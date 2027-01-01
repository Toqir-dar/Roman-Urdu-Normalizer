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
  confidence/            # Module 5 token gate + sentence abstain
  translit/              # Module 6 Roman → Urdu script
  pipeline.py
backend/                 # FastAPI app for the web UI
frontend/                # static workbench (progress, normalize, eval, sentiment)
scripts/                 # thin CLIs (train / eval / infer / export)
configs/                 # yaml hyperparameters
data/sft/                # exported instruction pairs
data/translit/           # Module 6 dictionary (built by scripts/train_translit.py)
notebooks/               # explore + Kaggle/Colab train/eval (07, 08)
docs/                    # plan, Module 2/3 notes, results PDF
results/eval/run1|run2/  # eval summaries, preds, error reports
results/sentiment/       # run2 LLM export of 19,417 sentiment rows
results/translit/        # Module 6 eval (dev, test_real)
sentiment/               # sentiment benchmark (Ahmad): 5 classifiers, raw vs normalized
module7_sentiment/       # Module 7 (Ahmad): raw vs rule vs LLM-normalized sentiment
adapters/                # local LoRA weights (gitignored)
external_raw/            # original source CSVs
```

## Sentiment benchmark

Module 7 (sentiment analysis, by Ahmad) compares raw and normalized text on 2,112
test comments with Linear SVM, Logistic Regression, BiLSTM, frozen mBERT and frozen
XLM-RoBERTa. See [`sentiment/README.md`](sentiment/README.md) for scores and setup.

```bash
cd sentiment
python -m pip install numpy==2.3.5 pandas==2.2.3 jupyterlab
python run.py data
python run.py verify
```

## Sentiment on raw, rule-based and LLM-normalized text

A second Module 7 study, also by Ahmad, compares raw text, rule-normalized text and
LLM-normalized text on the same 2,112 test comments with 10 sparse classifiers and
three neural models. The primary NB-SVM macro-F1 is 65.80% raw, 66.48% rules and
65.42% LLM; no paired difference is significant. See
[`module7_sentiment/README.md`](module7_sentiment/README.md), the report at
`module7_sentiment/docs/Module7_Sentiment.pdf` and
`module7_sentiment/results/sentiment/module7/summary.json`.

```bash
cd module7_sentiment
python -m pip install -r requirements.txt
python sentiment/verify.py
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements-ml.txt
pip install -r requirements-web.txt

# Web app
cd frontend
npm install
npm run build
cd ..
python scripts/run_app.py
# open http://127.0.0.1:8000

# Connected pipeline Modules 1–6 (normalize → LID → protect → confidence → Urdu script)
python scripts/run_pipeline.py
python scripts/infer_normalize.py "mujhy kl ghr jana h please Nawaz"

# Rule baseline only / LID only
python scripts/eval_rules.py
python scripts/lid_example.py "please Nawaz movie dekhni hai"
python scripts/eval_lid.py

# Module 5 confidence
python scripts/eval_confidence.py --backend rules --split test_social --split test_real

# Module 6 transliteration (char model ≈ 50 min on CPU; --dict-only for seconds)
python scripts/train_translit.py
python scripts/eval_translit.py

# Module 2 agreement / Module 3 eval artifacts
python scripts/score_human_review.py
python scripts/eval_normalize.py --backend all --adapter adapters/normalize_qwen15_run2 --run-name run2
```

Pipeline diagram: [`docs/pipeline.md`](docs/pipeline.md).  
Full write-up through LID: [`docs/progress_through_lid.md`](docs/progress_through_lid.md) · [`docs/progress_through_lid.pdf`](docs/progress_through_lid.pdf).  
Train / eval on GPU: `notebooks/07_colab_train_lora.ipynb`, `notebooks/08_kaggle_eval_lora.ipynb`.  
Architecture: [`docs/architecture.md`](docs/architecture.md) · [`docs/architecture.pdf`](docs/architecture.pdf). Other notes: `module3_lora.md` · `module3_results.md` · `module4_lid.md` · `module5_confidence.md` · `module6_translit.md` · `module2_agreement.md`.
