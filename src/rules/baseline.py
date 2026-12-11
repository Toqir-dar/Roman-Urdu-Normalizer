"""Thin wrapper around the v4 rule Normalizer in dataset/build_v4.py."""

from __future__ import annotations

import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

_DATASET_DIR = Path(__file__).resolve().parents[2] / "dataset"
if str(_DATASET_DIR) not in sys.path:
    sys.path.insert(0, str(_DATASET_DIR))

import build_v4  # noqa: E402

# Shared with dataset/notebook_utils.py — keep a single source of truth.
DEFAULT_CORE_FREQ = Counter(
    {
        "hai": 100,
        "nahi": 100,
        "mujhe": 50,
        "chahiye": 50,
        "bohat": 40,
        "mein": 40,
        "main": 40,
    }
)


@dataclass(frozen=True)
class NormalizedToken:
    noisy: str
    norm: str
    lang: str
    how: str
    ambiguous: bool = False


class RuleNormalizer:
    """Rule / lexicon / context normalizer (baseline for LLM comparison)."""

    def __init__(self) -> None:
        self._engine = build_v4.Normalizer(
            lex={}, core_freq=Counter(DEFAULT_CORE_FREQ), names=set()
        )

    def normalize(self, noisy_text: str) -> dict[str, Any]:
        """Return normalized text plus per-token decisions."""
        token_dicts = self._engine.normalize(noisy_text)
        tokens = [
            NormalizedToken(
                noisy=t["noisy"],
                norm=t["norm"],
                lang=t.get("lang", "UR"),
                how=t.get("how", ""),
                ambiguous=bool(t.get("ambiguous", False)),
            )
            for t in token_dicts
        ]
        normalized_text = build_v4.render(noisy_text, token_dicts)
        return {
            "noisy_text": noisy_text,
            "normalized_text": normalized_text,
            "tokens": tokens,
        }
