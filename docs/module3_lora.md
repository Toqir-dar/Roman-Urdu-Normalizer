# Module 3 — LoRA normalize (Person 3)

Fine-tune **Qwen2.5-1.5B-Instruct** with **QLoRA** so noisy Roman Urdu → project spelling.

This machine may have **no GPU**. Train on **Google Colab** (T4) or any CUDA box.

## Already prepared

- SFT data: `data/sft/normalize_train.jsonl` (~40k), `normalize_dev.jsonl` (~4.8k)
- Config: `configs/default.yaml`
- Code: `src/model/normalize_llm.py`, `scripts/train_normalize.py`, `infer_normalize.py`, `eval_normalize.py`

## Colab / CUDA setup

```bash
# 1) clone or upload the repo, cd to root
pip install -r requirements-ml.txt

# 2) (optional) regenerate SFT
python scripts/export_sft.py

# 3) train (~1–3h on T4 depending on epochs)
python scripts/train_normalize.py

# smoke (fast):
python scripts/train_normalize.py --max-train-samples 2000 --max-dev-samples 200 --num-epochs 1
```

Adapter lands in `adapters/normalize_qwen15/` (gitignored).

## Infer & eval

```bash
python scripts/infer_normalize.py "mujhy kl ghr jana h"

python scripts/eval_normalize.py --backend both --split test_social --split test_real
```

## Handoff checklist

- [ ] Adapter folder exists with `adapter_model.safetensors` (or `.bin`) + `normalize_meta.json`
- [ ] `infer_normalize.py` prints a normalized sentence
- [ ] Table: split × rules CER/WER × LLM CER/WER (from `eval_normalize.py`)

## Notes

- Instruction text must stay identical to SFT (`NORMALIZE_INSTRUCTION` in `src/model/normalize_llm.py`).
- Keep English / names; model is told this in the system prompt.
- Module 5 will reuse generation scores for confidence; inference API already has `mean_logprob` placeholder.
