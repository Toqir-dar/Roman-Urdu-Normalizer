"""QLoRA normalizer: noisy Roman Urdu → canonical Roman Urdu (Module 3)."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

NORMALIZE_INSTRUCTION = (
    "Normalize noisy Roman Urdu to the project standard spelling. "
    "Keep English words and names unchanged. Output only the normalized sentence."
)


@dataclass(frozen=True)
class LlmNormalizeResult:
    noisy_text: str
    normalized_text: str
    mean_logprob: float | None = None


def build_messages(noisy_text: str, gold: str | None = None) -> list[dict[str, str]]:
    """Chat messages for Qwen-style instruct models."""
    messages = [
        {"role": "system", "content": NORMALIZE_INSTRUCTION},
        {"role": "user", "content": noisy_text.strip()},
    ]
    if gold is not None:
        messages.append({"role": "assistant", "content": gold.strip()})
    return messages


def format_chat(
    tokenizer: Any,
    noisy_text: str,
    gold: str | None = None,
    *,
    add_generation_prompt: bool = False,
) -> str:
    """Apply the tokenizer chat template."""
    messages = build_messages(noisy_text, gold)
    return tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=add_generation_prompt or gold is None,
    )


def _clean_generation(text: str) -> str:
    text = (text or "").strip()
    # Drop accidental chat markers / multi-line spills
    for marker in ("<|im_end|>", "<|endoftext|>", "</s>"):
        if marker in text:
            text = text.split(marker)[0].strip()
    first = text.splitlines()[0].strip() if text else ""
    return first


class LlmNormalizer:
    """Inference wrapper for the fine-tuned normalize adapter."""

    def __init__(
        self,
        model: Any,
        tokenizer: Any,
        *,
        max_new_tokens: int = 128,
        device: str | None = None,
    ) -> None:
        self.model = model
        self.tokenizer = tokenizer
        self.max_new_tokens = max_new_tokens
        self.device = device

    @classmethod
    def from_pretrained(
        cls,
        adapter_dir: str | Path,
        *,
        base_model: str | None = None,
        max_new_tokens: int = 128,
        load_in_4bit: bool = True,
    ) -> "LlmNormalizer":
        """Load base model + LoRA adapter from `adapters/normalize_qwen15` (or similar)."""
        try:
            import torch
            from peft import PeftModel
            from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        except ImportError as exc:
            raise ImportError(
                "Module 3 needs torch/transformers/peft. "
                "Install with: pip install -r requirements-ml.txt"
            ) from exc

        adapter_path = Path(adapter_dir)
        if not adapter_path.exists():
            raise FileNotFoundError(
                f"Adapter not found: {adapter_path}. "
                "Train first: python scripts/train_normalize.py"
            )

        meta_path = adapter_path / "normalize_meta.json"
        meta: dict[str, Any] = {}
        if meta_path.exists():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        model_name = base_model or meta.get("base_model") or "Qwen/Qwen2.5-1.5B-Instruct"

        tokenizer = AutoTokenizer.from_pretrained(adapter_path, trust_remote_code=True)
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token

        use_cuda = torch.cuda.is_available()
        kwargs: dict[str, Any] = {"trust_remote_code": True}
        if use_cuda and load_in_4bit:
            kwargs["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_compute_dtype=torch.bfloat16,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_quant_type="nf4",
            )
            kwargs["device_map"] = "auto"
        elif use_cuda:
            kwargs["torch_dtype"] = torch.bfloat16
            kwargs["device_map"] = "auto"
        else:
            kwargs["torch_dtype"] = torch.float32

        base = AutoModelForCausalLM.from_pretrained(model_name, **kwargs)
        model = PeftModel.from_pretrained(base, str(adapter_path))
        if not use_cuda:
            model = model.to("cpu")
        model.eval()

        param_device = next(model.parameters()).device
        return cls(
            model,
            tokenizer,
            max_new_tokens=max_new_tokens,
            device=str(param_device),
        )

    def _resolve_device(self):
        import torch

        if self.device is not None:
            return torch.device(self.device)
        try:
            return next(self.model.parameters()).device
        except StopIteration:
            return torch.device("cpu")

    def normalize(self, noisy_text: str) -> LlmNormalizeResult:
        import torch

        prompt = format_chat(
            self.tokenizer,
            noisy_text,
            add_generation_prompt=True,
        )
        device = self._resolve_device()
        inputs = self.tokenizer(prompt, return_tensors="pt")
        inputs = {k: v.to(device) for k, v in inputs.items()}

        with torch.no_grad():
            out = self.model.generate(
                **inputs,
                max_new_tokens=self.max_new_tokens,
                do_sample=False,
                pad_token_id=self.tokenizer.pad_token_id,
                eos_token_id=self.tokenizer.eos_token_id,
            )

        prompt_len = inputs["input_ids"].shape[1]
        gen_ids = out[0, prompt_len:]
        text = _clean_generation(self.tokenizer.decode(gen_ids, skip_special_tokens=True))
        return LlmNormalizeResult(noisy_text=noisy_text, normalized_text=text)
