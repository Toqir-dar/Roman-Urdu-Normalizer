"""Build a 4-bit base model with a LoRA adapter and train it."""
from __future__ import annotations

from pathlib import Path

import torch
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import (
    AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig,
    DataCollatorForSeq2Seq, EarlyStoppingCallback, Trainer, TrainingArguments,
)
from transformers.trainer_utils import get_last_checkpoint

from src.model.sft_dataset import IGNORE_INDEX, AnswerOnlyDataset


def load_tokenizer(model_name: str):
    """Load the tokenizer and make sure a pad token exists."""
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    return tokenizer


def load_lora_model(model_name: str, lora_config: dict):
    """Load the base model in 4-bit NF4 (fp16 compute, T4-safe) and attach LoRA."""
    quantization = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.float16,
    )
    model = AutoModelForCausalLM.from_pretrained(
        model_name, quantization_config=quantization, torch_dtype=torch.float16, device_map={"": 0}
    )
    model.config.use_cache = False
    model = prepare_model_for_kbit_training(
        model, use_gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False},
    )
    peft_config = LoraConfig(
        r=lora_config["rank"],
        lora_alpha=lora_config["alpha"],
        lora_dropout=lora_config["dropout"],
        target_modules=lora_config["target_modules"],
        task_type="CAUSAL_LM",
    )
    model = get_peft_model(model, peft_config)
    model.print_trainable_parameters()
    return model


def train(config: dict, resume: bool) -> None:
    """Run LoRA fine-tuning, save checkpoints to output_dir, and save the final adapter."""
    settings = config["training"]
    output_dir = Path(config["output_dir"])
    tokenizer = load_tokenizer(config["model_name"])

    train_data = AnswerOnlyDataset(
        Path(config["train_path"]), tokenizer, config["max_seq_len"], config.get("max_train_examples")
    )
    dev_data = AnswerOnlyDataset(Path(config["dev_path"]), tokenizer, config["max_seq_len"])
    print(f"train={len(train_data)} (truncated {train_data.truncated}), "
          f"dev={len(dev_data)} (truncated {dev_data.truncated})")

    model = load_lora_model(config["model_name"], config["lora"])
    arguments = TrainingArguments(
        output_dir=str(output_dir),
        num_train_epochs=settings["epochs"],
        max_steps=settings["max_steps"],
        learning_rate=settings["learning_rate"],
        lr_scheduler_type="cosine",
        warmup_ratio=settings["warmup_ratio"],
        per_device_train_batch_size=settings["per_device_batch_size"],
        per_device_eval_batch_size=settings["per_device_batch_size"],
        gradient_accumulation_steps=settings["gradient_accumulation_steps"],
        fp16=True,
        optim="paged_adamw_8bit",
        eval_strategy="steps",
        eval_steps=settings["eval_steps"],
        save_strategy="steps",
        save_steps=settings["save_steps"],
        save_total_limit=2,
        load_best_model_at_end=True,
        metric_for_best_model="eval_loss",
        greater_is_better=False,
        logging_steps=settings["logging_steps"],
        seed=config["seed"],
        report_to="none",
        disable_tqdm=True,
    )
    trainer = Trainer(
        model=model,
        args=arguments,
        train_dataset=train_data,
        eval_dataset=dev_data,
        data_collator=DataCollatorForSeq2Seq(
            tokenizer, padding=True, label_pad_token_id=IGNORE_INDEX
        ),
        callbacks=[EarlyStoppingCallback(settings["early_stopping_patience"])],
    )

    last_checkpoint = get_last_checkpoint(str(output_dir)) if resume and output_dir.exists() else None
    trainer.train(resume_from_checkpoint=last_checkpoint)

    final_dir = output_dir / "final_adapter"
    trainer.model.save_pretrained(final_dir)
    tokenizer.save_pretrained(final_dir)
    print(f"Saved adapter to {final_dir}")
