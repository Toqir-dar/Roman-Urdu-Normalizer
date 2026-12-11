# Module 2 — Human gold review (Person 2)

All 300 `test_social` sentences currently have **Claude (AI)** gold in
[`dataset/annotation/social_test_gold.tsv`](../dataset/annotation/social_test_gold.tsv).
No human has checked them yet. This module produces a human-reviewed sample and related-work notes.

## Goal

1. Review a **40-sentence sample** for agreement with Claude gold.
2. Fix clear errors; mark status.
3. Write related-work bullets for the final report.

## Tag conventions (keep these)

| Tag | Meaning | Example |
|---|---|---|
| `word/E` | English word | `please/E`, `video/E` |
| `word/N` | Name / proper noun | `nawaz/N`, `iqra/N` |
| plain word | Roman Urdu (project spelling) | `nahi`, `mein`, `bohat` |

Gold is lowercase. Do **not** “fix grammar” unless the form is clearly a misspelling
(`gaya hain` as spelling for `gaya hai` is OK to fix; don’t rewrite whole sentences).

## Status values

| status | Meaning |
|---|---|
| `ok` | Claude gold is fine — leave `gold` as is |
| `edited` | You changed the gold — put your text in `human_gold` |
| `skip` | Garbled / unreadable — note why |

## Steps

```bash
# 1) Build the sample sheet (once)
python scripts/prepare_human_review.py

# 2) Open and fill
#    dataset/annotation/human_review_sample.csv
#    columns: human_status, human_gold, human_note, human_annotator

# 3) Score agreement (after you finish)
python scripts/score_human_review.py
```

## How to fill `human_review_sample.csv`

For each row:

1. Read `noisy` (original comment).
2. Read `claude_gold` (current project gold, may include `/E` `/N` tags).
3. Set `human_status`:
   - `ok` if you agree → leave `human_gold` empty
   - `edited` if you disagree → write full corrected gold in `human_gold` (same tag style)
   - `skip` if unusable → explain in `human_note`
4. Put your name/initials in `human_annotator`.

## After review

- Run `python scripts/score_human_review.py` → prints agreement %.
- If agreement is high, we can merge selected `edited` fixes into `social_test_gold.tsv` and rebuild test gold (ask before rebuild).
- Keep the filled sample CSV in git as the audit trail.

## Done when

- [x] 40 rows have `human_status` filled (Toqir Dar — all `ok`)  
- [x] `score_human_review.py`: **40/40 = 100%** agreement; no merges into `social_test_gold.tsv`  
- [x] Agreement write-up: [`module2_agreement.md`](module2_agreement.md)  
- [x] [`docs/related_work.md`](related_work.md) ready for the report  
