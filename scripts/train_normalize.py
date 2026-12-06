"""Fine-tune the Roman Urdu normalizer with QLoRA.

Usage (from repo root):
    python scripts/train_normalize.py --smoke
    python scripts/train_normalize.py --resume
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.model.lora_trainer import train  # noqa: E402


def merge_overrides(config: dict, overrides: dict) -> dict:
    """Return config with overrides applied; nested dicts are merged key by key."""
    merged = dict(config)
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = {**merged[key], **value}
        else:
            merged[key] = value
    return merged


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="configs/normalize_lora.yaml")
    parser.add_argument("--smoke", action="store_true", help="0.5B model, 20 steps")
    parser.add_argument("--resume", action="store_true", help="continue from the last checkpoint")
    args = parser.parse_args()

    config = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    smoke_overrides = config.pop("smoke")
    if args.smoke:
        config = merge_overrides(config, smoke_overrides)
    train(config, resume=args.resume)


if __name__ == "__main__":
    main()
