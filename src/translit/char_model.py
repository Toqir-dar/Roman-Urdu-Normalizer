"""Character-level Roman → Urdu transliteration model for words not in the dictionary.

A small Transformer encoder-decoder (about 1.4M parameters) trained on the dictionary's
word pairs. It runs on CPU: training takes under an hour, decoding a word a few milliseconds.
"""

from __future__ import annotations

import json
import math
import random
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import torch
from torch import nn

PAD, BOS, EOS, UNK = 0, 1, 2, 3
SPECIALS = ["<pad>", "<s>", "</s>", "<unk>"]


@dataclass
class CharModelConfig:
    d_model: int = 128             # 256 was 2.5x slower per step on CPU
    nhead: int = 4
    num_encoder_layers: int = 3
    num_decoder_layers: int = 3
    dim_feedforward: int = 512
    dropout: float = 0.1
    max_len: int = 40


class Vocab:
    def __init__(self, chars: list[str]) -> None:
        self.itos = SPECIALS + [c for c in chars if c not in SPECIALS]
        self.stoi = {c: i for i, c in enumerate(self.itos)}

    @classmethod
    def from_words(cls, words: list[str]) -> "Vocab":
        return cls(sorted({c for w in words for c in w}))

    def encode(self, word: str) -> list[int]:
        return [self.stoi.get(c, UNK) for c in word]

    def decode(self, ids: list[int]) -> str:
        out = []
        for i in ids:
            if i == EOS:
                break
            if i >= len(SPECIALS):
                out.append(self.itos[i])
        return "".join(out)

    def __len__(self) -> int:
        return len(self.itos)


class CharTransformer(nn.Module):
    def __init__(self, n_src: int, n_tgt: int, cfg: CharModelConfig) -> None:
        super().__init__()
        self.cfg = cfg
        self.src_emb = nn.Embedding(n_src, cfg.d_model, padding_idx=PAD)
        self.tgt_emb = nn.Embedding(n_tgt, cfg.d_model, padding_idx=PAD)
        self.pos = nn.Embedding(cfg.max_len + 2, cfg.d_model)
        self.tf = nn.Transformer(
            d_model=cfg.d_model,
            nhead=cfg.nhead,
            num_encoder_layers=cfg.num_encoder_layers,
            num_decoder_layers=cfg.num_decoder_layers,
            dim_feedforward=cfg.dim_feedforward,
            dropout=cfg.dropout,
            batch_first=True,
            norm_first=True,
        )
        self.out = nn.Linear(cfg.d_model, n_tgt)
        self.scale = math.sqrt(cfg.d_model)

    def _embed(self, emb: nn.Embedding, x: torch.Tensor) -> torch.Tensor:
        pos = torch.arange(x.size(1), device=x.device).unsqueeze(0)
        return emb(x) * self.scale + self.pos(pos)

    def encode(self, src: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        mask = src == PAD
        return self.tf.encoder(self._embed(self.src_emb, src), src_key_padding_mask=mask), mask

    def decode(self, tgt: torch.Tensor, memory: torch.Tensor, src_mask: torch.Tensor) -> torch.Tensor:
        causal = nn.Transformer.generate_square_subsequent_mask(tgt.size(1), device=tgt.device, dtype=torch.bool)
        h = self.tf.decoder(
            self._embed(self.tgt_emb, tgt),
            memory,
            tgt_mask=causal,
            tgt_key_padding_mask=tgt == PAD,
            memory_key_padding_mask=src_mask,
        )
        return self.out(h)

    def forward(self, src: torch.Tensor, tgt_in: torch.Tensor) -> torch.Tensor:
        memory, src_mask = self.encode(src)
        return self.decode(tgt_in, memory, src_mask)


def _pad(seqs: list[list[int]]) -> torch.Tensor:
    n = max(len(s) for s in seqs)
    return torch.tensor([s + [PAD] * (n - len(s)) for s in seqs], dtype=torch.long)


class CharTranslitModel:
    """Load / train / decode wrapper around :class:`CharTransformer`."""

    def __init__(self, model: CharTransformer, src: Vocab, tgt: Vocab) -> None:
        self.model = model.eval()
        self.src = src
        self.tgt = tgt
        self._cache: dict[tuple[str, int], tuple[str, float]] = {}

    # ------------------------------------------------------------------ decode
    @torch.no_grad()
    def greedy(self, words: list[str], batch_size: int = 512) -> list[str]:
        out: list[str] = []
        max_len = self.model.cfg.max_len
        for k in range(0, len(words), batch_size):
            chunk = words[k : k + batch_size]
            src = _pad([self.src.encode(w[:max_len]) for w in chunk])
            memory, mask = self.model.encode(src)
            ys = torch.full((len(chunk), 1), BOS, dtype=torch.long)
            done = torch.zeros(len(chunk), dtype=torch.bool)
            for _ in range(max_len + 1):
                nxt = self.model.decode(ys, memory, mask)[:, -1].argmax(-1)
                nxt = torch.where(done, torch.full_like(nxt, PAD), nxt)
                ys = torch.cat([ys, nxt.unsqueeze(1)], dim=1)
                done |= nxt == EOS
                if bool(done.all()):
                    break
            out.extend(self.tgt.decode(row[1:].tolist()) for row in ys)
        return out

    @torch.no_grad()
    def beam(self, word: str, beam_size: int = 5) -> tuple[str, float]:
        """Best Urdu spelling and its probability (length-normalized beam search)."""
        key = (word, beam_size)
        if key in self._cache:
            return self._cache[key]
        max_len = self.model.cfg.max_len
        src = _pad([self.src.encode(word[:max_len])])
        memory, mask = self.model.encode(src)
        beams: list[tuple[list[int], float]] = [([BOS], 0.0)]
        finished: list[tuple[list[int], float]] = []
        for _ in range(max_len + 1):
            ys = _pad([b[0] for b in beams])
            logp = self.model.decode(ys, memory.expand(len(beams), -1, -1), mask.expand(len(beams), -1))
            logp = logp[:, -1].log_softmax(-1)
            cand = []
            for (seq, score), row in zip(beams, logp):
                top = row.topk(beam_size)
                for lp, idx in zip(top.values.tolist(), top.indices.tolist()):
                    cand.append((seq + [idx], score + lp))
            cand.sort(key=lambda c: c[1], reverse=True)
            beams = []
            for seq, score in cand:
                if seq[-1] == EOS:
                    finished.append((seq, score))
                else:
                    beams.append((seq, score))
                if len(beams) == beam_size:
                    break
            if len(finished) >= beam_size or not beams:
                break
        pool = finished or beams
        best_seq, best = max(pool, key=lambda c: c[1] / max(len(c[0]) - 1, 1))
        result = (self.tgt.decode(best_seq[1:]), math.exp(best))
        self._cache[key] = result
        return result

    # ------------------------------------------------------------------ io
    def save(self, out_dir: Path) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        torch.save(self.model.state_dict(), out_dir / "char_model.pt")
        meta = {"config": asdict(self.model.cfg), "src": self.src.itos, "tgt": self.tgt.itos}
        (out_dir / "char_model.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")

    @classmethod
    def load(cls, out_dir: Path) -> "CharTranslitModel":
        meta = json.loads((out_dir / "char_model.json").read_text(encoding="utf-8"))
        src, tgt = Vocab(meta["src"]), Vocab(meta["tgt"])
        model = CharTransformer(len(src), len(tgt), CharModelConfig(**meta["config"]))
        model.load_state_dict(torch.load(out_dir / "char_model.pt", map_location="cpu", weights_only=True))
        return cls(model, src, tgt)

    # ------------------------------------------------------------------ train
    @classmethod
    def train(
        cls,
        pairs: list[tuple[str, str]],
        val_pairs: list[tuple[str, str]],
        *,
        cfg: CharModelConfig | None = None,
        epochs: int = 60,
        batch_size: int = 256,
        lr: float = 5e-4,
        warmup_steps: int = 500,
        label_smoothing: float = 0.1,
        eval_every: int = 5,
        patience: int = 3,
        seed: int = 2026,
        log=print,
    ) -> "CharTranslitModel":
        cfg = cfg or CharModelConfig()
        random.seed(seed)
        torch.manual_seed(seed)
        pairs = [(r, u) for r, u in pairs if len(r) <= cfg.max_len and len(u) <= cfg.max_len]
        src = Vocab.from_words([r for r, _ in pairs])
        tgt = Vocab.from_words([u for _, u in pairs])
        model = CharTransformer(len(src), len(tgt), cfg)
        wrapper = cls(model, src, tgt)
        n_params = sum(p.numel() for p in model.parameters())
        log(f"char model: {n_params / 1e6:.2f}M params, src vocab {len(src)}, tgt vocab {len(tgt)}, "
            f"{len(pairs)} train pairs, {len(val_pairs)} val pairs")

        opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)
        steps_per_epoch = math.ceil(len(pairs) / batch_size)
        total = steps_per_epoch * epochs

        def schedule(step: int) -> float:
            if step < warmup_steps:
                return (step + 1) / warmup_steps
            return 0.5 * (1 + math.cos(math.pi * (step - warmup_steps) / max(total - warmup_steps, 1)))

        sched = torch.optim.lr_scheduler.LambdaLR(opt, schedule)
        loss_fn = nn.CrossEntropyLoss(ignore_index=PAD, label_smoothing=label_smoothing)
        best_acc, best_state, bad = -1.0, None, 0
        t0 = time.time()
        for epoch in range(1, epochs + 1):
            model.train()
            random.shuffle(pairs)
            total_loss = 0.0
            for k in range(0, len(pairs), batch_size):
                batch = pairs[k : k + batch_size]
                s = _pad([src.encode(r) for r, _ in batch])
                t = _pad([[BOS] + tgt.encode(u) + [EOS] for _, u in batch])
                logits = model(s, t[:, :-1])
                loss = loss_fn(logits.reshape(-1, logits.size(-1)), t[:, 1:].reshape(-1))
                opt.zero_grad()
                loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
                sched.step()
                total_loss += loss.item() * len(batch)
            msg = f"epoch {epoch:3d}  loss {total_loss / len(pairs):.4f}  {time.time() - t0:.0f}s"
            if epoch % eval_every == 0 or epoch == epochs:
                model.eval()
                preds = wrapper.greedy([r for r, _ in val_pairs])
                acc = sum(p == u for p, (_, u) in zip(preds, val_pairs)) / max(len(val_pairs), 1)
                msg += f"  val word acc {acc:.4f}"
                if acc > best_acc:
                    best_acc, bad = acc, 0
                    best_state = {k: v.detach().clone() for k, v in model.state_dict().items()}
                else:
                    bad += 1
            log(msg)
            if bad >= patience:
                log(f"early stop: no val gain in {patience} evals")
                break
        if best_state is not None:
            model.load_state_dict(best_state)
        log(f"best val word acc {best_acc:.4f}")
        wrapper.model.eval()
        return wrapper
