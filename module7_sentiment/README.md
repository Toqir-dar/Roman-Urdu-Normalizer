# Module 7 | Roman Urdu sentiment

This standalone folder contains the downstream comparison of raw, rule-normalized and LLM-normalized comments. No project merge or web app is needed.

Open **docs/Module7_Sentiment.pdf** for the report. The primary results are in **results/sentiment/module7/summary.json**. The CSV files in that directory include all predictions, scores, class-level metrics, statistical comparisons and sensitivity checks. **notebooks/10_downstream_sentiment.ipynb** is the notebook.

## Quick start

From this extracted folder with Python 3.12, install the basic packages and verify the results.

    python -m pip install -r requirements.txt
    python sentiment/verify.py

To reconstruct the three NB-SVM models locally and check their predictions, run

    python sentiment/run.py

To refit all sparse models, regenerate statistics and verify the results, use a working copy and run

    python sentiment/run.py --refit

To rerun just the paired bootstrap and overlap analysis from the saved predictions, run

    python sentiment/analyze.py
    python sentiment/sensitivity.py

The prepared inputs cover all 19,417 comments and include the original run2 LLM output with the 25 specified fallbacks. The included rule functions support new raw comments. The LLM classifier expects previously normalized text. The original LLM, pretrained neural weights and unrelated training corpora are excluded. Normalizer training overlap flags come from the original audit. For optional neural retraining, see **docs/module7_sentiment.md**.

The primary test macro-F1 scores were 65.80% raw, 66.48% rules and 65.42% LLM. None of the three paired differences reached statistical significance.
