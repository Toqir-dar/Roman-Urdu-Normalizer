"""Normalize one sentence with the LoRA adapter (falls back to rules if missing).

Usage:
  python scripts/infer_normalize.py "mujhy kl ghr jana h"              # hybrid (config default)
  python scripts/infer_normalize.py "mujhy kl ghr jana h" --backend llm
  python scripts/infer_normalize.py "mujhy kl ghr jana h" --backend rules
  python scripts/infer_normalize.py "mujhy kl ghr jana h" --backend guarded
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
    parser.add_argument(
        "--backend",
        choices=("llm", "guarded", "rules", "hybrid"),
        default=None,
        help="Default: normalize.backend from config (hybrid)",
    )
    parser.add_argument("--adapter", type=Path, default=None)
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    args = parser.parse_args()

    with args.config.open(encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    ncfg = cfg.get("normalize") or {}
    backend = args.backend or str(ncfg.get("backend", "hybrid"))
    adapter = args.adapter
    if adapter is None and backend in ("llm", "guarded", "hybrid"):
        adapter = ROOT / ncfg.get("adapter_dir", "adapters/normalize_qwen15_run2")

    guard_cfg = cfg.get("guard")
    lid_cfg = cfg.get("lid") or {}
    protect = bool(lid_cfg.get("protect_en_ne", lid_cfg.get("enabled", False)))
    try:
        pipe = NormalizerPipeline(
            backend=backend,
            adapter_dir=adapter,
            guard_config=guard_cfg,
            protect_en_ne=protect,
        )
    except FileNotFoundError as exc:
        raise SystemExit(str(exc)) from exc
    except ImportError as exc:
        raise SystemExit(str(exc)) from exc

    result = pipe.normalize(args.text)
    print("noisy :", result["noisy_text"])
    print("norm  :", result["normalized_text"])
    print("backend:", result.get("backend", backend))
    if "guard_reason" in result:
        print("guard :", "accepted" if result["guard_accepted"] else f"rejected ({result['guard_reason']}) -> rules")
        print("llm   :", result["llm_text"])
    if result.get("lid_protect"):
        tags = " ".join(f"{t['word']}/{t['lang']}" for t in result.get("lid", []) if t["lang"] != "OTH")
        print("lid   :", tags)
        if result.get("normalized_before_lid") != result["normalized_text"]:
            print("preLID:", result["normalized_before_lid"])


if __name__ == "__main__":
    main()
