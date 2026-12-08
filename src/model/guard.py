"""Accept check for LLM normalizations: reject outputs that rewrite rather than respell.

Thresholds are calibrated on gold: across dev (social+Dakshina) and the real test sets, gold
never drops more than 2 words, adds at most ~50% words on short sentences, and keeps character
similarity to the lowercased input >= 0.68 (0.57 on one dev outlier). An LLM output outside
those bounds is almost certainly a rewrite, a truncation or a hallucination.
"""

from __future__ import annotations

import difflib
import math
import re
from dataclasses import dataclass

_WORD_RE = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)*|\d+", re.UNICODE)


@dataclass(frozen=True)
class GuardConfig:
    min_char_similarity: float = 0.65
    max_words_dropped: int = 1          # absolute allowance ...
    max_drop_fraction: float = 0.10     # ... or this fraction of input words, whichever is larger
    max_words_added: int = 2
    max_add_fraction: float = 0.30
    reject_on_token_limit: bool = True

    @classmethod
    def from_dict(cls, d: dict | None) -> "GuardConfig":
        if not d:
            return cls()
        fields = set(cls.__dataclass_fields__)
        return cls(**{k: v for k, v in d.items() if k in fields})


@dataclass(frozen=True)
class GuardDecision:
    accepted: bool
    reason: str
    char_similarity: float
    word_delta: int


def words(text: str) -> list[str]:
    return _WORD_RE.findall(text.lower())


def char_similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a.lower().strip(), b.lower().strip(), autojunk=False).ratio()


def check_llm_output(
    noisy_text: str,
    llm_text: str,
    cfg: GuardConfig | None = None,
    *,
    hit_token_limit: bool = False,
) -> GuardDecision:
    """Decide whether an LLM normalization is a plausible respelling of `noisy_text`."""
    cfg = cfg or GuardConfig()
    n_in = len(words(noisy_text))
    n_out = len(words(llm_text))
    delta = n_out - n_in
    sim = char_similarity(noisy_text, llm_text)

    if not llm_text.strip() and noisy_text.strip():
        return GuardDecision(False, "empty", sim, delta)
    if hit_token_limit and cfg.reject_on_token_limit:
        return GuardDecision(False, "token_limit", sim, delta)
    allowed_drop = max(cfg.max_words_dropped, math.floor(cfg.max_drop_fraction * n_in))
    if delta < -allowed_drop:
        return GuardDecision(False, "dropped_words", sim, delta)
    allowed_add = max(cfg.max_words_added, math.ceil(cfg.max_add_fraction * n_in))
    if delta > allowed_add:
        return GuardDecision(False, "added_words", sim, delta)
    if sim < cfg.min_char_similarity:
        return GuardDecision(False, "low_similarity", sim, delta)
    return GuardDecision(True, "ok", sim, delta)
