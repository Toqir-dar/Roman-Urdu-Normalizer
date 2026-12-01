# Roman Urdu Normalizer

Normalize noisy Roman Urdu (`mujhy kl ghr jana h` → `mujhe kal ghar jana hai`),
keep English in code-mixed text, later transliterate to Urdu and measure sentiment gains.

**Group 3:** Abrar Ali · Sharjeel Anjum · Mian Ahmad Mehmood · Toqir Dar

## Layout

```text
dataset/          # v4 gold data + build engine (do not rewrite for model work)
src/              # application code (Module 1+ foundation)
  data/           # load splits, export SFT
  rules/          # rule baseline
  eval/           # CER / WER
  lid/            # Module 4
  model/          # Module 3+
  confidence/     # Module 5
  pipeline.py
scripts/          # thin CLIs
configs/          # yaml hyperparameters
data/sft/         # exported instruction pairs (after export_sft)
notebooks/        # explore data (not source of truth)
docs/             # plan PDF, methodology figure, Module 2 notes
```

## Quick start (Module 1 — Person 1)

From repo root:

```bash
# Example normalize
python scripts/normalize_example.py "mujhy kl ghr jana h"

# Rule baseline CER/WER
python scripts/eval_rules.py --split test_social
python scripts/eval_rules.py --split test_social --split test_real

# Export SFT jsonl for Person 3 (LoRA)
python scripts/export_sft.py
```

## Module 2 — Person 2 (human gold review) — done

```bash
python scripts/prepare_human_review.py
python scripts/score_human_review.py
```

Guide: [`docs/module2_human_review.md`](docs/module2_human_review.md) · Related work: [`docs/related_work.md`](docs/related_work.md)

## Module 3 — Person 3 (LoRA normalize) ← current

Needs a **CUDA GPU** (Colab T4 is fine). This PC has no GPU, so train elsewhere.

```bash
pip install -r requirements-ml.txt
python scripts/train_normalize.py
python scripts/infer_normalize.py "mujhy kl ghr jana h"
python scripts/eval_normalize.py --backend both --split test_social --split test_real
```

Guide: [`docs/module3_lora.md`](docs/module3_lora.md)

## Dataset

- Pairs: [`dataset/data/v4/golden_pairs.csv`](dataset/data/v4/golden_pairs.csv)
- Details: [`dataset/data/v4/README.md`](dataset/data/v4/README.md)
- Rebuild: `cd dataset && python build_v4.py build && python audit_v4.py`

## Ordered modules (4 people)

1. **Person 1** — foundation — done  
2. **Person 2** — human gold review — done  
3. **Person 3** — LoRA normalize ← current (train on GPU/Colab)  
4. **Person 4** — LID → then transliteration  
5. Confidence → downstream report  

See [`.cursor/plans/roman_urdu_normalizer_9b02c450.plan.md`](.cursor/plans/roman_urdu_normalizer_9b02c450.plan.md).
