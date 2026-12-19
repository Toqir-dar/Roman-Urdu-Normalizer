"""Calibration metrics for Module 5 confidence (ECE)."""

from __future__ import annotations


def expected_calibration_error(
    confidences: list[float],
    correct: list[bool],
    *,
    n_bins: int = 10,
) -> float:
    """Expected Calibration Error: weighted |accuracy − mean confidence| per bin."""
    if len(confidences) != len(correct):
        raise ValueError("confidences and correct must have the same length")
    n = len(confidences)
    if n == 0:
        return 0.0
    bins: list[list[tuple[float, bool]]] = [[] for _ in range(n_bins)]
    for conf, ok in zip(confidences, correct, strict=True):
        idx = min(n_bins - 1, max(0, int(conf * n_bins)))
        bins[idx].append((conf, ok))
    ece = 0.0
    for bucket in bins:
        if not bucket:
            continue
        acc = sum(1 for _, ok in bucket if ok) / len(bucket)
        mean_c = sum(c for c, _ in bucket) / len(bucket)
        ece += (len(bucket) / n) * abs(acc - mean_c)
    return ece
