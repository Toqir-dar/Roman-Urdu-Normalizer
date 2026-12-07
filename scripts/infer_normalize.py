"""Normalize one sentence with the LoRA adapter (falls back to rules if missing).

Usage:
  python scripts/infer_normalize.py "mujhy kl ghr jana h"
  python scripts/infer_normalize.py "mujhy kl ghr jana h" --adapter adapters/normalize_qwen15
  python scripts/infer_normalize.py "mujhy kl ghr jana h" --backend rules
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.pipeline import NormalizerPipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize with LLM LoRA or rules")
    parser.add_argument("text", help="Noisy Roman Urdu text")
    parser.add_argument("--backend", choices=("llm", "rules", "hybrid"), default="llm")
    parser.add_argument("--adapter", type=Path, default=None)
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    args = parser.parse_args()

    adapter = args.adapter
    if adapter is None and args.backend in ("llm", "hybrid"):
        with args.config.open(encoding="utf-8") as f:
            cfg = yaml.safe_load(f) or {}
        ncfg = cfg.get("normalize") or {}
        adapter = ROOT / ncfg.get("adapter_dir", "adapters/normalize_qwen15")

    try:
        pipe = NormalizerPipeline(backend=args.backend, adapter_dir=adapter)
    except FileNotFoundError as exc:
        raise SystemExit(str(exc)) from exc
    except ImportError as exc:
        raise SystemExit(str(exc)) from exc

    result = pipe.normalize(args.text)
    print("noisy :", result["noisy_text"])
    print("norm  :", result["normalized_text"])
    print("backend:", result.get("backend", args.backend))


if __name__ == "__main__":
    main()
