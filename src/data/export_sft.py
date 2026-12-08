"""Export v4 pairs to instruction SFT jsonl for LoRA normalize training.

Run-2 mix (see docs/module3_lora.md, "Run 2"). Run 1 trained on 68% templated synthetic rows and
picked checkpoints on a dev set that was 71% templated; the real test sets are social + Dakshina.

train (normalize_train.jsonl):
  - templated   capped (round-robin over frames, so the cap keeps frame diversity)
  - social gold all
  - social silver capped, cleanest first (fewest unknown words); labels are rule output
  - dakshina    repeated N times (independent gold, closest to test_real)
  - augmented   noise injected into clean social-gold / Dakshina train sentences (src/data/augment.py)
dev (normalize_dev.jsonl): only the sources we test on (social gold + Dakshina) — used for
  checkpoint selection / early stopping.
dev_full (normalize_dev_full.jsonl): the whole v4 dev, for reference only.

Leakage guard: any train/augmented row whose noisy text matches a dev or test row is dropped.
"""

from __future__ import annotations

import random
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from src.data.augment import AugmentConfig, NoiseInjector, load_merges, load_variants
from src.data.io import load_split, project_root, v4_dir, write_jsonl
from src.model.normalize_llm import NORMALIZE_INSTRUCTION

EVAL_SPLITS = ("dev", "test_social", "test_real", "test_social_uci", "test_synth_iid", "test_synth_ood")

DEFAULT_MIX: dict[str, Any] = {
    "templated_cap": 6000,
    "include_social_gold": True,
    "silver_cap": 1500,
    "dakshina_repeat": 2,
    "augment_count": 5000,
    "dev_sources": ["social_new", "dakshina"],
    "dev_max_rows": None,
}


def _key(text: str) -> str:
    import re

    return " ".join(re.findall(r"[^\W_]+", text.lower()))


def _example(noisy: str, gold: str, row: dict[str, Any], source: str, tier: str) -> dict[str, str]:
    return {
        "instruction": NORMALIZE_INSTRUCTION,
        "input": noisy.strip(),
        "output": gold.strip(),
        "id": row.get("id", ""),
        "source": source,
        "tier": tier,
    }


def _round_robin_by_frame(rows: list[dict[str, Any]], cap: int, rng: random.Random) -> list[dict[str, Any]]:
    by_frame: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        by_frame[r.get("frame") or r.get("id", "")].append(r)
    buckets = list(by_frame.values())
    for b in buckets:
        rng.shuffle(b)
    rng.shuffle(buckets)
    out: list[dict[str, Any]] = []
    depth = 0
    while len(out) < cap and any(depth < len(b) for b in buckets):
        for b in buckets:
            if depth < len(b):
                out.append(b[depth])
                if len(out) >= cap:
                    break
        depth += 1
    return out


def export_normalize_sft(
    output_dir: Path | None = None,
    mix: dict[str, Any] | None = None,
    augment: dict[str, Any] | None = None,
    seed: int = 2026,
    lexicon_path: Path | None = None,
) -> dict[str, Any]:
    """Write normalize_train.jsonl, normalize_dev.jsonl, normalize_dev_full.jsonl; return stats."""
    out_dir = output_dir or (project_root() / "data" / "sft")
    m = {**DEFAULT_MIX, **(mix or {})}
    rng = random.Random(seed)

    train = load_split("train")
    dev = load_split("dev")

    eval_keys: set[str] = set()
    for split in EVAL_SPLITS:
        try:
            eval_keys.update(_key(r["noisy"]) for r in load_split(split))
        except FileNotFoundError:
            pass

    templated = [r for r in train if r.get("source") == "templated"]
    social_gold = [r for r in train if r.get("source") == "social_new" and r.get("tier") == "gold"]
    social_silver = [r for r in train if r.get("source") == "social_new" and r.get("tier") == "silver"]
    dakshina = [r for r in train if r.get("source") == "dakshina"]

    examples: list[dict[str, str]] = []
    stats: Counter = Counter()
    dropped_leak = 0

    def add(row: dict[str, Any], source: str, tier: str, noisy: str | None = None) -> None:
        nonlocal dropped_leak
        noisy_text = (noisy if noisy is not None else row.get("noisy") or "").strip()
        gold = (row.get("normalized") or "").strip()
        if not noisy_text or not gold:
            return
        if _key(noisy_text) in eval_keys:
            dropped_leak += 1
            return
        examples.append(_example(noisy_text, gold, row, source, tier))
        stats[source] += 1

    cap = m["templated_cap"]
    for r in _round_robin_by_frame(templated, len(templated) if cap is None else int(cap), rng):
        add(r, "templated", "gold")

    if m["include_social_gold"]:
        for r in social_gold:
            add(r, "social_gold", "gold")

    silver_cap = len(social_silver) if m["silver_cap"] is None else int(m["silver_cap"])
    if silver_cap > 0:
        ranked = sorted(social_silver, key=lambda r: (len(r.get("unknown_words") or []), rng.random()))
        for r in ranked[:silver_cap]:
            add(r, "social_silver", "silver")

    for _ in range(int(m["dakshina_repeat"])):
        for r in dakshina:
            add(r, "dakshina", "gold")

    n_aug = int(m["augment_count"])
    if n_aug > 0:
        lex = lexicon_path or (v4_dir() / "lexicon_trainsafe.tsv")
        injector = NoiseInjector(load_variants(lex), load_merges(), AugmentConfig.from_dict(augment))
        pool = social_gold + dakshina
        rng.shuffle(pool)
        made = 0
        for r in pool * 2:  # second pass only if the first could not corrupt enough rows
            if made >= n_aug:
                break
            noisy = injector.corrupt(r, rng)
            if noisy is None:
                continue
            before = len(examples)
            add(r, "augmented", "augmented", noisy=noisy)
            made += len(examples) - before

    rng.shuffle(examples)
    write_jsonl(out_dir / "normalize_train.jsonl", examples)

    dev_sources = set(m["dev_sources"] or [])
    dev_sel = [
        _example(r["noisy"], r["normalized"], r, r.get("source", ""), r.get("tier") or "gold")
        for r in dev
        if r.get("source") in dev_sources
        and (r.get("source") != "social_new" or r.get("tier", "gold") == "gold")
        and (r.get("noisy") or "").strip() and (r.get("normalized") or "").strip()
    ]
    if m.get("dev_max_rows"):
        rng.shuffle(dev_sel)
        dev_sel = dev_sel[: int(m["dev_max_rows"])]
    write_jsonl(out_dir / "normalize_dev.jsonl", dev_sel)

    dev_full = [
        _example(r["noisy"], r["normalized"], r, r.get("source", ""), r.get("tier") or "gold")
        for r in dev
        if (r.get("noisy") or "").strip() and (r.get("normalized") or "").strip()
    ]
    write_jsonl(out_dir / "normalize_dev_full.jsonl", dev_full)

    return {
        "normalize_train.jsonl": len(examples),
        "train_by_source": dict(stats),
        "dropped_eval_overlap": dropped_leak,
        "normalize_dev.jsonl": len(dev_sel),
        "dev_by_source": dict(Counter(e["source"] for e in dev_sel)),
        "normalize_dev_full.jsonl": len(dev_full),
    }
