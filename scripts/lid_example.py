"""Tag words as UR / EN / NE / OTH (Module 4).

Usage:
  python scripts/lid_example.py "please Nawaz movie dekhni hai"
  python scripts/lid_example.py "please Nawaz movie dekhni hai" --json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.lid.classifier import WordLanguageIdentifier


def main() -> None:
    ap = argparse.ArgumentParser(description="Word-level LID demo")
    ap.add_argument("text", help="Code-mixed Roman Urdu sentence")
    ap.add_argument("--json", action="store_true", help="Print JSON predictions")
    args = ap.parse_args()

    lid = WordLanguageIdentifier()
    preds = lid.predict_text(args.text)
    if args.json:
        print(
            json.dumps(
                [
                    {"word": p.word, "lang": p.lang, "probability": p.probability, "how": p.how}
                    for p in preds
                ],
                ensure_ascii=False,
                indent=2,
            )
        )
        return
    print("text :", args.text)
    print("tags :", lid.tag_string(args.text))
    print("-----")
    for p in preds:
        print(f"  {p.word:20s}  {p.lang:3s}  p={p.probability:.2f}  ({p.how})")


if __name__ == "__main__":
    main()
