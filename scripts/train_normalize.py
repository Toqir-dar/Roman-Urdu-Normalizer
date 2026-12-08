"""QLoRA fine-tune Qwen2.5-1.5B-Instruct for Roman Urdu normalization (run 2).

Changes vs run 1 (docs/module3_first_finetune_results.pdf):
- loss on the answer only (prompt tokens masked with -100), not on system prompt + input
- plain transformers.Trainer + own tokenization (no TRL: its API changed across versions)
- eval/save every `eval_steps` on the real-data dev set, early stopping, best checkpoint kept
- single GPU (T4 x2 on Kaggle would otherwise split the model across both cards)
- loss curves saved to <out>/train_log.json

Needs a CUDA GPU (Colab/Kaggle T4 or local). Install:
  pip install -r requirements-ml.txt

Usage (from repo root):
  python scripts/export_sft.py                    # build data/sft (run-2 mix)
  python scripts/train_normalize.py
  python scripts/train_normalize.py --max-train-samples 2000 --max-dev-samples 200 --num-epochs 1   # smoke
  python scripts/train_normalize.py --resume      # continue from the last checkpoint in the output dir
"""

from __future__ import annotations

import argparse
import inspect
import json
import os
import random
import sys
import time
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import read_jsonl
from src.model.normalize_llm import build_training_features


def load_config(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def tokenize_rows(
    tokenizer: Any,
    rows: list[dict[str, Any]],
    *,
    max_length: int,
    answer_only: bool,
) -> tuple[list[dict[str, list[int]]], int]:
    feats, skipped = [], 0
    for row in rows:
        f = build_training_features(tokenizer, row["input"], row["output"], max_length=max_length)
        if f is None:
            skipped += 1
            continue
        if not answer_only:  # run-1 behaviour, kept for ablation
            f["labels"] = list(f["input_ids"])
        feats.append(f)
    return feats, skipped


class PadCollator:
    """Right-pad a batch; labels padded with -100."""

    def __init__(self, pad_token_id: int) -> None:
        self.pad_token_id = pad_token_id

    def __call__(self, batch: list[dict[str, list[int]]]) -> dict[str, Any]:
        import torch

        n = max(len(b["input_ids"]) for b in batch)

        def pad(key: str, value: int) -> Any:
            return torch.tensor([b[key] + [value] * (n - len(b[key])) for b in batch], dtype=torch.long)

        return {
            "input_ids": pad("input_ids", self.pad_token_id),
            "attention_mask": pad("attention_mask", 0),
            "labels": pad("labels", -100),
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Train LoRA normalize adapter")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--model-name", default=None, help="Override base model (name or local path)")
    parser.add_argument("--max-train-samples", type=int, default=None)
    parser.add_argument("--max-dev-samples", type=int, default=None)
    parser.add_argument("--num-epochs", type=float, default=None)
    parser.add_argument("--learning-rate", type=float, default=None)
    parser.add_argument("--max-steps", type=int, default=-1, help="Stop after N optimizer steps (smoke)")
    parser.add_argument("--no-4bit", action="store_true", help="Disable QLoRA 4-bit load")
    parser.add_argument("--resume", action="store_true", help="Resume from last checkpoint in output dir")
    parser.add_argument("--cpu-debug", action="store_true",
                        help="Allow CPU (fp32, no 4-bit) — for testing the script with a tiny model only")
    args = parser.parse_args()

    # One GPU: a 4-bit 1.5B model fits on one T4; splitting across T4 x2 only adds transfer time.
    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "0")

    try:
        import torch
        from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
        from transformers import (
            AutoModelForCausalLM,
            AutoTokenizer,
            BitsAndBytesConfig,
            EarlyStoppingCallback,
            Trainer,
            TrainingArguments,
        )
    except ImportError as exc:
        raise SystemExit(
            "Missing ML deps. On a CUDA machine / Colab:\n"
            "  pip install -r requirements-ml.txt\n"
            f"Detail: {exc}"
        ) from exc

    on_gpu = torch.cuda.is_available()
    if not on_gpu and not args.cpu_debug:
        raise SystemExit(
            "No CUDA GPU detected. Train on Colab/Kaggle or a CUDA machine.\n"
            "See docs/module3_lora.md"
        )

    cfg = load_config(args.config)
    ncfg = cfg.get("normalize") or {}
    paths = cfg.get("paths") or {}
    seed = int((cfg.get("sft") or {}).get("seed", 2026))

    model_name = args.model_name or ncfg.get("model_name", "Qwen/Qwen2.5-1.5B-Instruct")
    out_dir = Path(args.output_dir or (ROOT / ncfg.get("adapter_dir", "adapters/normalize_qwen15_run2")))
    out_dir.mkdir(parents=True, exist_ok=True)

    sft_dir = ROOT / paths.get("sft_dir", "data/sft")
    train_path = sft_dir / "normalize_train.jsonl"
    dev_path = sft_dir / "normalize_dev.jsonl"
    if not train_path.exists():
        raise SystemExit(f"Missing {train_path}. Run: python scripts/export_sft.py")

    print(f"Base model: {model_name}")
    print(f"Train: {train_path}")
    print(f"Dev:   {dev_path}")
    print(f"Out:   {out_dir}")

    # ---------------------------------------------------------------- data
    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    train_rows = list(read_jsonl(train_path))
    dev_rows = list(read_jsonl(dev_path))
    rng = random.Random(seed)
    if args.max_train_samples and args.max_train_samples < len(train_rows):
        train_rows = rng.sample(train_rows, args.max_train_samples)
    if args.max_dev_samples and args.max_dev_samples < len(dev_rows):
        dev_rows = rng.sample(dev_rows, args.max_dev_samples)

    max_len = int(ncfg.get("max_seq_length", 384))
    answer_only = bool(ncfg.get("answer_only_loss", True))
    train_ds, skip_tr = tokenize_rows(tokenizer, train_rows, max_length=max_len, answer_only=answer_only)
    dev_ds, skip_dev = tokenize_rows(tokenizer, dev_rows, max_length=max_len, answer_only=answer_only)
    n_lab = sum(sum(1 for x in f["labels"] if x != -100) for f in train_ds)
    n_tok = sum(len(f["input_ids"]) for f in train_ds)
    print(f"Train rows: {len(train_ds)} (skipped {skip_tr} > {max_len} tokens) · "
          f"dev rows: {len(dev_ds)} (skipped {skip_dev})")
    print(f"Loss on {n_lab:,} of {n_tok:,} train tokens ({n_lab / max(n_tok, 1):.0%}); answer_only={answer_only}")

    # ---------------------------------------------------------------- model
    if on_gpu:
        major, minor = torch.cuda.get_device_capability()
        use_bf16 = major >= 8
        compute_dtype = torch.bfloat16 if use_bf16 else torch.float16
        print(f"GPU {torch.cuda.get_device_name(0)} sm_{major}{minor} → bf16={use_bf16}, compute={compute_dtype}")
    else:
        use_bf16, compute_dtype = False, torch.float32
        print("CPU debug mode (fp32, no 4-bit)")

    load_in_4bit = bool(ncfg.get("load_in_4bit", True)) and not args.no_4bit and on_gpu
    model_kwargs: dict[str, Any] = {"trust_remote_code": True}
    if on_gpu:
        model_kwargs["device_map"] = {"": 0}
    if load_in_4bit:
        model_kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=compute_dtype,
            bnb_4bit_use_double_quant=True,
            bnb_4bit_quant_type="nf4",
        )
    else:
        model_kwargs["torch_dtype"] = compute_dtype if on_gpu else torch.float32

    model = AutoModelForCausalLM.from_pretrained(model_name, **model_kwargs)
    model.config.use_cache = False
    grad_ckpt = bool(ncfg.get("gradient_checkpointing", False))
    if load_in_4bit:
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=grad_ckpt)
    elif grad_ckpt:
        model.gradient_checkpointing_enable()
        model.enable_input_require_grads()

    lora = LoraConfig(
        r=int(ncfg.get("lora_rank", 32)),
        lora_alpha=int(ncfg.get("lora_alpha", 64)),
        lora_dropout=float(ncfg.get("lora_dropout", 0.1)),
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=ncfg.get(
            "lora_target_modules",
            ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
        ),
    )
    model = get_peft_model(model, lora)
    # T4 (no bf16): keep trainable LoRA weights in fp32 and run without AMP (run-1 fix that worked)
    if not use_bf16:
        for _, p in model.named_parameters():
            if p.requires_grad and p.dtype != torch.float32:
                p.data = p.data.to(torch.float32)
    model.print_trainable_parameters()

    # ---------------------------------------------------------------- trainer
    epochs = float(args.num_epochs if args.num_epochs is not None else ncfg.get("num_epochs", 2))
    lr = float(args.learning_rate if args.learning_rate is not None else ncfg.get("learning_rate", 1e-4))
    eval_steps = int(ncfg.get("eval_steps", 250))
    warmup = float(ncfg.get("warmup_ratio", 0.03))

    ta_params = set(inspect.signature(TrainingArguments.__init__).parameters)
    ta: dict[str, Any] = {
        "output_dir": str(out_dir),
        "num_train_epochs": epochs,
        "max_steps": args.max_steps,
        "learning_rate": lr,
        "lr_scheduler_type": "cosine",
        "per_device_train_batch_size": int(ncfg.get("per_device_train_batch_size", 8)),
        "per_device_eval_batch_size": int(ncfg.get("per_device_eval_batch_size", 16)),
        "gradient_accumulation_steps": int(ncfg.get("gradient_accumulation_steps", 2)),
        "logging_steps": int(ncfg.get("logging_steps", 25)),
        "eval_steps": eval_steps,
        "save_strategy": "steps",
        "save_steps": int(ncfg.get("save_steps", eval_steps)),
        "save_total_limit": 3,
        "load_best_model_at_end": True,
        "metric_for_best_model": "eval_loss",
        "greater_is_better": False,
        "bf16": use_bf16,
        "fp16": False,  # GradScaler + 4-bit on T4 failed in run 1
        "gradient_checkpointing": grad_ckpt,
        "report_to": "none",
        "seed": seed,
        "remove_unused_columns": False,
        "dataloader_num_workers": 0,
    }
    if "eval_strategy" in ta_params:
        ta["eval_strategy"] = "steps"
    else:
        ta["evaluation_strategy"] = "steps"
    if "warmup_ratio" in ta_params:
        ta["warmup_ratio"] = warmup
    else:
        ta["warmup_steps"] = warmup  # float in [0, 1) = ratio in newer transformers
    if not on_gpu and "use_cpu" in ta_params:
        ta["use_cpu"] = True
    training_args = TrainingArguments(**{k: v for k, v in ta.items() if k in ta_params})

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_ds,
        eval_dataset=dev_ds,
        data_collator=PadCollator(tokenizer.pad_token_id),
        callbacks=[EarlyStoppingCallback(early_stopping_patience=int(ncfg.get("early_stopping_patience", 4)))],
    )

    resume = None
    if args.resume:
        ckpts = sorted(out_dir.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[-1]))
        resume = str(ckpts[-1]) if ckpts else None
        print(f"Resume from: {resume}")

    t0 = time.time()
    trainer.train(resume_from_checkpoint=resume)
    elapsed = time.time() - t0

    # best checkpoint is loaded (load_best_model_at_end) → save it as the adapter
    trainer.save_model(str(out_dir))
    tokenizer.save_pretrained(str(out_dir))
    (out_dir / "train_log.json").write_text(
        json.dumps(trainer.state.log_history, indent=2) + "\n", encoding="utf-8"
    )

    meta = {
        "base_model": model_name,
        "adapter_dir": str(out_dir.as_posix()),
        "lora_rank": ncfg.get("lora_rank", 32),
        "lora_alpha": ncfg.get("lora_alpha", 64),
        "learning_rate": lr,
        "num_epochs": epochs,
        "answer_only_loss": answer_only,
        "train_rows": len(train_ds),
        "dev_rows": len(dev_ds),
        "load_in_4bit": load_in_4bit,
        "best_checkpoint": trainer.state.best_model_checkpoint,
        "best_eval_loss": trainer.state.best_metric,
        "global_step": trainer.state.global_step,
        "train_minutes": round(elapsed / 60, 1),
    }
    (out_dir / "normalize_meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(meta, indent=2))
    print(f"Saved best adapter -> {out_dir}")
    print(f'Infer: python scripts/infer_normalize.py "mujhy kl ghr jana h" --adapter {out_dir}')


if __name__ == "__main__":
    main()
