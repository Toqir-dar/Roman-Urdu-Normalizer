"""Score saved LLM predictions with the existing member3 evaluator and write the LLM report."""
from __future__ import annotations

import csv
from pathlib import Path


class PrecomputedNormalizer:
    """Replays saved predictions in row order, so eval_normalize can score them unchanged."""

    def __init__(self, rows: list[dict[str, str]]):
        self.rows = rows
        self.position = 0

    def normalize(self, text: str, annotations=None) -> str:
        if self.position >= len(self.rows):
            raise ValueError(f"Predictions ended at row {self.position}; gold has more rows")
        row = self.rows[self.position]
        if row["noisy"] != text:
            raise ValueError(f"Row {self.position}: prediction file is not aligned with the gold file")
        self.position += 1
        return row["predicted_normalized"]


def load_prediction_rows(path: Path) -> list[dict[str, str]]:
    """Read a predictions CSV written by predict_normalize.py."""
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def count_fallbacks(rows: list[dict[str, str]]) -> int:
    """Number of rows where the model output was replaced by the input text."""
    return sum(row.get("used_fallback") == "True" for row in rows)


def load_rule_scores(path: Path) -> dict[str, tuple[float, float]]:
    """Return {dataset: (CER, WER)} from the rule-baseline metrics file, or {} if missing."""
    if not path.exists():
        return {}
    with open(path, newline="", encoding="utf-8-sig") as file:
        return {row["dataset"]: (float(row["CER"]), float(row["WER"])) for row in csv.DictReader(file)}


def write_llm_report(results: list, rules_metrics_path: Path, report_path: Path,
                     fallbacks: dict[str, int], issues: list[str]) -> None:
    """Write REPORT.md comparing the fine-tuned model with the rule baseline, split by split."""
    rules = load_rule_scores(rules_metrics_path)
    lines = [
        "# LoRA-Finetuned Normalization Evaluation", "",
        "## Methodology", "",
        "Model: Qwen2.5-1.5B-Instruct with a QLoRA adapter. Decoding is greedy. Output is cleaned to "
        "the first non-empty line; if it is empty or much longer than the input, the input text is "
        "used instead (counted as a fallback). Scoring uses the same `member3/eval_normalize.py` "
        "code and policy as the rule baseline, so the numbers are directly comparable. Scores are "
        "micro averages per dataset and datasets are never pooled.", "",
        "## Results vs rule baseline", "",
        "Delta = fine-tuned minus rules. A negative delta means the fine-tuned model is better.", "",
        "| Dataset | Rows | LLM CER | Rules CER | Delta CER | LLM WER | Rules WER | Delta WER | Fallbacks |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for result in results:
        metrics = result.metrics()
        rule_cer, rule_wer = rules.get(result.name, (None, None))
        cells = [result.name, str(result.rows), f"{metrics['CER']:.4f}"]
        cells += [f"{rule_cer:.4f}", f"{metrics['CER'] - rule_cer:+.4f}"] if rule_cer is not None else ["n/a", "n/a"]
        cells.append(f"{metrics['WER']:.4f}")
        cells += [f"{rule_wer:.4f}", f"{metrics['WER'] - rule_wer:+.4f}"] if rule_wer is not None else ["n/a", "n/a"]
        cells.append(str(fallbacks.get(result.name, 0)))
        lines.append("| " + " | ".join(cells) + " |")
    lines += [
        "", "## Limitations", "",
        "The `test_social` gold is rule-assisted and AI-reviewed, not yet human-checked, and "
        "`test_social_uci` is an earlier draft, so those scores measure agreement with imperfect "
        "labels. The social training labels are silver. Synthetic splits (IID and OOD) are generated "
        "and are not comparable to natural text. Training loss was far below dev loss, so "
        "`test_synth_iid` in particular may look better than real-world performance.", "",
        "Token-level errors are in `error_analysis.csv`.", "",
    ]
    if issues:
        lines += ["## Data-quality notes", ""] + [f"- {issue}" for issue in issues] + [""]
    report_path.write_text("\n".join(lines), encoding="utf-8")
