"""Evaluate Module 5 confidence gating (CER/WER + ECE + keep/abstain rates).

Tunes the confidence threshold on ``dev`` (WER, then ECE), then reports test
splits at that threshold.

Usage:
  python scripts/eval_confidence.py
  python scripts/eval_confidence.py --backend rules --split test_social --split test_real
  python scripts/eval_confidence.py --no-tune
"""

from __future__ import annotations

import argparse
import difflib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import load_split
from src.eval.calibration import expected_calibration_error
from src.eval.metrics import corpus_cer, corpus_wer
from src.pipeline import BACKENDS, NormalizerPipeline

TUNE_GRID = (0.30, 0.40, 0.50, 0.60, 0.70, 0.80)


def _align(a: list[str], b: list[str]) -> dict[int, int]:
    matcher = difflib.SequenceMatcher(
        a=[t.lower() for t in a],
        b=[t.lower() for t in b],
        autojunk=False,
    )
    mapping: dict[int, int] = {}
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in {"equal", "replace"}:
            for i, j in zip(range(i1, i2), range(j1, j2)):
                mapping[i] = j
    return mapping


def _token_correctness(row: dict, out: dict) -> tuple[list[float], list[bool]]:
    """Confidence vs whether the *proposed* UR token matches gold spelling."""
    gold_toks = [t for t in row.get("tokens") or [] if str(t.get("noisy", "")).strip()]
    gold_noisy = [str(t["noisy"]) for t in gold_toks]
    conf_rows = out.get("token_confidence") or []
    pipe_noisy = [str(t["noisy"]) for t in conf_rows]
    mapping = _align(pipe_noisy, gold_noisy)
    confs: list[float] = []
    labels: list[bool] = []
    for i, tok in enumerate(conf_rows):
        if tok.get("lang") != "UR":
            continue
        j = mapping.get(i)
        if j is None:
            continue
        gold_norm = str(gold_toks[j].get("norm", gold_toks[j]["noisy"]))
        confs.append(float(tok["confidence"]))
        labels.append(str(tok["proposed"]).lower() == gold_norm.lower())
    return confs, labels


def _eval_split(pipe: NormalizerPipeline, split: str) -> dict[str, float]:
    rows = load_split(split)
    outs = pipe.normalize_batch([r["noisy"] for r in rows])
    gold = [r["normalized"] for r in rows]
    before = [o.get("normalized_before_confidence", o["normalized_text"]) for o in outs]
    after = [o["normalized_text"] for o in outs]
    confs: list[float] = []
    labels: list[bool] = []
    for row, out in zip(rows, outs, strict=True):
        c, y = _token_correctness(row, out)
        confs.extend(c)
        labels.extend(y)
    n = len(rows)
    return {
        "n": float(n),
        "cer_before": corpus_cer(list(zip(gold, before))),
        "cer_after": corpus_cer(list(zip(gold, after))),
        "wer_before": corpus_wer(list(zip(gold, before))),
        "wer_after": corpus_wer(list(zip(gold, after))),
        "abstain": sum(1 for o in outs if o.get("sentence_abstained")) / n,
        "keep": sum(float(o.get("confidence_keep_rate", 0.0)) for o in outs) / n,
        "ece": expected_calibration_error(confs, labels),
        "n_tok": float(len(confs)),
    }


def _print_row(split: str, m: dict[str, float]) -> None:
    print(
        f"| {split} | {int(m['n'])} | {m['cer_before']:.4f} | {m['cer_after']:.4f} | "
        f"{m['wer_before']:.4f} | {m['wer_after']:.4f} | {m['ece']:.4f} | "
        f"{100 * m['abstain']:.1f} | {100 * m['keep']:.1f} |"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Eval Module 5 confidence gate")
    ap.add_argument("--backend", choices=BACKENDS, default="rules")
    ap.add_argument("--split", action="append", dest="splits", default=None)
    ap.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    ap.add_argument("--no-tune", action="store_true", help="Use config threshold as-is")
    args = ap.parse_args()
    splits = args.splits or ["test_social", "test_real"]

    pipe = NormalizerPipeline.from_config(args.config, backend=args.backend)
    print(
        f"backend={pipe.backend}  stages={' → '.join(pipe.stages)}"
    )

    if not args.no_tune:
        print("Tuning threshold on dev (min WER after gate, then ECE)...")
        best_tau = -1.0
        best_wer = 1e9
        best_ece = 1e9
        print("| tau | WER after | ECE | abstain% |")
        print("|---:|---:|---:|---:|")
        for tau in TUNE_GRID:
            pipe.confidence_threshold = tau
            m = _eval_split(pipe, "dev")
            print(
                f"| {tau:.2f} | {m['wer_after']:.4f} | {m['ece']:.4f} | {100 * m['abstain']:.1f} |"
            )
            # Lower WER wins. On a WER tie, keep the higher (more conservative) tau,
            # then the lower ECE. ECE of the scorer itself does not depend on tau.
            better = m["wer_after"] < best_wer - 1e-9 or (
                abs(m["wer_after"] - best_wer) <= 1e-9
                and (
                    tau > best_tau + 1e-9
                    or (abs(tau - best_tau) <= 1e-9 and m["ece"] < best_ece)
                )
            )
            if better:
                best_tau, best_wer, best_ece = tau, m["wer_after"], m["ece"]
        pipe.confidence_threshold = best_tau
        print(f"chosen tau={best_tau:.2f}  (dev WER {best_wer:.4f}, ECE {best_ece:.4f})")

    print(
        f"threshold={pipe.confidence_threshold:.2f}"
    )
    print(
        "| split | n | CER before | CER after | WER before | WER after | ECE | abstain% | keep% |"
    )
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for split in splits:
        _print_row(split, _eval_split(pipe, split))


if __name__ == "__main__":
    main()
