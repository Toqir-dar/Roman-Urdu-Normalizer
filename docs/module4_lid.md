# Module 4 — Word-level LID

## Why

Roman Urdu social text is **code-mixed**: Urdu spellings sit next to English and names.

| Tag | Meaning | Should the normalizer change it? |
|---|---|---|
| **UR** | Roman Urdu | Yes — project spelling (`ghr` → `ghar`) |
| **EN** | English | No — keep (`movie`, `please`) |
| **NE** | Name / entity | No — keep (`Nawaz`, `@user`) |
| **OTH** | punct / digits | Leave alone |

Without LID, the LoRA model (and sometimes rules) can over-correct EN/NE. Module 4 tags words so the pipeline can **protect** them.

## What we built

- `src/lid/classifier.py` — lexicon + heuristics (v4 English/name lists, TitleCase, EN context)
- `src/lid/protect.py` — after normalize, restore EN/NE noisy surface forms
- Pipeline flag `protect_en_ne` (on by default via `configs/default.yaml` → `lid.protect_en_ne`)
- CLIs: `scripts/lid_example.py`, `scripts/eval_lid.py`

No GPU model: same philosophy as the rest of the stack (small, inspectable).

## Try it

```bash
python scripts/lid_example.py "please Nawaz movie dekhni hai"
python scripts/eval_lid.py
python scripts/infer_normalize.py "please Nawaz movie dekhni hai" --backend rules
```

## Config

```yaml
lid:
  enabled: true
  protect_en_ne: true   # restore EN/NE after rules/llm/hybrid
```
