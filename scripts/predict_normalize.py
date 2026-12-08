"""Generate normalized predictions for the test splits (needs a GPU).

Usage (from repo root):
    python scripts/predict_normalize.py --adapter-path ADAPTER_DIR --splits test_social --limit 50
    python scripts/predict_normalize.py --adapter-path ADAPTER_DIR
"""
from __future__ import annotations

import argparse
import csv
import sys
import time
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.sft_export import read_jsonl  # noqa: E402
from src.model.lora_inference import load_normalizer, normalize_texts  # noqa: E402

ALL_SPLITS = ["test_social_uci", "test_social", "test_real", "test_synth_iid", "test_synth_ood"]
FIELDS = ["row", "id", "noisy", "gold_normalized", "predicted_normalized", "used_fallback"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adapter-path", required=True)
    parser.add_argument("--config", default="configs/normalize_lora.yaml")
    parser.add_argument("--data-dir", default="dataset/data/v4")
    parser.add_argument("--output-dir", default="member3/results/llm/raw_predictions")
    parser.add_argument("--splits", nargs="+", default=ALL_SPLITS, choices=ALL_SPLITS)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--max-new-tokens", type=int, default=256)
    parser.add_argument("--limit", type=int, default=None, help="first N rows only (writes to sample/)")
    parser.add_argument("--overwrite", action="store_true", help="redo splits that already have a file")
    args = parser.parse_args()

    config = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))
    output_dir = Path(args.output_dir) / ("sample" if args.limit else "")
    output_dir.mkdir(parents=True, exist_ok=True)

    model, tokenizer = load_normalizer(config["model_name"], args.adapter_path)
    for split in args.splits:
        output_path = output_dir / f"{split}.csv"
        if output_path.exists() and not args.overwrite:
            print(f"{split}: {output_path} exists, skipping (use --overwrite to redo)")
            continue
        records = read_jsonl(Path(args.data_dir) / f"{split}.jsonl")[: args.limit]
        print(f"{split}: {len(records)} rows", flush=True)
        started = time.time()
        results = normalize_texts(model, tokenizer, [r["noisy"] for r in records],
                                  args.batch_size, args.max_new_tokens)
        with open(output_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            for row, (record, (predicted, used_fallback)) in enumerate(zip(records, results)):
                writer.writerow({"row": row, "id": record.get("id", ""), "noisy": record["noisy"],
                                 "gold_normalized": record["normalized"],
                                 "predicted_normalized": predicted, "used_fallback": used_fallback})
        fallbacks = sum(used for _, used in results)
        print(f"{split}: done in {time.time() - started:.0f}s, fallbacks={fallbacks}", flush=True)


if __name__ == "__main__":
    main()
