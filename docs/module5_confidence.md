# Module 5 — Confidence / abstain

## Why

A normalizer can make a sentence worse (over-correct `ghr` → `ghari`, rewrite English, invent words). Module 5 **withholds** a change when confidence is low, instead of always emitting the proposed spelling.

Related-work framing: selective prediction / calibration — bad normalizations should not poison later sentiment F1 (Module 7).

## What it does

After normalize + LID + EN/NE protect:

1. Score every token in `[0, 1]`.
2. If confidence `< threshold` **or** LID is `EN`/`NE`, keep the **noisy** spelling.
3. If mean UR confidence is below the threshold, **abstain the whole sentence** back to the original noisy text.

Default threshold: `0.5` (`configs/default.yaml`). `scripts/eval_confidence.py` retunes it on `dev` (lowest WER; ties keep the higher τ) unless `--no-tune`.

## How scores are built

| Signal | Where |
|---|---|
| Rule `how` (`canon`, `fuzzy`, `unknown`, …) | `src/confidence/score.py` |
| LID probability | Module 4 tags on the pipeline output |
| LLM `mean_logprob` → `exp()` | `src/model/normalize_llm.py` |
| Rule vs LLM/hybrid spelling agreement | optional; disagreement lowers trust |
| Noisy vs proposed spelling similarity | down-weights wild untrusted rewrites |

Rules/hybrid score the normalizer token list, so splits such as `hojaiga` → `ho jayega` stay aligned. LLM/guarded outputs are span-aligned to the noisy tokens.

Gate itself: [`src/confidence/gate.py`](../src/confidence/gate.py).  
Apply to a sentence: [`src/confidence/apply.py`](../src/confidence/apply.py).

## Try it

```bash
python scripts/infer_normalize.py "mujhy kl ghr jana h please Nawaz" --backend rules
python scripts/eval_confidence.py --backend rules --split test_social --split test_real
```

Eval reports CER/WER before vs after the gate, token ECE, abstain rate, and keep-original rate.  
Pipeline stage name: `confidence:gate`.  
Calibration helper: [`src/eval/calibration.py`](../src/eval/calibration.py).

## Results (rules backend, τ = 0.50)

Tuned on `dev`: τ ∈ {0.30, 0.40, 0.50} share WER 0.2235, so the default **0.50** is kept. ECE is token-level on proposed UR spellings vs gold (independent of τ).

| split | n | CER before | CER after | WER before | WER after | ECE | abstain% | keep% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| test_social | 297 | 0.0314 | 0.0317 | 0.1006 | 0.1014 | 0.0501 | 0.0 | 7.1 |
| test_real | 394 | 0.0659 | 0.0659 | 0.2279 | 0.2279 | 0.0916 | 0.0 | 8.5 |
| dev | 4831 | 0.0628 | 0.0628 | 0.2235 | 0.2235 | 0.1461 | 0.0 | 18.7 |

On this CPU rules path the gate almost never changes Dakshina (`test_real`). Social WER moves slightly because `elongation-unknown` collapses (`yyy` → `y`) fall below 0.50 and the noisy spelling is kept. Keep% includes EN/NE tokens, which the gate always leaves in the original form. Sentence abstain did not fire on these splits (mean UR confidence stayed above 0.50).
