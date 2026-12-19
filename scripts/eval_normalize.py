"""Compare normalizer backends on v4 test splits: CER/WER with bootstrap CIs + saved predictions.

Every row of every split is scored unless --max-rows is given (then a seeded *random* sample,
not the first N rows). Predictions are written per split/backend so scripts/analyze_errors.py
can find the failures.

Usage (repo root):
  python scripts/eval_normalize.py --backend rules
  python scripts/eval_normalize.py --backend all --adapter adapters/normalize_qwen15 --run-name run1
  python scripts/eval_normalize.py --backend all --split test_real --max-rows 100

Backends: rules | llm | guarded | hybrid | all (= all four). llm, guarded and hybrid share one
cached LLM pass, so `all` costs about one generation run per split.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import load_split, write_jsonl
from src.eval.metrics import bootstrap_ci, paired_bootstrap, sentence_counts
from src.pipeline import BACKENDS, NormalizerPipeline

LLM_BACKENDS = ("llm", "guarded", "hybrid")


class CachedLlm:
    """Wraps LlmNormalizer so llm / guarded / hybrid reuse one generation per sentence."""

    def __init__(self, inner: Any) -> None:
        self.inner = inner
        self._cache: dict[str, Any] = {}

    def normalize_batch(self, texts: list[str]) -> list[Any]:
        missing = list(dict.fromkeys(t for t in texts if t not in self._cache))
        if missing:
            for t, r in zip(missing, self.inner.normalize_batch(missing)):
                self._cache[t] = r
        return [self._cache[t] for t in texts]

    def normalize(self, text: str) -> Any:
        return self.normalize_batch([text])[0]


def build_pipes(
    backends: list[str],
    adapter: Path,
    ncfg: dict,
    guard_cfg: dict | None,
    lid_cfg: dict | None = None,
):
    """Build eval backends; share one LLM load; honor LID protect from config."""
    lid_cfg = lid_cfg or {}
    lid_on = bool(lid_cfg.get("enabled", True))
    protect = bool(lid_cfg.get("protect_en_ne", lid_on))
    llm = None
    if any(b in LLM_BACKENDS for b in backends):
        from src.model.normalize_llm import LlmNormalizer

        llm = CachedLlm(
            LlmNormalizer.from_pretrained(
                adapter,
                max_new_tokens=int(ncfg.get("max_new_tokens", 256)),
                batch_size=int(ncfg.get("eval_batch_size", 16)),
                load_in_4bit=bool(ncfg.get("load_in_4bit", True)),
            )
        )
    return {
        b: NormalizerPipeline(
            backend=b,  # type: ignore[arg-type]
            llm=llm,
            guard_config=guard_cfg,
            lid_enabled=lid_on,
            protect_en_ne=protect,
        )
        for b in backends
    }


def fmt_ci(point: float, lo: float, hi: float) -> str:
    return f"{point:.4f} [{lo:.4f}, {hi:.4f}]"


def main() -> None:
    parser = argparse.ArgumentParser(description="Eval normalizer backends (CER/WER + CIs)")
    parser.add_argument("--split", action="append", dest="splits", default=None)
    parser.add_argument("--backend", choices=(*BACKENDS, "both", "all"), default="all",
                        help="both = rules+llm; all = rules+llm+guarded+hybrid")
    parser.add_argument("--adapter", type=Path, default=None)
    parser.add_argument("--config", type=Path, default=ROOT / "configs" / "default.yaml")
    parser.add_argument("--max-rows", type=int, default=None,
                        help="Random sample of N rows per split (seeded); default = all rows")
    parser.add_argument("--sample-seed", type=int, default=0)
    parser.add_argument("--bootstrap", type=int, default=1000, help="Bootstrap resamples")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="Default: results/eval/<run-name>")
    parser.add_argument("--run-name", default=None, help="Default: timestamp")
    args = parser.parse_args()

    with args.config.open(encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    splits = args.splits or cfg.get("eval", {}).get("splits") or ["test_social"]
    ncfg = cfg.get("normalize") or {}
    adapter = args.adapter or (ROOT / ncfg.get("adapter_dir", "adapters/normalize_qwen15"))

    if args.backend == "all":
        backends = list(BACKENDS)
    elif args.backend == "both":
        backends = ["rules", "llm"]
    else:
        backends = [args.backend]

    run_name = args.run_name or time.strftime("%Y%m%d-%H%M%S")
    out_dir = args.out_dir or (ROOT / "results" / "eval" / run_name)
    out_dir.mkdir(parents=True, exist_ok=True)

    pipes = build_pipes(backends, adapter, ncfg, cfg.get("guard"), cfg.get("lid"))

    summary: dict[str, Any] = {
        "run_name": run_name,
        "adapter": str(adapter) if any(b in LLM_BACKENDS for b in backends) else None,
        "lid": cfg.get("lid"),
        "stages": pipes[backends[0]].stages if backends else [],
        "max_rows": args.max_rows,
        "sample_seed": args.sample_seed,
        "splits": {},
    }
    header = f"{'split':16} {'backend':8} {'n':>5}  {'CER [95% CI]':28} {'WER [95% CI]':28} {'ΔWER vs rules':>14}"
    print(header)
    print("-" * len(header))

    for split_name in splits:
        rows = load_split(split_name)
        if args.max_rows and args.max_rows < len(rows):
            rows = random.Random(args.sample_seed).sample(rows, args.max_rows)
        noisy = [r["noisy"] for r in rows]
        split_sum: dict[str, Any] = {}
        counts_by_backend: dict[str, list[dict[str, int]]] = {}

        for b, pipe in pipes.items():
            t0 = time.time()
            outs = pipe.normalize_batch(noisy)
            elapsed = time.time() - t0
            pred_rows, counts = [], []
            for row, out in zip(rows, outs):
                c = sentence_counts(row["normalized"], out["normalized_text"])
                counts.append(c)
                rec = {
                    "id": row.get("id", ""),
                    "source": row.get("source", ""),
                    "tier": row.get("tier", ""),
                    "noisy": row["noisy"],
                    "gold": row["normalized"],
                    "pred": out["normalized_text"],
                    "cer": round(c["char_edits"] / c["char_len"], 4),
                    "wer": round(c["word_edits"] / c["word_len"], 4),
                    **c,
                }
                for k in ("llm_text", "mean_logprob", "hit_token_limit", "guard_accepted",
                          "guard_reason", "guard_char_similarity", "hybrid_mode", "llm_tokens_used"):
                    if k in out:
                        rec[k] = out[k]
                pred_rows.append(rec)
            write_jsonl(out_dir / f"pred_{split_name}_{b}.jsonl", pred_rows)
            counts_by_backend[b] = counts

            cer = bootstrap_ci(counts, "char", n_resamples=args.bootstrap)
            wer = bootstrap_ci(counts, "word", n_resamples=args.bootstrap)
            entry: dict[str, Any] = {
                "n": len(rows),
                "cer": cer[0], "cer_lo": cer[1], "cer_hi": cer[2],
                "wer": wer[0], "wer_lo": wer[1], "wer_hi": wer[2],
                "seconds": round(elapsed, 1),
            }
            delta_txt = ""
            if b != "rules" and "rules" in counts_by_backend:
                dw = paired_bootstrap(counts_by_backend["rules"], counts, "word", n_resamples=args.bootstrap)
                dc = paired_bootstrap(counts_by_backend["rules"], counts, "char", n_resamples=args.bootstrap)
                entry["delta_wer_vs_rules"] = dw
                entry["delta_cer_vs_rules"] = dc
                delta_txt = f"{dw['delta']:+.4f} (p={dw['p_b_better']:.2f})"
            if b == "guarded":
                acc = [r.get("guard_accepted") for r in pred_rows]
                reasons: dict[str, int] = {}
                for r in pred_rows:
                    reasons[r.get("guard_reason", "?")] = reasons.get(r.get("guard_reason", "?"), 0) + 1
                entry["guard_accept_rate"] = sum(bool(a) for a in acc) / max(len(acc), 1)
                entry["guard_reasons"] = reasons
            if b == "hybrid":
                entry["hybrid_llm_tokens_used"] = sum(r.get("llm_tokens_used", 0) for r in pred_rows)
            split_sum[b] = entry
            print(f"{split_name:16} {b:8} {len(rows):5d}  {fmt_ci(*cer):28} {fmt_ci(*wer):28} {delta_txt:>14}")
        summary["splits"][split_name] = split_sum

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (out_dir / "summary.md").write_text(render_markdown(summary), encoding="utf-8")
    print(f"\nSaved predictions + summary -> {out_dir}")
    print("ΔWER < 0 means fewer errors than rules; p = bootstrap share of resamples where it beats rules.")


def render_markdown(summary: dict[str, Any]) -> str:
    lines = [
        f"# Eval `{summary['run_name']}`",
        "",
        f"Adapter: `{summary['adapter']}` · rows: {'all' if not summary['max_rows'] else summary['max_rows']}",
        "",
        "| split | backend | n | CER [95% CI] | WER [95% CI] | ΔWER vs rules [95% CI] | P(beats rules) |",
        "|---|---|---:|---|---|---|---:|",
    ]
    for split, by_b in summary["splits"].items():
        for b, e in by_b.items():
            d = e.get("delta_wer_vs_rules")
            dtxt = f"{d['delta']:+.4f} [{d['lo']:+.4f}, {d['hi']:+.4f}]" if d else "–"
            ptxt = f"{d['p_b_better']:.2f}" if d else "–"
            lines.append(
                f"| {split} | {b} | {e['n']} | {fmt_ci(e['cer'], e['cer_lo'], e['cer_hi'])} | "
                f"{fmt_ci(e['wer'], e['wer_lo'], e['wer_hi'])} | {dtxt} | {ptxt} |"
            )
    guard_lines = [
        f"- {split}: accepted {e['guard_accept_rate']:.1%}; reasons {e['guard_reasons']}"
        for split, by_b in summary["splits"].items()
        for b, e in by_b.items()
        if b == "guarded"
    ]
    if guard_lines:
        lines += ["", "## Guard (LLM accept check)", "", *guard_lines]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main()
