# Roman Urdu Normalizer

Normalize noisy Roman Urdu (`mujhy kl ghr jana h` → `mujhe kal ghar jana hai`),
keep English in code-mixed text, later transliterate to Urdu and measure sentiment gains.

**Group 3:** Abrar Ali · Sharjeel Anjum · Mian Ahmad Mehmood · Toqir Dar

**Canonical Module 3 model (frozen):** Qwen2.5-1.5B QLoRA **run2**
(`adapters/normalize_qwen15_run2`, eval `results/eval/run2/`, default backend **hybrid**).
Results: [`docs/module3_results.md`](docs/module3_results.md).
Module 2 gold audit: [`docs/module2_agreement.md`](docs/module2_agreement.md).
Earlier member3 stack: branch `archive/member3`.

## Layout

```text
dataset/                 # v4 gold data + build engine
src/                     # application code
  data/                  # load splits, export SFT
  rules/                 # rule baseline
  eval/                  # CER / WER
  model/                 # LoRA normalize, guard, hybrid
  lid/                   # Module 4 word LID (UR/EN/NE)
  confidence/            # Module 5
  pipeline.py
scripts/                 # thin CLIs (train / eval / infer / export)
configs/                 # yaml hyperparameters
data/sft/                # exported instruction pairs
notebooks/               # explore + Kaggle/Colab train/eval (07, 08)
docs/                    # plan, Module 2/3 notes, results PDF
results/eval/run1|run2/  # eval summaries, preds, error reports
adapters/                # local LoRA weights (gitignored)
external_raw/            # original source CSVs
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements-ml.txt

# Rule baseline
python scripts/eval_rules.py

# Export SFT pairs
python scripts/export_sft.py

# Infer (default backend = hybrid from configs/default.yaml)
python scripts/infer_normalize.py "mujhy kl ghr jana h"
python scripts/infer_normalize.py "mujhy kl ghr jana h" --backend llm

# Full eval (frozen run already under results/eval/run2)
python scripts/eval_normalize.py --backend all --adapter adapters/normalize_qwen15_run2 --run-name run2

# Module 2 agreement
python scripts/score_human_review.py

# Module 4 word LID
python scripts/lid_example.py "please Nawaz movie dekhni hai"
python scripts/eval_lid.py
```

Train / eval on GPU: `notebooks/07_colab_train_lora.ipynb`, `notebooks/08_kaggle_eval_lora.ipynb`.  
Methodology: `docs/module3_lora.md` · Results: `docs/module3_results.md` · LID: `docs/module4_lid.md`.
