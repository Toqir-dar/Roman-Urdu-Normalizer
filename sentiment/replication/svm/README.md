# Roman Urdu sentiment • paired experiment

Use the original uploaded sentiment_data.zip, unchanged. From this folder under Python 3.12.16 run

    python -m pip install -r requirements.txt
    python run.py ../../data/sentiment_data.zip replication

The saved run is in results/. Compare replication/ with results/. The input archive SHA-256 and split checks are in log.txt. Minor floating point differences across machines are possible. The source archive is in the project data folder.

- dev_grid.csv lists development macro-F1 for each candidate and the equal-weight average used for selection. The first maximum wins.
- metrics.csv uses proportions. Accuracy applies to the whole test set. Support is the number of true examples. Each confusion matrix uses actual rows and predicted columns.
- predictions.csv pairs both predictions with the supplied sentiment and fallback indicator. Join by id to the original test CSV for qualitative review.
- inference.json uses proportions. The paired percentile interval uses 50,000 draws of 2,112 rows with replacement. The two-sided randomization test exchanges predictions within each row independently with probability 0.5 under the exchangeability null. It counts absolute differences at least as large as observed with a plus-one correction. Both procedures operate on grouped triples for speed and condition on the fitted models.
- No model-generated confidence scores, draft reference normalizations, metadata or IDs enter the features. The run uses the supplied run2 outputs. It does not retrain the normalizer.

Original data: Sharf, Z. (2017). Roman Urdu Data Set [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C58325 • CC BY 4.0 https://creativecommons.org/licenses/by/4.0/
The Roman Urdu Normalizer project supplied the processed splits and machine normalizations. This analysis applies the truncation fallback and adds paired classifier predictions.
Run python verify.py to check the supplied results and python overlap.py ../../data/sentiment_data.zip for the post hoc overlap analysis.
