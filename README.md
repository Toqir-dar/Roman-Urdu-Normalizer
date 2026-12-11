# Roman Urdu Normalizer

Normalize noisy Roman Urdu (`mujhy kl ghr jana h` → `mujhe kal ghar jana hai`),
keep English in code-mixed text, later transliterate to Urdu and measure sentiment gains.

**Group 3:** Abrar Ali · Sharjeel Anjum · Mian Ahmad Mehmood · Toqir Dar

**Canonical Module 3 model:** Qwen2.5-1.5B QLoRA **run2**
(`adapters/normalize_qwen15_run2`, eval in `results/eval/run2/`).
Earlier member3 lexicon/LLM stack is preserved on branch `archive/member3`.

## Layout

```text
dataset/                 # v4 gold data + build engine
src/                     # application code
  data/                  # load splits, export SFT
  rules/                 # rule baseline
  eval/                  # CER / WER
  model/                 # LoRA normalize, guard, hybrid
  lid/                   # Module 4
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

# Infer with run2 adapter (after unzipping into adapters/)
python scripts/infer_normalize.py "mujhy kl ghr jana h" --adapter adapters/normalize_qwen15_run2

# Full eval
python scripts/eval_normalize.py --backend all --adapter adapters/normalize_qwen15_run2 --run-name run2
```

Train / eval on GPU: `notebooks/07_colab_train_lora.ipynb`, `notebooks/08_kaggle_eval_lora.ipynb`.
Methodology notes: `docs/module3_lora.md`.
