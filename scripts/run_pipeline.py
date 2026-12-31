"""Demo the connected Modules 1–5 pipeline with explicit stages.

Shows what each stage contributes:

  noisy
    → normalize (rules | hybrid | llm | guarded)     Module 1 / 3
    → LID tags (UR/EN/NE/OTH)                        Module 4
    → protect EN/NE surface forms                    Module 4
    → confidence gate / sentence abstain             Module 5

Module 2 (human gold audit) is offline — see docs/module2_agreement.md.

Usage:
  python scripts/run_pipeline.py
  python scripts/run_pipeline.py "mujhy kl please Nawaz movie dekhni h"
  python scripts/run_pipeline.py "..." --backend rules
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.pipeline import BACKENDS, NormalizerPipeline
from src.rules.baseline import RuleNormalizer

DEFAULT = "mujhy kl ghr jana h please Nawaz movie dekhni hai"


def main() -> None:
    ap = argparse.ArgumentParser(description="Connected pipeline demo (M1–M5)")
    ap.add_argument("text", nargs="?", default=DEFAULT)
    ap.add_argument("--backend", choices=BACKENDS, default=None)
    ap.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    args = ap.parse_args()

    print("=" * 60)
    print("Connected pipeline (Modules 1–6)")
    print("=" * 60)
    print("noisy :", args.text)
    print()

    # --- Module 1 alone (rules baseline) ---
    rules = RuleNormalizer().normalize(args.text)
    print("① Module 1  rules")
    print("   ", rules["normalized_text"])
    print()

    # --- Full connected pipe from config (M1/M3 + M4) ---
    pipe = NormalizerPipeline.from_config(args.config, backend=args.backend)
    print("② Connected pipe  backend:", pipe.backend)
    print("   stages:", " → ".join(pipe.stages))
    if pipe.backend in ("hybrid", "llm", "guarded"):
        print("   loading fine-tuned run2 adapter (CPU is slow the first time)...")
    out = pipe.normalize(args.text)
    print("   norm :", out["normalized_text"])
    if out.get("llm_text"):
        print("   llm  :", out["llm_text"])
    if out.get("lid"):
        print("③ Module 4  LID tags")
        print(
            "   ",
            " ".join(
                f"{t['word']}/{t['lang']}" for t in out["lid"] if t["lang"] != "OTH"
            ),
        )
        after_lid = out.get("normalized_before_confidence", out["normalized_text"])
        if out.get("lid_protect") and out.get("normalized_before_lid") != after_lid:
            print("   protect restored EN/NE")
            print("   before:", out["normalized_before_lid"])
            print("   after :", after_lid)
    if "sentence_confidence" in out:
        print("④ Module 5  confidence")
        print(
            "   sentence:",
            f"{out['sentence_confidence']:.3f}",
            "abstained" if out.get("sentence_abstained") else "accepted",
        )
        if out.get("normalized_before_confidence") != out["normalized_text"]:
            print("   before:", out["normalized_before_confidence"])
            print("   after :", out["normalized_text"])
    if "urdu_text" in out:
        print("⑤ Module 6  Urdu script")
        print("   ", out["urdu_text"])
        model_words = [t["roman"] for t in out["translit"] if t["how"] in ("model", "unknown")]
        if model_words:
            print("   char model / unknown:", " ".join(model_words))
    print()
    if pipe.backend == "rules":
        print("Note: ran rules-only (no adapter or allow_cpu_infer: false).")
    else:
        print("Fine-tuned LoRA is in the pipeline (", pipe.backend, ").", sep="")
    print("Next module: 7 sentiment.")


if __name__ == "__main__":
    main()
