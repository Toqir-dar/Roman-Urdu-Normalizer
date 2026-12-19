"""Confidence gate and calibration (Module 5 — Person 1)."""

from src.confidence.apply import apply_to_result
from src.confidence.gate import GatedToken, apply_confidence_gate
from src.confidence.score import logprob_to_prob, rule_norm_map, score_token

__all__ = [
    "GatedToken",
    "apply_confidence_gate",
    "apply_to_result",
    "logprob_to_prob",
    "rule_norm_map",
    "score_token",
]
