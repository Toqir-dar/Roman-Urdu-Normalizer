# Architecture

This document describes the full Roman Urdu Normalizer stack: data, rule engine, QLoRA fine-tuning, PEFT and the rest of the training libraries, inference backends, word-level LID, confidence gating, evaluation, and the web app.

**Group 3:** Abrar Ali · Sharjeel Anjum · Mian Ahmad Mehmood · Toqir Dar

Canonical model: frozen **run 2** adapter `adapters/normalize_qwen15_run2`.  
Default runtime backend: `hybrid`.  
PDF copy: [`architecture.pdf`](architecture.pdf).

---

## 1. What the system does

Input is noisy Roman Urdu, often mixed with English and names:

```text
mujhy kl ghr jana h please Nawaz movie dekhni hai
```

Output is the same sentence in the project spelling, with English and names left as written:

```text
mujhe kal ghar jana hai please Nawaz movie dekhni hai
```

The live pass is:

```text
noisy text
   │
   ▼
normalize          rules | llm | guarded | hybrid
   │
   ▼
word LID           tag UR / EN / NE / OTH on the noisy tokens
   │
   ▼
protect EN / NE    restore original English and name spellings
   │
   ▼
confidence gate    keep a word, or the whole sentence, if the change looks unsure
   │
   ▼
normalized text
```

Human gold review is offline. It checks label quality. It does not run on each sentence.

Not built yet: Urdu-script transliteration, and a downstream sentiment F1 comparison. The 19,417-row run-2 rewrite of `social_sentiment.jsonl` is already stored for that later comparison.

---

## 2. Repository map

| Path | Role |
|---|---|
| `dataset/` | v4 gold builder, lexicons, review lists |
| `dataset/data/v4/` | Train, dev, test splits, sentiment file, stats |
| `src/rules/` | Dictionary / context normalizer |
| `src/data/` | Split loading, SFT export, train-time noise |
| `src/model/` | Fine-tuned rewrite, guard, hybrid merge |
| `src/lid/` | Word LID and EN/NE protection |
| `src/confidence/` | Token scores and the hold gate |
| `src/pipeline.py` | One connected runtime |
| `src/eval/` | CER, WER, calibration |
| `scripts/` | Train, eval, infer, export |
| `configs/default.yaml` | Frozen hyperparameters |
| `adapters/normalize_qwen15_run2/` | Local LoRA weights, gitignored |
| `results/eval/run2/` | Frozen CER/WER tables and predictions |
| `results/sentiment/` | Run-2 rewrite of 19,417 sentiment rows |
| `backend/` | FastAPI |
| `frontend/` | Product UI |

---

## 3. Data architecture

v4 gold lives in `dataset/data/v4/`. Splits are never pooled.

| Split | Rows | Gold | Use |
|---|---:|---|---|
| `train` | 48,702 | templated + social + Dakshina | Training pool |
| `dev` | 4,831 | same mix | Tuning |
| `test_real` | 394 | Dakshina | Primary fine-tune claim |
| `test_social` | 297 | reviewed social comments | Social claim |
| `test_social_uci` | 186 | earlier UCI gold | Extra social check |
| `test_synth_iid` / `test_synth_ood` | 2,000 / 11,755 | templated | Synthetic checks |
| `social_sentiment.jsonl` | 19,417 | labels and splits, no full gold normalize | Later sentiment work |

Metrics are **CER** (character error rate) and **WER** (word error rate). Lower is better. Each eval split is reported on its own, with 95% bootstrap confidence intervals.

Two facts matter for reading scores:

- `test_real` is independent gold. That is the main claim for the fine-tuned model.
- `test_social` gold started from rule output, so the dictionary has a home advantage there.

---

## 4. Rule baseline

The dictionary engine is the comparison baseline and the trusted half of hybrid.

For each sentence it:

1. Tokenizes with the v4 tokenizer.
2. Looks up each word: curated map, split map, canonical form, name, English, then fuzzy match.
3. Applies context rules such as `main` vs `mein` and `he` vs `hai`.
4. Writes a token list with `noisy`, `norm`, `lang`, and `how`.

`how` records why a word changed: `canon`, `curated`, `context`, `fuzzy`, `unknown`, and so on. Hybrid and the confidence gate both read that field.

Code: `src/rules/baseline.py`, engine in `dataset/build_v4.py`.

---

## 5. Fine-tuning architecture

### 5.1 Goal

The dictionary can only fix spellings it already knows. Fine-tuning teaches a small instruct model to rewrite a whole noisy sentence into project spelling, including words the lexicon misses.

The task prompt is fixed and shared by export, training, and inference:

```text
Normalize noisy Roman Urdu to the project standard spelling.
Keep English words and names unchanged. Output only the normalized sentence.
```

That string lives in `NORMALIZE_INSTRUCTION` in `src/model/normalize_llm.py`. The SFT export imports the same constant so train and serve cannot drift.

### 5.2 Library stack

| Library | What it does here |
|---|---|
| **PyTorch** | Tensor runtime. Training needs CUDA. Inference can fall back to CPU. |
| **Transformers** | Loads `Qwen2.5-1.5B-Instruct`, tokenizer, chat template, `Trainer`, generation. |
| **PEFT** | Parameter-Efficient Fine-Tuning. Training uses `prepare_model_for_kbit_training`, `LoraConfig`, and `get_peft_model`. Inference reloads the saved adapter with `PeftModel.from_pretrained`. |
| **bitsandbytes** | 4-bit NF4 quantization of the frozen base model, configured through Transformers `BitsAndBytesConfig`. This is the “Q” in QLoRA. |
| **Accelerate** | Device placement used under Transformers training. |
| **SentencePiece / protobuf** | Tokenizer dependencies for the Qwen stack. |
| **PyYAML** | Reads `configs/default.yaml`. |

`trl` and `datasets` are listed in `requirements-ml.txt`. Run-2 training uses plain `transformers.Trainer` with the project’s own tokenization, which avoided TRL API churn between versions.

### 5.3 Why QLoRA

Full fine-tuning would update all 1.5B weights and would not fit a T4 with this sequence length. QLoRA keeps the base model frozen and quantized, and trains only small adapter matrices.

LoRA idea, in one line: for a large weight `W`, train a low-rank update `BA` and use `W + BA` at runtime.

Training sequence in `scripts/train_normalize.py`:

1. Load the tokenizer and the 4-bit base model.
2. Call `prepare_model_for_kbit_training` so the quantized model can be trained with gradient checkpointing.
3. Build `LoraConfig` from `configs/default.yaml`.
4. Wrap the model with `get_peft_model`. Only LoRA weights stay trainable.
5. On T4, cast those trainable weights to fp32.
6. Train with `transformers.Trainer`, then `save_model` writes the PEFT adapter.

| LoRA knob | Run-2 value | Meaning |
|---|---|---|
| `r` | 32 | Rank of the adapter. Higher rank = more trainable capacity. |
| `lora_alpha` | 64 | Scales the adapter update. Here alpha is `2 × rank`. |
| `lora_dropout` | 0.1 | Dropout on adapter activations. |
| target modules | attention + MLP projections | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| bias | none | Bias terms stay frozen. |
| task type | `CAUSAL_LM` | Next-token generation. |

Quantization settings:

- load in 4-bit
- quant type `nf4`
- double quantization on
- compute dtype `float16` on T4, `bfloat16` on newer GPUs

T4 has no usable bf16 path here, so trainable LoRA weights are kept in fp32 and fp16 AMP is off. Run 1 found that GradScaler plus 4-bit failed on T4.

### 5.4 Training data mix

`python scripts/export_sft.py` writes `data/sft/normalize_train.jsonl` and `normalize_dev.jsonl`.

Run-2 train mix, about 24,197 rows:

| Source | Rows | Why |
|---|---:|---|
| Templated | 6,000 | Controlled noise, round-robin over frames |
| Social gold | 5,405 | Real comments with better labels |
| Social silver | 1,500 | Rule labels, fewest unknown words first |
| Dakshina | 6,292 | Independent gold, repeated twice |
| Augmented | 5,000 | Extra noise on clean train sentences |

Augmentation, in `src/data/augment.py`, injects train-safe lexicon variants, split-map merges, light character noise, and casing. English words, names, and symbols are not noised. Any row whose noisy text matches a dev or test row is dropped.

Dev for checkpoint selection is **social gold + Dakshina only**. Templated rows are kept out of that decision because the real tests are social and formal, not templated.

Each exported row is:

```json
{
  "instruction": "...",
  "input": "noisy sentence",
  "output": "gold normalized sentence"
}
```

### 5.5 Tokenization and answer-only loss

Training formats a Qwen chat:

1. system: normalize instruction  
2. user: noisy sentence  
3. assistant: gold sentence  

`build_training_features()` tokenizes the prompt and the full chat. Prompt tokens get label `-100`. Only the assistant answer and the end token contribute to the loss. If the full chat is longer than 384 tokens, the pair is skipped rather than truncated, because a cut answer would train the model on a broken target.

Padding is on the right during training. Labels for pad positions are also `-100`.

### 5.6 Trainer settings

`scripts/train_normalize.py` requires CUDA unless `--cpu-debug` is set for a tiny smoke test.

| Setting | Run 2 |
|---|---|
| Learning rate | `1e-4` |
| Scheduler | cosine |
| Warmup | 3% |
| Epochs | up to 2 |
| Per-device batch | 4 |
| Gradient accumulation | 4 |
| Effective batch | 16 |
| Eval / save | every 250 steps |
| Early stopping | patience 4 |
| Best model | lowest `eval_loss` |
| Gradient checkpointing | on |
| GPU | one card only (`CUDA_VISIBLE_DEVICES=0`) |

One GPU is intentional. A 4-bit 1.5B model fits on one T4. Splitting across two T4s only adds transfer cost.

The trainer saves the best adapter, the tokenizer, and `train_log.json` into `adapters/normalize_qwen15_run2`.

### 5.7 What run 1 got wrong

Run 1 is kept only as history. It trained on 68% templated rows, computed loss on the prompt as well as the answer, used learning rate `2e-4` for 3 epochs, and chose checkpoints on a templated-heavy dev set. The rewrite fixed some words and also damaged whole sentences. Run 2 is the frozen model.

### 5.8 Inference load path

`LlmNormalizer.from_pretrained()`:

1. Reads `normalize_meta.json` if present, else uses `Qwen/Qwen2.5-1.5B-Instruct`.
2. Loads the tokenizer from the adapter folder.
3. On CUDA with 4-bit: bitsandbytes NF4, then `PeftModel.from_pretrained(base, adapter)`.
4. On CPU: loads bf16 base weights and the same adapter. Slower, same fine-tuned weights.
5. Sets `eval()` and generates.

PEFT’s job at serve time is to wrap the frozen base model with the saved LoRA matrices. The base model is not rewritten on disk.

Generation details:

- greedy decoding, no sampling
- left padding for batches
- length-sorted batches to reduce padding
- per-batch `max_new_tokens` ≈ `1.5 × input tokens + 16`, hard cap 256
- stops on EOS or `<|im_end|>`
- optional mean log-probability of the chosen tokens, used later as a sentence confidence signal
- output is cleaned of chat markers and extra lines

---

## 6. Inference backends

`src/pipeline.py` exposes four normalize backends.

| Backend | Behavior |
|---|---|
| `rules` | Dictionary only |
| `llm` | Raw run-2 rewrite |
| `guarded` | Keep the rewrite if the accept check passes, else rules |
| `hybrid` | Dictionary everywhere; rewrite only on weak or unknown tokens |

### Guard

`src/model/guard.py` rejects a rewrite that looks like a paraphrase, truncation, or hallucination rather than a respelling.

Reject if:

- output is empty
- generation hit the token limit
- character similarity to the input is below `0.65`
- more words were dropped than `max(1, 10% of input words)`
- more words were added than `max(2, 30% of input words)`

On the frozen eval, the guard accepted at least 99.7% of rewrites, so `guarded` scores almost the same as raw `llm`.

### Hybrid

`src/model/hybrid_normalize.py` starts from the dictionary token list. The rewrite is called only when some token is weak: `unknown`, `elongation-unknown`, or `fuzzy`.

Then:

1. Align dictionary words with rewrite words.
2. A weak token may take the aligned rewrite word or words, including a split such as `kardeya` → `kar diya`.
3. The rewrite word must look like a respelling of the noisy word. Unknown words need similarity of at least `0.6`. Known words are accepted only if their canonical form still resembles the noisy spelling.
4. Trusted dictionary decisions stay: `curated`, `canon`, `english`, `name`, `keep`, `split`, `context`, `elongation`, `izafat`, `symbol`.

Config default is `hybrid`. Social comments still score best with plain rules. Formal `test_real` scores best with raw `llm`. Hybrid is the mixed default because it limits rewrite over-correction.

---

## 7. LID architecture, in detail

LID means language identification. Here it is **word-level**. A sentence is not one language. Each token is tagged.

This is intentional: normalization should change Urdu spelling variants, not English and not names.

### 7.1 Tags

| Tag | Meaning | Pipeline action |
|---|---|---|
| `UR` | Roman Urdu | May be rewritten |
| `EN` | English | Keep the noisy spelling |
| `NE` | Name, handle, hashtag, entity | Keep the noisy spelling and casing |
| `OTH` | Punctuation, digits, symbols | Leave alone |

Each prediction stores:

- `word`
- `lang`
- `probability`
- `how`: `lexicon`, `titlecase`, `context`, `homograph`, `handle`, `default`, or `symbol`

Code: `src/lid/classifier.py`, class `WordLanguageIdentifier`.

### 7.2 Why lexicon LID

The project stack is small and inspectable. LID reuses the English and name lists already curated for v4, plus a short extra list of social English words. The tagger runs on CPU. Gold token tags in the v4 splits are used only to score the tagger.

### 7.3 Lexicons

Loaded at startup:

- English: `ENGLISH_SYN`, `ENGLISH_COMMON`, `ENGLISH_MORE`, plus extras such as `movie`, `please`, `video`, `thanks`, `comment`
- Names: `PEOPLE`, `CITIES`, `APPS`, `NAMES_MORE`
- Homographs: words that are often Urdu in this domain, so the English lexicon alone must not force `EN`
- Loans: treated like homographs for the English-only set

`en_only` is the English set minus homographs and loans. Those words can be tagged English with high confidence.

### 7.4 Tokenization

LID uses `build_v4.tokenize`, the same tokenizer as the rule engine. That keeps tag positions aligned with later protect and confidence steps.

A token is a word only if it matches letters, optionally with an apostrophe. Digits and punctuation become `OTH`.

### 7.5 Sentence-level English lean

Before tagging words, the classifier counts:

- `en_n`: word tokens that are in `en_only`
- `ur_n`: word tokens that are outside `en_only`, and that are either in the English list or not in the name list

That second count includes ordinary Urdu words and English homographs, and it excludes pure names. The sentence leans English when `en_n >= 3` and `en_n > 1.5 × max(ur_n, 1)`. That flag later helps short ambiguous tokens.

### 7.6 Decision order for one token

The first matching rule wins.

1. **Not a word** → `OTH`, probability `1.0`, reason `symbol`.
2. **`@handle` or `#hashtag`** → `NE`, `0.95`, `handle`.
3. **Name lexicon** → `NE`, `0.98`, `lexicon`.
4. **Mid-sentence TitleCase**, alphabetic, not English-only → `NE`, `0.75`, `titlecase`. Social text often capitalizes names this way. The first token is excluded because sentence start is commonly capitalized.
5. **English-only lexicon** → `EN`, `0.95`, `lexicon`.
6. **English list, but not English-only** (homograph or loan):
   - if English context is present, or the word is a loan rather than a homograph → `EN`, `0.80` with context else `0.65`
   - otherwise a homograph without English context → `UR`, `0.60`, `homograph`
7. **Short leftover token** of length ≤ 3, with English-only neighbors on both sides, inside English context → `EN`, `0.55`, `context`.
8. **Default** → `UR`, `0.70`, `default`.

English context is true when the sentence leans English, or when the previous token is English-only and the next token is English-only or missing.

### 7.7 Worked example

```text
please Nawaz movie dekhni hai
```

| Token | Tag | Why |
|---|---|---|
| `please` | `EN` | English lexicon |
| `Nawaz` | `NE` | TitleCase mid-sentence, or name list |
| `movie` | `EN` | English lexicon / extra social list |
| `dekhni` | `UR` | default |
| `hai` | `UR` | default |

A live rules pass lowercased `Nawaz` to `nawaz`. Protection put `Nawaz` back.

### 7.8 Protection after normalize

Code: `src/lid/protect.py`, function `protect_en_ne`.

LID always tags the **noisy** sentence, not the rewrite. After normalize:

1. Tokenize noisy and normalized text.
2. Align them with `difflib.SequenceMatcher` on lowercased tokens.
3. For each noisy token tagged `EN` or `NE`, write the original noisy surface back onto the aligned normalized position.
4. For `NE`, restore even when only casing changed.
5. Leave `UR` and `OTH` as the normalizer wrote them.
6. Rejoin with simple spacing and punctuation cleanup.

If alignment fails for a protected token, that token is left as the normalizer wrote it. Protection is best-effort on messy rewrites, which is one reason the later confidence gate still holds `EN` and `NE`.

### 7.9 How LID is scored

`scripts/eval_lid.py` compares predicted tags with gold `tokens[].lang`.

Last recorded social numbers from the Module 4 eval:

| Split | Accuracy | EN-F1 | NE-F1 |
|---|---:|---:|---:|
| `test_social` | 0.967 | 0.848 | 0.613 |

Accuracy is high because most tokens are `UR`. EN-F1 and NE-F1 are the useful scores. Names are rarer and harder.

### 7.10 LID limits

- A new English word that is not in the lexicon can fall through to `UR` and get rewritten.
- A name that is lowercase and missing from the name list can also be treated as Urdu.
- Homographs depend on neighbors, so a short mixed sentence can still be tagged wrongly.
- Protection depends on token alignment. A rewrite that inserts or deletes many words can leave a protected token unrestored.

### 7.11 LID files

| Path | Role |
|---|---|
| `src/lid/classifier.py` | Tagger |
| `src/lid/protect.py` | Restore EN/NE |
| `scripts/lid_example.py` | Tag one sentence |
| `scripts/eval_lid.py` | Score against gold tags |
| `configs/default.yaml` | `lid.enabled`, `lid.protect_en_ne` |

```bash
python scripts/lid_example.py "please Nawaz movie dekhni hai"
python scripts/eval_lid.py
```

---

## 8. Confidence gate

After normalize, LID, and protection, each token gets a score in `[0, 1]`.

Signals:

- dictionary `how` trust
- LID probability
- rewrite mean log-probability, converted with `exp()`
- whether dictionary and rewrite agree
- similarity between noisy spelling and proposed spelling

Then:

1. If score `< 0.50`, or LID is `EN` / `NE`, keep the original spelling.
2. If mean Urdu-token confidence is below `0.50`, abstain the whole sentence back to the noisy text.

Rules and hybrid score the dictionary token list, so splits such as `hojaiga` → `ho jayega` stay aligned. Raw rewrite outputs are span-aligned to the noisy tokens.

On the rules path at threshold `0.50`, sentence abstain did not fire on the reported splits. The gate mostly holds unsure Urdu tokens and always holds English and names.

---

## 9. Runtime pipeline object

`NormalizerPipeline.from_config("configs/default.yaml")` loads:

- backend and adapter path
- LID on/off and protect on/off
- confidence on/off, threshold, sentence abstain

If the adapter is missing, it falls back to rules plus LID so a CPU machine can still run.

One call returns a structured result: noisy text, normalized text, backend, stages, LID tags, confidence fields, and optional rewrite / guard metadata.

```bash
python scripts/run_pipeline.py
python scripts/infer_normalize.py "mujhy kl ghr jana h please Nawaz"
```

---

## 10. Evaluation architecture

| Script | What it measures |
|---|---|
| `scripts/eval_rules.py` | Dictionary CER/WER |
| `scripts/eval_normalize.py` | All backends, CIs, delta vs rules |
| `scripts/analyze_errors.py` | Error reports |
| `scripts/eval_lid.py` | Tag accuracy and F1 |
| `scripts/eval_confidence.py` | WER before/after the gate, ECE, hold rate |

Frozen run-2 headline:

| Split | Best backend | CER | WER |
|---|---|---:|---:|
| `test_social` | rules | 0.0305 | 0.1041 |
| `test_real` | llm | 0.0533 | 0.1400 |
| `test_social_uci` | rules on CER, llm on WER | 0.0619 / 0.0657 | 0.2255 / 0.2151 |

Full table: `results/eval/run2/summary.md`.

---

## 11. Web architecture

The product UI is a React frontend served by FastAPI.

| Layer | Stack |
|---|---|
| API | FastAPI, Uvicorn, Pydantic |
| UI | React, React Router, Framer Motion, Lenis. Product name: RUMI |
| Model runtime | same `NormalizerPipeline` as the CLI |

The API lazy-loads the rewrite model. Dictionary requests stay on CPU and return immediately. The UI defaults to the dictionary engine on this machine because there is no CUDA GPU.

Main routes: `/api/health`, `/api/status`, `/api/progress`, `/api/examples`, `/api/normalize`, `/api/lid`, `/api/eval`, `/api/eval/errors`, `/api/dataset`, `/api/dataset/sample`, `/api/sentiment/stats`, `/api/sentiment`, `/api/sentiment/{id}`.

```bash
python scripts/run_app.py
```

---

## 12. End-to-end picture

```text
v4 gold
  ├─ rule engine ──────────────────────────────┐
  ├─ SFT export + augmentation                 │
  │     └─ QLoRA train                         │
  │           Transformers + PEFT + bitsandbytes
  │           → adapters/normalize_qwen15_run2 │
  │                 └─ llm / guarded / hybrid ─┤
  └────────────────────────────────────────────┤
                                               ▼
                                         normalized text
                                               │
                                               ▼
                                         word LID tags
                                               │
                                               ▼
                                         protect EN / NE
                                               │
                                               ▼
                                         confidence hold
                                               │
                                               ▼
                                      CLI, eval, or web UI
```

Fine-tuning supplies rewrites the dictionary cannot make. PEFT keeps that training small enough for a T4. LID decides which words those rewrites are allowed to change. The confidence gate refuses a change when the evidence is weak.
