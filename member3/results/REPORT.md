# Rule-Based Normalization Evaluation

## Methodology

Predictions use `RuleBasedNormalizer` with `lexicon_trainsafe.tsv`. No test data is used for fitting or tuning. CER uses Unicode NFC, lowercase, collapsed whitespace, and character-level Levenshtein edits; spaces count as characters after whitespace collapse. WER uses the same normalized text and whitespace-delimited words. Scores are corpus micro averages: total edits divided by total reference units. An empty reference yields 0 when there are no edits, otherwise the edit count as the rate.

## Datasets and results

| Dataset | Rows | CER | WER | Character edits | Word edits |
|---|---:|---:|---:|---:|---:|
| test_social | 297 | 0.0649 | 0.2160 | 1200 | 786 |
| test_social_uci | 186 | 0.0739 | 0.2753 | 721 | 530 |
| test_real | 394 | 0.0463 | 0.1613 | 1556 | 998 |
| test_synth_iid | 2000 | 0.0350 | 0.1509 | 3145 | 2602 |
| test_synth_ood | 11755 | 0.0471 | 0.1870 | 27653 | 21012 |

Datasets remain separate. Synthetic IID and OOD results indicate performance on generated examples; social and real datasets represent user/social or Dakshina text and are not pooled with synthetic scores.

## Error analysis

Error examples are in `error_analysis.csv`, with substitutions, deletions, insertions, and EN/NE changes tagged when labels align. Token category counts below reflect available input annotations; unannotated records/tokens are not assigned guessed labels.


### Errors by token category

Counts below are error examples grouped by aligned input label; EN/NE changed counts identify erroneous output tokens that differ from the input spelling. Categories may overlap in interpretation but each example has one primary category.

| Dataset | UR | EN | NE | Ambiguous | Unknown | Unannotated/other | EN/NE changed |
|---|---:|---:|---:|---:|---:|---:|---:|
| test_social | 433 | 33 | 5 | 0 | 207 | 108 | 4 |
| test_social_uci | 308 | 16 | 3 | 0 | 0 | 203 | 4 |
| test_real | 893 | 0 | 0 | 10 | 0 | 95 | 0 |
| test_synth_iid | 2053 | 155 | 9 | 0 | 0 | 387 | 0 |
| test_synth_ood | 17349 | 1567 | 46 | 0 | 0 | 2063 | 0 |

Across these aligned error examples, the evaluator flagged EN/NE output changes in test_social: 4, test_social_uci: 4, test_real: 0, test_synth_iid: 0, test_synth_ood: 0. Token annotations are approximate v4 labels; zero flagged changes means no such mismatch was identified by this alignment, not a guarantee of perfect language/entity detection.

- **test_social:** EN=285, NE=34, UNANNOTATED=81, UR=3152
- **test_social_uci:** EN=295, NE=89, OTH=1, UNANNOTATED=441, UR=1026
- **test_real:** EN=18, NE=30, UNANNOTATED=1, UR=5776, ambiguous=231
- **test_synth_iid:** EN=2116, NE=596, UNANNOTATED=274, UR=14233
- **test_synth_ood:** EN=13974, NE=5219, UNANNOTATED=1321, UR=91772

## Gold and interpretation limitations

The v4 README describes `test_social` as Claude rule-assisted and sentence-reviewed, but not yet human-checked; `test_social_uci` is an earlier Claude draft. Their scores therefore measure agreement with those gold labels, which may contain errors. Dakshina `test_real` is cleaned formal text, while synthetic sets are generated and have different distributions. The lexicon baseline does exact known-variant lookup and cannot resolve every contextual ambiguity or unseen spelling.
