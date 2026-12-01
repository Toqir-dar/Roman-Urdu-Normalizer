"""Read dataset files under dataset/data/v4/."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterator


def project_root() -> Path:
    """Repo root (parent of src/)."""
    return Path(__file__).resolve().parents[2]


def v4_dir() -> Path:
    return project_root() / "dataset" / "data" / "v4"


def read_jsonl(path: Path) -> Iterator[dict[str, Any]]:
    """Yield one JSON object per non-empty line."""
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                yield json.loads(line)


def load_split(split_name: str, base_dir: Path | None = None) -> list[dict[str, Any]]:
    """Load a named split, e.g. train, dev, test_social."""
    directory = base_dir or v4_dir()
    path = directory / f"{split_name}.jsonl"
    if not path.exists():
        raise FileNotFoundError(f"Split not found: {path}")
    return list(read_jsonl(path))


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    """Write rows as UTF-8 JSON Lines."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
