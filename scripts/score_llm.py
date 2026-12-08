"""Score saved LLM predictions and write predictions/, normalization_metrics.csv,
error_analysis.csv and REPORT.md (runs on a laptop, no GPU).

Usage (from repo root):
    python scripts/score_llm.py
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from member3.eval_normalize import evaluate_dataset, write_results  # noqa: E402
from src.eval.llm_scoring import (  # noqa: E402
    PrecomputedNormalizer, count_fallbacks, load_prediction_rows, write_llm_report,
)

SPLITS = ["test_social", "test_social_uci", "test_real", "test_synth_iid", "test_synth_ood"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", default="member3/results/llm/raw_predictions")
    parser.add_argument("--data-dir", default="dataset/data/v4")
    parser.add_argument("--output-dir", default="member3/results/llm")
    parser.add_argument("--rules-metrics",
                        default="member3/results/rule base model/normalization_metrics.csv")
    args = parser.parse_args()

    results, issues, fallbacks = [], [], {}
    for split in SPLITS:
        raw_path = Path(args.raw_dir) / f"{split}.csv"
        if not raw_path.exists():
            print(f"{split}: no predictions at {raw_path}, skipping")
            continue
        rows = load_prediction_rows(raw_path)
        normalizer = PrecomputedNormalizer(rows)
        result, split_issues = evaluate_dataset(split, Path(args.data_dir) / f"{split}.jsonl", normalizer)
        if normalizer.position != len(rows):
            split_issues.append(f"{split}: {len(rows) - normalizer.position} extra prediction rows unused")
        results.append(result)
        issues += split_issues
        fallbacks[split] = count_fallbacks(rows)
        metrics = result.metrics()
        print(f"{split}: rows={result.rows} CER={metrics['CER']:.4f} WER={metrics['WER']:.4f}")

    if not results:
        sys.exit("No prediction files found. Run predict_normalize.py first.")

    output_dir = Path(args.output_dir)
    write_results(results, output_dir, issues)  # predictions/, metrics, error analysis
    write_llm_report(results, Path(args.rules_metrics), output_dir / "REPORT.md", fallbacks, issues)
    print(f"Wrote results to {output_dir}")


if __name__ == "__main__":
    main()
