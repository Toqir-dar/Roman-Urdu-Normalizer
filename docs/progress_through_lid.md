# Progress through Module 4 (LID)

**Group 3:** Abrar Ali · Sharjeel Anjum · Mian Ahmad Mehmood · Toqir Dar  
**Canonical branch:** `main`  
**Scope of this document:** everything built from the v4 dataset through word-level LID, including how it was done and the files that implement it.

Shorter module notes already exist: [`module2_human_review.md`](module2_human_review.md), [`module2_agreement.md`](module2_agreement.md), [`module3_lora.md`](module3_lora.md), [`module3_results.md`](module3_results.md), [`module4_lid.md`](module4_lid.md), [`pipeline.md`](pipeline.md). This file is the joined write-up. PDF copy: [`progress_through_lid.pdf`](progress_through_lid.pdf).

---

## 1. Problem

Noisy Roman Urdu social text is mapped to a project spelling:

```text
mujhy kl ghr jana h  →  mujhe kal ghar jana hai
```

The text is **code-mixed**: Urdu spellings sit next to English words and names. The stack therefore has four jobs up to this point:

1. Normalize Urdu spellings with rules (Module 1).
2. Check whether the social gold labels are trustworthy (Module 2).
3. Fine-tune a small LLM so it can handle spellings the lexicon misses (Module 3).
4. Tag each word so English and names are left alone (Module 4).

Runtime order after LID:

```text
noisy text
  → normalize (rules | llm | guarded | hybrid)
  → LID tags (UR / EN / NE / OTH)
  → restore EN/NE surface forms
  → normalized text
```

That wiring lives in [`src/pipeline.py`](../src/pipeline.py). Module 2 is an **offline** gold audit, not a runtime stage.

---

## 2. Dataset (needed to understand every module)

v4 gold lives under `dataset/data/v4/` and is built by the engine in `dataset/`.

| File | Role |
|---|---|
| [`dataset/build_v4.py`](../dataset/build_v4.py) | Tokenizer, rule `Normalizer`, gold rendering, tagged gold (`/E`, `/N`) |
| [`dataset/v4_resources.py`](../dataset/v4_resources.py) | English lists, names, homographs, loans |
| [`dataset/v4_review.py`](../dataset/v4_review.py) | Extra English / name lists used by rules and LID |
| [`dataset/audit_v4.py`](../dataset/audit_v4.py) | Split / generalization audit |
| [`dataset/data/v4/README.md`](../dataset/data/v4/README.md) | Split definitions and gold quality notes |
| `external_raw/dataset.csv` | Original social/templated source CSV |
| `dataset/sources/` | Dakshina and UCI source jsonl |

**Primary eval splits** (never pooled):

| Split | n | Gold | Why it matters |
|---|---:|---|---|
| `test_real` | 394 | Dakshina (independent) | Primary claim for Module 3 |
| `test_social` | 297 | Rules + Claude sentence review | Social comments; rules have a home advantage |
| `test_social_uci` | 186 | Earlier Claude draft | Extra social check |

Metrics: **CER** (character error rate) and **WER** (word error rate). Lower is better. Implementation: [`src/eval/metrics.py`](../src/eval/metrics.py). Split loader: [`src/data/io.py`](../src/data/io.py).

---

## 3. Module 1 — Rule baseline

### What is done

A reusable rule normalizer that looks up known Roman Urdu variants, applies context rules (`main` vs `mein`, `he` vs `hai`), and leaves unknown / English / name tokens mostly unchanged. This is the comparison baseline for the LLM.

### How it is done

1. [`src/rules/baseline.py`](../src/rules/baseline.py) wraps `build_v4.Normalizer`.
2. For each sentence, the engine tokenizes, looks up each word, tags `lang` (`UR` / `EN` / `NE` / `OTH`) and `how` (`canon`, `curated`, `context`, `unknown`, …).
3. [`build_v4.render`](../dataset/build_v4.py) writes the normalized string back onto the original spacing.
4. [`scripts/eval_rules.py`](../scripts/eval_rules.py) scores CER/WER on a split.
5. A one-sentence demo: [`scripts/normalize_example.py`](../scripts/normalize_example.py) and notebook [`notebooks/02_normalize_examples.ipynb`](../notebooks/02_normalize_examples.ipynb).

Lookup order inside `Normalizer.lookup` (curated map, unclear, split map, keep, canonical, name, English, fuzzy) is in [`dataset/build_v4.py`](../dataset/build_v4.py) around the `Normalizer` class.

### Files

| Path | Role |
|---|---|
| `src/rules/baseline.py` | Public `RuleNormalizer` |
| `src/rules/__init__.py` | Package export |
| `dataset/build_v4.py` | Engine |
| `scripts/eval_rules.py` | Baseline eval CLI |
| `scripts/normalize_example.py` | Single-sentence demo |
| `results/eval/run2/errors_test_*_rules.md` | Rule error reports from the frozen eval |

On the frozen run2 eval, rules scored:

| Split | CER | WER |
|---|---:|---:|
| `test_social` | 0.0305 | 0.1041 |
| `test_real` | 0.0546 | 0.1872 |
| `test_social_uci` | 0.0619 | 0.2255 |

Source: [`results/eval/run2/summary.md`](../results/eval/run2/summary.md).

---

## 4. Module 2 — Human gold review

### What is done

`test_social` gold was produced with Claude (AI) review, not a human check. Module 2 audited a **40-sentence stratified sample** against that gold.

Result: **40/40 = 100%** agreement. Annotator: Toqir Dar. All rows marked `ok`. No edits were merged into `social_test_gold.tsv`. Write-up: [`docs/module2_agreement.md`](module2_agreement.md). Related-work bullets for the final report: [`docs/related_work.md`](related_work.md).

Limitation: the sample is small, and social gold remains AI-assisted overall.

### How it is done

1. [`scripts/prepare_human_review.py`](../scripts/prepare_human_review.py) draws 40 ids from [`dataset/annotation/social_test_gold.tsv`](../dataset/annotation/social_test_gold.tsv) (about half Claude `ok`, half `edited`) with a fixed seed.
2. A human fills `human_status` / `human_gold` in [`dataset/annotation/human_review_sample.csv`](../dataset/annotation/human_review_sample.csv). Procedure: [`docs/module2_human_review.md`](module2_human_review.md).
3. [`scripts/score_human_review.py`](../scripts/score_human_review.py) counts agreement (`ok`, or `edited` whose `human_gold` matches Claude gold) and writes `docs/module2_agreement.md`.

### Files

| Path | Role |
|---|---|
| `docs/module2_human_review.md` | Review protocol |
| `dataset/annotation/human_review_sample.csv` | Filled 40-row sheet |
| `dataset/annotation/social_test_gold.tsv` | Claude gold for 300 social test rows |
| `scripts/prepare_human_review.py` | Sample builder |
| `scripts/score_human_review.py` | Agreement scorer + report writer |
| `docs/module2_agreement.md` | Frozen agreement result |
| `docs/related_work.md` | Citations / positioning for the report |

```bash
python scripts/score_human_review.py
```

---

## 5. Module 3 — QLoRA fine-tune (run 2, frozen)

### What is done

**Qwen2.5-1.5B-Instruct** was fine-tuned with **QLoRA** so noisy Roman Urdu maps to project spelling. Two runs exist. **Run 2 is frozen** as the project model.

| Run | Adapter (local, gitignored) | Eval |
|---|---|---|
| run 1 | `adapters/normalize_qwen15` | [`results/eval/run1/`](../results/eval/run1/) |
| **run 2 (canonical)** | `adapters/normalize_qwen15_run2` | [`results/eval/run2/`](../results/eval/run2/) |

Earlier parallel member3 LLM/rules work is archived on branch `archive/member3`. `main` keeps only this run2 stack.

### How run 2 was trained

Run 1 trained mostly on templated synthetic rows, used loss on the full chat (prompt + answer), and picked checkpoints on a templated-heavy dev set. Run 2 changed that. Comparison table: [`docs/module3_lora.md`](module3_lora.md).

**SFT mix** ([`src/data/export_sft.py`](../src/data/export_sft.py), knobs in [`configs/default.yaml`](../configs/default.yaml) under `sft:`):

| Source | Rows | Note |
|---|---:|---|
| templated | 6,000 | round-robin over frames |
| social gold | all gold-tier social | |
| social silver | ≤ 1,500 | fewest unknown words first |
| Dakshina | ×2 | closest to `test_real` |
| augmented | 5,000 | noise injected into clean train sentences ([`src/data/augment.py`](../src/data/augment.py)) |

Train file: `data/sft/normalize_train.jsonl` (~24,197 rows). Dev for checkpointing: `data/sft/normalize_dev.jsonl` (social gold + Dakshina).

**Training settings** ([`scripts/train_normalize.py`](../scripts/train_normalize.py)):

- QLoRA rank 32 / alpha 64 / dropout 0.1
- Answer-only loss (prompt tokens masked)
- LR `1e-4`, up to 2 epochs, eval every 250 steps, early stopping
- T4-safe: batch 4, grad accum 4, gradient checkpointing
- Chat prompt constant: `NORMALIZE_INSTRUCTION` in [`src/model/normalize_llm.py`](../src/model/normalize_llm.py)

GPU notebooks: [`notebooks/07_colab_train_lora.ipynb`](../notebooks/07_colab_train_lora.ipynb) (train), [`notebooks/08_kaggle_eval_lora.ipynb`](../notebooks/08_kaggle_eval_lora.ipynb) (eval).

### How inference backends work

[`src/pipeline.py`](../src/pipeline.py) exposes four backends:

| Backend | Code | Behaviour |
|---|---|---|
| `rules` | `src/rules/baseline.py` | Lexicon / context only |
| `llm` | `src/model/normalize_llm.py` | Raw run2 LoRA output |
| `guarded` | `src/model/guard.py` | Keep LLM if it looks like a respelling; else rules |
| `hybrid` (default) | `src/model/hybrid_normalize.py` | Rules everywhere; LLM only on weak/unknown tokens |

**Guard:** reject empty output, token-limit hits, too many dropped/added words, or low character similarity (`min_char_similarity: 0.65` in config). Thresholds were calibrated on gold.

**Hybrid:** align rule words with LLM words; a weak token (`unknown`, `fuzzy`, …) may take the aligned LLM word only if it is a plausible respelling of the noisy word. Trusted rule decisions (`canon`, `english`, `name`, `context`, …) stay.

Config freeze: [`configs/default.yaml`](../configs/default.yaml) — `normalize.backend: hybrid`, `adapter_dir: adapters/normalize_qwen15_run2`.

### Frozen run2 scores

Full table with 95% bootstrap CIs: [`results/eval/run2/summary.md`](../results/eval/run2/summary.md) and [`docs/module3_results.md`](module3_results.md). Frozen Module 3 PDF: [`docs/module3_results.pdf`](module3_results.pdf).

| Split | Backend | CER | WER |
|---|---|---:|---:|
| `test_social` | rules | **0.0305** | **0.1041** |
| `test_social` | llm | 0.0533 | 0.1679 |
| `test_social` | hybrid | 0.0412 | 0.1363 |
| `test_real` | rules | 0.0546 | 0.1872 |
| `test_real` | llm | **0.0533** | **0.1400** |
| `test_real` | hybrid | 0.0554 | 0.1676 |
| `test_social_uci` | rules | **0.0619** | 0.2255 |
| `test_social_uci` | llm | 0.0657 | **0.2151** |

Verdict used in reports:

- On **`test_real`**, run2 **llm** beats rules on WER (bootstrap P = 1.0) and slightly beats CER.
- On **`test_social`**, rules remain best; hybrid is better than raw llm and still behind rules.
- `guarded` ≈ `llm` on these splits (accept rate ≥ 99.7%).

Error reports and saved predictions: `results/eval/run2/errors_*.md`, `results/eval/run2/pred_*.jsonl`. Error analysis script: [`scripts/analyze_errors.py`](../scripts/analyze_errors.py). Full eval CLI: [`scripts/eval_normalize.py`](../scripts/eval_normalize.py).

### Module 3 files

| Path | Role |
|---|---|
| `configs/default.yaml` | Frozen hyper-parameters and backend |
| `src/data/export_sft.py` | Run-2 SFT export |
| `src/data/augment.py` | Train-time noise |
| `scripts/export_sft.py` | Export CLI |
| `scripts/train_normalize.py` | QLoRA train CLI |
| `src/model/normalize_llm.py` | Load adapter + generate |
| `src/model/guard.py` | Accept check |
| `src/model/hybrid_normalize.py` | Rules + LLM merge |
| `src/pipeline.py` | Backend orchestration |
| `scripts/eval_normalize.py` | CER/WER + CIs |
| `scripts/analyze_errors.py` | Error markdown |
| `notebooks/07_colab_train_lora.ipynb` | Train on Colab/Kaggle |
| `notebooks/08_kaggle_eval_lora.ipynb` | Eval on Kaggle |
| `docs/module3_lora.md` | Training notes |
| `docs/module3_results.md` | Frozen results |
| `results/eval/run1/`, `results/eval/run2/` | Saved eval |

---

## 6. Module 4 — Word-level LID

### What is done

Each token is tagged:

| Tag | Meaning | Normalizer should |
|---|---|---|
| `UR` | Roman Urdu | Change spelling |
| `EN` | English | Keep |
| `NE` | Name / handle | Keep |
| `OTH` | Punctuation / digits / symbols | Leave |

After normalize, **protect** restores the noisy surface form of `EN` and `NE` tokens. Example that the live demo already showed: rules lowercased `Nawaz` → `nawaz`; LID put `Nawaz` back.

This is **lexicon + heuristics**, not a neural tagger. That matches the project’s small, inspectable stack.

### How tagging is done

Implementation: [`src/lid/classifier.py`](../src/lid/classifier.py) (`WordLanguageIdentifier`).

1. Tokenize with the same v4 tokenizer (`build_v4.tokenize`) so tags line up with the rest of the pipeline.
2. Non-words → `OTH`.
3. `@handles` / `#hashtags` → `NE`.
4. Name lexicon (`PEOPLE`, `CITIES`, `APPS`, `NAMES_MORE`) → `NE`.
5. Mid-sentence TitleCase (e.g. `Nawaz`) → `NE`, unless the word is English-only.
6. English lexicon (v4 lists + a small social extra set: `movie`, `please`, `strong`, …) → `EN`.
7. Homographs (`are`, `do`, `main`, …) stay `UR` unless English context is present.
8. Otherwise default `UR`.

Lexicons come from [`dataset/v4_resources.py`](../dataset/v4_resources.py) and [`dataset/v4_review.py`](../dataset/v4_review.py).

### How protect is done

Implementation: [`src/lid/protect.py`](../src/lid/protect.py) (`protect_en_ne`).

1. Tag the **noisy** sentence.
2. Align noisy tokens to normalized tokens (`difflib.SequenceMatcher`).
3. For aligned `EN` / `NE` positions, write the noisy token back.

Pipeline flags: `lid.enabled` and `lid.protect_en_ne` in [`configs/default.yaml`](../configs/default.yaml). When on, every backend in `NormalizerPipeline` tags and protects.

### How LID is scored

[`scripts/eval_lid.py`](../scripts/eval_lid.py) compares predicted tags to gold `tokens[].lang` on v4 splits. Last recorded social numbers from the Module 4 smoke eval:

| Split | Accuracy | EN-F1 | NE-F1 |
|---|---:|---:|---:|
| `test_social` | 0.967 | 0.848 | 0.613 |

Accuracy looks high because most tokens are `UR`. The useful scores are EN-F1 and NE-F1. NE is rarer and harder. Demo: [`scripts/lid_example.py`](../scripts/lid_example.py).

### Module 4 files

| Path | Role |
|---|---|
| `src/lid/classifier.py` | Tagger |
| `src/lid/protect.py` | Restore EN/NE after normalize |
| `src/lid/__init__.py` | Exports |
| `scripts/lid_example.py` | Tag a sentence |
| `scripts/eval_lid.py` | Score vs gold tags |
| `docs/module4_lid.md` | Short Module 4 note |
| `configs/default.yaml` (`lid:`) | Enable tag + protect |

```bash
python scripts/lid_example.py "please Nawaz movie dekhni hai"
python scripts/eval_lid.py
```

---

## 7. Connected pipeline (Modules 1–4)

[`src/pipeline.py`](../src/pipeline.py) is the single runtime entry:

```python
from src.pipeline import NormalizerPipeline

pipe = NormalizerPipeline.from_config("configs/default.yaml")
out = pipe.normalize("mujhy kl ghr jana h please Nawaz")
# out["normalized_text"], out["stages"], out["lid"]
```

`from_config` reads [`configs/default.yaml`](../configs/default.yaml): backend, adapter path, LID flags, guard thresholds.

CLIs:

| Script | Role |
|---|---|
| [`scripts/run_pipeline.py`](../scripts/run_pipeline.py) | Prints Module 1 rules, then the connected pipe, then LID |
| [`scripts/infer_normalize.py`](../scripts/infer_normalize.py) | One-sentence infer through the same factory |
| [`scripts/eval_normalize.py`](../scripts/eval_normalize.py) | Full-split eval with LID protect from config |

CPU note: this PC often has **no CUDA**. `normalize.allow_cpu_infer: true` lets the frozen run2 adapter load in fp32 on CPU (slow). If CUDA is missing and CPU infer is turned off, the factory falls back to `rules` + LID.

---

## 8. How to reproduce what is done

```bash
# Module 1
python scripts/eval_rules.py --split test_real --split test_social

# Module 2
python scripts/score_human_review.py

# Module 3 (eval artifacts already saved; re-run needs adapter + GPU preferred)
python scripts/eval_normalize.py --backend all --adapter adapters/normalize_qwen15_run2 --run-name run2

# Module 4
python scripts/lid_example.py "please Nawaz movie dekhni hai"
python scripts/eval_lid.py

# Connected path
python scripts/run_pipeline.py
python scripts/infer_normalize.py "mujhy kl ghr jana h please Nawaz"
```

Adapter weights are gitignored. Unzip run2 into `adapters/normalize_qwen15_run2/` before any `llm` / `hybrid` / `guarded` call.

---

## 9. What this document does not cover (next)

| Module | Status in repo |
|---|---|
| 5 Confidence / abstain | Stub in [`src/confidence/gate.py`](../src/confidence/gate.py) — keep original if confidence is low or lang is EN/NE |
| 6 Transliteration to Urdu script | Not started |
| 7 Downstream sentiment F1 | Not started (`dataset/data/v4/social_sentiment.jsonl` is ready as a later input) |

Project plan PDF: [`docs/Roman_Urdu_Normalizer_Project_Plan.pdf`](Roman_Urdu_Normalizer_Project_Plan.pdf).
