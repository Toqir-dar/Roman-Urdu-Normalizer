"""Export v4 pairs to instruction SFT jsonl for LoRA normalize training."""

from __future__ import annotations

import random
from pathlib import Path
from typing import Any

from src.data.io import load_split, project_root, write_jsonl

NORMALIZE_INSTRUCTION = (
    "Normalize noisy Roman Urdu to the project standard spelling. "
    "Keep English words and names unchanged. Output only the normalized sentence."
)


def _row_to_example(row: dict[str, Any]) -> dict[str, str] | None:
    noisy = (row.get("noisy") or "").strip()
    gold = (row.get("normalized") or "").strip()
    if not noisy or not gold:
        return None
    return {
        "instruction": NORMALIZE_INSTRUCTION,
        "input": noisy,
        "output": gold,
        "id": row.get("id", ""),
        "source": row.get("source", ""),
        "tier": row.get("tier", "gold"),
    }


def export_normalize_sft(
    output_dir: Path | None = None,
    include_silver: bool = True,
    silver_keep_probability: float = 0.35,
    seed: int = 2026,
) -> dict[str, int]:
    """Write normalize_train.jsonl and normalize_dev.jsonl under data/sft/."""
    out_dir = output_dir or (project_root() / "data" / "sft")
    rng = random.Random(seed)
    counts: dict[str, int] = {}

    for split_name, out_name in (("train", "normalize_train.jsonl"), ("dev", "normalize_dev.jsonl")):
        examples: list[dict[str, str]] = []
        for row in load_split(split_name):
            tier = row.get("tier", "gold")
            if tier == "silver":
                if not include_silver or rng.random() > silver_keep_probability:
                    continue
            example = _row_to_example(row)
            if example:
                examples.append(example)
        write_jsonl(out_dir / out_name, examples)
        counts[out_name] = len(examples)

    return counts
