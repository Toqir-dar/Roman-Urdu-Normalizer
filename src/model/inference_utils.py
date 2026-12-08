"""Torch-free helpers for batched generation (easy to test without a GPU)."""
from __future__ import annotations

MAX_LENGTH_RATIO = 3
MAX_EXTRA_CHARS = 20


def clean_output(generated_text: str, noisy_text: str) -> tuple[str, bool]:
    """Keep the first non-empty line; fall back to the input if it is empty or far too long.

    Returns (normalized_text, used_fallback).
    """
    first_line = next((line.strip() for line in generated_text.splitlines() if line.strip()), "")
    too_long = len(first_line) > MAX_LENGTH_RATIO * len(noisy_text) + MAX_EXTRA_CHARS
    if not first_line or too_long:
        return noisy_text, True
    return first_line, False


def length_sorted_batches(texts: list[str], batch_size: int) -> list[list[int]]:
    """Return batches of indices, grouped by text length to reduce padding."""
    order = sorted(range(len(texts)), key=lambda index: len(texts[index]))
    return [order[start:start + batch_size] for start in range(0, len(order), batch_size)]
