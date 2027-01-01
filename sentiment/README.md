# Roman Urdu sentiment benchmark

Does spelling normalization improve sentiment classification? This study compares raw and normalized versions of 2,112 test comments across five classifiers. Each prediction is positive, neutral or negative.

| Model | Raw accuracy | Normalized accuracy | Raw macro F1 | Normalized macro F1 |
| --- | ---: | ---: | ---: | ---: |
| Linear SVM | 65.53% | 65.06% | 64.78% | 64.51% |
| Logistic regression | 65.29% | 64.77% | 64.86% | 64.45% |
| BiLSTM | 62.59% | 61.41% | 61.47% | 61.15% |
| Frozen mBERT with classifier | 55.45% | 55.73% | 53.24% | 53.62% |
| Frozen XLM-RoBERTa with classifier | 59.47% | 58.76% | 59.00% | 58.40% |

None of the five within-model changes in macro F1 reached statistical significance after Holm correction across 25 comparisons.

Read the [benchmark report](reports/Roman_Urdu_Benchmark.pdf), view [model scores](replication/tables/model_scores.csv) or inspect [paired comparisons](replication/tables/paired_tests.csv). The Python scripts below reproduce the analysis. Verification uses saved predictions and requires no dataset download.

## Start here

Extract the project ZIP once. Leave `data/sentiment_data.zip` compressed. It contains 19,417 comments across 15,388 training, 1,917 development and 2,112 test rows.

Open these notebooks in order or choose one model. Saved outputs are visible without training.

- [Benchmark overview](notebooks/00_overview.ipynb)
- [Linear SVM](notebooks/01_svm.ipynb)
- [Logistic Regression](notebooks/02_lr.ipynb)
- [BiLSTM](notebooks/03_bilstm.ipynb)
- [mBERT](notebooks/04_mbert.ipynb)
- [XLM-RoBERTa](notebooks/05_xlmr.ipynb)

## Project layout

| Location | Contents |
| --- | --- |
| notebooks/ | Six Jupyter notebooks for analysis and optional training |
| reports/ | Original benchmark PDF |
| replication/tables/ | Combined scores, class metrics, predictions and statistical tests |
| replication/ | Original scripts, model folders, training logs and [method details](replication/README.md) |
| data/ | Original dataset ZIP and [split counts and source notes](data/README.md) |
| runs/ | Created during retraining and excluded from Git |

## Run locally

Use Python 3.12 in a fresh virtual environment. From the extracted project root run the following commands to verify the saved results and open JupyterLab.

```bash
python -m pip install numpy==2.3.5 pandas==2.2.3 jupyterlab
python run.py data
python run.py verify
python -m jupyterlab
```

## Optional retraining

Use the Linux CPU environment described in the method details. The two transformer tasks download pinned weights from Hugging Face and verify checksums. The original scripts save predictions and metrics. They do not export fitted classifiers for deployment.

```bash
python -m pip install -r requirements.txt
python run.py all
```

Replace all with svm, lr, bilstm, mbert or xlmr for one model. Only the full run builds combined tables under runs/tables/. Repeated training replaces previous run outputs. Reference checks assume the published dataset and some specific outcomes, so differences across hardware or software may trigger assertions.

This version tracks the supplied dataset in Git. Before publishing it, review the comments for personal information and confirm permission to redistribute processed data and results. No license is assigned here.
