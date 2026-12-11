"""Use LID tags to keep English / names from being rewritten by the normalizer.

Why
---
After rules or LLM normalize a sentence, EN and NE tokens should usually keep
their *noisy* surface form (or at least not be rewritten into Urdu orthography).
We align noisy tokens to normalized tokens and restore EN/NE sides.
"""

from __future__ import annotations

import difflib
from typing import Iterable

from src.lid.classifier import WordLangPrediction, WordLanguageIdentifier


def protect_en_ne(
    noisy_text: str,
    normalized_text: str,
    *,
    lid: WordLanguageIdentifier | None = None,
    predictions: list[WordLangPrediction] | None = None,
) -> tuple[str, list[WordLangPrediction]]:
    """Return (protected_text, lid_predictions).

    Only word tokens tagged EN or NE are forced back to the noisy spelling when
    the normalizer changed them. Punctuation/OTH and UR stay as normalized.
    """
    lid = lid or WordLanguageIdentifier()
    preds = predictions if predictions is not None else lid.predict_text(noisy_text)
    noisy_toks = [p.word for p in preds]
    norm_toks = lid.tokenize(normalized_text)

    # Map each noisy word index → best-aligned normalized index via SequenceMatcher.
    matcher = difflib.SequenceMatcher(a=[t.lower() for t in noisy_toks], b=[t.lower() for t in norm_toks], autojunk=False)
    noisy_to_norm: dict[int, int] = {}
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal" or tag == "replace":
            for k, (i, j) in enumerate(zip(range(i1, i2), range(j1, j2))):
                noisy_to_norm[i] = j
            # unequal lengths on replace: pair prefix only (zip truncates)

    out = list(norm_toks)
    for i, pred in enumerate(preds):
        if pred.lang not in {"EN", "NE"}:
            continue
        j = noisy_to_norm.get(i)
        if j is None or j >= len(out):
            continue
        # Restore noisy surface for protected langs when the model changed the token.
        if out[j].lower() != pred.word.lower() or pred.lang == "NE":
            # For NE prefer original casing from noisy; for EN keep noisy form too.
            out[j] = pred.word

    # Re-join with simple spacing (good enough for protect step; rules render is richer).
    protected = _detok(out)
    return protected, preds


def _detok(parts: Iterable[str]) -> str:
    import re

    s = " ".join(p for p in parts if p)
    s = re.sub(r"\s+([.,!?;:%)\]}؟،۔])", r"\1", s)
    s = re.sub(r"([(\[{#@])\s+", r"\1", s)
    return s
