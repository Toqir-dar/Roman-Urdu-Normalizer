"""Run the connected pipeline (Modules 1–6) on one sentence.

Usage:
  python scripts/infer_normalize.py "mujhy kl ghr jana h please Nawaz"
  python scripts/infer_normalize.py "..." --backend rules
  python scripts/infer_normalize.py "..." --backend llm
  python scripts/infer_normalize.py "..." --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.pipeline import BACKENDS, NormalizerPipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Connected normalize pipeline (M1–M6)")
    parser.add_argument("text", help="Noisy Roman Urdu text")
    parser.add_argument(
        "--backend",
        choices=BACKENDS,
        default=None,
        help="Override config normalize.backend (default hybrid)",
    )
    parser.add_argument("--adapter", type=Path, default=None)
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    parser.add_argument("--json", action="store_true", help="Print full result JSON")
    parser.add_argument(
        "--require-llm",
        action="store_true",
        help="Fail if adapter missing (default: fall back to rules+LID)",
    )
    args = parser.parse_args()

    try:
        pipe = NormalizerPipeline.from_config(
            args.config,
            backend=args.backend,
            adapter_dir=args.adapter,
            require_llm=args.require_llm,
        )
    except (FileNotFoundError, ImportError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc

    result = pipe.normalize(args.text)
    if args.json:
        # tokens may be dataclasses
        serializable = dict(result)
        if "tokens" in serializable:
            serializable["tokens"] = [
                t if isinstance(t, dict) else getattr(t, "__dict__", str(t))
                for t in serializable["tokens"]
            ]
        print(json.dumps(serializable, ensure_ascii=False, indent=2, default=str))
        return

    print("noisy  :", result["noisy_text"])
    print("norm   :", result["normalized_text"])
    if "urdu_text" in result:
        print("urdu   :", result["urdu_text"])
    print("backend:", result.get("backend"))
    print("stages :", " → ".join(result.get("stages", [])))
    if "guard_reason" in result:
        print(
            "guard  :",
            "accepted"
            if result["guard_accepted"]
            else f"rejected ({result['guard_reason']}) -> rules",
        )
        print("llm    :", result.get("llm_text"))
    if result.get("lid"):
        tags = " ".join(
            f"{t['word']}/{t['lang']}" for t in result["lid"] if t["lang"] != "OTH"
        )
        print("lid    :", tags)
        if result.get("lid_protect") and result.get("normalized_before_lid") not in {
            None,
            result.get("normalized_before_confidence"),
            result["normalized_text"],
        }:
            print("preLID :", result["normalized_before_lid"])
    if "sentence_confidence" in result:
        print(
            "conf   :",
            f"{result['sentence_confidence']:.3f}",
            "(abstained)" if result.get("sentence_abstained") else "",
        )
        kept = [
            t["noisy"]
            for t in result.get("token_confidence", [])
            if t.get("kept_original") and t.get("lang") == "UR"
        ]
        if kept:
            print("kept   :", " ".join(kept[:12]), ("..." if len(kept) > 12 else ""))
        if result.get("normalized_before_confidence") not in {
            None,
            result["normalized_text"],
        }:
            print("preConf:", result["normalized_before_confidence"])


if __name__ == "__main__":
    main()
