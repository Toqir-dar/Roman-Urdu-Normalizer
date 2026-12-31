# Connected pipeline (Modules 1–6)

One entry point runs everything built so far.

```text
noisy Roman Urdu
        │
        ▼
┌───────────────────────┐
│  Normalize (M1 / M3)  │  rules | llm | guarded | hybrid (default)
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│  Word LID (M4)        │  tag UR / EN / NE / OTH on noisy tokens
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│  Protect EN/NE (M4)   │  restore English + names if rewrite happened
└───────────┬───────────┘
            │
            ▼
┌───────────────────────┐
│  Confidence (M5)      │  keep original if unsure; optional sentence abstain
└───────────┬───────────┘
            │
            ▼
     normalized text
            │
            ▼
┌───────────────────────┐
│  Transliterate (M6)   │  dictionary + ke context + char model → Urdu script
└───────────┬───────────┘
            │
            ▼
     urdu_text
```

| Module | Role in pipeline |
|---|---|
| **1 Rules** | Lexicon/context baseline (`backend=rules` or inside hybrid/guarded) |
| **2 Human audit** | Offline gold quality (`docs/module2_agreement.md`) — not a runtime stage |
| **3 LoRA run2** | Frozen adapter for `llm` / `guarded` / `hybrid` |
| **4 LID** | Tag + protect EN/NE |
| **5 Confidence** | Token gate + sentence abstain (`docs/module5_confidence.md`) |
| **6 Transliterate** | Normalized Roman → Urdu script, `urdu_text` (`docs/module6_translit.md`) |

## Code

```python
from src.pipeline import NormalizerPipeline

pipe = NormalizerPipeline.from_config("configs/default.yaml")
out = pipe.normalize("mujhy kl ghr jana h please Nawaz")
print(out["normalized_text"])
print(out["stages"])   # e.g. normalize:hybrid → lid:tag → lid:protect_en_ne → confidence:gate
print(out["lid"])      # per-token tags
print(out["sentence_confidence"])
print(out["urdu_text"])  # مجھے کل گھر جانا ہے please Nawaz
```

## CLI

```bash
# Full connected path (falls back to rules+LID if adapter missing)
python scripts/run_pipeline.py
python scripts/infer_normalize.py "mujhy kl please Nawaz movie dekhni h"

# Force rules-only normalize + LID
python scripts/infer_normalize.py "..." --backend rules
```

Config knobs: `configs/default.yaml` → `normalize.backend`, `lid.enabled`, `lid.protect_en_ne`, `confidence.enabled`, `confidence.threshold`, `confidence.abstain_sentence`, `translit.enabled`, `translit.latin_policy`.

## Fine-tuned model on this PC

`normalize.backend: hybrid` (or `llm`) loads `adapters/normalize_qwen15_run2`.

- **GPU:** 4-bit QLoRA (fast)  
- **CPU:** fp32 LoRA if `allow_cpu_infer: true` (default) — slower, but same fine-tuned weights  
- Set `allow_cpu_infer: false` to force rules+LID when there is no CUDA  

```bash
python scripts/run_pipeline.py
python scripts/infer_normalize.py "mujhy kl ghr jana h" --backend hybrid
python scripts/infer_normalize.py "mujhy kl ghr jana h" --backend llm
```

## Not connected yet

- Module 7 downstream sentiment F1  
