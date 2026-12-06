"""Convert v4 normalization rows into chat-style SFT examples."""
from __future__ import annotations

import json
import random
from collections import Counter, defaultdict
from pathlib import Path

SYSTEM_PROMPT = (
    "Normalize noisy Roman Urdu to the project standard spelling. "
    "Keep English words and names unchanged. Output only the normalized sentence."
)


def read_jsonl(path: Path) -> list[dict]:
    """Read one JSON object per line."""
    with open(path, encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def write_jsonl(rows: list[dict], path: Path) -> None:
    """Write rows as UTF-8 JSON lines, creating parent folders."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        for row in rows:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")


def group_name(row: dict) -> str:
    """Return the 'source/noise_level' group of a row."""
    return f"{row.get('source', '')}/{row.get('noise_level', '')}"


def clean_rows(rows: list[dict]) -> list[dict]:
    """Drop rows with empty text and exact (noisy, normalized) duplicates."""
    seen: set[tuple[str, str]] = set()
    kept = []
    for row in rows:
        noisy = (row.get("noisy") or "").strip()
        normalized = (row.get("normalized") or "").strip()
        if not noisy or not normalized or (noisy, normalized) in seen:
            continue
        seen.add((noisy, normalized))
        kept.append({**row, "noisy": noisy, "normalized": normalized})
    return kept


def drop_overlap(rows: list[dict], other_rows: list[dict]) -> list[dict]:
    """Remove rows whose noisy text also appears in other_rows."""
    blocked = {row["noisy"] for row in other_rows}
    return [row for row in rows if row["noisy"] not in blocked]


def cap_groups(rows: list[dict], group_caps: dict[str, int], seed: int) -> list[dict]:
    """Randomly keep at most group_caps[group] rows for each listed group."""
    rng = random.Random(seed)
    by_group: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_group[group_name(row)].append(row)
    kept = []
    for name, group_rows in by_group.items():
        cap = group_caps.get(name)
        if cap is not None and len(group_rows) > cap:
            group_rows = rng.sample(group_rows, cap)
        kept.extend(group_rows)
    rng.shuffle(kept)
    return kept


def sample_rows(rows: list[dict], max_examples: int | None, seed: int) -> list[dict]:
    """Randomly keep at most max_examples rows."""
    if max_examples is None or len(rows) <= max_examples:
        return rows
    return random.Random(seed).sample(rows, max_examples)


def to_sft_example(row: dict) -> dict:
    """Turn one row into a chat example (system, user, assistant)."""
    return {
        "id": row.get("id", ""),
        "group": group_name(row),
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": row["noisy"]},
            {"role": "assistant", "content": row["normalized"]},
        ],
    }


def summarize(rows: list[dict]) -> dict:
    """Return counts, identity rate, token-count mismatches and length stats."""
    if not rows:
        return {"rows": 0}
    lengths = [len(row["noisy"]) for row in rows]
    identity = sum(row["noisy"] == row["normalized"] for row in rows)
    mismatch = sum(len(row["noisy"].split()) != len(row["normalized"].split()) for row in rows)
    return {
        "rows": len(rows),
        "groups": dict(Counter(group_name(row) for row in rows)),
        "identity_rate": round(identity / len(rows), 4),
        "token_count_mismatch_rate": round(mismatch / len(rows), 4),
        "noisy_chars_mean": round(sum(lengths) / len(lengths), 1),
        "noisy_chars_max": max(lengths),
    }
