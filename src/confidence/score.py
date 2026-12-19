"""Token and sentence confidence for Module 5.

Sources
-------
- Rule ``how`` tags: lexicon hits are trusted; unknown/fuzzy are not.
- LID probability: English/name tags stay high because the gate keeps them.
- LLM ``mean_logprob``: converted with exp() to a 0–1 sentence score.
- Surface similarity: a rewrite that barely resembles the noisy word is down-weighted.
"""

from __future__ import annotations

import difflib
import math
from typing import Any

# Rule decisions and how much we trust a *change* they propose.
HOW_CONFIDENCE: dict[str, float] = {
    "canon": 0.96,
    "curated": 0.96,
    "keep": 0.98,
    "english": 0.98,
    "name": 0.98,
    "split": 0.90,
    "context": 0.82,
    "elongation": 0.80,
    "izafat": 0.95,
    "symbol": 1.00,
    "fuzzy": 0.62,
    "unknown": 0.32,
    "elongation-unknown": 0.30,
    "hybrid-llm": 0.68,
}

DEFAULT_HOW = 0.55
# Trusted rule decisions may rewrite short tokens (`v` → `bhi`); do not punish those.
TRUSTED_HOW = frozenset(
    {
        "canon",
        "curated",
        "keep",
        "english",
        "name",
        "split",
        "context",
        "elongation",
        "izafat",
        "symbol",
    }
)


def logprob_to_prob(mean_logprob: float | None) -> float | None:
    """Map mean token log-probability to (0, 1]. None stays None."""
    if mean_logprob is None:
        return None
    # Clamp so a very negative score does not underflow to 0.
    return float(min(1.0, max(0.0, math.exp(max(mean_logprob, -20.0)))))


def surface_similarity(a: str, b: str) -> float:
    # Ignore spaces so a split (`hojaiga` → `ho jayega`) still looks like a respelling.
    left = a.lower().replace(" ", "")
    right = b.lower().replace(" ", "")
    return difflib.SequenceMatcher(None, left, right, autojunk=False).ratio()


def score_token(
    *,
    noisy: str,
    proposed: str,
    lang: str,
    how: str | None = None,
    lid_probability: float | None = None,
    sentence_llm_prob: float | None = None,
    rule_agrees: bool | None = None,
) -> float:
    """Return confidence in [0, 1] that ``proposed`` is a safe replacement."""
    if lang in {"EN", "NE", "OTH"}:
        return float(lid_probability if lid_probability is not None else 0.95)

    unchanged = noisy.lower() == proposed.lower()
    how_score = HOW_CONFIDENCE.get(how or "", DEFAULT_HOW if how else None)

    parts: list[float] = []
    if how_score is not None:
        parts.append(how_score)
    if sentence_llm_prob is not None:
        parts.append(sentence_llm_prob)
    if lid_probability is not None:
        parts.append(0.5 + 0.5 * lid_probability)  # LID is a weak prior for UR
    if rule_agrees is True:
        parts.append(0.92)  # LLM/hybrid agreed with the rule spelling
    elif rule_agrees is False:
        parts.append(0.42)  # disagreement: trust the rewrite less

    if not parts:
        parts.append(0.70 if unchanged else 0.45)

    conf = sum(parts) / len(parts)
    if unchanged:
        conf = max(conf, 0.88)
    elif how not in TRUSTED_HOW:
        sim = surface_similarity(noisy, proposed)
        # Wild rewrites (ghr → ghari) get pulled down unless the rule was trusted.
        conf *= 0.55 + 0.45 * sim
    return float(min(1.0, max(0.0, conf)))


def _tok_field(tok: Any, name: str) -> str:
    if isinstance(tok, dict):
        return str(tok.get(name, ""))
    return str(getattr(tok, name, ""))


def rule_how_map(tokens: list[Any] | None) -> dict[str, str]:
    """noisy-word (lower) → rule ``how`` tag, last write wins."""
    out: dict[str, str] = {}
    if not tokens:
        return out
    for tok in tokens:
        noisy = _tok_field(tok, "noisy")
        if noisy:
            out[noisy.lower()] = _tok_field(tok, "how")
    return out


def rule_norm_map(tokens: list[Any] | None) -> dict[str, str]:
    """noisy-word (lower) → rule normalized spelling, last write wins."""
    out: dict[str, str] = {}
    if not tokens:
        return out
    for tok in tokens:
        noisy = _tok_field(tok, "noisy")
        if noisy:
            out[noisy.lower()] = _tok_field(tok, "norm")
    return out
