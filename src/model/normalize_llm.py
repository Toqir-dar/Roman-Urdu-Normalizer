"""QLoRA normalizer: noisy Roman Urdu → canonical Roman Urdu (Module 3)."""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any

NORMALIZE_INSTRUCTION = (
    "Normalize noisy Roman Urdu to the project standard spelling. "
    "Keep English words and names unchanged. Output only the normalized sentence."
)

# Normalized output is about as long as the input (gold never adds more than ~50% words).
OUTPUT_TOKEN_RATIO = 1.5
OUTPUT_TOKEN_MARGIN = 16


@dataclass(frozen=True)
class LlmNormalizeResult:
    noisy_text: str
    normalized_text: str
    mean_logprob: float | None = None
    hit_token_limit: bool = False


def build_messages(noisy_text: str, gold: str | None = None) -> list[dict[str, str]]:
    """Chat messages for Qwen-style instruct models."""
    messages = [
        {"role": "system", "content": NORMALIZE_INSTRUCTION},
        {"role": "user", "content": noisy_text.strip()},
    ]
    if gold is not None:
        messages.append({"role": "assistant", "content": gold.strip()})
    return messages


def format_chat(
    tokenizer: Any,
    noisy_text: str,
    gold: str | None = None,
    *,
    add_generation_prompt: bool = False,
) -> str:
    """Apply the tokenizer chat template."""
    messages = build_messages(noisy_text, gold)
    return tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=add_generation_prompt or gold is None,
    )


def build_training_features(
    tokenizer: Any,
    noisy_text: str,
    gold: str,
    *,
    max_length: int,
) -> dict[str, list[int]] | None:
    """Tokenize one SFT pair with loss on the answer only.

    Prompt tokens (system + user + assistant header) get label -100, so the model is trained
    only to produce the normalized sentence and the end-of-turn token. Returns None if the
    pair does not fit in `max_length` (truncating would cut the answer).
    """
    prompt = format_chat(tokenizer, noisy_text, add_generation_prompt=True)
    full = format_chat(tokenizer, noisy_text, gold)
    if not full.startswith(prompt):
        raise ValueError("Chat template: prompt is not a prefix of the full conversation")
    prompt_ids = tokenizer(prompt, add_special_tokens=False)["input_ids"]
    full_ids = tokenizer(full, add_special_tokens=False)["input_ids"]
    if full_ids[: len(prompt_ids)] != prompt_ids:
        raise ValueError("Tokenization of the prompt changes when the answer is appended")
    if len(full_ids) > max_length:
        return None
    labels = [-100] * len(prompt_ids) + full_ids[len(prompt_ids):]
    return {"input_ids": full_ids, "attention_mask": [1] * len(full_ids), "labels": labels}


def _clean_generation(text: str) -> str:
    text = (text or "").strip()
    # Drop accidental chat markers / multi-line spills
    for marker in ("<|im_end|>", "<|endoftext|>", "</s>"):
        if marker in text:
            text = text.split(marker)[0].strip()
    first = text.splitlines()[0].strip() if text else ""
    return first


class LlmNormalizer:
    """Inference wrapper for the fine-tuned normalize adapter."""

    def __init__(
        self,
        model: Any,
        tokenizer: Any,
        *,
        max_new_tokens: int = 256,
        batch_size: int = 16,
        device: str | None = None,
        compute_logprob: bool = True,
    ) -> None:
        self.model = model
        self.tokenizer = tokenizer
        self.max_new_tokens = max_new_tokens  # hard cap; per batch the limit follows input length
        self.batch_size = batch_size
        self.device = device
        self.compute_logprob = compute_logprob
        # Batched generation needs left padding so every prompt ends at the same position.
        self.tokenizer.padding_side = "left"
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token

    @classmethod
    def from_pretrained(
        cls,
        adapter_dir: str | Path,
        *,
        base_model: str | None = None,
        max_new_tokens: int = 256,
        batch_size: int = 16,
        load_in_4bit: bool = True,
        compute_logprob: bool = True,
    ) -> "LlmNormalizer":
        """Load base model + LoRA adapter from `adapters/normalize_qwen15` (or similar)."""
        try:
            import torch
            from peft import PeftModel
            from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        except ImportError as exc:
            raise ImportError(
                "Module 3 needs torch/transformers/peft. "
                "Install with: pip install -r requirements-ml.txt"
            ) from exc

        adapter_path = Path(adapter_dir)
        if not adapter_path.exists():
            raise FileNotFoundError(
                f"Adapter not found: {adapter_path}. "
                "Train first: python scripts/train_normalize.py"
            )

        meta_path = adapter_path / "normalize_meta.json"
        meta: dict[str, Any] = {}
        if meta_path.exists():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        model_name = base_model or meta.get("base_model") or "Qwen/Qwen2.5-1.5B-Instruct"

        tokenizer = AutoTokenizer.from_pretrained(adapter_path, trust_remote_code=True)

        use_cuda = torch.cuda.is_available()
        kwargs: dict[str, Any] = {"trust_remote_code": True}
        if use_cuda and load_in_4bit:
            major, _ = torch.cuda.get_device_capability()
            compute = torch.bfloat16 if major >= 8 else torch.float16
            kwargs["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_compute_dtype=compute,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_quant_type="nf4",
            )
            kwargs["device_map"] = {"": 0}
        elif use_cuda:
            kwargs["torch_dtype"] = torch.float16
            kwargs["device_map"] = {"": 0}
        else:
            # CPU: bf16 halves RAM vs fp32 so a 1.5B adapter can load on 8 GB machines.
            kwargs["torch_dtype"] = torch.bfloat16

        base = AutoModelForCausalLM.from_pretrained(model_name, **kwargs)
        model = PeftModel.from_pretrained(base, str(adapter_path))
        if not use_cuda:
            model = model.to("cpu")
        model.eval()

        param_device = next(model.parameters()).device
        return cls(
            model,
            tokenizer,
            max_new_tokens=max_new_tokens,
            batch_size=batch_size,
            device=str(param_device),
            compute_logprob=compute_logprob,
        )

    def _resolve_device(self):
        import torch

        if self.device is not None:
            return torch.device(self.device)
        try:
            return next(self.model.parameters()).device
        except StopIteration:
            return torch.device("cpu")

    def _token_limit(self, texts: list[str]) -> int:
        longest = max(len(self.tokenizer(t, add_special_tokens=False)["input_ids"]) for t in texts)
        limit = int(math.ceil(longest * OUTPUT_TOKEN_RATIO)) + OUTPUT_TOKEN_MARGIN
        return max(8, min(limit, self.max_new_tokens))

    def _generate_batch(self, texts: list[str]) -> list[LlmNormalizeResult]:
        import torch

        prompts = [format_chat(self.tokenizer, t, add_generation_prompt=True) for t in texts]
        device = self._resolve_device()
        enc = self.tokenizer(prompts, return_tensors="pt", padding=True, add_special_tokens=False)
        enc = {k: v.to(device) for k, v in enc.items()}
        limit = self._token_limit(texts)

        eos_ids = {self.tokenizer.eos_token_id}
        im_end = self.tokenizer.convert_tokens_to_ids("<|im_end|>")
        if isinstance(im_end, int) and im_end >= 0 and im_end != self.tokenizer.unk_token_id:
            eos_ids.add(im_end)
        eos_ids.discard(None)

        with torch.no_grad():
            out = self.model.generate(
                **enc,
                max_new_tokens=limit,
                do_sample=False,
                pad_token_id=self.tokenizer.pad_token_id,
                eos_token_id=sorted(eos_ids),
                return_dict_in_generate=True,
                output_scores=self.compute_logprob,
            )

        prompt_len = enc["input_ids"].shape[1]
        gen = out.sequences[:, prompt_len:]
        chosen = None
        if self.compute_logprob:
            # Gather only the chosen-token logprob at each step. Stacking the full
            # vocab log-softmax ([batch, steps, vocab]) OOMs on a T4 at batch 16.
            chosen_steps = []
            for t, scores in enumerate(out.scores):
                logp = torch.log_softmax(scores.float(), dim=-1)
                tok = gen[:, t].clamp(min=0)
                chosen_steps.append(logp.gather(-1, tok.unsqueeze(-1)).squeeze(-1))
            chosen = torch.stack(chosen_steps, dim=1) if chosen_steps else None

        results: list[LlmNormalizeResult] = []
        for i, noisy in enumerate(texts):
            ids = gen[i].tolist()
            n_tokens = len(ids)
            for j, tok in enumerate(ids):
                if tok in eos_ids:
                    n_tokens = j + 1  # include the end token in the score
                    break
            hit_limit = n_tokens == len(ids) and (not ids or ids[-1] not in eos_ids) and len(ids) >= limit
            mean_lp = None
            if chosen is not None:
                lp = chosen[i, :n_tokens]
                mean_lp = float(lp.mean()) if n_tokens else None
            text = _clean_generation(self.tokenizer.decode(ids[:n_tokens], skip_special_tokens=True))
            results.append(
                LlmNormalizeResult(
                    noisy_text=noisy,
                    normalized_text=text,
                    mean_logprob=mean_lp,
                    hit_token_limit=hit_limit,
                )
            )
        return results

    def normalize_batch(self, noisy_texts: list[str]) -> list[LlmNormalizeResult]:
        """Greedy-normalize many sentences; batches are length-sorted to cut padding."""
        if not noisy_texts:
            return []
        order = sorted(range(len(noisy_texts)), key=lambda i: len(noisy_texts[i]))
        results: list[LlmNormalizeResult | None] = [None] * len(noisy_texts)
        for start in range(0, len(order), self.batch_size):
            idx = order[start : start + self.batch_size]
            batch = [noisy_texts[i].strip() for i in idx]
            for i, res in zip(idx, self._generate_batch(batch)):
                results[i] = res
        return [r for r in results if r is not None]

    def normalize(self, noisy_text: str) -> LlmNormalizeResult:
        return self.normalize_batch([noisy_text])[0]
