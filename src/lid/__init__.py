"""Word-level language identification (Module 4 — Person 4)."""

from src.lid.classifier import WordLangPrediction, WordLanguageIdentifier
from src.lid.protect import protect_en_ne

__all__ = [
    "WordLangPrediction",
    "WordLanguageIdentifier",
    "protect_en_ne",
]
