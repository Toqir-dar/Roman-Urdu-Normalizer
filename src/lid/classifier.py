"""Word-level language ID for code-mixed Roman Urdu (Module 4).

Labels: UR (Roman Urdu) | EN (English) | NE (named entity / name) | OTH (punct, digits, symbols).

Why this exists
---------------
Normalization should change *Urdu spelling variants*, not English or names.
Tagging each word lets the pipeline (and Module 5 confidence gate) keep EN/NE
as written while still normalizing UR tokens.

Approach (intentionally simple, no GPU)
---------------------------------------
1. Reuse the v4 English + name lexicons already curated for the dataset.
2. Heuristics: digits/punct → OTH; TitleCase / @handles → NE; lexicon EN → EN.
3. Light context: a word between two EN-only neighbours is more likely EN
   (helps short ambiguous tokens like "to", "in", "me" in English spans).

This is lexicon+rules LID, not a neural tagger — good enough for Module 4 and
aligned with the project's "small open stack" constraint. Gold token tags in
v4 splits are used to measure accuracy (`scripts/eval_lid.py`).
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

_DATASET_DIR = Path(__file__).resolve().parents[2] / "dataset"
if str(_DATASET_DIR) not in sys.path:
    sys.path.insert(0, str(_DATASET_DIR))

import build_v4  # noqa: E402
import v4_resources as R  # noqa: E402
import v4_review as V  # noqa: E402

WORD_RE = re.compile(r"^[^\W\d_]+(?:'[^\W\d_]+)*$", re.UNICODE)
HANDLE_RE = re.compile(r"^@\w+$")
HASHTAG_RE = re.compile(r"^#\w+$")


@dataclass(frozen=True)
class WordLangPrediction:
    word: str
    lang: str  # UR | EN | NE | OTH
    probability: float
    how: str = ""  # lexicon | titlecase | context | default | symbol


class WordLanguageIdentifier:
    """Predict language tag and probability for each word / token."""

    def __init__(self) -> None:
        # Extra social-English types often missing from the curated lists.
        extra_en = {
            "strong", "protest", "protests", "movie", "movies", "video", "videos",
            "please", "thanks", "sorry", "hello", "ok", "okay", "yes", "no",
            "comment", "comments", "share", "likes", "follower", "followers",
            "update", "updates", "message", "messages", "friend", "friends",
        }
        english = set(R.ENGLISH_SYN) | set(R.ENGLISH_COMMON) | set(V.ENGLISH_MORE) | extra_en
        names = (
            set(R.PEOPLE)
            | set(R.CITIES)
            | set(R.APPS)
            | set(V.NAMES_MORE)
        )
        # Homographs that are often Urdu in our domain — don't force EN from lexicon alone.
        self.homographs = set(getattr(R, "URDU_HOMOGRAPHS", set()))
        self.english = {w.lower() for w in english}
        self.en_only = {
            w
            for w in self.english
            if w not in self.homographs and w not in set(getattr(R, "LOANS", set()))
        }
        self.names = {w.lower() for w in names}

    def tokenize(self, text: str) -> list[str]:
        return build_v4.tokenize(text)

    def predict(self, words: list[str]) -> list[WordLangPrediction]:
        """Tag a pre-tokenized word list (same order as input)."""
        low = [w.lower() for w in words]
        is_w = [bool(WORD_RE.match(w)) for w in words]
        # Sentence-level English lean (same idea as build_v4.Normalizer).
        en_n = sum(1 for w, ok in zip(low, is_w) if ok and w in self.en_only)
        ur_n = sum(
            1
            for w, ok in zip(low, is_w)
            if ok and w not in self.en_only and (w in self.english or w not in self.names)
        )
        sent_en = en_n >= 3 and en_n > 1.5 * max(ur_n, 1)

        out: list[WordLangPrediction] = []
        for i, (raw, w, ok) in enumerate(zip(words, low, is_w)):
            if not ok:
                out.append(WordLangPrediction(raw, "OTH", 1.0, "symbol"))
                continue
            if HANDLE_RE.match(raw) or HASHTAG_RE.match(raw):
                out.append(WordLangPrediction(raw, "NE", 0.95, "handle"))
                continue
            if w in self.names:
                out.append(WordLangPrediction(raw, "NE", 0.98, "lexicon"))
                continue
            # Capitalized mid-sentence → likely name (noisy social often TitleCases names).
            if raw[:1].isupper() and i > 0 and raw.isalpha() and w not in self.en_only:
                out.append(WordLangPrediction(raw, "NE", 0.75, "titlecase"))
                continue

            prev = low[i - 1] if i > 0 and is_w[i - 1] else None
            nxt = low[i + 1] if i + 1 < len(low) and is_w[i + 1] else None
            en_ctx = sent_en or (
                (prev in self.en_only and (nxt in self.en_only or nxt is None))
            )

            if w in self.en_only:
                out.append(WordLangPrediction(raw, "EN", 0.95, "lexicon"))
                continue
            if w in self.english:
                if en_ctx or w not in self.homographs:
                    out.append(WordLangPrediction(raw, "EN", 0.80 if en_ctx else 0.65, "lexicon"))
                else:
                    out.append(WordLangPrediction(raw, "UR", 0.60, "homograph"))
                continue
            if en_ctx and prev in self.en_only and nxt in self.en_only and len(w) <= 3:
                # Short token inside an English span (a, to, in, of, …) already covered;
                # leftover shorts → soft EN.
                out.append(WordLangPrediction(raw, "EN", 0.55, "context"))
                continue
            out.append(WordLangPrediction(raw, "UR", 0.70, "default"))
        return out

    def predict_text(self, text: str) -> list[WordLangPrediction]:
        return self.predict(self.tokenize(text))

    def tag_string(self, text: str) -> str:
        """Human-readable: `please/E nawaz/N nahi` (untagged = UR; OTH unmarked)."""
        parts: list[str] = []
        for p in self.predict_text(text):
            if p.lang == "EN":
                parts.append(f"{p.word}/E")
            elif p.lang == "NE":
                parts.append(f"{p.word}/N")
            elif p.lang == "OTH":
                parts.append(p.word)
            else:
                parts.append(p.word)
        return " ".join(parts)
