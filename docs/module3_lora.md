# Module 3 — LoRA normalize (Person 3)

Fine-tune **Qwen2.5-1.5B-Instruct** with **QLoRA** so noisy Roman Urdu → project spelling.

**FROZEN on `main`:** adapter `adapters/normalize_qwen15_run2`, eval `results/eval/run2/`,
default backend `hybrid` in `configs/default.yaml`. Short results:
[`module3_results.md`](module3_results.md) · PDF [`module3_results.pdf`](module3_results.pdf).

This machine may have **no GPU**. Train on **Kaggle** / **Colab** (T4) or any CUDA box.

## Run 1 (done) — what went wrong

Results: [`module3_first_finetune_results.pdf`](module3_first_finetune_results.pdf). Rules beat the LLM on CER
(test_real 0.059 vs 0.083) although the LLM had the better WER (0.176 vs 0.192) → it fixes more words but sometimes
fails badly on a sentence. Causes found in the code and data:

| Problem | Run 1 | Run 2 |
|---|---|---|
| Training mix | 68% templated synthetic (27.6k of 40.7k) | templated ≤ 6k, Dakshina ×2, +5k noise-injected real sentences |
| Rule-made labels | social gold + 4.5k silver are rule output | silver ≤ 1.5k (cleanest first) |
| Checkpoint selection | dev was 71% templated; per epoch only | dev = social gold + Dakshina; eval every 250 steps, early stopping |
| Loss | system prompt + noisy input + answer (answer = ~28% of tokens) | answer only |
| Epochs / LR | 3 / 2e-4 (eval loss rose in epoch 3) | ≤ 2 / 1e-4 |
| Output length | fixed `max_new_tokens=128` | ~1.5× input tokens + 16 (cap 256) |
| Bad outputs | used as is | `guarded` backend: accept check, falls back to rules |
| Hybrid | whole LLM sentence when word counts differ + skeleton snap → worse than both | word alignment; only weak tokens change; else rules |
| Eval | first 100 rows, no CIs | all rows, 95% bootstrap CIs, ΔWER vs rules, saved predictions |

Note: run 1 used `load_best_model_at_end=True`, so `adapters/normalize_qwen15` holds the **epoch-2** weights
(step 5084), not the final step.

## Step 0 — re-evaluate run 1 (no training)

Notebook [`08_kaggle_eval_lora.ipynb`](../notebooks/08_kaggle_eval_lora.ipynb): full splits, all backends, error
reports in `results/eval/run1/`.

```bash
python scripts/eval_normalize.py --backend all --split test_social --split test_real --split test_social_uci \
    --adapter adapters/normalize_qwen15 --run-name run1
python scripts/analyze_errors.py --run-dir results/eval/run1
```

Backends: `rules` · `llm` (raw) · `guarded` (LLM if it passes the accept check in `src/model/guard.py`, else rules)
· `hybrid` (rules; only weak/unknown tokens take the aligned LLM word). `llm`/`guarded`/`hybrid` share one LLM pass.

Read `errors_test_real_llm.md` first: the share of char edits from the worst 10% of rows tells you whether a few
catastrophic sentences drive the CER (then `guarded` should fix most of the gap).

## Run 2 — train

Notebook [`07_colab_train_lora.ipynb`](../notebooks/07_colab_train_lora.ipynb) (Kaggle or Colab). Do **not** use an
old copy: its "patch train script" cell overwrites `scripts/train_normalize.py` with the run-1 version.

```bash
pip install -r requirements-ml.txt
python scripts/export_sft.py          # data/sft: train 24,197 · dev 1,377 (social gold + Dakshina) · dev_full 4,831
python scripts/train_normalize.py     # → adapters/normalize_qwen15_run2 (best checkpoint), train_log.json
python scripts/train_normalize.py --resume   # after a disconnect, while checkpoint-* folders exist

# smoke
python scripts/train_normalize.py --max-train-samples 2000 --max-dev-samples 200 --num-epochs 1
```

All settings are in [`configs/default.yaml`](../configs/default.yaml) (`normalize:`, `sft.mix`, `sft.augment`,
`guard:`), with the run-1 values in comments. Expect ~3,000 optimizer steps (vs 7,626), fewer with early stopping.

Run-2 dev loss is on answer tokens only — **not comparable** with run 1's ~0.72.

### Data mix (`src/data/export_sft.py`, `src/data/augment.py`)

| source | rows | note |
|---|---:|---|
| templated | 6,000 | round-robin over 1,653 frames |
| social gold | 5,405 | all |
| social silver | 1,500 | fewest unknown words first |
| Dakshina | 6,292 | 3,146 × 2 — independent gold, closest to test_real |
| augmented | 5,000 | train-safe lexicon variants, split-map merges, light char noise and casing injected into clean social-gold / Dakshina train sentences; EN/NE words untouched |

Rows whose noisy text matches any dev/test row are dropped (0 in the current build).

### Evaluate run 2

```bash
python scripts/eval_normalize.py --backend all --split test_social --split test_real --split test_social_uci \
    --adapter adapters/normalize_qwen15_run2 --run-name run2
python scripts/analyze_errors.py --run-dir results/eval/run2
```

Report `test_real` first (independent Dakshina gold). `test_social` gold started from rule output, so rules have a
home advantage there. Never pool splits; quote the CIs.

## Notes

- Instruction text must stay identical between training and inference (`NORMALIZE_INSTRUCTION` in
  `src/model/normalize_llm.py`; the SFT export imports it).
- Generation returns `mean_logprob` per sentence (saved in predictions) for Module 5's confidence gate.
- The adapter folder is gitignored; results under `results/eval/` are not.
