"""Evaluate the rule baseline (CER / WER) on one or more v4 test splits.

Usage (from repo root):
    python scripts/eval_rules.py --split test_social
    python scripts/eval_rules.py --split test_social --split test_real
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import load_split
from src.eval.metrics import corpus_cer, corpus_wer
from src.rules.baseline import RuleNormalizer


def evaluate_split(split_name: str, normalizer: RuleNormalizer) -> dict[str, float]:
    rows = load_split(split_name)
    pairs: list[tuple[str, str]] = []
    for row in rows:
        gold = row["normalized"]
        predicted = normalizer.normalize(row["noisy"])["normalized_text"]
        pairs.append((gold, predicted))
    return {
        "n": float(len(pairs)),
        "cer": corpus_cer(pairs),
        "wer": corpus_wer(pairs),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Eval rule baseline CER/WER")
    parser.add_argument(
        "--split",
        action="append",
        dest="splits",
        default=None,
        help="Split name under dataset/data/v4/ (repeatable)",
    )
    args = parser.parse_args()
    splits = args.splits or ["test_social"]

    normalizer = RuleNormalizer()
    print(f"{'split':20} {'n':>6} {'CER':>8} {'WER':>8}")
    for split_name in splits:
        scores = evaluate_split(split_name, normalizer)
        print(
            f"{split_name:20} {int(scores['n']):6d} "
            f"{scores['cer']:8.4f} {scores['wer']:8.4f}"
        )


if __name__ == "__main__":
    main()
