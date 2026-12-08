"""Load the base model plus LoRA adapter and normalize text with greedy decoding."""
from __future__ import annotations

import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

from src.data.sft_export import SYSTEM_PROMPT
from src.model.inference_utils import clean_output, length_sorted_batches


def load_normalizer(model_name: str, adapter_path: str):
    """Load the 4-bit base model, attach the adapter, and return (model, tokenizer)."""
    tokenizer = AutoTokenizer.from_pretrained(model_name, padding_side="left")
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    quantization = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.float16,
    )
    base_model = AutoModelForCausalLM.from_pretrained(
        model_name, quantization_config=quantization, torch_dtype=torch.float16, device_map={"": 0}
    )
    model = PeftModel.from_pretrained(base_model, adapter_path)
    model.eval()
    return model, tokenizer


def build_prompt(tokenizer, noisy_text: str) -> str:
    """Render the same system + user prompt that was used for training."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": noisy_text},
    ]
    return tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)


@torch.no_grad()
def generate_batch(model, tokenizer, noisy_texts: list[str], max_new_tokens: int) -> list[str]:
    """Greedy-decode one batch and return only the newly generated text."""
    prompts = [build_prompt(tokenizer, text) for text in noisy_texts]
    inputs = tokenizer(prompts, return_tensors="pt", padding=True, add_special_tokens=False)
    inputs = inputs.to(model.device)
    longest_input = max(len(ids) for ids in tokenizer(noisy_texts, add_special_tokens=False)["input_ids"])
    output_ids = model.generate(
        **inputs,
        do_sample=False,
        max_new_tokens=min(max_new_tokens, 2 * longest_input + 16),
        pad_token_id=tokenizer.pad_token_id,
    )
    new_tokens = output_ids[:, inputs["input_ids"].shape[1]:]
    return tokenizer.batch_decode(new_tokens, skip_special_tokens=True)


def normalize_texts(model, tokenizer, noisy_texts: list[str], batch_size: int,
                    max_new_tokens: int) -> list[tuple[str, bool]]:
    """Normalize every text; returns (normalized_text, used_fallback) in input order."""
    results: list[tuple[str, bool]] = [("", False)] * len(noisy_texts)
    batches = length_sorted_batches(noisy_texts, batch_size)
    for number, indices in enumerate(batches, 1):
        generated = generate_batch(model, tokenizer, [noisy_texts[i] for i in indices], max_new_tokens)
        for index, text in zip(indices, generated):
            results[index] = clean_output(text, noisy_texts[index])
        if number % 10 == 0 or number == len(batches):
            print(f"  batch {number}/{len(batches)}", flush=True)
    return results
