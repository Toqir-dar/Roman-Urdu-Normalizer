"""Small helpers for the viewing notebooks (keeps notebook cells short)."""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterator

DATASET_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = DATASET_DIR.parent
V4_DIR = DATASET_DIR / "data" / "v4"

if str(DATASET_DIR) not in sys.path:
    sys.path.insert(0, str(DATASET_DIR))


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def load_split(split_name: str) -> list[dict[str, Any]]:
    path = V4_DIR / f"{split_name}.jsonl"
    if not path.exists():
        raise FileNotFoundError(f"Missing split: {path}")
    return read_jsonl(path)


def load_stats() -> dict[str, Any]:
    return json.loads((V4_DIR / "stats.json").read_text(encoding="utf-8"))


def load_generalization_report() -> dict[str, Any]:
    path = V4_DIR / "generalization_report.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def load_golden_pairs(limit: int | None = None) -> list[dict[str, str]]:
    path = V4_DIR / "golden_pairs.csv"
    rows: list[dict[str, str]] = []
    with path.open(encoding="utf-8", newline="") as handle:
        for i, row in enumerate(csv.DictReader(handle)):
            rows.append(row)
            if limit is not None and i + 1 >= limit:
                break
    return rows


def count_by(rows: list[dict[str, Any]], key: str) -> Counter:
    return Counter(row.get(key, "") for row in rows)


def make_rule_normalizer():
    """Build the v4 rule Normalizer (same core_freq as src/rules/baseline.py)."""
    import build_v4

    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))
    from src.rules.baseline import DEFAULT_CORE_FREQ

    return (
        build_v4.Normalizer(lex={}, core_freq=Counter(DEFAULT_CORE_FREQ), names=set()),
        build_v4,
    )


def normalize_text(noisy_text: str) -> dict[str, Any]:
    """Run rule baseline; return normalized text and token table rows."""
    engine, build_v4 = make_rule_normalizer()
    token_dicts = engine.normalize(noisy_text)
    normalized_text = build_v4.render(noisy_text, token_dicts)
    token_rows = [
        {
            "noisy": t["noisy"],
            "norm": t["norm"],
            "lang": t.get("lang", ""),
            "how": t.get("how", ""),
            "changed": t["noisy"].lower() != t["norm"].lower(),
        }
        for t in token_dicts
        if t.get("lang") != "OTH" or t["noisy"] != t["norm"]
    ]
    return {
        "noisy_text": noisy_text,
        "normalized_text": normalized_text,
        "tokens": token_rows,
    }


def iter_examples(
    split_name: str = "test_social",
    source: str | None = None,
    n: int = 10,
) -> Iterator[dict[str, Any]]:
    """Yield a few example records from a split."""
    rows = load_split(split_name)
    shown = 0
    for row in rows:
        if source and row.get("source") != source:
            continue
        yield row
        shown += 1
        if shown >= n:
            break


def load_social_map() -> dict[str, str]:
    """noisy spelling → canonical (from v4_resources + v4_review)."""
    import build_v4

    return build_v4.parse_social_map()


def resource_summary() -> dict[str, Any]:
    """Counts for the hand-written maps (v4_resources + v4_review)."""
    import v4_resources as R
    import v4_review as V

    social_map = load_social_map()
    return {
        "convention_rules": len(R.CONVENTION),
        "people": len(R.PEOPLE),
        "cities": len(R.CITIES),
        "apps": len(R.APPS),
        "split_map": len(R.SPLIT_MAP),
        "social_map_variants": len(social_map),
        "social_ok_words": len(V.SOCIAL_OK.split()),
        "unclear_words": len(V.UNCLEAR),
        "english_extra": len(V.ENGLISH_MORE),
        "names_extra": len(V.NAMES_MORE),
    }


def lookup_variant(noisy_word: str) -> dict[str, Any]:
    """Look up one spelling in the curated map / unclear / split lists."""
    import v4_resources as R
    import v4_review as V

    word = noisy_word.lower().strip()
    social_map = load_social_map()
    return {
        "word": word,
        "social_map": social_map.get(word),
        "split_map": R.SPLIT_MAP.get(word),
        "convention": R.CONVENTION.get(word),
        "is_unclear": word in V.UNCLEAR,
        "is_social_ok": word in set(V.SOCIAL_OK.split()),
    }


def run_full_build(
    test_size: int = 300,
    dev_size: int = 1000,
    force_sheet: bool = False,
    refresh_sheet: bool = False,
) -> None:
    """Rebuild dataset/data/v4/ (same as: python build_v4.py build). ~1–3 min."""
    import argparse

    import build_v4

    args = argparse.Namespace(
        test_size=test_size,
        dev_size=dev_size,
        force_sheet=force_sheet,
        refresh_sheet=refresh_sheet,
    )
    build_v4.cmd_build(args)


def run_full_audit() -> dict[str, Any]:
    """Run audit_v4 and return the generalization report dict."""
    import audit_v4

    audit_v4.main()
    return load_generalization_report()
