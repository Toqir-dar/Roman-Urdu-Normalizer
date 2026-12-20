# Notebooks

Guided, readable views of the dataset pipeline.  
The `.py` files under `dataset/` remain the **engine** (imports + CLI); notebooks are how you **read and run** them step by step.

| Notebook | Replaces viewing of | Purpose |
|---|---|---|
| [`01_explore_dataset.ipynb`](01_explore_dataset.ipynb) | v4 jsonl / csv | Split sizes, sample pairs |
| [`02_normalize_examples.ipynb`](02_normalize_examples.ipynb) | `Normalizer` in build_v4 | Try rule normalization |
| [`03_audit_splits.ipynb`](03_audit_splits.ipynb) | quick metrics | Change-rate snapshot |
| [`04_build_dataset.ipynb`](04_build_dataset.ipynb) | **`build_v4.py`** | Explain + optionally rebuild v4 |
| [`05_resources_and_maps.ipynb`](05_resources_and_maps.ipynb) | **`v4_resources.py`**, **`v4_review.py`** | Browse maps / unclear / entities |
| [`06_audit_full.ipynb`](06_audit_full.ipynb) | **`audit_v4.py`** | Full generalization audit |
| [`07_colab_train_lora.ipynb`](07_colab_train_lora.ipynb) | Module 3 train/infer/eval | **Colab/Kaggle** QLoRA train (GPU) |
| [`08_kaggle_eval_lora.ipynb`](08_kaggle_eval_lora.ipynb) | Module 3 eval | Upload adapter + eval CER/WER |
| [`09_kaggle_sentiment_run2.ipynb`](09_kaggle_sentiment_run2.ipynb) | Sentiment export | Run2 LLM on all 19,417 `social_sentiment` rows |

Shared helpers: [`dataset/notebook_utils.py`](../dataset/notebook_utils.py)

## Open & run

1. Open a notebook in Cursor / VS Code  
2. Run cells top to bottom  
3. For rebuild / full audit, set `RUN_BUILD = True` or `RUN_AUDIT = True` in that notebook  

## CLI (same engine)

```bash
cd dataset
python build_v4.py build
python audit_v4.py
```
