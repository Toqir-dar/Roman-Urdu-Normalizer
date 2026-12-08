"""Error analysis over saved predictions from scripts/eval_normalize.py.

For each pred_<split>_<backend>.jsonl in a run directory it reports:
  - how concentrated the errors are (share of all char edits from the worst 10 rows / 10% of rows)
  - sentence-level failure tags: token_limit, dropped_words, added_words, rewrite
  - word-level error types: missed (left noisy), over_corrected (changed a correct word),
    wrong_fix (changed, but to the wrong form), deleted, inserted — split by gold language
    (UR / EN / NE) so English/name damage is visible
  - top confusions per type, the worst rows, and (if rules was run too) the largest
    regressions vs rules

Usage (repo root):
  python scripts/analyze_errors.py --run-dir results/eval/run1
  python scripts/analyze_errors.py --run-dir results/eval/run1 --split test_real --backend llm
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
_DATASET_DIR = ROOT / "dataset"
if str(_DATASET_DIR) not in sys.path:
    sys.path.insert(0, str(_DATASET_DIR))

import build_v4  # noqa: E402

from src.data.io import load_split, read_jsonl  # noqa: E402
from src.model.guard import char_similarity  # noqa: E402

_WORD_RE = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)*|\d+", re.UNICODE)
PRED_RE = re.compile(r"^pred_(?P<split>.+)_(?P<backend>rules|llm|guarded|hybrid)\.jsonl$")
WORD_TYPES = ("missed", "over_corrected", "wrong_fix", "deleted", "inserted")


def words(text: str) -> list[str]:
    return _WORD_RE.findall(text.lower())


def gold_lang_map(row: dict[str, Any]) -> list[str]:
    """Language tag per gold word (from v4 tokens), '?' where tokens do not line up."""
    tags: list[str] = []
    for t in row.get("tokens") or []:
        for w in words(t.get("norm", "")):
            tags.append(t.get("lang", "?"))
    return tags


def sentence_tags(rec: dict[str, Any]) -> list[str]:
    tags = []
    gw, pw = len(words(rec["gold"])), len(words(rec["pred"]))
    if rec.get("hit_token_limit"):
        tags.append("token_limit")
    if pw < gw - max(1, int(0.1 * gw)):
        tags.append("dropped_words")
    if pw > gw + max(2, int(0.3 * gw)):
        tags.append("added_words")
    if char_similarity(rec["noisy"], rec["pred"]) < 0.65:
        tags.append("rewrite")
    return tags


def word_errors(rec: dict[str, Any], langs: list[str]) -> list[dict[str, str]]:
    noisy_w, gold_w, pred_w = words(rec["noisy"]), words(rec["gold"]), words(rec["pred"])
    # gold word index -> aligned noisy word(s)
    noisy_for_gold: dict[int, str] = {}
    gi = 0
    for src, tgt in build_v4.align(noisy_w, gold_w):
        for _ in tgt:
            noisy_for_gold[gi] = " ".join(src)
            gi += 1
    lang_ok = len(langs) == len(gold_w)
    errors = []
    gi = 0
    for g_chunk, p_chunk in build_v4.align(gold_w, pred_w):
        idx = list(range(gi, gi + len(g_chunk)))
        gi += len(g_chunk)
        g, p = " ".join(g_chunk), " ".join(p_chunk)
        if g == p:
            continue
        n = " ".join(dict.fromkeys(noisy_for_gold.get(i, "") for i in idx)).strip()
        if not g_chunk:
            kind = "inserted"
        elif not p_chunk:
            kind = "deleted"
        elif p.replace(" ", "") == n.replace(" ", ""):
            kind = "missed"
        elif n.replace(" ", "") == g.replace(" ", ""):
            kind = "over_corrected"
        else:
            kind = "wrong_fix"
        lang = langs[idx[0]] if (lang_ok and idx) else "?"
        errors.append({"type": kind, "noisy": n, "gold": g, "pred": p, "lang": lang})
    return errors


def analyze(path: Path, split: str, backend: str, top: int, rules_path: Path | None) -> str:
    recs = list(read_jsonl(path))
    try:
        by_id = {r.get("id"): r for r in load_split(split)}
    except FileNotFoundError:
        by_id = {}

    total_char = sum(r["char_edits"] for r in recs) or 1
    total_word = sum(r["word_edits"] for r in recs) or 1
    char_len = sum(r["char_len"] for r in recs) or 1
    word_len = sum(r["word_len"] for r in recs) or 1
    worst = sorted(recs, key=lambda r: -r["char_edits"])
    share10 = sum(r["char_edits"] for r in worst[:10]) / total_char
    k10 = max(1, len(recs) // 10)
    share10pct = sum(r["char_edits"] for r in worst[:k10]) / total_char

    tag_counts: Counter = Counter()
    tag_char: Counter = Counter()
    type_counts: Counter = Counter()
    type_lang: dict[str, Counter] = defaultdict(Counter)
    confusions: dict[str, Counter] = defaultdict(Counter)
    for r in recs:
        tags = sentence_tags(r)
        for t in tags:
            tag_counts[t] += 1
            tag_char[t] += r["char_edits"]
        langs = gold_lang_map(by_id.get(r.get("id"), {}))
        for e in word_errors(r, langs):
            type_counts[e["type"]] += 1
            type_lang[e["type"]][e["lang"]] += 1
            confusions[e["type"]][(e["noisy"], e["gold"], e["pred"])] += 1

    L: list[str] = []
    L.append(f"# Errors: {split} / {backend}")
    L.append("")
    L.append(f"- rows: {len(recs)} · CER {total_char / char_len:.4f} · WER {total_word / word_len:.4f}")
    L.append(f"- rows with any word error: {sum(r['word_edits'] > 0 for r in recs)}")
    L.append(f"- share of all char edits from the worst 10 rows: **{share10:.1%}**; "
             f"from the worst 10% ({k10} rows): **{share10pct:.1%}**")
    L.append("  (high share = a few catastrophic rows drive CER → accept check / guard should help)")
    L.append("")
    L.append("## Sentence-level failure tags")
    L.append("")
    L.append("| tag | rows | share of char edits |")
    L.append("|---|---:|---:|")
    for t in ("token_limit", "dropped_words", "added_words", "rewrite"):
        L.append(f"| {t} | {tag_counts[t]} | {tag_char[t] / total_char:.1%} |")
    L.append("")
    L.append("## Word-level error types (by gold language)")
    L.append("")
    L.append("| type | count | UR | EN | NE | other/? |")
    L.append("|---|---:|---:|---:|---:|---:|")
    for t in WORD_TYPES:
        c = type_lang[t]
        other = sum(v for k, v in c.items() if k not in ("UR", "EN", "NE"))
        L.append(f"| {t} | {type_counts[t]} | {c['UR']} | {c['EN']} | {c['NE']} | {other} |")
    L.append("")
    L.append("missed = output kept the noisy spelling · over_corrected = input was already right · "
             "wrong_fix = changed to the wrong form")
    for t in WORD_TYPES:
        if not confusions[t]:
            continue
        L.append("")
        L.append(f"### Top {t} (noisy → gold / pred)")
        L.append("")
        for (n, g, p), c in confusions[t].most_common(top):
            L.append(f"- {c}× `{n}` → gold `{g}` / pred `{p}`")
    L.append("")
    L.append(f"## Worst {top} rows (by char edits)")
    for r in worst[:top]:
        if r["char_edits"] == 0:
            break
        L.append("")
        L.append(f"**{r.get('id', '')}** char_edits={r['char_edits']} CER={r['cer']} WER={r['wer']} "
                 f"tags={sentence_tags(r) or '-'}"
                 + (f" guard={r.get('guard_reason')}" if "guard_reason" in r else ""))
        L.append(f"- noisy: `{r['noisy']}`")
        L.append(f"- gold:  `{r['gold']}`")
        L.append(f"- pred:  `{r['pred']}`")
        if r.get("llm_text") and r["llm_text"] != r["pred"]:
            L.append(f"- llm:   `{r['llm_text']}`")

    if rules_path and rules_path.exists() and backend != "rules":
        rules = {r.get("id"): r for r in read_jsonl(rules_path)}
        diffs = []
        for r in recs:
            rr = rules.get(r.get("id"))
            if rr is not None:
                diffs.append((r["char_edits"] - rr["char_edits"], r, rr))
        worse = sum(d > 0 for d, _, _ in diffs)
        better = sum(d < 0 for d, _, _ in diffs)
        L.append("")
        L.append(f"## vs rules: {better} rows better, {worse} rows worse, {len(diffs) - better - worse} equal")
        L.append("")
        L.append(f"### Largest regressions vs rules (top {top})")
        for d, r, rr in sorted(diffs, key=lambda x: -x[0])[:top]:
            if d <= 0:
                break
            L.append("")
            L.append(f"**{r.get('id', '')}** +{d} char edits")
            L.append(f"- noisy: `{r['noisy']}`")
            L.append(f"- gold:  `{r['gold']}`")
            L.append(f"- rules: `{rr['pred']}`")
            L.append(f"- {backend}: `{r['pred']}`")
    return "\n".join(L) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Error analysis on saved predictions")
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--split", action="append", dest="splits", default=None)
    parser.add_argument("--backend", action="append", dest="backends", default=None)
    parser.add_argument("--top", type=int, default=25)
    args = parser.parse_args()

    found = []
    for p in sorted(args.run_dir.glob("pred_*.jsonl")):
        m = PRED_RE.match(p.name)
        if not m:
            continue
        if args.splits and m["split"] not in args.splits:
            continue
        if args.backends and m["backend"] not in args.backends:
            continue
        found.append((p, m["split"], m["backend"]))
    if not found:
        raise SystemExit(f"No matching pred_*.jsonl in {args.run_dir}")

    for path, split, backend in found:
        rules_path = args.run_dir / f"pred_{split}_rules.jsonl"
        report = analyze(path, split, backend, args.top, rules_path)
        out = args.run_dir / f"errors_{split}_{backend}.md"
        out.write_text(report, encoding="utf-8")
        head = report.split("## Word-level")[0].strip().splitlines()
        print("\n".join(head[:4]))
        print(f"  -> {out}\n")


if __name__ == "__main__":
    main()
