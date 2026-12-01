"""Single entry: noisy text → normalized Roman Urdu."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

from src.rules.baseline import RuleNormalizer

Backend = Literal["rules", "llm"]


class NormalizerPipeline:
    """Orchestrates rules now; LoRA LLM via Module 3."""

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

        if backend == "rules":
            self._rules = RuleNormalizer()
        elif backend == "llm":
            from src.model.normalize_llm import LlmNormalizer

            path = adapter_dir
            if path is None:
                raise ValueError("adapter_dir is required for backend=llm")
            self._llm = LlmNormalizer.from_pretrained(
                path,
                max_new_tokens=max_new_tokens,
                load_in_4bit=load_in_4bit,
            )
        else:
            raise ValueError(f"Unknown backend: {backend}")

    def normalize(self, noisy_text: str) -> dict[str, Any]:
        """Normalize one sentence; return structured result."""
        if self.backend == "rules":
            assert self._rules is not None
            out = self._rules.normalize(noisy_text)
            out["backend"] = "rules"
            return out

        assert self._llm is not None
        result = self._llm.normalize(noisy_text)
        return {
            "noisy_text": result.noisy_text,
            "normalized_text": result.normalized_text,
            "mean_logprob": result.mean_logprob,
            "backend": "llm",
        }
