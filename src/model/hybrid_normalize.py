"""Hybrid normalizer: keep strong rule hits, LLM only on weak/unknown tokens."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

_DATASET_DIR = Path(__file__).resolve().parents[2] / "dataset"
if str(_DATASET_DIR) not in sys.path:
    sys.path.insert(0, str(_DATASET_DIR))

import build_v4  # noqa: E402

# Rule decisions that usually beat free-form LLM edits
TRUSTED_HOW = frozenset(
    {
        "curated",
        "canon",
        "english",
        "name",
        "keep",
        "split",
        "context",
        "elongation",
        "izafat",
        "symbol",
    }
)
# Let the LLM propose a replacement (then lexicon-snap if possible)
WEAK_HOW = frozenset({"unknown", "elongation-unknown", "fuzzy"})


def _word_tokens(token_dicts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [t for t in token_dicts if build_v4.is_word(t["noisy"])]


def _tokenize_words(text: str) -> list[str]:
    return [
        text[a:b].lower()
        for a, b in ((m.start(), m.end()) for m in build_v4.TOKEN_RE.finditer(text))
        if build_v4.is_word(text[a:b])
    ]


def _best_skel(engine: Any, word: str) -> str | None:
    """Closest canon/core word with the same consonant skeleton."""
    w = (word or "").strip().lower()
    if len(w) < 2:
        return None
    # High bar (e.g. ghari→ghar ~0.89) so we do not rewrite valid forms (jana↛jane ~0.75)
    cands = [
        c
        for c in engine.skel.get(build_v4.skeleton(w), [])
        if (c in engine.canon or engine.core[c] >= 20)
        and build_v4.sim(w, c) >= 0.85
    ]
    if not cands:
        return None
    return max(cands, key=lambda c: (build_v4.sim(w, c), engine.core[c]))


def _snap_word(engine: Any, word: str, *, noisy: str | None = None) -> str:
    """Map an LLM/noisy word through lookup, fuzzy, then skeleton snap."""
    w = (word or "").strip().lower()
    if not w:
        return w
    hit = engine.lookup(w)
    if hit is not None:
        return hit[0]
    if re.search(r"(.)\1{2,}", w):
        for cand in (
            build_v4.squash(w, 1),
            build_v4.squash(w, 2),
            re.sub(r"(.)\1+", r"\1", w),
        ):
            h = engine.lookup(cand)
            if h:
                return h[0]
    fuzzy = engine.fuzzy(w)
    if fuzzy:
        return fuzzy
    sk = _best_skel(engine, w)
    if sk:
        return sk
    if noisy:
        n = noisy.strip().lower()
        if n and n != w:
            hit_n = engine.lookup(n)
            if hit_n is not None:
                return hit_n[0]
            fz_n = engine.fuzzy(n)
            if fz_n:
                return fz_n
            sk_n = _best_skel(engine, n)
            if sk_n:
                return sk_n
    return w


def merge_rules_llm(
    noisy_text: str,
    *,
    engine: Any,
    llm_text: str,
) -> dict[str, Any]:
    """Merge rule tokens with an LLM hypothesis.

    - Trusted rule hits stay.
    - Weak/unknown tokens take the aligned LLM word (lexicon-snapped).
    - If word counts diverge, fall back to rules(llm_text) full-sentence snap.
    """
    rule_toks = engine.normalize(noisy_text)
    weak = [
        t
        for t in rule_toks
        if t.get("how") in WEAK_HOW and build_v4.is_word(t["noisy"])
    ]

    if not weak:
        text = build_v4.render(noisy_text, rule_toks)
        return {
            "noisy_text": noisy_text,
            "normalized_text": text,
            "backend": "hybrid",
            "hybrid_mode": "rules_only",
            "tokens": rule_toks,
        }

    llm_words = _tokenize_words(llm_text)
    rule_words = _word_tokens(rule_toks)

    if len(llm_words) == len(rule_words):
        for tok, llm_w in zip(rule_words, llm_words):
            if tok.get("how") in WEAK_HOW:
                snapped = _snap_word(engine, llm_w, noisy=tok.get("noisy"))
                tok["norm"] = snapped
                tok["how"] = "hybrid-llm"
        text = build_v4.render(noisy_text, rule_toks)
        return {
            "noisy_text": noisy_text,
            "normalized_text": text,
            "backend": "hybrid",
            "hybrid_mode": "token_merge",
            "tokens": rule_toks,
        }

    # Length mismatch: LLM sentence + full rules pass (kills many invented spellings)
    snapped_toks = engine.normalize(llm_text)
    text = build_v4.render(llm_text, snapped_toks)
    return {
        "noisy_text": noisy_text,
        "normalized_text": text,
        "backend": "hybrid",
        "hybrid_mode": "llm_then_rules",
        "tokens": snapped_toks,
    }
