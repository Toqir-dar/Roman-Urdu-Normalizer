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

Read the [benchmark report](../reports/Roman_Urdu_Benchmark.pdf), view [model scores](tables/model_scores.csv) or inspect [paired comparisons](tables/paired_tests.csv). The Python scripts below reproduce the analysis. Verification uses saved predictions and requires no dataset download.

## Results format

Open tables/model_scores.csv for the ten test scores and tables/paired_tests.csv for inference. All scores and intervals are **proportions**. Multiply by 100 for percentages or percentage-point changes. Scores are based on the supplied labels. An ID joins each row of tables/paired_predictions.csv to the original test CSV. The comments are in the [dataset archive](../data/sentiment_data.zip). Pretrained weights are downloaded separately.

## Verify the saved results

Use Python 3.12 (original 3.12.16) from the replication directory. The original dataset and neural dependencies are unnecessary for the first check.

    python -m pip install numpy==2.3.5 pandas==2.2.3
    python verify_all.py

For full reanalysis from the existing predictions, install scikit-learn==1.8.0 and scipy==1.17.0, then run the following using your unchanged dataset ZIP. The file name may differ.

    python compare.py ../data/sentiment_data.zip

## Replicate training

Work in a separate copy of the project from its replication folder to preserve the supplied outputs. In a clean virtual environment on a Linux CPU supporting AVX-512 BF16, run the following in Bash. Model retrieval requires internet access. The dataset is processed locally. A compatible CPU build of torch may be installed first from the official PyTorch CPU wheel index.

    export DATA=../data/sentiment_data.zip
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 RAYON_NUM_THREADS=2
    python -m pip install -r requirements.txt
    python download.py
    python svm/run.py "$DATA" svm/results
    python logistic.py "$DATA" lr
    python lstm.py "$DATA"
    python encoder.py "$DATA" mbert mbert
    python encoder.py "$DATA" xlmr xlmr
    python compare.py "$DATA"
    python verify_all.py

The original SVM predictions and tuning trace are retained in svm/results. The SVM implementation uses LinearSVC. The other four pairs were newly trained. The flags and source rows are checked in the two sparse pipelines. The original run used 4 CPU threads for each frozen encoder and 2 for the BiLSTM. Hardware, libraries and BF16 kernels can affect replicated scores. The model weights are retrieved at pinned revisions, checked against checksums.txt. Unused language modeling and pooler parameters are expected to be discarded. There is no gradient update to either pretrained encoder. The classifiers are trained independently for each input.

## File guide

- tables/dev_selection.csv gives the shared choice for each model. Blank epoch or C fields are inapplicable. Each model directory contains a full dev_grid.csv. Ties use the first maximum.
- tables/per_class.csv includes support, precision, recall and F1. tables/confusion.csv uses actual labels in rows and predictions in columns. Labels pos, neu and neg mean positive, neutral and negative.
- tables/model_scores.csv includes test accuracy, unweighted macro metrics and sensitivity_f1. The latter excludes 13 test comments matching training or development after the fallback and normalization, in both arms, without refitting. The primary analysis retains all 2,112.
- tables/paired_tests.csv uses B minus A. A_only_correct counts A correct and B wrong. B_only_correct is the reverse. Both_wrong includes any pair of incorrect predictions. The 95% intervals are marginal. The significance flag uses the Holm-adjusted p across all 25 tests at 0.05.
- For each pair, compare.py aggregates (label, A, B) into 27 cells and samples multinomial counts for 50,000 bootstrap replicates. This exactly implements paired row resampling for these scores. Under exchangeability, independent binomial draws swap predictions within each cell for 100,000 paired randomizations. The p-value is (extreme + 1) / 100001, two-sided. Seed 42 is reset per comparison to reproduce the earlier SVM analysis. The randomization tests assume within-comment exchangeability, stronger than equal population macro-F1 alone.
- verify_all.py independently recomputes scores, differences, Holm adjustments and percentile intervals (20,000 additional draws, seed 117, 0.002 absolute interval tolerance). No model selection occurs here.

## Provenance

Dataset SHA-256 dc538b3c0cac72506316cd245111d09d98715dcf3ee8de387f5ce49d1014244d

Sharf, Z. (2017). Roman Urdu Data Set [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C58325 • CC BY 4.0 for the original dataset https://creativecommons.org/licenses/by/4.0/
The Roman Urdu Normalizer project supplied deduplicated splits and machine-generated run2 normalizations. We applied the specified truncation fallback and generated sentiment predictions. No assessment of the project's separate licensing terms is made.

- https://huggingface.co/google-bert/bert-base-multilingual-cased
- https://huggingface.co/FacebookAI/xlm-roberta-base

## Training diagnostics

Some development candidates on the two multilingual representations hit the 500-iteration L-BFGS limit (four warnings per encoder across 24 candidate fits). The selected heads refitted without convergence warnings. Model selection was based on the scores within this fixed training budget. The logs record the warnings before the selected configuration and the test runs. The BiLSTM keeps at most 64 tokens per comment and maps tokens seen fewer than twice in training to unknown. The frozen models keep at most 128 subword tokens including special tokens.
