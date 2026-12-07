"""Single entry: noisy text → normalized Roman Urdu."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

from src.rules.baseline import RuleNormalizer

Backend = Literal["rules", "llm", "hybrid"]


class NormalizerPipeline:
    """Orchestrates rules, LoRA LLM, or hybrid (rules + LLM on unknowns)."""

    def __init__(
        self,
        backend: Backend = "rules",
        *,
        adapter_dir: str | Path | None = None,
        max_new_tokens: int = 128,
        load_in_4bit: bool = True,
    ) -> None:
        self.backend = backend
        self._rules: RuleNormalizer | None = None
        self._llm = None

        if backend in ("rules", "hybrid"):
            self._rules = RuleNormalizer()

        if backend in ("llm", "hybrid"):
            from src.model.normalize_llm import LlmNormalizer

            path = adapter_dir
            if path is None:
                raise ValueError("adapter_dir is required for backend=llm|hybrid")
            self._llm = LlmNormalizer.from_pretrained(
                path,
                max_new_tokens=max_new_tokens,
                load_in_4bit=load_in_4bit,
            )

        if backend not in ("rules", "llm", "hybrid"):
            raise ValueError(f"Unknown backend: {backend}")

    def normalize(self, noisy_text: str) -> dict[str, Any]:
        """Normalize one sentence; return structured result."""
        if self.backend == "rules":
            assert self._rules is not None
            out = self._rules.normalize(noisy_text)
            out["backend"] = "rules"
            return out

        if self.backend == "llm":
            assert self._llm is not None
            result = self._llm.normalize(noisy_text)
            return {
                "noisy_text": result.noisy_text,
                "normalized_text": result.normalized_text,
                "mean_logprob": result.mean_logprob,
                "backend": "llm",
            }

        assert self._rules is not None and self._llm is not None
        from src.model.hybrid_normalize import WEAK_HOW, merge_rules_llm

        # build_v4 is imported by the rules package (dataset on sys.path)
        import build_v4  # noqa: WPS433

        engine = self._rules._engine
        rule_toks = engine.normalize(noisy_text)
        has_weak = any(
            t.get("how") in WEAK_HOW and build_v4.is_word(t["noisy"]) for t in rule_toks
        )
        if not has_weak:
            return merge_rules_llm(noisy_text, engine=engine, llm_text="")

        llm_text = self._llm.normalize(noisy_text).normalized_text
        return merge_rules_llm(noisy_text, engine=engine, llm_text=llm_text)
