"""Normalize one sentence with the rule baseline.

Usage:
    python scripts/normalize_example.py "mujhy kl ghr jana h"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.pipeline import NormalizerPipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize one Roman Urdu sentence")
    parser.add_argument("text", help="Noisy Roman Urdu text")
    args = parser.parse_args()

    result = NormalizerPipeline(backend="rules").normalize(args.text)
    print("noisy :", result["noisy_text"])
    print("norm  :", result["normalized_text"])


if __name__ == "__main__":
    main()
