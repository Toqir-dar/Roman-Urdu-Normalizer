"""Roman → Urdu word dictionary with a context model for ambiguous words.

Built only from training data, so evaluation words stay unseen:

1. Dakshina train sentences (v4 ``train.jsonl``, source ``dakshina``): every token has
   the normalized Roman word and the Urdu word it was aligned to. Counts give the usual
   spelling and show which Roman words have more than one Urdu spelling (``ke`` → کے / کہ).
2. ``lexicon_trainsafe.tsv``: v4 canonical spellings with an Urdu form (eval-only words are
   already removed there). It fills words Dakshina never saw.
3. The same lexicon's noisy variants (``mujhy`` → ``mujhe``), for words the normalizer left
   unchanged (e.g. Module 5 kept the original spelling).

Ambiguous words are decided by a small naive Bayes over the neighbouring words.
"""

from __future__ import annotations

import csv
import json
import math
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from src.translit.urdu_text import normalize_urdu

BOS = "<s>"

# Noise filter for aligned Dakshina pairs: a second Urdu spelling only counts as a real
# alternative when it is frequent enough (alignment errors are mostly count 1).
MIN_ALT_COUNT = 5
MIN_ALT_SHARE = 0.05

# Minimum train count for a lexicon variant. Variants with train_count 0 come from the older
# (Dakshina-derived) lexicon: on clean input they sometimes map a correct unseen word to a
# different one (``blog`` → ``baligh``), but on noisy input they fix more than they break.
# Dakshina dev, noisy → rules normalize → Urdu: WER 16.09 with 0, 17.50 with 5 → default 0.
MIN_VARIANT_TRAIN = 0


def _is_roman_word(w: str) -> bool:
    return bool(w) and w.replace("'", "").isalpha() and w.isascii()


@dataclass
class ContextModel:
    """Naive Bayes over neighbour words for one ambiguous Roman word."""

    prior: dict[str, int]
    feats: dict[str, dict[str, int]]  # label → feature → count
    alpha: float = 0.5

    def predict(self, feats: list[str]) -> tuple[str, float]:
        labels = list(self.prior)
        total = sum(self.prior.values())
        vocab = len({f for c in self.feats.values() for f in c}) + 1
        scores = {}
        for y in labels:
            fy = self.feats.get(y, {})
            n_y = sum(fy.values())
            s = math.log(self.prior[y] / total)
            for f in feats:
                s += math.log((fy.get(f, 0) + self.alpha) / (n_y + self.alpha * vocab))
            scores[y] = s
        best = max(scores, key=scores.get)
        z = max(scores.values())
        norm = sum(math.exp(v - z) for v in scores.values())
        return best, 1.0 / norm


def context_features(words: list[str], i: int) -> list[str]:
    """Previous word only. On Dakshina dev ``ke``: 98.3% vs 88.6% for always کے;
    adding next / second neighbours overfit (84–94%)."""
    return [f"p1={words[i - 1] if i > 0 else BOS}"]


@dataclass
class TranslitDictionary:
    words: dict[str, str] = field(default_factory=dict)           # roman → urdu
    source: dict[str, str] = field(default_factory=dict)          # roman → dakshina | lexicon
    variants: dict[str, list] = field(default_factory=dict)       # noisy variant → [canonical, train count]
    context: dict[str, ContextModel] = field(default_factory=dict)
    min_variant_train: int = MIN_VARIANT_TRAIN

    # ------------------------------------------------------------------ lookup
    def lookup(self, words: list[str], i: int, *, use_variants: bool = True) -> tuple[str, str, float] | None:
        """Return (urdu, how, confidence) for ``words[i]`` or None if unknown.

        ``use_variants`` maps a known misspelling to its canonical word (see MIN_VARIANT_TRAIN)."""
        w = words[i]
        if w in self.context:
            urdu, p = self.context[w].predict(context_features(words, i))
            return urdu, "context", p
        if w in self.words:
            return self.words[w], "dict", 1.0
        hit = self.variants.get(w) if use_variants else None
        if hit and hit[1] >= self.min_variant_train and hit[0] in self.words:
            return self.words[hit[0]], "variant", 0.9
        return None

    # ------------------------------------------------------------------ build
    @classmethod
    def build(cls, dakshina_rows: Iterable[dict[str, Any]], lexicon_tsv: Path) -> "TranslitDictionary":
        counts: dict[str, Counter] = defaultdict(Counter)
        sentences: list[list[tuple[str, str]]] = []
        for row in dakshina_rows:
            sent = []
            for t in row.get("tokens") or []:
                norm = (t.get("norm") or "").lower()
                urdu = normalize_urdu(t.get("urdu") or "")
                sent.append((norm, urdu))
                if _is_roman_word(norm) and urdu and " " not in urdu and " " not in norm:
                    counts[norm][urdu] += 1
            sentences.append(sent)

        d = cls()
        ambiguous: dict[str, set[str]] = {}
        for w, c in counts.items():
            top, n_top = c.most_common(1)[0]
            d.words[w] = top
            d.source[w] = "dakshina"
            total = sum(c.values())
            alts = {u for u, n in c.items() if n >= MIN_ALT_COUNT and n / total >= MIN_ALT_SHARE}
            if len(alts) > 1:
                ambiguous[w] = alts

        lex_rows = list(csv.DictReader(lexicon_tsv.open(encoding="utf-8"), delimiter="\t"))
        for r in lex_rows:
            c, u = r["canonical"].lower(), normalize_urdu(r["urdu"])
            if u and _is_roman_word(c) and c not in d.words:
                d.words[c] = u
                d.source[c] = "lexicon"
        variant_votes: dict[str, Counter] = defaultdict(Counter)
        for r in lex_rows:
            c, v = r["canonical"].lower(), r["variant"].lower()
            if v and v != c and c in d.words and _is_roman_word(v):
                variant_votes[v][c] += int(r.get("train_count") or 0)
        for v, votes in variant_votes.items():
            if v not in d.words:
                canon, n = max(votes.items(), key=lambda kv: (kv[1], kv[0]))
                d.variants[v] = [canon, n]

        for w, labels in ambiguous.items():
            prior: Counter = Counter()
            feats: dict[str, Counter] = defaultdict(Counter)
            for sent in sentences:
                words = [n for n, _ in sent]
                for i, (n, u) in enumerate(sent):
                    if n == w and u in labels:
                        prior[u] += 1
                        feats[u].update(context_features(words, i))
            d.context[w] = ContextModel(dict(prior), {k: dict(v) for k, v in feats.items()})
        return d

    # ------------------------------------------------------------------ io
    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "words": self.words,
            "source": self.source,
            "variants": self.variants,
            "context": {w: {"prior": m.prior, "feats": m.feats} for w, m in self.context.items()},
        }
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    @classmethod
    def load(cls, path: Path) -> "TranslitDictionary":
        data = json.loads(path.read_text(encoding="utf-8"))
        return cls(
            words=data["words"],
            source=data.get("source", {}),
            variants=data.get("variants", {}),
            context={w: ContextModel(m["prior"], m["feats"]) for w, m in data.get("context", {}).items()},
        )

    def training_pairs(self) -> list[tuple[str, str]]:
        """Roman → Urdu word pairs for the character model (canonical words only)."""
        return sorted(
            (w, u) for w, u in self.words.items()
            if _is_roman_word(w) and u and all("\u0600" <= ch <= "\u06ff" for ch in u)
        )
