"""Module 6: normalized Roman Urdu → Urdu script.

Per token, in order:

1. punctuation / digits / emoji → Urdu punctuation (``.`` → ``۔``) or unchanged
2. EN / NE words → kept in Latin (``latin_policy="keep"``, default) or transliterated
3. dictionary word (``dict``); ambiguous words decided by the previous word (``context``)
4. a misspelling seen in training data for a dictionary word (``variant``: ``ghr`` → گھر)
5. character model for anything else (``model``)
6. no model loaded → kept in Latin (``unknown``)

Example::

    tr = Transliterator.from_config()
    tr.transliterate("mujhe kal ghar jana hai please")["urdu_text"]
    # 'مجھے کل گھر جانا ہے please'
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml

from src.translit.dictionary import TranslitDictionary, _is_roman_word
from src.translit.urdu_text import PUNCT, detokenize

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DICT = ROOT / "data" / "translit" / "dictionary.json"
DEFAULT_MODEL = ROOT / "adapters" / "translit_char"
LATIN_POLICIES = ("keep", "transliterate")


@dataclass(frozen=True)
class TranslitToken:
    roman: str
    urdu: str
    lang: str
    how: str           # punct | symbol | keep_latin | dict | context | variant | model | unknown
    confidence: float


class Transliterator:
    def __init__(
        self,
        dictionary: TranslitDictionary,
        char_model: Any = None,
        *,
        latin_policy: str = "keep",
        beam_size: int = 5,
        use_variants: bool = True,
        lid: Any = None,
    ) -> None:
        if latin_policy not in LATIN_POLICIES:
            raise ValueError(f"latin_policy must be one of {LATIN_POLICIES}")
        self.dictionary = dictionary
        self.char_model = char_model
        self.latin_policy = latin_policy
        self.beam_size = beam_size
        self.use_variants = use_variants
        self._lid = lid

    # ------------------------------------------------------------------ factory
    @classmethod
    def load(
        cls,
        dict_path: str | Path = DEFAULT_DICT,
        model_dir: str | Path | None = DEFAULT_MODEL,
        **kwargs: Any,
    ) -> "Transliterator":
        dict_path = Path(dict_path)
        if not dict_path.exists():
            raise FileNotFoundError(f"{dict_path} missing: run python scripts/train_translit.py --dict-only")
        dictionary = TranslitDictionary.load(dict_path)
        model = None
        if model_dir is not None and (Path(model_dir) / "char_model.pt").exists():
            from src.translit.char_model import CharTranslitModel

            model = CharTranslitModel.load(Path(model_dir))
        return cls(dictionary, model, **kwargs)

    @classmethod
    def from_config(cls, config_path: str | Path | None = None, *, lid: Any = None) -> "Transliterator":
        path = Path(config_path) if config_path else ROOT / "configs" / "default.yaml"
        with path.open(encoding="utf-8") as f:
            cfg = (yaml.safe_load(f) or {}).get("translit") or {}
        tr = cls.load(
            ROOT / cfg.get("dictionary", "data/translit/dictionary.json"),
            ROOT / cfg.get("model_dir", "adapters/translit_char"),
            latin_policy=str(cfg.get("latin_policy", "keep")),
            beam_size=int(cfg.get("beam_size", 5)),
            use_variants=bool(cfg.get("use_variants", True)),
            lid=lid,
        )
        if "min_variant_train" in cfg:
            tr.dictionary.min_variant_train = int(cfg["min_variant_train"])
        return tr

    @property
    def has_model(self) -> bool:
        return self.char_model is not None

    # ------------------------------------------------------------------ api
    def transliterate(self, text: str, langs: list[str] | None = None) -> dict[str, Any]:
        """Transliterate a normalized sentence. ``langs`` (UR/EN/NE/OTH per token) is optional;
        without it the Module 4 word LID tags the tokens."""
        lid = self._get_lid()
        tokens = lid.tokenize(text)
        if langs is None or len(langs) != len(tokens):
            langs = [p.lang for p in lid.predict(tokens)]
        out = self.transliterate_tokens(tokens, langs)
        return {
            "roman_text": text,
            "urdu_text": detokenize(t.urdu for t in out),
            "tokens": [asdict(t) for t in out],
        }

    def transliterate_tokens(self, tokens: list[str], langs: list[str]) -> list[TranslitToken]:
        low = [t.lower() for t in tokens]
        out: list[TranslitToken] = []
        for i, (raw, w, lang) in enumerate(zip(tokens, low, langs)):
            if not _is_roman_word(w):  # punctuation, digits, emoji, text already in Urdu script
                out.append(self._symbol(raw, lang))
                continue
            if lang in ("EN", "NE") and self.latin_policy == "keep":
                out.append(TranslitToken(raw, raw, lang, "keep_latin", 1.0))
                continue
            hit = self.dictionary.lookup(low, i, use_variants=self.use_variants)
            if hit is not None:
                urdu, how, conf = hit
                out.append(TranslitToken(raw, urdu, lang, how, conf))
            elif self.char_model is not None:
                urdu, conf = self.char_model.beam(w.replace("'", ""), self.beam_size)
                out.append(TranslitToken(raw, urdu or raw, lang, "model", round(conf, 4)))
            else:
                out.append(TranslitToken(raw, raw, lang, "unknown", 0.0))
        return out

    # ------------------------------------------------------------------ helpers
    @staticmethod
    def _symbol(raw: str, lang: str) -> TranslitToken:
        if raw in PUNCT:
            return TranslitToken(raw, PUNCT[raw], lang, "punct", 1.0)
        return TranslitToken(raw, raw, lang, "symbol", 1.0)

    def _get_lid(self) -> Any:
        if self._lid is None:
            from src.lid.classifier import WordLanguageIdentifier

            self._lid = WordLanguageIdentifier()
        return self._lid
