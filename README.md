# Roman Urdu Normalizer

Normalize noisy Roman Urdu (`mujhy kl ghr jana h` → `mujhe kal ghar jana hai`),
keep English in code-mixed text, later transliterate to Urdu and measure sentiment gains.

**Group 3:** Abrar Ali · Sharjeel Anjum · Mian Ahmad Mehmood · Toqir Dar

## Layout

```text
dataset/          # v4 gold data + build engine (do not rewrite for model work)
src/              # application code (Module 1+ foundation)
  data/           # load splits, export SFT
  rules/          # rule baseline
  eval/           # CER / WER
  lid/            # Module 4
  model/          # Module 3+
  confidence/     # Module 5
  pipeline.py
scripts/          # thin CLIs
configs/          # yaml hyperparameters
data/sft/         # exported instruction pairs (after export_sft)
notebooks/        # explore data (not source of truth)
docs/             # plan PDF, methodology figure, Module 2 notes
```

## Quick start (Module 1 — Person 1)

- Abrar Ali
- Sharjeel Anjum
- Mian Ahmad Mehmood
- Toqir Dar
