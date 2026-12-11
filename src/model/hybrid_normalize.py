"""Hybrid normalizer: keep trusted rule decisions, take the LLM only for weak/unknown tokens.

Run-1 lesson (docs/module3_first_finetune_results.pdf): the old merge fell back to the *whole* LLM
sentence whenever word counts differed (common on long Dakshina sentences and word splits) and
then skeleton-snapped rare correct words to frequent wrong ones — worse than both rules and LLM.

This version never uses LLM text outside the weak tokens:
1. Align the rule output words with the LLM words (difflib on word lists).
2. Inside each changed block, a weak token takes the aligned LLM word(s) only when the block
   covers whole rule tokens and the counts line up (1:1, or 1:n for a split such as
   `kardeya → kar diya`).
3. Each LLM word must be a plausible respelling of the noisy word, else the rule output stays.
"""

from __future__ import annotations

import copy
import difflib
import sys
from pathlib import Path
from typing import Any

_DATASET_DIR = Path(__file__).resolve().parents[2] / "dataset"
if str(_DATASET_DIR) not in sys.path:
    sys.path.insert(0, str(_DATASET_DIR))

import build_v4  # noqa: E402

# Rule decisions that usually beat free-form LLM edits (kept for reference / analysis)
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
# Let the LLM propose a replacement for these
WEAK_HOW = frozenset({"unknown", "elongation-unknown", "fuzzy"})

MIN_WORD_SIMILARITY = 0.6  # LLM word vs noisy word, for words the rules do not know
MAX_SPLIT_PARTS = 3


def has_weak_tokens(rule_toks: list[dict[str, Any]]) -> bool:
    return any(t.get("how") in WEAK_HOW and build_v4.is_word(t["noisy"]) for t in rule_toks)


def _tokenize_words(text: str) -> list[str]:
    return [
        m.group(0).lower()
        for m in build_v4.TOKEN_RE.finditer(text)
        if build_v4.is_word(m.group(0))
    ]


def _accept_word(engine: Any, noisy: str, llm_word: str) -> str | None:
    """Return the form to use for a weak token, or None to keep the rule output."""
    n = noisy.lower()
    w = llm_word.lower()
    if not w or w == n:
        return None
    hit = engine.lookup(w)
    if hit is not None:
        norm = hit[0]
        # Known word: use its canonical spelling, if it is still a respelling of the input
        if build_v4.sim(n, norm.replace(" ", "")) >= 0.5:
            return norm
        return None
    if build_v4.sim(n, w) >= MIN_WORD_SIMILARITY:
        return w
    return None


def _accept_split(engine: Any, noisy: str, parts: list[str]) -> str | None:
    """Weak merged word (e.g. `kardeya`) → LLM split (`kar diya`)."""
    if not 1 < len(parts) <= MAX_SPLIT_PARTS:
        return None
    joined = "".join(parts)
    if build_v4.sim(noisy.lower(), joined) < MIN_WORD_SIMILARITY:
        return None
    out = []
    for p in parts:
        hit = engine.lookup(p)
        out.append(hit[0] if hit is not None else p)
    return " ".join(out)


def merge_rules_llm(
    noisy_text: str,
    *,
    engine: Any,
    llm_text: str,
    rule_toks: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Merge the rule tokens with an LLM hypothesis (see module docstring)."""
    toks = copy.deepcopy(rule_toks if rule_toks is not None else engine.normalize(noisy_text))

    if not has_weak_tokens(toks) or not llm_text.strip():
        return {
            "noisy_text": noisy_text,
            "normalized_text": build_v4.render(noisy_text, toks),
            "backend": "hybrid",
            "hybrid_mode": "rules_only",
            "llm_tokens_used": 0,
            "tokens": toks,
        }

    # Flatten rule output to words, remembering which token produced each word
    flat: list[str] = []
    owner: list[int] = []
    for k, t in enumerate(toks):
        if not build_v4.is_word(t["noisy"]):
            continue
        for w in t["norm"].lower().split():
            flat.append(w)
            owner.append(k)
    positions: dict[int, list[int]] = {}
    for i, k in enumerate(owner):
        positions.setdefault(k, []).append(i)

    llm_words = _tokenize_words(llm_text)
    matcher = difflib.SequenceMatcher(None, flat, llm_words, autojunk=False)
    used = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag != "replace":
            continue  # equal: LLM agrees; delete/insert: never trust dropped/added words
        owners = list(dict.fromkeys(owner[i1:i2]))
        # the block must cover each owner token completely
        if any(not all(i1 <= p < i2 for p in positions[k]) for k in owners):
            continue
        if not any(toks[k].get("how") in WEAK_HOW for k in owners):
            continue
        span = llm_words[j1:j2]
        if len(owners) == len(span):
            pairs = list(zip(owners, [[w] for w in span]))
        elif len(owners) == 1:
            pairs = [(owners[0], span)]
        else:
            continue
        for k, parts in pairs:
            tok = toks[k]
            if tok.get("how") not in WEAK_HOW:
                continue
            if len(parts) == 1:
                new = _accept_word(engine, tok["noisy"], parts[0])
            else:
                new = _accept_split(engine, tok["noisy"], parts)
            if new is not None and new != tok["norm"]:
                tok["norm"] = new
                tok["how"] = "hybrid-llm"
                used += 1

    return {
        "noisy_text": noisy_text,
        "normalized_text": build_v4.render(noisy_text, toks),
        "backend": "hybrid",
        "hybrid_mode": "token_merge",
        "llm_tokens_used": used,
        "tokens": toks,
    }
