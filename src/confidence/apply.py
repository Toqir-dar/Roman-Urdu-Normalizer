"""Apply the Module 5 confidence gate to a pipeline result.

After normalize + LID:
- score each noisy token
- keep the original spelling when confidence < threshold or lang is EN/NE
- optionally abstain the whole sentence back to the noisy text

Rules/hybrid keep a 1:1 token list (including splits such as ``hojaiga`` →
``ho jayega``). LLM/guarded outputs are span-aligned to the noisy tokens.
"""

from __future__ import annotations

import difflib
from typing import Any

from src.confidence.gate import GatedToken, apply_confidence_gate
from src.confidence.score import (
    logprob_to_prob,
    rule_how_map,
    rule_norm_map,
    score_token,
)
from src.lid.classifier import WordLanguageIdentifier
from src.lid.protect import _detok


def apply_to_result(
    out: dict[str, Any],
    *,
    threshold: float = 0.5,
    abstain_sentence: bool = True,
    lid: WordLanguageIdentifier | None = None,
) -> dict[str, Any]:
    """Return a copy of ``out`` with gated ``normalized_text`` and confidence fields."""
    lid = lid or WordLanguageIdentifier()
    noisy_text = out["noisy_text"]
    proposed_text = out["normalized_text"]
    lid_rows = out.get("lid")
    if lid_rows:
        noisy_toks = [r["word"] for r in lid_rows]
        langs = [r["lang"] for r in lid_rows]
        lid_ps = [float(r.get("probability", 0.7)) for r in lid_rows]
    else:
        preds = lid.predict_text(noisy_text)
        noisy_toks = [p.word for p in preds]
        langs = [p.lang for p in preds]
        lid_ps = [p.probability for p in preds]

    backend = str(out.get("backend", ""))
    tokens = out.get("tokens")
    use_rule_tokens = (
        backend in {"rules", "hybrid"}
        and bool(tokens)
        and len(tokens) == len(noisy_toks)
    )
    llm_prob = logprob_to_prob(out.get("mean_logprob"))
    hows = rule_how_map(tokens)
    norms = rule_norm_map(tokens)

    proposed_toks = lid.tokenize(proposed_text)
    spans = None if use_rule_tokens else _align_spans(noisy_toks, proposed_toks)

    proposed_for_noisy: list[str] = []
    confidences: list[float] = []
    how_for_noisy: list[str | None] = []
    for i, noisy in enumerate(noisy_toks):
        if use_rule_tokens:
            proposed = _tok_norm(tokens[i])
            how = _tok_how(tokens[i]) or None
            # LID protect already restored EN/NE; score against that surface.
            if langs[i] in {"EN", "NE"}:
                proposed = noisy
        else:
            proposed = _span_text(proposed_toks, spans[i] if spans else [], fallback=noisy)
            how = hows.get(noisy.lower())
        proposed_for_noisy.append(proposed)
        how_for_noisy.append(how)
        rule_agrees = None
        if backend in {"llm", "hybrid", "guarded"} and noisy.lower() in norms:
            rule_agrees = norms[noisy.lower()].lower() == proposed.lower()
        confidences.append(
            score_token(
                noisy=noisy,
                proposed=proposed,
                lang=langs[i],
                how=how,
                lid_probability=lid_ps[i],
                sentence_llm_prob=llm_prob,
                rule_agrees=rule_agrees,
            )
        )

    gated = apply_confidence_gate(
        noisy_toks, proposed_for_noisy, langs, confidences, threshold
    )

    reverted = any(g.final_norm != g.proposed_norm for g in gated)
    if use_rule_tokens:
        gated_text = (
            _detok([g.final_norm for g in gated]) if reverted else proposed_text
        )
    else:
        gated_text = (
            _rebuild_from_spans(proposed_toks, spans or [], gated)
            if reverted
            else proposed_text
        )

    ur_scores = [c for c, lang in zip(confidences, langs) if lang == "UR"]
    sentence_conf = (
        sum(ur_scores) / len(ur_scores)
        if ur_scores
        else (llm_prob if llm_prob is not None else 0.7)
    )
    abstained = bool(abstain_sentence and sentence_conf < threshold)
    final = noisy_text if abstained else gated_text

    result = dict(out)
    result["normalized_before_confidence"] = proposed_text
    result["normalized_text"] = final
    result["confidence_threshold"] = threshold
    result["sentence_confidence"] = round(sentence_conf, 4)
    result["sentence_abstained"] = abstained
    result["token_confidence"] = [
        {
            "noisy": g.noisy,
            "proposed": g.proposed_norm,
            "final": g.noisy if abstained else g.final_norm,
            "lang": g.lang,
            "confidence": round(g.confidence, 4),
            "kept_original": True if abstained else g.kept_original,
            "how": how_for_noisy[i],
        }
        for i, g in enumerate(gated)
    ]
    n_keep = sum(1 for t in result["token_confidence"] if t["kept_original"])
    result["confidence_keep_rate"] = round(n_keep / len(gated), 4) if gated else 0.0
    return result


def _tok_field(tok: Any, name: str) -> str:
    if isinstance(tok, dict):
        return str(tok.get(name, ""))
    return str(getattr(tok, name, ""))


def _tok_norm(tok: Any) -> str:
    return _tok_field(tok, "norm")


def _tok_how(tok: Any) -> str:
    return _tok_field(tok, "how")


def _span_text(proposed_toks: list[str], indices: list[int], *, fallback: str) -> str:
    if not indices:
        return fallback
    return " ".join(proposed_toks[j] for j in indices if 0 <= j < len(proposed_toks))


def _align_spans(noisy_toks: list[str], proposed_toks: list[str]) -> list[list[int]]:
    """Map each noisy token to zero or more proposed indices (splits / merges)."""
    spans: list[list[int]] = [[] for _ in noisy_toks]
    matcher = difflib.SequenceMatcher(
        a=[t.lower() for t in noisy_toks],
        b=[t.lower() for t in proposed_toks],
        autojunk=False,
    )
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            for k, i in enumerate(range(i1, i2)):
                spans[i] = [j1 + k]
        elif tag == "replace":
            n_noisy, n_prop = i2 - i1, j2 - j1
            if n_noisy == 1:
                spans[i1] = list(range(j1, j2))
            elif n_prop == 1:
                for i in range(i1, i2):
                    spans[i] = [j1]
            else:
                paired = min(n_noisy, n_prop)
                for k in range(paired):
                    spans[i1 + k] = [j1 + k]
                if n_prop > n_noisy:
                    spans[i2 - 1].extend(range(j1 + paired, j2))
        elif tag == "insert":
            target = i1 - 1 if i1 > 0 else (0 if noisy_toks else None)
            if target is not None:
                spans[target].extend(range(j1, j2))
        # delete: noisy token has no proposed span; gate falls back to noisy
    return spans


def _rebuild_from_spans(
    proposed_toks: list[str],
    spans: list[list[int]],
    gated: list[GatedToken],
) -> str:
    pieces: list[str] = []
    used: set[int] = set()
    for g, js in zip(gated, spans, strict=True):
        used.update(js)
        if g.kept_original:
            pieces.append(g.noisy)
        elif js:
            pieces.extend(proposed_toks[j] for j in js if 0 <= j < len(proposed_toks))
        else:
            pieces.append(g.proposed_norm)
    for j, tok in enumerate(proposed_toks):
        if j not in used:
            pieces.append(tok)
    return _detok(pieces) if pieces else ""
