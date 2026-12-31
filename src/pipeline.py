"""Connected pipeline (Modules 1–6): noisy Roman Urdu → normalized text → Urdu script.

Stages
------
1. **Normalize** (Module 1 rules and/or Module 3 LoRA)
   - ``rules``    lexicon / context baseline
   - ``llm``      frozen run2 LoRA output
   - ``guarded``  LLM if accept-check passes, else rules
   - ``hybrid``   rules; weak/unknown tokens take aligned LLM words  ← default
2. **LID** (Module 4) — tag each noisy token UR/EN/NE/OTH
3. **Protect** (Module 4) — restore EN/NE surface forms after normalize
4. **Confidence** (Module 5) — keep original spelling when unsure; optional sentence abstain
5. **Transliterate** (Module 6) — normalized Roman Urdu → Urdu script (``urdu_text``)

Module 2 (human gold audit) is offline data quality, not a runtime stage.
Module 7 (sentiment) plugs in later.

Load everything from config::

    pipe = NormalizerPipeline.from_config("configs/default.yaml")
    pipe.normalize("mujhy kl ghr jana h please Nawaz")
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

import yaml

from src.rules.baseline import RuleNormalizer

Backend = Literal["rules", "llm", "guarded", "hybrid"]
BACKENDS = ("rules", "llm", "guarded", "hybrid")
ROOT = Path(__file__).resolve().parents[1]


class NormalizerPipeline:
    """End-to-end normalizer: backend → LID → EN/NE protect → confidence gate."""

    def __init__(
        self,
        backend: Backend = "hybrid",
        *,
        adapter_dir: str | Path | None = None,
        max_new_tokens: int = 256,
        batch_size: int = 16,
        load_in_4bit: bool = True,
        guard_config: dict | None = None,
        llm: Any = None,
        lid_enabled: bool = True,
        protect_en_ne: bool = True,
        confidence_enabled: bool = True,
        confidence_threshold: float = 0.5,
        abstain_sentence: bool = True,
        transliterator: Any = None,
    ) -> None:
        if backend not in BACKENDS:
            raise ValueError(f"Unknown backend: {backend}")
        self.backend = backend
        self._rules: RuleNormalizer | None = None
        self._llm = llm
        self.lid_enabled = lid_enabled
        self.protect_en_ne = protect_en_ne
        self.confidence_enabled = confidence_enabled
        self.confidence_threshold = confidence_threshold
        self.abstain_sentence = abstain_sentence
        self._translit = transliterator
        self._lid = None
        if lid_enabled or protect_en_ne:
            from src.lid.classifier import WordLanguageIdentifier

            self._lid = WordLanguageIdentifier()

        from src.model.guard import GuardConfig

        self.guard_config = GuardConfig.from_dict(guard_config)

        if backend in ("rules", "guarded", "hybrid"):
            self._rules = RuleNormalizer()

        if backend in ("llm", "guarded", "hybrid") and self._llm is None:
            from src.model.normalize_llm import LlmNormalizer

            if adapter_dir is None:
                raise ValueError("adapter_dir is required for backend=llm|guarded|hybrid")
            self._llm = LlmNormalizer.from_pretrained(
                adapter_dir,
                max_new_tokens=max_new_tokens,
                batch_size=batch_size,
                load_in_4bit=load_in_4bit,
            )

    # ------------------------------------------------------------------ factory
    @classmethod
    def from_config(
        cls,
        config_path: str | Path | None = None,
        *,
        backend: Backend | None = None,
        adapter_dir: str | Path | None = None,
        llm: Any = None,
        require_llm: bool = False,
    ) -> "NormalizerPipeline":
        """Build the connected pipeline from ``configs/default.yaml`` (or given path).

        If the requested backend needs an LLM adapter that is missing and
        ``require_llm`` is False, falls back to ``rules`` (+ LID) so CPU-only
        machines still run the Module 1+4 path.
        """
        path = Path(config_path) if config_path else ROOT / "configs" / "default.yaml"
        with path.open(encoding="utf-8") as f:
            cfg = yaml.safe_load(f) or {}
        ncfg = cfg.get("normalize") or {}
        lid_cfg = cfg.get("lid") or {}
        conf_cfg = cfg.get("confidence") or {}
        tr_cfg = cfg.get("translit") or {}
        chosen: Backend = backend or str(ncfg.get("backend", "hybrid"))  # type: ignore[assignment]
        if chosen not in BACKENDS:
            raise ValueError(f"Unknown backend in config: {chosen}")

        adapter = adapter_dir or (ROOT / ncfg.get("adapter_dir", "adapters/normalize_qwen15_run2"))
        adapter_path = Path(adapter) if adapter is not None else None
        needs_llm = chosen in ("llm", "guarded", "hybrid")
        lid_on = bool(lid_cfg.get("enabled", True))
        protect = bool(lid_cfg.get("protect_en_ne", lid_on))

        has_cuda = False
        try:
            import torch

            has_cuda = bool(torch.cuda.is_available())
        except ImportError:
            has_cuda = False

        if needs_llm and llm is None:
            ok = adapter_path is not None and (
                adapter_path.is_dir()
                and (
                    (adapter_path / "adapter_config.json").exists()
                    or (adapter_path / "adapter_model.safetensors").exists()
                )
            )
            # Fine-tuned adapter can run on CPU (slower, fp32). Opt out with allow_cpu_infer: false.
            allow_cpu = bool(ncfg.get("allow_cpu_infer", True))
            if not ok:
                if require_llm:
                    raise FileNotFoundError(
                        f"LLM backend={chosen} needs adapter at {adapter_path}. "
                        "Unzip run2 adapter there, or pass backend='rules'."
                    )
                chosen = "rules"
            elif not has_cuda and not allow_cpu:
                if require_llm:
                    raise FileNotFoundError(
                        f"LLM backend={chosen} needs CUDA (allow_cpu_infer is false)."
                    )
                chosen = "rules"

        use_4bit = bool(ncfg.get("load_in_4bit", True)) and has_cuda
        batch = int(ncfg.get("eval_batch_size", 16))
        if chosen != "rules" and not has_cuda:
            batch = min(batch, 2)  # CPU: keep memory/latency sane

        transliterator = None
        dict_path = ROOT / tr_cfg.get("dictionary", "data/translit/dictionary.json")
        if bool(tr_cfg.get("enabled", False)) and dict_path.exists():
            from src.translit.transliterator import Transliterator

            transliterator = Transliterator.from_config(path)

        return cls(
            backend=chosen,
            adapter_dir=adapter_path if chosen != "rules" else None,
            max_new_tokens=int(ncfg.get("max_new_tokens", 256)),
            batch_size=batch,
            load_in_4bit=use_4bit,
            guard_config=cfg.get("guard"),
            llm=llm,
            lid_enabled=lid_on,
            protect_en_ne=protect,
            confidence_enabled=bool(conf_cfg.get("enabled", True)),
            confidence_threshold=float(conf_cfg.get("threshold", 0.5)),
            abstain_sentence=bool(conf_cfg.get("abstain_sentence", True)),
            transliterator=transliterator,
        )

    @property
    def llm(self) -> Any:
        return self._llm

    @property
    def stages(self) -> list[str]:
        """Runtime stages active in this pipeline instance."""
        out = [f"normalize:{self.backend}"]
        if self.lid_enabled:
            out.append("lid:tag")
        if self.protect_en_ne:
            out.append("lid:protect_en_ne")
        if self.confidence_enabled:
            out.append("confidence:gate")
        if self._translit is not None:
            out.append("translit:urdu" if self._translit.has_model else "translit:urdu(dict-only)")
        return out

    @property
    def transliterator(self) -> Any:
        return self._translit

    def normalize(self, noisy_text: str) -> dict[str, Any]:
        """Normalize one sentence; return structured result with stage metadata."""
        return self.normalize_batch([noisy_text])[0]

    def normalize_batch(self, noisy_texts: list[str]) -> list[dict[str, Any]]:
        """Normalize many sentences (LLM calls are batched)."""
        if self.backend == "rules":
            assert self._rules is not None
            outs = []
            for text in noisy_texts:
                out = self._rules.normalize(text)
                out["backend"] = "rules"
                outs.append(out)
        elif self.backend == "llm":
            outs = [self._llm_dict(r) for r in self._llm.normalize_batch(noisy_texts)]
        elif self.backend == "guarded":
            outs = self._guarded_batch(noisy_texts)
        else:
            outs = self._hybrid_batch(noisy_texts)

        if self.lid_enabled or self.protect_en_ne:
            outs = [self._apply_lid(o) for o in outs]
        if self.confidence_enabled:
            outs = [self._apply_confidence(o) for o in outs]
        if self._translit is not None:
            outs = [self._apply_translit(o) for o in outs]
        for o in outs:
            o["stages"] = list(self.stages)
        return outs

    def _apply_translit(self, out: dict[str, Any]) -> dict[str, Any]:
        if self._translit._lid is None and self._lid is not None:
            self._translit._lid = self._lid
        res = self._translit.transliterate(out["normalized_text"])
        out = dict(out)
        out["urdu_text"] = res["urdu_text"]
        out["translit"] = res["tokens"]
        return out

    def _apply_confidence(self, out: dict[str, Any]) -> dict[str, Any]:
        from src.confidence.apply import apply_to_result

        scored = dict(out)
        if not scored.get("tokens"):
            if self._rules is None:
                self._rules = RuleNormalizer()
            scored["tokens"] = self._rules.normalize(scored["noisy_text"])["tokens"]
        return apply_to_result(
            scored,
            threshold=self.confidence_threshold,
            abstain_sentence=self.abstain_sentence,
            lid=self._lid,
        )

    def _apply_lid(self, out: dict[str, Any]) -> dict[str, Any]:
        from src.lid.protect import protect_en_ne

        assert self._lid is not None
        out = dict(out)
        if self.protect_en_ne:
            protected, preds = protect_en_ne(
                out["noisy_text"], out["normalized_text"], lid=self._lid
            )
            out["normalized_before_lid"] = out["normalized_text"]
            out["normalized_text"] = protected
            out["lid_protect"] = True
        else:
            preds = self._lid.predict_text(out["noisy_text"])
            out["lid_protect"] = False
        out["lid"] = [
            {"word": p.word, "lang": p.lang, "probability": p.probability, "how": p.how}
            for p in preds
        ]
        return out

    # ------------------------------------------------------------------ backends
    @staticmethod
    def _llm_dict(result: Any) -> dict[str, Any]:
        return {
            "noisy_text": result.noisy_text,
            "normalized_text": result.normalized_text,
            "mean_logprob": result.mean_logprob,
            "hit_token_limit": result.hit_token_limit,
            "backend": "llm",
        }

    def _guarded_batch(self, noisy_texts: list[str]) -> list[dict[str, Any]]:
        from src.model.guard import check_llm_output

        assert self._rules is not None
        llm_results = self._llm.normalize_batch(noisy_texts)
        outs = []
        for text, res in zip(noisy_texts, llm_results):
            decision = check_llm_output(
                text, res.normalized_text, self.guard_config, hit_token_limit=res.hit_token_limit
            )
            if decision.accepted:
                normalized = res.normalized_text
            else:
                normalized = self._rules.normalize(text)["normalized_text"]
            outs.append(
                {
                    "noisy_text": text,
                    "normalized_text": normalized,
                    "llm_text": res.normalized_text,
                    "mean_logprob": res.mean_logprob,
                    "hit_token_limit": res.hit_token_limit,
                    "guard_accepted": decision.accepted,
                    "guard_reason": decision.reason,
                    "guard_char_similarity": round(decision.char_similarity, 4),
                    "backend": "guarded",
                }
            )
        return outs

    def _hybrid_batch(self, noisy_texts: list[str]) -> list[dict[str, Any]]:
        from src.model.hybrid_normalize import has_weak_tokens, merge_rules_llm

        assert self._rules is not None
        engine = self._rules._engine
        rule_toks = [engine.normalize(t) for t in noisy_texts]
        need = [i for i, toks in enumerate(rule_toks) if has_weak_tokens(toks)]
        llm_text: dict[int, str] = {}
        llm_logprob: dict[int, float | None] = {}
        if need:
            results = self._llm.normalize_batch([noisy_texts[i] for i in need])
            llm_text = {i: r.normalized_text for i, r in zip(need, results)}
            llm_logprob = {i: r.mean_logprob for i, r in zip(need, results)}
        outs = []
        for i, text in enumerate(noisy_texts):
            out = merge_rules_llm(
                text, engine=engine, llm_text=llm_text.get(i, ""), rule_toks=rule_toks[i]
            )
            out["llm_text"] = llm_text.get(i)
            if i in llm_logprob:
                out["mean_logprob"] = llm_logprob[i]
            outs.append(out)
        return outs
