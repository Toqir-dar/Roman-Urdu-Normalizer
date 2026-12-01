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
