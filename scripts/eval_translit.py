"""Evaluate Module 6 transliteration on Dakshina (the only split with real Urdu-script gold).

A. Word level, gold normalized input + gold language tags (oracle Modules 1–5),
   ablation: dictionary → + context (ke) → + misspelling variants → + char model (full).
   EN/NE are transliterated here because the Dakshina gold writes them in Urdu script.
B. Sentence level, word error rate against the gold Urdu sentence, from three inputs:
   gold normalized text, rule-normalized noisy text (Module 1 + LID), raw noisy text.

Usage:
  python scripts/eval_translit.py
  python scripts/eval_translit.py --split test_real --backend hybrid   # LLM normalize (slow on CPU)
"""

from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import read_jsonl, v4_dir
from src.translit.transliterator import Transliterator
from src.translit.urdu_text import edit_distance, normalize_urdu

OUT = ROOT / "results" / "translit"
FULL = "+ char model (full)"
ALT = "full, variants seen ≥5× only"
_SPLIT_PUNCT = re.compile(r"([۔،؟؛.,!?;:()\"'\-])")


def load(split: str) -> list[dict]:
    return [r for r in read_jsonl(v4_dir() / f"{split}.jsonl") if r["source"] == "dakshina"]


def ablations(full: Transliterator) -> dict[str, Transliterator]:
    def variant(context: bool, model: bool, variants: bool = True, min_variant: int | None = None) -> Transliterator:
        d = copy.copy(full.dictionary)
        d.context = full.dictionary.context if context else {}
        if min_variant is not None:
            d.min_variant_train = min_variant
        return Transliterator(d, full.char_model if model else None, latin_policy="transliterate",
                              beam_size=full.beam_size, use_variants=variants, lid=full._lid)

    out = {
        "dictionary": variant(False, False, variants=False),
        "+ context (ke)": variant(True, False, variants=False),
        "+ variants": variant(True, False, min_variant=0),
    }
    if full.has_model:
        out[FULL] = variant(True, True, min_variant=0)
        out[ALT] = variant(True, True, min_variant=5)
    return out


def word_eval(tr: Transliterator, rows: list[dict]) -> dict:
    c: Counter = Counter()
    by_how: Counter = Counter()
    by_how_ok: Counter = Counter()
    ke = Counter()
    for r in rows:
        toks = r["tokens"]
        pred = tr.transliterate_tokens([t["norm"] for t in toks], [t["lang"] for t in toks])
        sent_ok = True
        for t, p in zip(toks, pred):
            gold = normalize_urdu(t.get("urdu") or "")
            if not gold or " " in gold or " " in t["norm"]:
                continue  # unaligned or multi-word gold: not scorable at word level
            hyp = normalize_urdu(p.urdu)
            ok = hyp == gold
            sent_ok &= ok
            if t["lang"] == "OTH":
                continue
            key = "ur" if t["lang"] == "UR" else "en_ne"
            c[f"{key}_n"] += 1
            c[f"{key}_ok"] += ok
            if key == "ur":
                c["ur_chars"] += len(gold)
                c["ur_edits"] += edit_distance(hyp, gold)
                by_how[p.how] += 1
                by_how_ok[p.how] += ok
                if t["norm"] == "ke":
                    ke["n"] += 1
                    ke["ok"] += ok
        c["sent_n"] += 1
        c["sent_ok"] += sent_ok
    pct = lambda a, b: round(100 * a / b, 2) if b else None  # noqa: E731
    return {
        "ur_tokens": c["ur_n"],
        "ur_word_acc": pct(c["ur_ok"], c["ur_n"]),
        "ur_cer": pct(c["ur_edits"], c["ur_chars"]),
        "en_ne_tokens": c["en_ne_n"],
        "en_ne_word_acc": pct(c["en_ne_ok"], c["en_ne_n"]),
        "sentence_exact": pct(c["sent_ok"], c["sent_n"]),
        "ke_acc": pct(ke["ok"], ke["n"]),
        "by_how": {h: {"tokens": n, "acc": pct(by_how_ok[h], n)} for h, n in by_how.most_common()},
    }


def _words(urdu: str) -> list[str]:
    return _SPLIT_PUNCT.sub(r" \1 ", normalize_urdu(urdu)).split()


def sentence_wer(tr: Transliterator, rows: list[dict], inputs: list[str]) -> dict:
    edits = n = 0
    for r, text in zip(rows, inputs):
        gold = _words(r["urdu"])
        hyp = _words(tr.transliterate(text)["urdu_text"])
        edits += edit_distance(hyp, gold)
        n += len(gold)
    return {"wer": round(100 * edits / n, 2), "gold_words": n}


def main() -> None:
    ap = argparse.ArgumentParser(description="Eval Module 6 transliteration")
    ap.add_argument("--split", action="append", dest="splits", default=None)
    ap.add_argument("--backend", default="rules", help="normalizer for the end-to-end row (rules|hybrid|llm)")
    args = ap.parse_args()
    splits = args.splits or ["dev", "test_real"]

    from src.lid.classifier import WordLanguageIdentifier
    from src.pipeline import NormalizerPipeline

    lid = WordLanguageIdentifier()
    full = Transliterator.load(lid=lid, latin_policy="transliterate")
    print(f"char model loaded: {full.has_model}")
    pipe = NormalizerPipeline.from_config(backend=args.backend)
    OUT.mkdir(parents=True, exist_ok=True)

    for split in splits:
        rows = load(split)
        print(f"\n## {split} ({len(rows)} sentences)\n")
        report: dict = {"split": split, "sentences": len(rows), "word_level": {}, "sentence_level": {}}
        print("| system | UR word acc | UR CER | EN/NE word acc | ke acc | sentence exact |")
        print("|---|---:|---:|---:|---:|---:|")
        for name, tr in ablations(full).items():
            m = word_eval(tr, rows)
            report["word_level"][name] = m
            print(f"| {name} | {m['ur_word_acc']} | {m['ur_cer']} | {m['en_ne_word_acc']} | {m['ke_acc']} | "
                  f"{m['sentence_exact']} |")
        print("\nfull system, UR tokens by decision:",
              ", ".join(f"{h} {v['tokens']} ({v['acc']}%)" for h, v in report["word_level"][FULL if FULL in report["word_level"] else list(report["word_level"])[-1]]["by_how"].items()))

        t0 = time.time()
        normalized = [o["normalized_text"] for o in pipe.normalize_batch([r["noisy"] for r in rows])]
        inputs = {
            "gold normalized": [r["normalized"] for r in rows],
            f"noisy → {pipe.backend} normalize": normalized,
            "noisy, no normalization": [r["noisy"] for r in rows],
        }
        systems = ablations(full)
        sent_systems = {k: systems[k] for k in systems if k in (FULL, ALT)} or {"+ variants": systems["+ variants"]}
        print(f"\n| input to Module 6 | " + " | ".join(sent_systems) + f" |  (WER vs gold Urdu; {pipe.backend} normalize {time.time() - t0:.0f}s)")
        print("|---|" + "---:|" * len(sent_systems))
        for name, texts in inputs.items():
            cells = []
            for sname, tr in sent_systems.items():
                m = sentence_wer(tr, rows, texts)
                report["sentence_level"].setdefault(name, {})[sname] = m
                cells.append(str(m["wer"]))
            print(f"| {name} | " + " | ".join(cells) + " |")
        (OUT / f"eval_{split}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nwritten → {OUT}")


if __name__ == "__main__":
    main()
