"""Sample 40 social_test rows for human vs Claude gold agreement.

Writes dataset/annotation/human_review_sample.csv
  - stratified: ~half status=ok, ~half status=edited (from Claude pass)
  - fixed seed so the sample is reproducible

Usage:
  python scripts/prepare_human_review.py
  python scripts/prepare_human_review.py --n 40 --seed 42
"""

from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GOLD = ROOT / "dataset" / "annotation" / "social_test_gold.tsv"
SHEET = ROOT / "dataset" / "annotation" / "social_test_sheet.tsv"
OUT = ROOT / "dataset" / "annotation" / "human_review_sample.csv"

OUT_FIELDS = [
    "id",
    "noisy",
    "claude_status",
    "claude_gold",
    "human_status",
    "human_gold",
    "human_note",
    "human_annotator",
]


def load_delim(path: Path, delimiter: str) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=40, help="Sample size")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--force", action="store_true", help="Overwrite existing sample")
    args = ap.parse_args()

    if OUT.exists() and not args.force:
        existing = load_delim(OUT, ",")
        filled = sum(1 for r in existing if (r.get("human_status") or "").strip())
        if filled:
            raise SystemExit(
                f"{OUT} already has {filled} filled rows. "
                "Pass --force only if you want a fresh sample (loses human work)."
            )
        print(f"Sample already exists ({len(existing)} rows): {OUT}")
        print("Open it and fill human_status / human_gold. Use --force to regenerate.")
        return

    gold_rows = {r["id"]: r for r in load_delim(GOLD, "\t")}
    sheet_rows = {r["id"]: r for r in load_delim(SHEET, "\t")}

    by_status: dict[str, list[str]] = {"ok": [], "edited": [], "skip": []}
    for rid, row in gold_rows.items():
        st = (row.get("status") or "").strip()
        if st in by_status:
            by_status[st].append(rid)

    rng = random.Random(args.seed)
    for st in by_status:
        rng.shuffle(by_status[st])

    n_ok = args.n // 2
    n_ed = args.n - n_ok
    picked: list[str] = []
    picked.extend(by_status["ok"][:n_ok])
    picked.extend(by_status["edited"][:n_ed])
    need = args.n - len(picked)
    if need > 0:
        rest = [i for i in by_status["ok"][n_ok:] + by_status["edited"][n_ed:] if i not in picked]
        picked.extend(rest[:need])

    rng.shuffle(picked)

    out_rows: list[dict[str, str]] = []
    for rid in picked:
        g = gold_rows[rid]
        s = sheet_rows.get(rid, {})
        out_rows.append(
            {
                "id": rid,
                "noisy": s.get("noisy", ""),
                "claude_status": g.get("status", ""),
                "claude_gold": g.get("gold", ""),
                "human_status": "",
                "human_gold": "",
                "human_note": "",
                "human_annotator": "",
            }
        )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=OUT_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)

    old_tsv = OUT.with_suffix(".tsv")
    if old_tsv.exists():
        old_tsv.unlink()

    print(f"Wrote {len(out_rows)} rows -> {OUT}")
    print(f"  ok bucket: {sum(1 for r in out_rows if r['claude_status']=='ok')}")
    print(f"  edited bucket: {sum(1 for r in out_rows if r['claude_status']=='edited')}")
    print("Fill human_status / human_gold, then: python scripts/score_human_review.py")


if __name__ == "__main__":
    main()
