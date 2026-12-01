"""QLoRA fine-tune Qwen2.5-1.5B-Instruct for Roman Urdu normalization.

Needs a CUDA GPU (Colab T4/A100 or local). Install:
  pip install -r requirements-ml.txt

Usage (from repo root):
  python scripts/train_normalize.py
  python scripts/train_normalize.py --max-train-samples 2000 --num-epochs 1   # smoke
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.model.normalize_llm import format_chat


def load_config(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def main() -> None:
    parser = argparse.ArgumentParser(description="Train LoRA normalize adapter")
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--max-train-samples", type=int, default=None)
    parser.add_argument("--max-dev-samples", type=int, default=None)
    parser.add_argument("--num-epochs", type=float, default=None)
    parser.add_argument("--learning-rate", type=float, default=None)
    parser.add_argument("--no-4bit", action="store_true", help="Disable QLoRA 4-bit load")
    args = parser.parse_args()

    try:
        import torch
        from datasets import load_dataset
        from peft import LoraConfig
        from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        from trl import SFTConfig, SFTTrainer
    except ImportError as exc:
        raise SystemExit(
            "Missing ML deps. On a CUDA machine / Colab:\n"
            "  pip install -r requirements-ml.txt\n"
            f"Detail: {exc}"
        ) from exc

    if not torch.cuda.is_available():
        raise SystemExit(
            "No CUDA GPU detected. Train on Colab/Kaggle or a CUDA machine.\n"
            "See docs/module3_lora.md"
        )

    cfg = load_config(args.config) or {}
    ncfg = cfg.get("normalize") or {}
    paths = cfg.get("paths") or {}

    model_name = ncfg.get("model_name", "Qwen/Qwen2.5-1.5B-Instruct")
    out_dir = args.output_dir or (ROOT / ncfg.get("adapter_dir", "adapters/normalize_qwen15"))
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    sft_dir = paths.get("sft_dir", "data/sft")
    train_path = ROOT / sft_dir / "normalize_train.jsonl"
    dev_path = ROOT / sft_dir / "normalize_dev.jsonl"
    if not train_path.exists():
        raise SystemExit(f"Missing {train_path}. Run: python scripts/export_sft.py")

    print(f"Base model: {model_name}")
    print(f"Train: {train_path}")
    print(f"Out:   {out_dir}")

    tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    # Ampere+ (sm_80+): bf16 AMP. T4 (sm_75): no AMP — GradScaler + QLoRA bf16 mismatch.
    major, minor = torch.cuda.get_device_capability()
    use_bf16 = major >= 8
    use_fp16 = False  # avoid GradScaler path with 4-bit/QLoRA on Colab T4
    compute_dtype = torch.bfloat16 if use_bf16 else torch.float16
    print(
        f"GPU compute capability: {major}.{minor} → "
        f"bf16={use_bf16} fp16={use_fp16} compute={compute_dtype}"
    )

    load_in_4bit = bool(ncfg.get("load_in_4bit", True)) and not args.no_4bit
    model_kwargs: dict = {"trust_remote_code": True, "device_map": "auto"}
    if load_in_4bit:
        model_kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=compute_dtype,
            bnb_4bit_use_double_quant=True,
            bnb_4bit_quant_type="nf4",
        )
    else:
        model_kwargs["torch_dtype"] = compute_dtype

    model = AutoModelForCausalLM.from_pretrained(model_name, **model_kwargs)
    model.config.use_cache = False
    if load_in_4bit:
        from peft import prepare_model_for_kbit_training

        model = prepare_model_for_kbit_training(model)

    # Keep trainable weights in fp32 so AMP/scaler never sees bf16 grads on T4.
    if not use_bf16:
        for name, param in model.named_parameters():
            if param.requires_grad and param.dtype != torch.float32:
                param.data = param.data.to(torch.float32)

    data_files = {"train": str(train_path), "validation": str(dev_path)}
    ds = load_dataset("json", data_files=data_files)
    if args.max_train_samples:
        ds["train"] = ds["train"].select(range(min(args.max_train_samples, len(ds["train"]))))
    if args.max_dev_samples:
        n = min(args.max_dev_samples, len(ds["validation"]))
        ds["validation"] = ds["validation"].select(range(n))

    def to_text(example: dict) -> dict:
        text = format_chat(
            tokenizer,
            example["input"],
            example["output"],
            add_generation_prompt=False,
        )
        return {"text": text}

    ds = ds.map(to_text, remove_columns=ds["train"].column_names)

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

    epochs = float(args.num_epochs if args.num_epochs is not None else ncfg.get("num_epochs", 3))
    lr = float(args.learning_rate if args.learning_rate is not None else ncfg.get("learning_rate", 2e-4))
    max_seq = int(ncfg.get("max_seq_length", 512))
    batch = int(ncfg.get("per_device_train_batch_size", 4))
    accum = int(ncfg.get("gradient_accumulation_steps", 4))

    # Build kwargs compatible across TRL versions (warmup_ratio / max_seq_length removed in newer TRL).
    import inspect

    sft_kwargs: dict = {
        "output_dir": str(out_dir),
        "num_train_epochs": epochs,
        "learning_rate": lr,
        "per_device_train_batch_size": batch,
        "per_device_eval_batch_size": batch,
        "gradient_accumulation_steps": accum,
        "logging_steps": 20,
        "save_strategy": "epoch",
        "load_best_model_at_end": True,
        "metric_for_best_model": "eval_loss",
        "greater_is_better": False,
        "bf16": use_bf16,
        "fp16": use_fp16,
        "lr_scheduler_type": "cosine",
        "dataset_text_field": "text",
        "report_to": "none",
        "seed": int(cfg.get("sft", {}).get("seed", 2026)),
    }
    sft_params = set(inspect.signature(SFTConfig.__init__).parameters)
    if "eval_strategy" in sft_params:
        sft_kwargs["eval_strategy"] = "epoch"
    elif "evaluation_strategy" in sft_params:
        sft_kwargs["evaluation_strategy"] = "epoch"
    if "warmup_steps" in sft_params:
        # Newer TRL/transformers: float < 1 is treated as a ratio of total steps
        sft_kwargs["warmup_steps"] = 0.03
    elif "warmup_ratio" in sft_params:
        sft_kwargs["warmup_ratio"] = 0.03
    if "max_length" in sft_params:
        sft_kwargs["max_length"] = max_seq
    elif "max_seq_length" in sft_params:
        sft_kwargs["max_seq_length"] = max_seq

    sft_args = SFTConfig(**{k: v for k, v in sft_kwargs.items() if k in sft_params or k == "output_dir"})

    trainer_kwargs: dict = {
        "model": model,
        "args": sft_args,
        "train_dataset": ds["train"],
        "eval_dataset": ds["validation"],
        "peft_config": lora,
    }
    trainer_params = set(inspect.signature(SFTTrainer.__init__).parameters)
    if "processing_class" in trainer_params:
        trainer_kwargs["processing_class"] = tokenizer
    elif "tokenizer" in trainer_params:
        trainer_kwargs["tokenizer"] = tokenizer

    trainer = SFTTrainer(**trainer_kwargs)

    trainer.train()
    trainer.save_model(str(out_dir))
    tokenizer.save_pretrained(str(out_dir))

    meta = {
        "base_model": model_name,
        "adapter_dir": str(out_dir.as_posix()),
        "lora_rank": ncfg.get("lora_rank", 32),
        "lora_alpha": ncfg.get("lora_alpha", 64),
        "learning_rate": lr,
        "num_epochs": epochs,
        "train_rows": len(ds["train"]),
        "dev_rows": len(ds["validation"]),
        "load_in_4bit": load_in_4bit,
    }
    (out_dir / "normalize_meta.json").write_text(
        json.dumps(meta, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Saved adapter -> {out_dir}")
    print("Infer: python scripts/infer_normalize.py \"mujhy kl ghr jana h\"")


if __name__ == "__main__":
    main()
