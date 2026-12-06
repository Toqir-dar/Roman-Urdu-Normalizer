"""Tokenize chat SFT examples with loss on the assistant answer only."""
from __future__ import annotations

import json
from pathlib import Path

from torch.utils.data import Dataset

IGNORE_INDEX = -100


class AnswerOnlyDataset(Dataset):
    """Tokenized examples whose labels mask everything except the assistant answer."""

    def __init__(self, path: Path, tokenizer, max_seq_len: int, max_examples: int | None = None):
        with open(path, encoding="utf-8") as file:
            rows = [json.loads(line) for line in file if line.strip()]
        if max_examples:
            rows = rows[:max_examples]
        self.truncated = 0
        self.items = [self._encode(row["messages"], tokenizer, max_seq_len) for row in rows]

    def _encode(self, messages: list[dict], tokenizer, max_seq_len: int) -> dict:
        """Return input_ids, attention_mask and labels for one example."""
        prompt_text = tokenizer.apply_chat_template(
            messages[:-1], tokenize=False, add_generation_prompt=True
        )
        prompt_ids = tokenizer(prompt_text, add_special_tokens=False)["input_ids"]
        answer_ids = tokenizer(
            messages[-1]["content"] + tokenizer.eos_token, add_special_tokens=False
        )["input_ids"]

        input_ids = prompt_ids + answer_ids
        labels = [IGNORE_INDEX] * len(prompt_ids) + answer_ids
        if len(input_ids) > max_seq_len:
            self.truncated += 1
            input_ids, labels = input_ids[:max_seq_len], labels[:max_seq_len]
        return {"input_ids": input_ids, "attention_mask": [1] * len(input_ids), "labels": labels}

    def __len__(self) -> int:
        return len(self.items)

    def __getitem__(self, index: int) -> dict:
        return self.items[index]
