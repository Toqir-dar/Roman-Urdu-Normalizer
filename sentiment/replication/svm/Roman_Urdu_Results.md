# Does run2 normalization improve Roman Urdu sentiment classification?

**No measurable improvement was detected with this classifier.** On 2,112 paired test comments, the raw model classified 1,384 correctly and the normalized model classified 1,374 correctly. The primary outcome was macro-F1, which gives each sentiment equal weight.

## Test results

Scores are percentages. Differences are normalized minus raw in percentage points, calculated before rounding.

| Metric | Raw | Normalized | Difference |
|---|---:|---:|---:|
| Macro-F1 | 64.78 | 64.51 | −0.28 |
| Accuracy | 65.53 | 65.06 | −0.47 |
| Macro precision | 65.18 | 64.70 | −0.48 |
| Macro recall | 64.50 | 64.35 | −0.15 |

| Sentiment | Count | Raw precision | Raw recall | Raw F1 | Normalized precision | Normalized recall | Normalized F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Positive | 633 | 66.56 | 65.40 | 65.98 | 65.98 | 65.56 | 65.77 |
| Neutral | 909 | 66.56 | 70.74 | 68.59 | 66.35 | 68.54 | 67.42 |
| Negative | 570 | 62.40 | 57.37 | 59.78 | 61.76 | 58.95 | 60.32 |

The normalized model corrected 125 raw-model errors but missed 135 previously correct predictions. Both were correct on 1,249 and both were wrong on 603. The main trade-off was 20 fewer correctly identified neutral comments, offset by 9 more correct negative and 1 more correct positive. Class-level changes are descriptive.

### Confusion matrices

Each row is the supplied sentiment. Columns show the predicted sentiment.

| Actual | Raw positive | Raw neutral | Raw negative | Normalized positive | Normalized neutral | Normalized negative |
|---|---:|---:|---:|---:|---:|---:|
| Positive | 414 | 153 | 66 | 415 | 147 | 71 |
| Neutral | 135 | 643 | 131 | 149 | 623 | 137 |
| Negative | 73 | 170 | 327 | 65 | 169 | 336 |

## Statistical interpretation

Macro-F1 changed by 0.645053 − 0.647811 = −0.002758. The paired 95% percentile bootstrap interval was [−0.01843, +0.01295] across 50,000 resamples. A two-sided paired randomization test with 100,000 swaps of prediction vectors gave p = 0.7276. In each replicate the two predictions could be exchanged independently for each comment. A separate 20,000-draw row bootstrap produced [−0.01858, +0.01291].

The interval includes zero and allows for both modest harm and modest benefit. These results do not establish equivalence. They quantify test-sampling uncertainty with the models held fixed and assume independent comments. Dependence among comments from the same author or discussion could affect uncertainty.

## Experimental design and quality checks

| Split | Positive | Neutral | Negative | Total | Raw fallbacks |
|---|---:|---:|---:|---:|---:|
| Training | 4,609 | 6,617 | 4,162 | 15,388 | 20 |
| Development | 578 | 839 | 500 | 1,917 | 2 |
| Test | 633 | 909 | 570 | 2,112 | 3 |

All 19,417 IDs and raw strings were unique. Text, normalized text, labels, split assignments and truncation flags matched the run2 JSONL by ID. No effective input was blank. All 25 truncated outputs used the raw comment. The 186 draft reference examples were never used for selection or training. They remained in the fixed sentiment test set.

Both pipelines used lowercase TF-IDF word unigrams and bigrams plus character sequences of 3–5 characters within word boundaries. Each feature block used sublinear term frequency, minimum document frequency 2 and L2 normalization. Vocabulary and IDF were learned separately on training data only. This produced 96,332 raw and 85,942 normalized features. Identical linear support vector classifiers used seed 42.

We compared C values 0.01, 0.1, 0.3, 1, 3 and 10 with uniform and balanced class weights. The highest mean development macro-F1 across the two pipelines selected C = 0.1 with balanced weights. Both pipelines individually preferred this setting (67.36% raw and 66.18% normalized). Final models were refitted on training only before reading the test CSV.

No raw test string matched training or development. After normalization, 12 test strings matched training and 4 matched development, covering 13 distinct test rows. In a post hoc sensitivity check excluding those 13 rows from both arms, macro-F1 was 64.68% raw and 64.35% normalized (n = 2,099). The primary analysis retained every test row.

## Conclusion and scope

For this TF-IDF and linear SVM pipeline, raw Roman Urdu is the simpler default for sentiment classification. The experiment found no statistically significant improvement from run2 normalization. The small negative-class gain warrants further study if negative sentiment is the priority. The comparison cannot determine whether normalization preserves meaning, whether the normalizer previously saw test data, or how other classifiers would respond. The supplied sentiment labels may contain errors and the normalized text lacks human verification.

## Source and attribution

Sharf, Z. (2017). *Roman Urdu Data Set* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C58325

[UCI record](https://archive.ics.uci.edu/dataset/458/roman+urdu+data+set) · [CC BY 4.0 for the original dataset](https://creativecommons.org/licenses/by/4.0/). The Roman Urdu Normalizer project supplied deduplicated splits and run2 normalizations. This analysis applied the fallback rule and generated paired predictions. The UCI licence alone does not verify separate terms for project additions.
