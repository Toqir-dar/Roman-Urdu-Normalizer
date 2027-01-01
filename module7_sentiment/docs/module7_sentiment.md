# Module 7 | Downstream Roman Urdu sentiment

The primary question is whether preprocessing changes macro-F1 for the same classifier on the same test IDs. See [the report](Module7_Sentiment.pdf), the [notebook](../notebooks/10_downstream_sentiment.ipynb) or [the aggregate JSON](../results/sentiment/module7/summary.json). Run commands from the project root. All outputs are under `results/sentiment/module7/`.  This is an offline benchmark.

## Quick start

This standalone package omits model weights. The export command below reconstructs the three verified NB-SVM models locally. Use Python 3.12. The sparse classifiers and statistical analysis need only the scientific Python packages below. Create a virtual environment before installing. The original run used Python 3.12.16.

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0 pandas==2.2.3 scikit-learn==1.8.0 joblib==1.5.3 threadpoolctl==3.6.0
python sentiment/verify.py
python sentiment/classifier.py --export --check
python sentiment/classifier.py --input raw "ye film bohat achi hai"
python sentiment/classifier.py --input rules "ye film bht achi h"
python sentiment/classifier.py --input llm "ye film bohat achi hai"
```

Raw accepts the original comment. Rules applies the project's RuleNormalizer to the original comment. The LLM option expects an already normalized run2 sentence. Use the original sentence for a truncated output. The provided project contains the saved run2 export. There is no need to load the LoRA adapter to reproduce the sentiment study. Classification returns pos, neu or neg.

## Rebuild the experiment
 
To rerun the entire sparse search, analysis and verification in one command, use `python sentiment/run.py --refit`. To verify saved results without retraining, run `python sentiment/run.py`.

Use a separate working copy to preserve the delivered evidence. Each command replaces its own outputs. The scripts are CPU-compatible. Steps below use the fixed settings in the supplied study. Keep the included inputs.csv and exclusions.csv in place.

```bash
python sentiment/common.py
python sentiment/sparse_models.py raw
python sentiment/sparse_models.py rules
python sentiment/sparse_models.py llm
python sentiment/sparse_models.py
python sentiment/classifier.py --export --check
```

The first step validates the packaged three-way data and checks the rule output for all rows. The normalizer training overlap flags are retained from the original audit. Each run with an argument fits on train and saves development margins. Running without arguments chooses a common configuration and refits on train only for test prediction. The classifier exporter is specific to the reported NB-SVM recipe (configuration 48). It recreates the three primary models in compressed NPZ format with no executable pickle data.

## Neural comparisons

The nine supplementary neural prediction files are included. Skip this section to keep their saved results. To regenerate them, install the neural requirements in an isolated environment, using the PyTorch 2.6.0 CPU distribution on a BF16-capable CPU for the closest match. Download pinned public checkpoints (approximately 1.83 GB). In Bash run

```bash
python -m pip install -r sentiment/requirements.txt
(cd sentiment && python download.py)
for arm in raw rules llm; do
    python sentiment/lstm.py "$arm"
    python sentiment/encoder.py "$arm" mbert sentiment/mbert
    python sentiment/encoder.py "$arm" xlmr sentiment/xlmr
done
```

The raw and LLM neural predictions came from the prior paired benchmark with an identical run2 file (SHA-256 d0c96b46186b46caa46acbfc7abb0b891166121f144738f327db76225bd755ac). Predictions are aligned by test ID and label. We trained the missing rule models with the prior settings. Those settings originated in the earlier raw/LLM development search, so neural rows are supplementary. The included scripts regenerate each arm at the fixed settings. Numeric replication can vary by hardware. The BiLSTM uses learned 96-dimensional embeddings, 64 hidden units per direction, a 64-token limit, mean and max pooling, balanced cross-entropy, dropout 0.3 and six epochs. Frozen multilingual BERT and XLM-RoBERTa base representations average the final four layers and non-padding tokens up to 128 tokens. Standardization is learned on train. After L2 normalization, a multinomial logistic classifier is trained (mBERT C=3 uniform, XLM-R C=1 balanced). Neither transformer was end-to-end fine-tuned.

## Statistics and verification

```bash
python sentiment/analyze.py
python sentiment/sensitivity.py
python sentiment/verify.py
```

All tables use proportions. Multiply by 100 for percentages or changes in percentage points.

- inputs.csv contains three effective representations per comment. Raw and run2 fields come from the project export. Rules uses src.rules.RuleNormalizer directly. No hybrid or confidence-gated output is substituted.
- dev_search.csv includes 50 single configurations and three ensembles. Feature recipes are classic (word 1–2 and within-word character 3–5), word (1–2), char (2–5), binary (binary word 1–2 and character 2–5 without IDF), rich (word 1–3 including punctuation, character 2–6 and within-word character 3–5). Minimum document frequency is 2. The vocabulary and IDF are learned separately per training input. LR is one-vs-rest logistic regression, so this row differs from the previous multinomial LR benchmark. The strength column is C for SVM, LR and NB-SVM, alpha for Complement NB, and unused for votes. The three votes equally average centered margins scaled by development standard deviation. Vote2 uses SVM and LR. Vote3 adds NB-SVM. Vote4 adds Complement NB to Vote3.
- selected.json maps each model to zero-based development configurations. Primary selection maximizes the unweighted average of the three development macro-F1 scores. A tie takes the first configuration. No test score selects the recipe.
- scores.csv gives test performance and marginal 95% intervals. per_class.csv and confusion.csv contain class-specific results, with actual rows and predicted columns. predictions.csv has all 30 test predictions per ID. Individual CSVs support rerunning the analysis.
- paired.csv uses B minus A. Joint counts of (gold, prediction A, prediction B) define 27 cells. Sampling these counts with replacement is equivalent to drawing the same comment IDs for both arms. Each of 50,000 replicates recomputes macro-F1. Percentiles 2.5 and 97.5 give individual 95% confidence limits. bootstrap_B_higher is a resampling frequency, not a null-hypothesis p-value. The two-sided randomization test swaps A and B independently within each comment under exchangeability, using 100,000 draws and the plus-one correction. primary_holm3 adjusts the three primary contrasts. holm30 adjusts all 30 comparisons. Seed 42 is reset per contrast. Intervals assume independent comments and condition on the fitted models.
- overlap.csv counts exact string matches. clean_f1 in scores.csv excludes the union of downstream matches across all three arms. strict_sensitivity.csv additionally excludes raw strings in the supplied normalization fine-tuning inputs and all test fallbacks. exclusions.csv shows this union by ID. Sensitivity checks use fixed predictions without refitting.
- verify.py checks ID alignment, metrics, paired changes, corrected p-values and primary intervals, the last by direct resampling of 20,000 test ID sets with seed 117. A 0.002 absolute tolerance accounts for simulation differences.

## Data attribution

Sharf, Z. (2017). *Roman Urdu Data Set* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C58325. The original UCI data are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The project supplied its own deduplicated split, normalization engine and run2 outputs. This module adds three-way classification, predictions and inference. Review separate third-party terms before redistribution.
