"""Keep original spelling when confidence is low or word is EN/NE."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GatedToken:
    noisy: str
    proposed_norm: str
    final_norm: str
    lang: str
    confidence: float
    kept_original: bool


def apply_confidence_gate(
    noisy_words: list[str],
    proposed_norms: list[str],
    langs: list[str],
    confidences: list[float],
    threshold: float,
) -> list[GatedToken]:
    """If confidence < threshold or lang in {EN, NE}, keep the noisy form."""
    if not (len(noisy_words) == len(proposed_norms) == len(langs) == len(confidences)):
        raise ValueError("All token lists must have the same length.")

    gated: list[GatedToken] = []
    for noisy, proposed, lang, confidence in zip(
        noisy_words, proposed_norms, langs, confidences, strict=True
    ):
        keep = confidence < threshold or lang in {"EN", "NE"}
        gated.append(
            GatedToken(
                noisy=noisy,
                proposed_norm=proposed,
                final_norm=noisy if keep else proposed,
                lang=lang,
                confidence=confidence,
                kept_original=keep,
            )
        )
    return gated
