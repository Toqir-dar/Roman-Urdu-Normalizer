"""Score human vs Claude agreement on the Module 2 sample sheet.

Usage (after filling human_review_sample.csv):
  python scripts/score_human_review.py
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "dataset" / "annotation" / "human_review_sample.csv"


def _norm(s: str) -> str:
    return " ".join((s or "").strip().lower().split())


def main() -> None:
    if not SAMPLE.exists():
        raise SystemExit(f"Missing {SAMPLE}. Run: python scripts/prepare_human_review.py")

    with SAMPLE.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    filled = [r for r in rows if (r.get("human_status") or "").strip()]
    pending = len(rows) - len(filled)
    if not filled:
        raise SystemExit(
            f"No human_status filled yet ({len(rows)} rows). "
            "See docs/module2_human_review.md"
        )

    ok = sum(1 for r in filled if r["human_status"].strip().lower() == "ok")
    edited = sum(1 for r in filled if r["human_status"].strip().lower() == "edited")
    skip = sum(1 for r in filled if r["human_status"].strip().lower() == "skip")

    agree = 0
    disagree_ids: list[str] = []
    for r in filled:
        st = r["human_status"].strip().lower()
        if st == "skip":
            continue
        if st == "ok":
            agree += 1
            continue
        if st == "edited":
            if _norm(r.get("human_gold", "")) == _norm(r.get("claude_gold", "")):
                agree += 1
            else:
                disagree_ids.append(r["id"])
            continue
        disagree_ids.append(r["id"])

    judged = ok + edited
    rate = (agree / judged) if judged else 0.0

    print(f"Sample rows:     {len(rows)}")
    print(f"Filled:          {len(filled)}  (pending {pending})")
    print(f"  human ok:      {ok}")
    print(f"  human edited:  {edited}")
    print(f"  human skip:    {skip}")
    print(f"Agreement:       {agree}/{judged} = {rate:.1%}  (ok + exact-match edits)")
    if disagree_ids:
        print(f"Disagree ids:    {', '.join(disagree_ids[:20])}"
              + (" ..." if len(disagree_ids) > 20 else ""))
    print()
    print("Next: merge clear human edits into social_test_gold.tsv only after review.")


if __name__ == "__main__":
    main()
