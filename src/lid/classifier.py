"""Word-level LID. Implemented in Module 4."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class WordLangPrediction:
    word: str
    lang: str  # UR | EN | NE | OTH
    probability: float


class WordLanguageIdentifier:
    """Predict language tag and probability for each word."""

    def predict(self, words: list[str]) -> list[WordLangPrediction]:
        raise NotImplementedError("Module 4 (Person 4): train/load the LID model.")
