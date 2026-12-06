"""Conservative, train-safe lexicon normalizer for Roman Urdu."""
from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

_TOKEN_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)*|\d+(?:[.:,/]\d+)*(?:%|[A-Za-z]+)?|[^\w\s]", re.UNICODE)


class RuleBasedNormalizer:
    """Normalize exact lexicon variants while conservatively retaining uncertain text."""

    def __init__(self, lexicon_path: str | Path):
        """Load canonical/variant pairs from a v4 train-safe TSV lexicon."""
        self.lexicon_path = Path(lexicon_path)
        self.mapping: dict[str, str] = {}
        canonical_words: set[str] = set()
        candidates: dict[str, dict[str, int]] = {}
        with self.lexicon_path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                canonical = (row.get("canonical") or "").strip().lower()
                variant = (row.get("variant") or "").strip().lower()
                if not canonical:
                    continue
                # Canonical forms are identity mappings; ignore eval-only rows defensively.
                if row.get("eval_only", "0").strip() == "1":
                    continue
                canonical_words.add(canonical)
                if variant:
                    try:
                        count = int(row.get("train_count") or 0)
                    except ValueError:
                        count = 0
                    counts = candidates.setdefault(variant, {})
                    counts[canonical] = counts.get(canonical, 0) + count
        # A few noisy forms have multiple readings. Prefer the best-supported training
        # mapping; ties remain unchanged. Canonical spellings always retain identity.
        self.mapping.update({word: word for word in canonical_words})
        for variant, counts in candidates.items():
            if variant in canonical_words:
                continue
            highest = max(counts.values())
            winners = [word for word, count in counts.items() if count == highest]
            if len(winners) == 1:
                self.mapping[variant] = winners[0]

    @staticmethod
    def _annotation(annotations: Any, index: int, token: str) -> Mapping[str, Any]:
        if isinstance(annotations, Mapping):
            value = annotations.get(index, annotations.get(token, {}))
            return value if isinstance(value, Mapping) else {}
        if isinstance(annotations, Sequence) and not isinstance(annotations, (str, bytes)) and index < len(annotations):
            value = annotations[index]
            return value if isinstance(value, Mapping) else {}
        return {}

    @staticmethod
    def _case_like(source: str, target: str) -> str:
        if source.isupper():
            return target.upper()
        if source[:1].isupper():
            return target[:1].upper() + target[1:]
        return target

    def normalize_tokens(self, tokens: Iterable[str], token_annotations: Any = None) -> list[str]:
        """Normalize a sequence of tokens; annotations may mark lang/ambiguous/name."""
        result: list[str] = []
        for i, token in enumerate(tokens):
            if not isinstance(token, str) or not token:
                result.append(token if isinstance(token, str) else "")
                continue
            ann = self._annotation(token_annotations, i, token)
            lower = token.lower()
            lang = str(ann.get("lang", "")).upper()
            if ann.get("ambiguous") or lang in {"EN", "NE"}:
                result.append(token)
                continue
            # Without annotations, preserve visibly proper-cased words as possible names.
            if not ann and token[:1].isupper() and not token.isupper():
                result.append(token)
                continue
            result.append(self._case_like(token, self.mapping.get(lower, token)))
        return result

    def normalize(self, text: str, token_annotations: Any = None) -> str:
        """Normalize text in place, preserving whitespace, punctuation, and unknown words."""
        if not isinstance(text, str) or not text:
            return ""
        matches = list(_TOKEN_RE.finditer(text))
        words = [m for m in matches if re.fullmatch(r"[A-Za-z]+(?:'[A-Za-z]+)*", m.group())]
        replacements: dict[int, str] = {}
        for index, match in enumerate(words):
            token = match.group()
            ann = self._annotation(token_annotations, index, token)
            lang = str(ann.get("lang", "")).upper()
            if ann.get("ambiguous") or lang in {"EN", "NE"}:
                continue
            if not ann and token[:1].isupper() and not token.isupper():
                continue
            replacements[id(match)] = self._case_like(token, self.mapping.get(token.lower(), token))
        out: list[str] = []
        pos = 0
        for match in matches:
            out.append(text[pos:match.start()])
            out.append(replacements.get(id(match), match.group()))
            pos = match.end()
        out.append(text[pos:])
        return "".join(out)
