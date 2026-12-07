"""Compare rules vs LoRA normalizer CER/WER on v4 test splits.

Usage:
  python scripts/eval_normalize.py --split test_social
  python scripts/eval_normalize.py --split test_social --split test_real --backend both
  python scripts/eval_normalize.py --backend all --adapter adapters/normalize_qwen15
  python scripts/eval_normalize.py --backend hybrid --max-rows 100
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import load_split
from src.eval.metrics import corpus_cer, corpus_wer
from src.pipeline import NormalizerPipeline


def evaluate(split_name: str, pipe: NormalizerPipeline) -> dict[str, float]:
    pairs: list[tuple[str, str]] = []
    for row in load_split(split_name):
        pred = pipe.normalize(row["noisy"])["normalized_text"]
        pairs.append((row["normalized"], pred))
    return {"n": float(len(pairs)), "cer": corpus_cer(pairs), "wer": corpus_wer(pairs)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Eval rules and/or LLM CER/WER")
    parser.add_argument("--split", action="append", dest="splits", default=None)
    parser.add_argument(
        "--backend",
        choices=("rules", "llm", "hybrid", "both", "all"),
        default="both",
        help="both=rules+llm; all=rules+llm+hybrid",
    )
    parser.add_argument("--adapter", type=Path, default=None)
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    parser.add_argument("--max-rows", type=int, default=None, help="Cap rows per split (smoke)")
    args = parser.parse_args()

    with args.config.open(encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    splits = args.splits or cfg.get("eval", {}).get("splits") or ["test_social"]
    ncfg = cfg.get("normalize") or {}
    adapter = args.adapter or (
        ROOT / ncfg.get("adapter_dir", "adapters/normalize_qwen15")
    )

    backends: list[str] = []
    if args.backend == "all":
        backends = ["rules", "llm", "hybrid"]
    elif args.backend == "both":
        backends = ["rules", "llm"]
    else:
        backends = [args.backend]

    pipes: dict[str, NormalizerPipeline] = {}
    for b in backends:
        if b == "rules":
            pipes[b] = NormalizerPipeline(backend="rules")
        elif b == "llm":
            pipes[b] = NormalizerPipeline(backend="llm", adapter_dir=adapter)
        else:
            pipes[b] = NormalizerPipeline(backend="hybrid", adapter_dir=adapter)

    header = f"{'split':18} {'backend':8} {'n':>6} {'CER':>8} {'WER':>8}"
    print(header)
    print("-" * len(header))
    for split_name in splits:
        rows = load_split(split_name)
        if args.max_rows:
            rows = rows[: args.max_rows]
        for b, pipe in pipes.items():
            pairs = []
            for row in rows:
                pred = pipe.normalize(row["noisy"])["normalized_text"]
                pairs.append((row["normalized"], pred))
            cer = corpus_cer(pairs)
            wer = corpus_wer(pairs)
            print(f"{split_name:18} {b:8} {len(pairs):6d} {cer:8.4f} {wer:8.4f}")


if __name__ == "__main__":
    main()
