---
name: Roman Urdu Normalizer
overview: "Ordered, module-wise build for 4 people: Person 1 foundation → Person 2 gold review → Person 3 LoRA normalize → Person 4 LID → then confidence, transliteration, downstream, report. Clean src/ layout; LoRA LLM (not ByT5)."
todos:
  - id: m1-person1-foundation
    content: "Module 1 (Person 1): src/ skeleton, rules, CER/WER, SFT export, configs"
    status: completed
  - id: m2-person2-gold
    content: "Module 2 (Person 2): human-review social_test_gold + related-work notes"
    status: completed
  - id: m3-person3-lora
    content: "Module 3 (Person 3): QLoRA normalize train/infer; rules vs LLM table"
    status: in_progress
  - id: m4-person4-lid
    content: "Module 4 (Person 4): word-level LID UR/EN/NE + probabilities"
    status: pending
  - id: m5-person1-confidence
    content: "Module 5 (Person 1): confidence gate + ECE (needs LLM + LID)"
    status: pending
  - id: m6-person4-translit
    content: "Module 6 (Person 4): transliterate LoRA; Char-BLEU/CHRF"
    status: pending
  - id: m7-person2-downstream
    content: "Module 7 (Person 2): sentiment F1 raw vs normalized + final report"
    status: pending
isProject: false
---

# Roman Urdu Normalizer — ordered module plan (4 people)

**Rule:** finish Module N (handoff checklist) before Module N+1 starts coding on top of it. Reading/docs can overlap; code dependencies do not.

```mermaid
flowchart TD
  m1[Module1_Person1_Foundation]
  m2[Module2_Person2_GoldReview]
  m3[Module3_Person3_LoRA]
  m4[Module4_Person4_LID]
  m5[Module5_Person1_Confidence]
  m6[Module6_Person4_Translit]
  m7[Module7_Person2_DownstreamReport]

  m1 --> m2
  m1 --> m3
  m2 --> m3
  m1 --> m4
  m3 --> m5
  m4 --> m5
  m5 --> m6
  m5 --> m7
  m6 --> m7
```

**Defaults:** Qwen2.5-1.5B-Instruct + QLoRA; sentiment downstream; GPU Colab/local; stretch LLM prompts last.

---

## Already done (no owner)

- v4 dataset: [`dataset/data/v4/`](dataset/data/v4/)
- Rule engine inside [`dataset/build_v4.py`](dataset/build_v4.py)
- Docs / notebooks for exploring data
- Plan PDF + methodology figure in [`docs/`](docs/)

---

## Module 1 — Person 1 — Foundation (do this first)

**Modules / folders:** `src/data/`, `src/rules/`, `src/eval/`, `src/pipeline.py`, `scripts/`, `configs/`

**Build**
1. Create clean layout (`__init__.py` files, clear names).
2. Wrap existing `Normalizer` → `src/rules/baseline.py`.
3. CER / WER in `src/eval/metrics.py`.
4. `scripts/eval_rules.py` — eval per split (never pool).
5. `src/data/` — load v4 jsonl; **export SFT** jsonl (noisy → gold instruction pairs).
6. `configs/default.yaml` — paths, model name placeholder, LoRA hyperparams.

**Handoff when**
- `python scripts/eval_rules.py --split test_social` prints CER/WER
- `data/sft/normalize_train.jsonl` (+ dev) exists
- README snippet: install → eval rules → example normalize

**Blocks:** Person 3 (needs SFT + eval harness), Person 4 (needs `src/` layout).

---

## Module 2 — Person 2 — Gold quality (second)

**Modules / folders:** `dataset/annotation/`, `docs/` notes

**Status:** done — 40/40 sample marked `ok` by Toqir Dar; agreement **100%** (no gold merges needed).

**Build**
1. Human-review sample of [`dataset/annotation/social_test_gold.tsv`](dataset/annotation/social_test_gold.tsv) (all 300 are Claude-only today).
2. Guide: [`docs/module2_human_review.md`](docs/module2_human_review.md)
3. Sample sheet: `python scripts/prepare_human_review.py` → [`dataset/annotation/human_review_sample.csv`](dataset/annotation/human_review_sample.csv) (40 rows, seed 42).
4. Score: `python scripts/score_human_review.py` after filling `human_status` / `human_gold`.
5. Related-work notes: [`docs/related_work.md`](docs/related_work.md)
6. Optional: flag bad silver examples for Person 3 to down-weight.

**Handoff when**
- 40-row sample filled + agreement scored
- Clear human edits merged into `social_test_gold.tsv` if needed
- Related-work bullets ready for final report

**Blocks:** final published numbers for Person 3’s LLM vs rules table; Module 7 report.

---

## Module 3 — Person 3 — LoRA normalize (third)

**Modules / folders:** `src/model/`, `scripts/train_normalize.py`, `scripts/infer_normalize.py`, `scripts/eval_normalize.py`

**Depends on:** Module 1 (SFT + eval). Prefer Module 2 gold review before reporting finals.

**Status:** code + docs ready; **adapter not trained yet** (no local CUDA — use Colab). See [`docs/module3_lora.md`](docs/module3_lora.md).

**Build**
1. QLoRA on **Qwen2.5-1.5B-Instruct** (r=32, α=64, dropout 0.1, LR ~2e-4, ~3 epochs).
2. Instruction: normalize Roman Urdu; keep English/names; output sentence only.
3. Train on SFT from Person 1; early-stop on dev (`python scripts/train_normalize.py`).
4. Compare **rules vs LLM** (`python scripts/eval_normalize.py --backend both`).
5. Error slices: names, English, elongations, `main`/`mein` / `he` (optional notebook).

**Handoff when**
- Adapter under `adapters/normalize_qwen15/` + `normalize_meta.json`
- Table: split × rules WER × LLM WER
- `scripts/infer_normalize.py "mujhy kl ghr jana h"` works

**Blocks:** Module 5 (confidence needs model logprobs).

---

## Module 4 — Person 4 — Word-level LID (fourth)

**Modules / folders:** `src/lid/`

**Depends on:** Module 1 (`src/` + v4 token `lang` labels).

**Build**
1. Classifier: `UR` / `EN` / `NE` / `OTH` from v4 tokens.
2. Features: char n-grams + lexicon membership.
3. Output per word: `lang` + probability.
4. Simple CLI or unit demo on a few code-mixed sentences.

**Handoff when**
- `predict(words) → [{word, lang, probability}, …]` API stable
- Accuracy note on a held-out sample of tagged tokens

**Blocks:** Module 5 (gate uses EN/NE), Module 6 (copy English through transliteration).

---

## Module 5 — Person 1 — Confidence gate (fifth)

**Modules / folders:** `src/confidence/`, wire into `src/pipeline.py`

**Depends on:** Module 3 (LLM) + Module 4 (LID).

**Build**
1. Confidence from generation logprob (optional: agree with rules).
2. Gate: if conf &lt; τ **or** LID ∈ {EN, NE} → keep original spelling.
3. Tune τ on `dev` (ECE + WER); report ECE on test.
4. Pipeline: noisy → LID → normalize → gate → consistent Roman.

**Handoff when**
- Pipeline returns gated text
- ECE + WER numbers on at least `test_social`

**Blocks:** Module 6 and 7 (they consume gated/normalized output).

---

## Module 6 — Person 4 — Transliteration (sixth)

**Modules / folders:** `src/model/` transliterate adapter, `src/eval/` Char-BLEU/CHRF

**Depends on:** Module 5 (normalized Roman + LID masks).

**Build**
1. Second LoRA: normalized Roman → Urdu script.
2. Data: Dakshina + **Roman-Urdu-Parl** (leakage-safe split).
3. Metrics: CER/WER + **Char-BLEU + CHRF** (cite LoResMT 2025).
4. English spans stay Latin via LID.

**Handoff when**
- Transliterate script/CLI works on normalized input
- Metric table on held-out Dakshina / RUP sample
- Honest note vs m2m100 Char-BLEU ~97 if not beaten

---

## Module 7 — Person 2 — Downstream + report (seventh / last)

**Modules / folders:** downstream script under `scripts/`, final `docs/` write-up

**Depends on:** Module 5 (normalized text); Module 6 optional for report completeness.

**Build**
1. Sentiment classifier on UCI [`social_sentiment.jsonl`](dataset/data/v4/social_sentiment.jsonl): raw vs rules vs LLM(+gate).
2. Macro-F1 + bootstrap.
3. Final report: related work, CER/WER/ECE/Char-BLEU, name/English errors, ΔF1.
4. Optional stretch: frozen LLM prompts with/without normalizer in front.

**Handoff when**
- F1 before/after table
- Report PDF/Markdown ready for submission

---

## Code layout (everyone uses this)

```text
src/
  data/           # Person 1
  rules/          # Person 1
  eval/           # Person 1 (+ Char-BLEU Person 4)
  lid/            # Person 4
  model/          # Person 3 (normalize), Person 4 (transliterate)
  confidence/     # Person 1
  pipeline.py     # Person 1 wires; others plug in
scripts/          # thin CLIs only
configs/          # yaml — no magic numbers in code
dataset/          # do not rewrite build_v4 for model work
notebooks/        # explore only — not source of truth
```

**Style:** one job per module; clear names (`noisy_text`, `confidence_threshold`); typed public APIs; one runnable command per module handoff.

---

## Related work (for Person 2 report)

| Work | Takeaway |
|---|---|
| [COMI-LINGUA-TN](https://huggingface.co/LingoIITGN/COMI-LINGUA-TN) | LoRA recipe for noisy romanized Indic normalize |
| [VarDial 2025 LLMs as Normalizer](https://aclanthology.org/2025.vardial-1.5.pdf) | LoRA-SFT ≫ prompting |
| [LoResMT 2025 m2m100](https://aclanthology.org/2025.loresmt-1.13/) | Translit SOTA Char-BLEU ~97; use Parl + Dakshina |
| [Roman-Urdu-Parl](https://dl.acm.org/doi/10.1145/3464424) | Large Urdu↔Roman parallel data |
| Dakshina, RUWV-NSR, UrduPhone, Khan & Karim | Lexicon / historical baselines |

---

## Quick start order

1. **Person 1** builds foundation →  
2. **Person 2** reviews gold →  
3. **Person 3** trains LoRA →  
4. **Person 4** builds LID →  
5. **Person 1** adds confidence →  
6. **Person 4** transliterates →  
7. **Person 2** downstream + report  

Assign real names (Abrar / Sharjeel / Ahmad / 4th) to Person 1–4 when ready.
