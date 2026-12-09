# LoRA-Finetuned Normalization Evaluation

## Methodology

Model: Qwen2.5-1.5B-Instruct with a QLoRA adapter. Decoding is greedy. Output is cleaned to the first non-empty line; if it is empty or much longer than the input, the input text is used instead (counted as a fallback). Scoring uses the same `member3/eval_normalize.py` code and policy as the rule baseline, so the numbers are directly comparable. Scores are micro averages per dataset and datasets are never pooled.

## Results vs rule baseline

Delta = fine-tuned minus rules. A negative delta means the fine-tuned model is better.

| Dataset | Rows | LLM CER | Rules CER | Delta CER | LLM WER | Rules WER | Delta WER | Fallbacks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| test_social | 297 | 0.0348 | 0.0649 | -0.0301 | 0.1184 | 0.2160 | -0.0976 | 0 |
| test_social_uci | 186 | 0.0687 | 0.0739 | -0.0052 | 0.2317 | 0.2753 | -0.0436 | 2 |
| test_real | 394 | 0.0574 | 0.0463 | +0.0111 | 0.1571 | 0.1613 | -0.0042 | 0 |
| test_synth_iid | 2000 | 0.0020 | 0.0350 | -0.0330 | 0.0046 | 0.1509 | -0.1462 | 0 |
| test_synth_ood | 11755 | 0.0161 | 0.0471 | -0.0310 | 0.0354 | 0.1870 | -0.1516 | 0 |

## Limitations

The `test_social` gold is rule-assisted and AI-reviewed, not yet human-checked, and `test_social_uci` is an earlier draft, so those scores measure agreement with imperfect labels. The social training labels are silver. Synthetic splits (IID and OOD) are generated and are not comparable to natural text. Training loss was far below dev loss, so `test_synth_iid` in particular may look better than real-world performance.

Token-level errors are in `error_analysis.csv`.
