"""Character and word error rates for normalization."""

from __future__ import annotations

import difflib


def _edit_distance(reference: list[str], hypothesis: list[str]) -> int:
    matcher = difflib.SequenceMatcher(a=reference, b=hypothesis, autojunk=False)
    distance = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        if tag == "replace":
            distance += max(i2 - i1, j2 - j1)
        elif tag == "delete":
            distance += i2 - i1
        elif tag == "insert":
            distance += j2 - j1
    return distance


def character_error_rate(reference: str, hypothesis: str) -> float:
    """CER = edit_distance(chars) / len(reference chars)."""
    ref_chars = list(reference)
    hyp_chars = list(hypothesis)
    if not ref_chars:
        return 0.0 if not hyp_chars else 1.0
    return _edit_distance(ref_chars, hyp_chars) / len(ref_chars)


def word_error_rate(reference: str, hypothesis: str) -> float:
    """WER = edit_distance(words) / len(reference words)."""
    ref_words = reference.split()
    hyp_words = hypothesis.split()
    if not ref_words:
        return 0.0 if not hyp_words else 1.0
    return _edit_distance(ref_words, hyp_words) / len(ref_words)


def corpus_cer(pairs: list[tuple[str, str]]) -> float:
    """Micro-averaged CER over (reference, hypothesis) pairs."""
    total_edits = 0
    total_chars = 0
    for reference, hypothesis in pairs:
        ref_chars = list(reference)
        hyp_chars = list(hypothesis)
        total_edits += _edit_distance(ref_chars, hyp_chars)
        total_chars += max(len(ref_chars), 1)
    return total_edits / total_chars if total_chars else 0.0


def corpus_wer(pairs: list[tuple[str, str]]) -> float:
    """Micro-averaged WER over (reference, hypothesis) pairs."""
    total_edits = 0
    total_words = 0
    for reference, hypothesis in pairs:
        ref_words = reference.split()
        hyp_words = hypothesis.split()
        total_edits += _edit_distance(ref_words, hyp_words)
        total_words += max(len(ref_words), 1)
    return total_edits / total_words if total_words else 0.0


def sentence_counts(reference: str, hypothesis: str) -> dict[str, int]:
    """Per-sentence edit and length counts; summing them reproduces corpus_cer / corpus_wer."""
    ref_chars, hyp_chars = list(reference), list(hypothesis)
    ref_words, hyp_words = reference.split(), hypothesis.split()
    return {
        "char_edits": _edit_distance(ref_chars, hyp_chars),
        "char_len": max(len(ref_chars), 1),
        "word_edits": _edit_distance(ref_words, hyp_words),
        "word_len": max(len(ref_words), 1),
    }


def _rate(rows: list[dict[str, int]], level: str) -> float:
    edits = sum(r[f"{level}_edits"] for r in rows)
    total = sum(r[f"{level}_len"] for r in rows)
    return edits / total if total else 0.0


def bootstrap_ci(
    rows: list[dict[str, int]],
    level: str = "word",
    *,
    n_resamples: int = 1000,
    alpha: float = 0.05,
    seed: int = 0,
) -> tuple[float, float, float]:
    """Corpus rate plus a sentence-level bootstrap (1 - alpha) interval.

    `rows` are `sentence_counts` dicts; `level` is "char" (CER) or "word" (WER).
    """
    import random

    point = _rate(rows, level)
    if len(rows) < 2:
        return point, point, point
    rng = random.Random(seed)
    n = len(rows)
    stats = sorted(_rate([rows[rng.randrange(n)] for _ in range(n)], level) for _ in range(n_resamples))
    lo = stats[int((alpha / 2) * (n_resamples - 1))]
    hi = stats[int((1 - alpha / 2) * (n_resamples - 1))]
    return point, lo, hi


def paired_bootstrap(
    rows_a: list[dict[str, int]],
    rows_b: list[dict[str, int]],
    level: str = "word",
    *,
    n_resamples: int = 1000,
    alpha: float = 0.05,
    seed: int = 0,
) -> dict[str, float]:
    """Difference rate(b) - rate(a) on the same sentences, with CI and P(b better than a).

    Negative delta means system b has fewer errors than system a.
    """
    import random

    if len(rows_a) != len(rows_b):
        raise ValueError("paired_bootstrap needs the same sentences for both systems")
    n = len(rows_a)
    delta = _rate(rows_b, level) - _rate(rows_a, level)
    if n < 2:
        return {"delta": delta, "lo": delta, "hi": delta, "p_b_better": float(delta < 0)}
    rng = random.Random(seed)
    deltas = []
    for _ in range(n_resamples):
        idx = [rng.randrange(n) for _ in range(n)]
        deltas.append(_rate([rows_b[i] for i in idx], level) - _rate([rows_a[i] for i in idx], level))
    deltas.sort()
    return {
        "delta": delta,
        "lo": deltas[int((alpha / 2) * (n_resamples - 1))],
        "hi": deltas[int((1 - alpha / 2) * (n_resamples - 1))],
        "p_b_better": sum(d < 0 for d in deltas) / n_resamples,
    }
