"""Run separate CER/WER evaluation on v4 Roman Urdu test sets."""
from __future__ import annotations

import argparse
from pathlib import Path

from member3.eval_normalize import EXPECTED_ROWS, evaluate_dataset, write_results
from member3.rule_baseline import RuleBasedNormalizer

DATASETS = tuple(EXPECTED_ROWS)


def main() -> int:
    repo = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", type=Path, default=repo / "dataset" / "data" / "v4")
    parser.add_argument("--lexicon", type=Path, default=repo / "dataset" / "data" / "v4" / "lexicon_trainsafe.tsv")
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parents[1] / "results")
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--all", action="store_true", help="Evaluate all five test sets separately")
    choice.add_argument("--dataset", choices=DATASETS, help="Evaluate one test set (without test_ prefix also accepted below)")
    args = parser.parse_args()
    if not args.lexicon.is_file():
        parser.error(f"lexicon not found: {args.lexicon}")
    normalizer = RuleBasedNormalizer(args.lexicon)
    names = DATASETS if args.all else (args.dataset.removeprefix("test_"),)
    # Accept the CLI's documented short name and map it to the v4 filename.
    results, issues = [], []
    for short in names:
        name = short if short.startswith("test_") else "test_" + short
        path = args.dataset_dir / f"{name}.jsonl"
        if not path.is_file():
            parser.error(f"dataset not found: {path}")
        result, found = evaluate_dataset(name, path, normalizer)
        results.append(result); issues.extend(found)
        m = result.metrics()
        print(f"{name}: rows={result.rows} CER={m['CER']:.6f} WER={m['WER']:.6f}")
    write_results(results, args.output_dir, issues)
    print(f"Results written to {args.output_dir}")
    if issues:
        print(f"Data-quality notes: {len(issues)} (see REPORT.md)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
