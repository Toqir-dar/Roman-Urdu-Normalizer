# Module 3 — Frozen results (run2)

**Status:** frozen on `main`  
**Adapter:** `adapters/normalize_qwen15_run2` (gitignored locally)  
**Default backend:** `hybrid` (`configs/default.yaml`)  
**Eval:** `results/eval/run2/` (all rows, 95% bootstrap CIs)

## Recommended backend by domain

| Domain | Prefer | Why |
|---|---|---|
| Social / noisy comments | `rules` (or `hybrid`) | Rules win CER/WER on `test_social` |
| Dakshina / formal (`test_real`) | `llm` | Clear WER win; CER ≈ rules |
| Mixed / product default | `hybrid` | Softens LLM over-corrections |

## Primary table (run2)

| Split | Backend | n | CER [95% CI] | WER [95% CI] | ΔWER vs rules | P(beats rules) |
|---|---|---:|---|---|---|---:|
| test_social | rules | 297 | **0.0305** [0.0262, 0.0347] | **0.1041** [0.0902, 0.1173] | – | – |
| test_social | llm | 297 | 0.0533 [0.0468, 0.0597] | 0.1679 [0.1516, 0.1833] | +0.0638 | 0.00 |
| test_social | hybrid | 297 | 0.0412 [0.0364, 0.0461] | 0.1363 [0.1207, 0.1507] | +0.0322 | 0.00 |
| test_real | rules | 394 | 0.0546 [0.0506, 0.0587] | 0.1872 [0.1761, 0.2001] | – | – |
| test_real | llm | 394 | **0.0533** [0.0486, 0.0581] | **0.1400** [0.1283, 0.1522] | **−0.0472** | **1.00** |
| test_real | hybrid | 394 | 0.0554 [0.0512, 0.0596] | 0.1676 [0.1566, 0.1788] | −0.0196 | 1.00 |
| test_social_uci | rules | 186 | **0.0619** [0.0551, 0.0686] | 0.2255 [0.2045, 0.2457] | – | – |
| test_social_uci | llm | 186 | 0.0657 [0.0585, 0.0728] | **0.2151** [0.1953, 0.2372] | −0.0104 | 0.88 |
| test_social_uci | hybrid | 186 | 0.0662 [0.0589, 0.0731] | 0.2177 [0.1979, 0.2387] | −0.0078 | 0.90 |

`guarded` ≈ `llm` (accept rate ≥ 99.7%); omitted from the short table. Full numbers: `results/eval/run2/summary.md`.

## Verdict

1. On **primary gold** (`test_real`), run2 **llm** beats rules on WER (P=1.0) and matches/slightly beats CER.
2. On **social**, rules remain best; hybrid is better than raw llm but still behind rules.
3. Module 3 deliverable is **run2** + this table; earlier run1 / `archive/member3` are historical only.

## Module 2 link

Human audit of Claude social gold: **40/40 = 100%** agreement (`docs/module2_agreement.md`). No gold merges required.
