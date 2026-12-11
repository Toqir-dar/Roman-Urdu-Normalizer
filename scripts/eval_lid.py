"""Evaluate word LID against v4 gold token language tags.

Usage:
  python scripts/eval_lid.py
  python scripts/eval_lid.py --split test_social --split test_real
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.lid.classifier import WordLanguageIdentifier

V4 = ROOT / "dataset" / "data" / "v4"
LABELS = ("UR", "EN", "NE", "OTH")


def load_split(name: str) -> list[dict]:
    path = V4 / f"{name}.jsonl"
    rows = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description="Eval Module 4 LID vs gold token langs")
    ap.add_argument("--split", action="append", dest="splits", default=None)
    args = ap.parse_args()
    splits = args.splits or ["test_social", "test_real", "test_social_uci"]

    lid = WordLanguageIdentifier()
    print("| split | tokens | accuracy | UR-F1* | EN-F1 | NE-F1 |")
    print("|---|---:|---:|---:|---:|---:|")

    for split in splits:
        rows = load_split(split)
        correct = total = 0
        tp = Counter()
        fp = Counter()
        fn = Counter()
        for row in rows:
            gold_toks = row.get("tokens") or []
            # Prefer noisy-side alignment: gold tokens include noisy + lang.
            gold_words = [t.get("noisy") or t.get("norm") or "" for t in gold_toks]
            gold_langs = [t.get("lang", "UR") for t in gold_toks]
            preds = lid.predict(gold_words)
            for g_lang, pred in zip(gold_langs, preds):
                total += 1
                if pred.lang == g_lang:
                    correct += 1
                    tp[g_lang] += 1
                else:
                    fp[pred.lang] += 1
                    fn[g_lang] += 1

        def f1(label: str) -> float:
            p = tp[label] / (tp[label] + fp[label]) if (tp[label] + fp[label]) else 0.0
            r = tp[label] / (tp[label] + fn[label]) if (tp[label] + fn[label]) else 0.0
            return 0.0 if p + r == 0 else 2 * p * r / (p + r)

        acc = correct / total if total else 0.0
        print(
            f"| {split} | {total} | {acc:.3f} | {f1('UR'):.3f} | {f1('EN'):.3f} | {f1('NE'):.3f} |"
        )

    print()
    print("*F1 is per-label; majority class is UR so accuracy alone can look high.")
    print("LID goal: catch EN/NE so the normalizer does not rewrite them.")


if __name__ == "__main__":
    main()
