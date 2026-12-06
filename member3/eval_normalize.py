"""Evaluation utilities for the Member 3 rule-based normalizer."""
from __future__ import annotations

import csv
import difflib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Iterator

from member3.rule_baseline import RuleBasedNormalizer

WORD_RE = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)*", re.UNICODE)
EXPECTED_ROWS = {"test_social": 297, "test_social_uci": 186, "test_real": 394,
                 "test_synth_iid": 2000, "test_synth_ood": 11755}


def metric_text(text: str) -> str:
    """Comparison policy: Unicode NFC, lowercase, and collapse all whitespace runs."""
    import unicodedata
    return " ".join(unicodedata.normalize("NFC", text).lower().split())


def levenshtein(left: list[str] | str, right: list[str] | str) -> int:
    """Return Levenshtein distance using a memory-efficient dynamic program."""
    if len(left) < len(right):
        left, right = right, left
    previous = list(range(len(right) + 1))
    for i, a in enumerate(left, 1):
        current = [i]
        for j, b in enumerate(right, 1):
            current.append(min(current[-1] + 1, previous[j] + 1,
                               previous[j - 1] + (a != b)))
        previous = current
    return previous[-1]


def cer_counts(prediction: str, reference: str) -> tuple[int, int]:
    ref, pred = metric_text(reference), metric_text(prediction)
    return levenshtein(pred, ref), len(ref)


def wer_counts(prediction: str, reference: str) -> tuple[int, int]:
    ref, pred = metric_text(reference), metric_text(prediction)
    ref_words, pred_words = ref.split(), pred.split()
    return levenshtein(pred_words, ref_words), len(ref_words)


def rate(edits: int, units: int) -> float:
    """Empty-reference policy: zero edits -> 0.0; edits against empty -> edits as rate."""
    return edits / units if units else (0.0 if edits == 0 else float(edits))


def load_jsonl(path: str | Path) -> tuple[list[dict[str, Any]], list[str]]:
    """Load valid object records and return nonfatal line-level data issues."""
    records: list[dict[str, Any]] = []
    issues: list[str] = []
    with Path(path).open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                issues.append(f"line {line_no}: blank record")
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                issues.append(f"line {line_no}: invalid JSON ({exc.msg})")
                continue
            if not isinstance(record, dict):
                issues.append(f"line {line_no}: record is not an object")
                continue
            if not isinstance(record.get("noisy"), str) or not isinstance(record.get("normalized"), str):
                issues.append(f"line {line_no}: missing string noisy/normalized field")
                continue
            if not record["noisy"].strip() or not record["normalized"].strip():
                issues.append(f"line {line_no}: empty noisy or normalized text")
            records.append(record)
    return records, issues


def annotations_for(record: dict[str, Any]) -> list[dict[str, Any]] | None:
    """Align available v4 token labels to the normalizer's word-only annotation API."""
    token_rows = record.get("tokens")
    if not isinstance(token_rows, list):
        return None
    words = list(WORD_RE.finditer(record["noisy"]))
    out: list[dict[str, Any]] = [{} for _ in words]
    cursor = 0
    for wi, match in enumerate(words):
        needle = match.group().lower()
        found = None
        for j in range(cursor, len(token_rows)):
            item = token_rows[j]
            if isinstance(item, dict) and str(item.get("noisy", "")).lower() == needle:
                found = j
                break
        if found is not None:
            item = token_rows[found]
            out[wi] = {k: item[k] for k in ("lang", "ambiguous") if k in item}
            cursor = found + 1
    return out


def _tokens(text: str) -> list[str]:
    return metric_text(text).split()


def error_rows(dataset: str, record: dict[str, Any], prediction: str) -> list[dict[str, str]]:
    """Create word-level edit examples, attaching input token metadata when alignable."""
    source_tokens = [m.group().lower() for m in WORD_RE.finditer(metric_text(record["noisy"]))]
    pred_tokens, ref_tokens = _tokens(prediction), _tokens(record["normalized"])
    source_for_pred: dict[int, int] = {}
    aligner = difflib.SequenceMatcher(a=source_tokens, b=pred_tokens, autojunk=False)
    for op, a0, a1, b0, b1 in aligner.get_opcodes():
        if op == "equal":
            for offset in range(a1 - a0): source_for_pred[b0 + offset] = a0 + offset
        elif op == "replace":
            for offset in range(min(a1 - a0, b1 - b0)): source_for_pred[b0 + offset] = a0 + offset
    matcher = difflib.SequenceMatcher(a=pred_tokens, b=ref_tokens, autojunk=False)
    input_annotations = annotations_for(record) or []
    unknown = {str(word).lower() for word in record.get("unknown_words", [])} if isinstance(record.get("unknown_words"), list) else set()
    rows = []
    for op, a0, a1, b0, b1 in matcher.get_opcodes():
        if op == "equal":
            continue
        n = max(a1 - a0, b1 - b0)
        for k in range(n):
            pi = a0 + k if a0 + k < a1 else None
            ri = b0 + k if b0 + k < b1 else None
            source_index = source_for_pred.get(pi) if pi is not None else None
            source = source_tokens[source_index] if source_index is not None else ""
            pred = pred_tokens[pi] if pi is not None else ""
            ref = ref_tokens[ri] if ri is not None else ""
            info = input_annotations[source_index] if source_index is not None and source_index < len(input_annotations) else {}
            lang = str(info.get("lang", "")).upper()
            if lang == "EN": category = "EN"
            elif lang == "NE": category = "NE"
            elif info.get("ambiguous"): category = "ambiguous"
            elif source in unknown: category = "unknown"
            elif not info: category = "unannotated"
            elif lang == "UR": category = "UR"
            else: category = "other"
            if not pred: kind = "deletion"
            elif not ref: kind = "insertion"
            else: kind = "substitution"
            if category in {"EN", "NE"} and source and pred and source != pred:
                category = category + "_changed"
            elif category in {"EN", "NE"} and not source:
                category = category + "_inserted"
            rows.append({"dataset": dataset, "error_category": category, "edit_type": kind,
                         "original_token": source, "predicted_token": pred,
                         "reference_token": ref, "sentence": record["noisy"]})
    return rows


@dataclass
class DatasetResult:
    name: str
    rows: int
    char_edits: int
    ref_chars: int
    word_edits: int
    ref_words: int
    predictions: list[dict[str, Any]]
    errors: list[dict[str, str]]
    annotation_counts: dict[str, int]

    def metrics(self) -> dict[str, Any]:
        return {"dataset": self.name, "rows": self.rows, "CER": rate(self.char_edits, self.ref_chars),
                "WER": rate(self.word_edits, self.ref_words), "total_character_edits": self.char_edits,
                "total_word_edits": self.word_edits, "reference_characters": self.ref_chars,
                "reference_words": self.ref_words}


def evaluate_dataset(name: str, path: str | Path, normalizer: RuleBasedNormalizer) -> tuple[DatasetResult, list[str]]:
    records, issues = load_jsonl(path)
    result = DatasetResult(name, len(records), 0, 0, 0, 0, [], [], {})
    for row_index, record in enumerate(records):
        anns = annotations_for(record)
        if anns is None:
            issues.append(f"record {row_index}: token annotations unavailable")
        else:
            for ann in anns:
                key = str(ann.get("lang", "unannotated")).upper()
                if ann.get("ambiguous"): key = "ambiguous"
                result.annotation_counts[key] = result.annotation_counts.get(key, 0) + 1
        prediction = normalizer.normalize(record["noisy"], anns)
        ce, cc = cer_counts(prediction, record["normalized"])
        we, wc = wer_counts(prediction, record["normalized"])
        result.char_edits += ce; result.ref_chars += cc
        result.word_edits += we; result.ref_words += wc
        result.predictions.append({"row": row_index, "id": record.get("id", ""), "noisy": record["noisy"],
                                   "gold_normalized": record["normalized"], "predicted_normalized": prediction,
                                   "CER": rate(ce, cc), "WER": rate(we, wc)})
        result.errors.extend(error_rows(name, record, prediction))
    expected = EXPECTED_ROWS.get(name)
    if expected is not None and len(records) != expected:
        issues.append(f"{name}: expected {expected} rows, loaded {len(records)}")
    return result, issues


def write_results(results: Iterable[DatasetResult], output_dir: str | Path,
                  issues: Iterable[str] = ()) -> None:
    """Write separate dataset predictions plus aggregate metrics and error examples."""
    out = Path(output_dir); pred_dir = out / "predictions"
    pred_dir.mkdir(parents=True, exist_ok=True)
    results = list(results)
    with (out / "normalization_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["dataset", "rows", "CER", "WER", "total_character_edits", "total_word_edits", "reference_characters", "reference_words"]
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for result in results: writer.writerow(result.metrics())
    for result in results:
        if result.predictions:
            with (pred_dir / f"{result.name}.csv").open("w", newline="", encoding="utf-8-sig") as f:
                writer = csv.DictWriter(f, fieldnames=list(result.predictions[0])); writer.writeheader(); writer.writerows(result.predictions)
    all_errors = [error for result in results for error in result.errors]
    with (out / "error_analysis.csv").open("w", newline="", encoding="utf-8-sig") as f:
        fields = ["dataset", "error_category", "edit_type", "original_token", "predicted_token", "reference_token", "sentence"]
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerows(all_errors)
    write_report(results, out / "REPORT.md", list(issues))


def write_report(results: list[DatasetResult], path: Path, issues: list[str]) -> None:
    lines = ["# Rule-Based Normalization Evaluation", "", "## Methodology", "",
             "Predictions use `RuleBasedNormalizer` with `lexicon_trainsafe.tsv`. No test data is used for fitting or tuning. CER uses Unicode NFC, lowercase, collapsed whitespace, and character-level Levenshtein edits; spaces count as characters after whitespace collapse. WER uses the same normalized text and whitespace-delimited words. Scores are corpus micro averages: total edits divided by total reference units. An empty reference yields 0 when there are no edits, otherwise the edit count as the rate.", "",
             "## Datasets and results", "", "| Dataset | Rows | CER | WER | Character edits | Word edits |", "|---|---:|---:|---:|---:|---:|"]
    for r in results:
        m = r.metrics(); lines.append(f"| {r.name} | {r.rows} | {m['CER']:.4f} | {m['WER']:.4f} | {r.char_edits} | {r.word_edits} |")
    lines += ["", "Datasets remain separate. Synthetic IID and OOD results indicate performance on generated examples; social and real datasets represent user/social or Dakshina text and are not pooled with synthetic scores.", "",
              "## Error analysis", "", "Error examples are in `error_analysis.csv`, with substitutions, deletions, insertions, and EN/NE changes tagged when labels align. Token category counts below reflect available input annotations; unannotated records/tokens are not assigned guessed labels.", ""]
    lines += ["", "### Errors by token category", "", "Counts below are error examples grouped by aligned input label; EN/NE changed counts identify erroneous output tokens that differ from the input spelling. Categories may overlap in interpretation but each example has one primary category.", "", "| Dataset | UR | EN | NE | Ambiguous | Unknown | Unannotated/other | EN/NE changed |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for r in results:
        counts: dict[str, int] = {}
        for error in r.errors:
            category = error["error_category"]
            base = category.replace("_changed", "").replace("_inserted", "")
            counts[base] = counts.get(base, 0) + 1
        # The changed suffix is retained as its own category in the CSV; count it separately here.
        changed = sum(1 for e in r.errors if e["error_category"].endswith("_changed"))
        lines.append(f"| {r.name} | {counts.get('UR', 0)} | {counts.get('EN', 0)} | {counts.get('NE', 0)} | {counts.get('ambiguous', 0)} | {counts.get('unknown', 0)} | {counts.get('unannotated', 0) + counts.get('other', 0)} | {changed} |")
    changed_totals = {r.name: sum(1 for e in r.errors if e["error_category"].endswith("_changed")) for r in results}
    lines += ["", f"Across these aligned error examples, the evaluator flagged EN/NE output changes in {', '.join(f'{name}: {count}' for name, count in changed_totals.items())}. Token annotations are approximate v4 labels; zero flagged changes means no such mismatch was identified by this alignment, not a guarantee of perfect language/entity detection.", ""]
    for r in results:
        lines.append(f"- **{r.name}:** {', '.join(f'{k}={v}' for k, v in sorted(r.annotation_counts.items())) or 'no aligned token labels'}")
    lines += ["", "## Gold and interpretation limitations", "", "The v4 README describes `test_social` as Claude rule-assisted and sentence-reviewed, but not yet human-checked; `test_social_uci` is an earlier Claude draft. Their scores therefore measure agreement with those gold labels, which may contain errors. Dakshina `test_real` is cleaned formal text, while synthetic sets are generated and have different distributions. The lexicon baseline does exact known-variant lookup and cannot resolve every contextual ambiguity or unseen spelling.", ""]
    if issues:
        lines += ["## Data-quality notes", ""] + [f"- {issue}" for issue in issues] + [""]
    path.write_text("\n".join(lines), encoding="utf-8")
