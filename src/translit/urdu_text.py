"""Urdu-script helpers: Unicode clean-up, punctuation map, detokenizer, edit distance."""

from __future__ import annotations

import re
import unicodedata
from typing import Iterable

# Diacritics (zabar, zer, pesh, tanween, shadda, sukun, small marks) and tatweel.
# Dakshina gold has almost none, so they are removed before training and scoring.
_STRIP = {chr(c) for c in range(0x064B, 0x0653)} | {chr(c) for c in range(0x0656, 0x0660)}
_STRIP |= {"\u0670", "\u0640", "\u200c", "\u200d", "\u200e", "\u200f"}

# Arabic code points that Urdu writes with a different letter.
_MAP = {
    "\u064a": "\u06cc",  # ي arabic yeh       → ی farsi yeh
    "\u0649": "\u06cc",  # ى alef maksura     → ی
    "\u0643": "\u06a9",  # ك arabic kaf       → ک keheh
    "\u0647": "\u06c1",  # ه arabic heh       → ہ heh goal
    "\u0629": "\u06c3",  # ة teh marbuta      → ۃ teh marbuta goal
    "\u06c0": "\u06c2",  # ۀ                  → ۂ
}

# Latin punctuation → Urdu punctuation (other symbols pass through).
PUNCT = {".": "۔", ",": "،", "?": "؟", ";": "؛"}

_NO_SPACE_BEFORE = "۔،؟؛.,!?;:%)]}\"'”’…"
_NO_SPACE_AFTER = "([{\"'“‘#@"


def normalize_urdu(text: str) -> str:
    """Canonical form for training targets and for scoring (diacritics ignored)."""
    text = unicodedata.normalize("NFC", text)
    return "".join(_MAP.get(ch, ch) for ch in text if ch not in _STRIP)


def detokenize(parts: Iterable[str]) -> str:
    """Join tokens with spaces, attaching punctuation the way Urdu text is written."""
    s = " ".join(p for p in parts if p)
    s = re.sub(r"\s+([" + re.escape(_NO_SPACE_BEFORE) + r"])", r"\1", s)
    s = re.sub(r"([" + re.escape(_NO_SPACE_AFTER) + r"])\s+", r"\1", s)
    return s


def edit_distance(a: str | list, b: str | list) -> int:
    """Levenshtein distance over characters (str) or tokens (list)."""
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]
