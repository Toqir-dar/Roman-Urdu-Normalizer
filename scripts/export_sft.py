"""Export v4 train/dev jsonl into SFT chat files.

Usage (from repo root):
    python scripts/export_sft.py --stats-only
    python scripts/export_sft.py
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.sft_export import (  # noqa: E402
    cap_groups, clean_rows, drop_overlap, read_jsonl,
    sample_rows, summarize, to_sft_example, write_jsonl,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="configs/sft_export.yaml")
    parser.add_argument("--stats-only", action="store_true", help="print stats, write nothing")
    args = parser.parse_args()

    config = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    seed = config["seed"]

    train_rows = clean_rows(read_jsonl(Path(config["train_path"])))
    dev_rows = clean_rows(read_jsonl(Path(config["dev_path"])))

    if config.get("drop_train_dev_overlap", True):
        before = len(train_rows)
        train_rows = drop_overlap(train_rows, dev_rows)
        print(f"Dropped {before - len(train_rows)} train rows that overlap dev")

    train_rows = cap_groups(train_rows, config.get("train_group_caps") or {}, seed)
    dev_rows = cap_groups(dev_rows, config.get("dev_group_caps") or {}, seed)
    dev_rows = sample_rows(dev_rows, config.get("dev_max_examples"), seed)

    stats = {"train": summarize(train_rows), "dev": summarize(dev_rows)}
    print(json.dumps(stats, indent=2, ensure_ascii=False))
    if args.stats_only:
        return

    output_dir = Path(config["output_dir"])
    write_jsonl([to_sft_example(row) for row in train_rows], output_dir / "train_sft.jsonl")
    write_jsonl([to_sft_example(row) for row in dev_rows], output_dir / "dev_sft.jsonl")
    (output_dir / "sft_stats.json").write_text(
        json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print(f"\nWrote files to {output_dir}. First 3 train examples:")
    for row in train_rows[:3]:
        print(f"  {row['noisy']!r}\n  -> {row['normalized']!r}")


if __name__ == "__main__":
    main()
