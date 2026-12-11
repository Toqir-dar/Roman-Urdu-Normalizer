"""Export v4 train/dev pairs to instruction SFT jsonl for LoRA training (run-2 mix).

The mix (templated cap, silver cap, Dakshina repeat, augmentation) lives in configs/default.yaml
under `sft:`. Standard library + PyYAML only.

Usage (from repo root):
    python scripts/export_sft.py
    python scripts/export_sft.py --config configs/default.yaml --out-dir data/sft
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.export_sft import export_normalize_sft


def main() -> None:
    parser = argparse.ArgumentParser(description="Export normalize SFT jsonl")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    parser.add_argument("--out-dir", type=Path, default=None, help="Default: paths.sft_dir")
    args = parser.parse_args()

    with args.config.open(encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    sft = cfg.get("sft") or {}
    out_dir = args.out_dir or (ROOT / (cfg.get("paths") or {}).get("sft_dir", "data/sft"))

    stats = export_normalize_sft(
        output_dir=out_dir,
        mix=sft.get("mix"),
        augment=sft.get("augment"),
        seed=int(sft.get("seed", 2026)),
    )
    print(f"Wrote under {out_dir}")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
