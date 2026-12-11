"""Single entry: noisy text → normalized Roman Urdu.

Backends:
  rules    rule / lexicon / context normalizer (baseline)
  llm      LoRA LLM output as is
  guarded  LLM output if it passes the accept check (src/model/guard.py), else the rule output
  hybrid   rule output; only weak/unknown tokens take the aligned LLM word
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

from src.rules.baseline import RuleNormalizer

Backend = Literal["rules", "llm", "guarded", "hybrid"]
BACKENDS = ("rules", "llm", "guarded", "hybrid")


class NormalizerPipeline:
    """Orchestrates rules, LoRA LLM, guarded LLM, or hybrid (rules + LLM on unknowns).

    Optional Module 4 LID: when ``protect_en_ne=True``, English and name tokens
    tagged on the *noisy* side are restored after normalization so the LLM/rules
    cannot rewrite ``movie`` / ``Nawaz`` into Urdu-looking spellings.
    """

    def __init__(
        self,
        backend: Backend = "rules",
        *,
        adapter_dir: str | Path | None = None,
        max_new_tokens: int = 256,
        batch_size: int = 16,
        load_in_4bit: bool = True,
        guard_config: dict | None = None,
        llm: Any = None,
        protect_en_ne: bool = False,
    ) -> None:
        if backend not in BACKENDS:
            raise ValueError(f"Unknown backend: {backend}")
        self.backend = backend
        self._rules: RuleNormalizer | None = None
        self._llm = llm
        self.protect_en_ne = protect_en_ne
        self._lid = None
        if protect_en_ne:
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

    @property
    def llm(self) -> Any:
        return self._llm

    def normalize(self, noisy_text: str) -> dict[str, Any]:
        """Normalize one sentence; return structured result."""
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
        if self.protect_en_ne:
            outs = [self._apply_lid_protect(o) for o in outs]
        return outs

    def _apply_lid_protect(self, out: dict[str, Any]) -> dict[str, Any]:
        from src.lid.protect import protect_en_ne

        assert self._lid is not None
        protected, preds = protect_en_ne(
            out["noisy_text"], out["normalized_text"], lid=self._lid
        )
        out = dict(out)
        out["normalized_before_lid"] = out["normalized_text"]
        out["normalized_text"] = protected
        out["lid"] = [
            {"word": p.word, "lang": p.lang, "probability": p.probability, "how": p.how}
            for p in preds
        ]
        out["lid_protect"] = True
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
        if need:
            results = self._llm.normalize_batch([noisy_texts[i] for i in need])
            llm_text = {i: r.normalized_text for i, r in zip(need, results)}
        outs = []
        for i, text in enumerate(noisy_texts):
            out = merge_rules_llm(
                text, engine=engine, llm_text=llm_text.get(i, ""), rule_toks=rule_toks[i]
            )
            out["llm_text"] = llm_text.get(i)
            outs.append(out)
        return outs
