"""Module 6: build the Roman → Urdu dictionary and train the character model.

Dictionary: Dakshina train sentences + lexicon_trainsafe.tsv → data/translit/dictionary.json
Char model: dictionary word pairs → adapters/translit_char/ (validated on Dakshina dev
words that are not in the dictionary, i.e. the words the model will really see).

Usage:
  python scripts/train_translit.py
  python scripts/train_translit.py --epochs 5          # smoke test
  python scripts/train_translit.py --dict-only
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import read_jsonl, v4_dir
from src.translit.dictionary import TranslitDictionary, _is_roman_word
from src.translit.urdu_text import normalize_urdu


def dev_oov_pairs(d: TranslitDictionary) -> list[tuple[str, str]]:
    seen: dict[str, str] = {}
    for row in read_jsonl(v4_dir() / "dev.jsonl"):
        if row["source"] != "dakshina":
            continue
        for t in row["tokens"]:
            w, u = (t.get("norm") or "").lower(), normalize_urdu(t.get("urdu") or "")
            if t.get("lang") == "UR" and _is_roman_word(w) and u and " " not in u and d.lookup([w], 0) is None:
                seen.setdefault(w, u)
    return sorted(seen.items())


def main() -> None:
    ap = argparse.ArgumentParser(description="Train Module 6 transliteration")
    ap.add_argument("--dict-out", type=Path, default=ROOT / "data" / "translit" / "dictionary.json")
    ap.add_argument("--model-out", type=Path, default=ROOT / "adapters" / "translit_char")
    ap.add_argument("--epochs", type=int, default=60)
    ap.add_argument("--batch-size", type=int, default=256)
    ap.add_argument("--lr", type=float, default=5e-4)
    ap.add_argument("--dict-only", action="store_true")
    args = ap.parse_args()

    rows = [r for r in read_jsonl(v4_dir() / "train.jsonl") if r["source"] == "dakshina"]
    d = TranslitDictionary.build(rows, v4_dir() / "lexicon_trainsafe.tsv")
    d.save(args.dict_out)
    n_dak = sum(1 for s in d.source.values() if s == "dakshina")
    print(f"dictionary: {len(d.words)} words ({n_dak} Dakshina, {len(d.words) - n_dak} lexicon), "
          f"{len(d.variants)} variants, context words {sorted(d.context)} → {args.dict_out}")
    if args.dict_only:
        return

    from src.translit.char_model import CharTranslitModel

    args.model_out.mkdir(parents=True, exist_ok=True)
    log_path = args.model_out / "train_log.txt"
    log_file = log_path.open("w", encoding="utf-8")

    def log(msg: str) -> None:
        print(msg, flush=True)
        log_file.write(msg + "\n")
        log_file.flush()

    model = CharTranslitModel.train(
        d.training_pairs(),
        dev_oov_pairs(d),
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        log=log,
    )
    model.save(args.model_out)
    log(f"saved → {args.model_out}")
    log_file.close()


if __name__ == "__main__":
    main()
