"""Noise injection on clean *real* sentences (social gold + Dakshina train) for SFT.

Templated data has real noise but synthetic sentences; real social rows have real sentences but
rule-made labels. Injecting observed misspellings into gold sentences gives real sentence
structure with a target that is correct by construction.

Noise sources (all train-only, no eval leakage):
- word variants from `lexicon_trainsafe.tsv` (eval-only variants are already removed there),
  sampled ∝ sqrt(train_count) so rarer real spellings also appear
- merges from the rule engine's SPLIT_MAP (`ho gaya → hogaya`, `main ne → maine`)
- light character noise on Urdu words (dropped vowel, -e → -y, elongation)
- casing like the real inputs (Dakshina capitalizes sentence starts and names)
English (EN), names (NE) and symbols (OTH) are never changed, matching the task instruction.
"""

from __future__ import annotations

import csv
import math
import random
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

_DATASET_DIR = Path(__file__).resolve().parents[2] / "dataset"
if str(_DATASET_DIR) not in sys.path:
    sys.path.insert(0, str(_DATASET_DIR))

_WORD_RE = re.compile(r"[a-z]+(?:'[a-z]+)*")
_ELONG_RE = re.compile(r"(.)\1{2,}")


@dataclass(frozen=True)
class AugmentConfig:
    word_noise_prob: float = 0.40     # per Urdu word with known variants
    char_noise_prob: float = 0.06     # per other Urdu word of length >= 3
    merge_prob: float = 0.50          # per mergeable bigram
    capitalize_prob_social: float = 0.10
    capitalize_prob_dakshina: float = 0.80
    max_tries: int = 3

    @classmethod
    def from_dict(cls, d: dict | None) -> "AugmentConfig":
        if not d:
            return cls()
        fields = set(cls.__dataclass_fields__)
        return cls(**{k: v for k, v in d.items() if k in fields})


def load_variants(lexicon_path: Path) -> dict[str, tuple[list[str], list[float]]]:
    """canonical -> (variants, weights) from train-safe lexicon rows."""
    by_canon: dict[str, list[tuple[str, float]]] = defaultdict(list)
    with lexicon_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            canon, var = row["canonical"].strip(), row["variant"].strip()
            if not canon or not var or var == canon or " " in canon or " " in var:
                continue
            if row.get("eval_only", "0") != "0":
                continue
            n = int(row.get("train_count") or 0)
            if n <= 0 or _ELONG_RE.search(var):
                continue  # elongation is added separately, at a controlled rate
            by_canon[canon].append((var, math.sqrt(n)))
    return {c: ([v for v, _ in vs], [w for _, w in vs]) for c, vs in by_canon.items()}


def load_merges() -> dict[tuple[str, str], list[str]]:
    """('ho', 'gaya') -> ['hogaya', 'hogya', ...] from the rule engine's split map."""
    import v4_resources as R

    merges: dict[tuple[str, str], list[str]] = defaultdict(list)
    for merged, split in R.SPLIT_MAP.items():
        parts = split.split()
        if len(parts) == 2:
            merges[(parts[0], parts[1])].append(merged)
    return dict(merges)


def _char_noise(w: str, rng: random.Random) -> str:
    ops = []
    inner_vowels = [i for i in range(1, len(w) - 1) if w[i] in "aeiou"]
    if inner_vowels:
        ops.append("drop_vowel")
    if w.endswith("e"):
        ops.append("e_to_y")
    if w[-1] in "aeiou":
        ops.append("elongate")
    if not ops:
        return w
    op = rng.choice(ops)
    if op == "drop_vowel":
        i = rng.choice(inner_vowels)
        return w[:i] + w[i + 1:]
    if op == "e_to_y":
        return w[:-1] + rng.choice(["y", "ay", "ey"])
    return w + w[-1] * rng.randint(2, 4)


def _word_langs(row: dict[str, Any]) -> dict[str, str]:
    """gold word -> language tag (EN/NE win over UR if a word has several tags)."""
    langs: dict[str, str] = {}
    for t in row.get("tokens") or []:
        for w in _WORD_RE.findall((t.get("norm") or "").lower()):
            if langs.get(w) in ("EN", "NE"):
                continue
            langs[w] = t.get("lang", "UR")
    return langs


class NoiseInjector:
    def __init__(
        self,
        variants: dict[str, tuple[list[str], list[float]]],
        merges: dict[tuple[str, str], list[str]],
        cfg: AugmentConfig | None = None,
    ) -> None:
        self.variants = variants
        self.merges = merges
        self.cfg = cfg or AugmentConfig()

    def corrupt(self, row: dict[str, Any], rng: random.Random) -> str | None:
        """Noisy version of row['normalized'], or None if nothing could be changed."""
        gold = row["normalized"]
        langs = _word_langs(row)
        cap_prob = (
            self.cfg.capitalize_prob_dakshina
            if row.get("source") == "dakshina"
            else self.cfg.capitalize_prob_social
        )
        for _ in range(self.cfg.max_tries):
            noisy = self._corrupt_once(gold, langs, rng)
            if noisy != gold:
                return self._case(noisy, langs, rng, cap_prob)
        return None

    def _corrupt_once(self, gold: str, langs: dict[str, str], rng: random.Random) -> str:
        cfg = self.cfg
        matches = list(_WORD_RE.finditer(gold))
        new_words: list[str] = []
        for m in matches:
            w = m.group(0)
            lang = langs.get(w, "UR")
            if lang != "UR":
                new_words.append(w)
                continue
            if w in self.variants and rng.random() < cfg.word_noise_prob:
                vs, ws = self.variants[w]
                new_words.append(rng.choices(vs, weights=ws, k=1)[0])
            elif len(w) >= 3 and rng.random() < cfg.char_noise_prob:
                new_words.append(_char_noise(w, rng))
            else:
                new_words.append(w)

        # rebuild the string, merging selected bigrams (drop the space between them)
        out: list[str] = []
        pos = 0
        consumed: set[int] = set()
        for i, m in enumerate(matches):
            gap = gold[pos:m.start()]
            if i in consumed:  # merged into the previous word: drop it and its gap
                pos = m.end()
                continue
            out.append(gap)
            w = new_words[i]
            if i + 1 < len(matches):
                pair = (m.group(0), matches[i + 1].group(0))
                between = gold[m.end():matches[i + 1].start()]
                if (
                    pair in self.merges
                    and between == " "
                    and langs.get(pair[0], "UR") == "UR"
                    and rng.random() < cfg.merge_prob
                ):
                    w = rng.choice(self.merges[pair])
                    consumed.add(i + 1)
            out.append(w)
            pos = m.end()
        out.append(gold[pos:])
        return re.sub(r" {2,}", " ", "".join(out)).strip()

    @staticmethod
    def _case(noisy: str, langs: dict[str, str], rng: random.Random, cap_prob: float) -> str:
        if rng.random() >= cap_prob:
            return noisy

        def cap_name(m: re.Match) -> str:
            w = m.group(0)
            return w.capitalize() if langs.get(w) == "NE" else w

        noisy = _WORD_RE.sub(cap_name, noisy)
        return noisy[:1].upper() + noisy[1:]
