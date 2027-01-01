# Roman Urdu sentiment data

The included `sentiment_data.zip` is the unchanged archive supplied for this benchmark. Leave it compressed. The scripts read the CSV and JSONL files directly from the archive. From the project root, run `python run.py data` to validate it.

| Split | Positive | Neutral | Negative | Total | Truncated normalizations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Train | 4,609 | 6,617 | 4,162 | 15,388 | 20 |
| Development | 578 | 839 | 500 | 1,917 | 2 |
| Test | 633 | 909 | 570 | 2,112 | 3 |
| Total | 5,820 | 8,365 | 5,232 | 19,417 | 25 |

## Inside the archive

All paths below are relative to the inner `sentiment_data/` folder.

- `csv/train.csv`, `csv/dev.csv` and `csv/test.csv` contain the fixed splits. The raw condition uses `text`. The normalized condition uses `llm_normalized` except when `hit_token_limit` is true, in which case it uses `text`.
- `jsonl/social_sentiment.jsonl` links source rows, labels and splits. The file `jsonl/social_sentiment_run2_llm.jsonl` adds machine normalizations and diagnostics.
- `jsonl/test_social_uci.jsonl` contains draft AI normalizations for 186 test comments. These are part of the existing test set and have no human verification.
- `raw/Roman Urdu DataSet.csv` contains source data. Use the prepared splits for replication.
- `README.md` contains the original provider's notes.

## Attribution and sharing

The [UCI Roman Urdu Data Set](https://doi.org/10.24432/C58325) is the source of the comments. The Roman Urdu Normalizer project provided deduplicated splits and run2 normalizations. See the [benchmark provenance](../replication/README.md#provenance) and the README inside the archive. Before public release, check redistribution rights for the processed data and review the social media text for personal information.

SHA-256 of the unchanged ZIP is `dc538b3c0cac72506316cd245111d09d98715dcf3ee8de387f5ce49d1014244d`.
