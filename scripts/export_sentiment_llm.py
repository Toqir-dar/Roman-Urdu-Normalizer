"""Run the frozen run2 LLM on every social_sentiment row and write JSONL.

Keeps the original sentiment fields and adds run2 LLM output:

  llm_normalized, mean_logprob, hit_token_limit

Usage:
  python scripts/export_sentiment_llm.py
  python scripts/export_sentiment_llm.py --resume
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import read_jsonl
from src.model.normalize_llm import LlmNormalizer

DEFAULT_IN = ROOT / "dataset" / "data" / "v4" / "social_sentiment.jsonl"
DEFAULT_OUT = ROOT / "results" / "sentiment" / "social_sentiment_run2_llm.jsonl"
ADAPTER = ROOT / "adapters" / "normalize_qwen15_run2"


def _done_ids(path: Path) -> set[str]:
    if not path.exists():
        return set()
    ids: set[str] = set()
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            ids.add(str(json.loads(line)["id"]))
    return ids


def main() -> None:
    ap = argparse.ArgumentParser(description="Export run2 LLM normalizations for sentiment rows")
    ap.add_argument("--input", type=Path, default=DEFAULT_IN)
    ap.add_argument("--output", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--adapter", type=Path, default=ADAPTER)
    ap.add_argument("--batch-size", type=int, default=2)
    ap.add_argument("--max-new-tokens", type=int, default=512)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="Optional cap for smoke tests")
    args = ap.parse_args()

    rows = list(read_jsonl(args.input))
    if args.limit:
        rows = rows[: args.limit]
    done = _done_ids(args.output) if args.resume else set()
    todo = [r for r in rows if str(r["id"]) not in done]
    print(f"rows={len(rows)}  already={len(done)}  todo={len(todo)}  batch={args.batch_size}")
    if not todo:
        print("nothing to do:", args.output)
        return

    args.output.parent.mkdir(parents=True, exist_ok=True)
    if not args.resume and args.output.exists():
        args.output.unlink()

    print("loading run2 adapter...", flush=True)
    llm = LlmNormalizer.from_pretrained(
        args.adapter,
        max_new_tokens=args.max_new_tokens,
        batch_size=args.batch_size,
        load_in_4bit=False,
        compute_logprob=False,
    )

    t0 = time.time()
    written = 0
    with args.output.open("a", encoding="utf-8") as handle:
        for start in range(0, len(todo), args.batch_size):
            batch = todo[start : start + args.batch_size]
            texts = [str(r["text"]) for r in batch]
            results = llm.normalize_batch(texts)
            for row, res in zip(batch, results, strict=True):
                out = dict(row)
                out["llm_normalized"] = res.normalized_text
                out["hit_token_limit"] = res.hit_token_limit
                handle.write(json.dumps(out, ensure_ascii=False) + "\n")
                written += 1
            handle.flush()
            if written == len(todo) or written % 20 == 0 or start == 0:
                elapsed = time.time() - t0
                rate = written / elapsed if elapsed else 0.0
                left = (len(todo) - written) / rate if rate else 0.0
                print(
                    f"{written}/{len(todo)}  {rate:.2f} sent/s  eta_min={left/60:.1f}",
                    flush=True,
                )

    print("wrote", args.output, "rows", written + len(done))


if __name__ == "__main__":
    main()
