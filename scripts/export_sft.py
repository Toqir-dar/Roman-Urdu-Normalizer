"""Export v4 train/dev pairs to instruction SFT jsonl for LoRA training.

Usage (from repo root):
    python scripts/export_sft.py
    python scripts/export_sft.py --no-silver
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.export_sft import export_normalize_sft


def main() -> None:
    parser = argparse.ArgumentParser(description="Export normalize SFT jsonl")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=ROOT / "data" / "sft",
        help="Output directory (default: data/sft)",
    )
    parser.add_argument(
        "--no-silver",
        action="store_true",
        help="Drop silver-tier social rows entirely",
    )
    parser.add_argument(
        "--silver-prob",
        type=float,
        default=0.35,
        help="Keep probability for silver rows when included (default: 0.35)",
    )
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()

    counts = export_normalize_sft(
        output_dir=args.out_dir,
        include_silver=not args.no_silver,
        silver_keep_probability=args.silver_prob,
        seed=args.seed,
    )
    print(f"Wrote under {args.out_dir}")
    for name, n in counts.items():
        print(f"  {name}: {n} examples")


if __name__ == "__main__":
    main()
