"""FastAPI backend for the connected Modules 1–5 pipeline.

Serves JSON APIs and the static frontend in ``frontend/``.
"""

from __future__ import annotations

import json
import sys
import threading
import time
from collections import Counter
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any, Literal

import yaml
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data.io import load_split, read_jsonl
from src.lid.classifier import WordLanguageIdentifier
from src.pipeline import BACKENDS, NormalizerPipeline
from src.rules.baseline import RuleNormalizer

FRONTEND = ROOT / "frontend"
FRONTEND_DIST = FRONTEND / "dist"
CONFIG_PATH = ROOT / "configs" / "default.yaml"
ADAPTER = ROOT / "adapters" / "normalize_qwen15_run2"
SENTIMENT_GOLD = ROOT / "dataset" / "data" / "v4" / "social_sentiment.jsonl"
SENTIMENT_LLM = ROOT / "results" / "sentiment" / "social_sentiment_run2_llm.jsonl"
EVAL_RUN2 = ROOT / "results" / "eval" / "run2" / "summary.json"
STATS_PATH = ROOT / "dataset" / "data" / "v4" / "stats.json"

app = FastAPI(title="Roman Urdu Normalizer", version="1.0")

_lock = threading.Lock()
_rules: RuleNormalizer | None = None
_lid: WordLanguageIdentifier | None = None
_llm: Any = None
_llm_error: str | None = None
_pipes: dict[tuple[Any, ...], NormalizerPipeline] = {}
_sentiment_rows: list[dict[str, Any]] | None = None
_sentiment_by_id: dict[str, dict[str, Any]] | None = None


def _cfg() -> dict[str, Any]:
    with CONFIG_PATH.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def _has_cuda() -> bool:
    try:
        import torch

        return bool(torch.cuda.is_available())
    except ImportError:
        return False


def _adapter_ready() -> bool:
    return ADAPTER.is_dir() and (
        (ADAPTER / "adapter_config.json").exists()
        or (ADAPTER / "adapter_model.safetensors").exists()
    )


def _jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if is_dataclass(value):
        return asdict(value)
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(v) for v in value]
    if hasattr(value, "__dict__"):
        return {k: _jsonable(v) for k, v in vars(value).items() if not k.startswith("_")}
    return str(value)


def _get_rules() -> RuleNormalizer:
    global _rules
    if _rules is None:
        _rules = RuleNormalizer()
    return _rules


def _get_lid() -> WordLanguageIdentifier:
    global _lid
    if _lid is None:
        _lid = WordLanguageIdentifier()
    return _lid


def _get_llm() -> Any:
    """Lazy-load the frozen run2 adapter once. Slow on CPU."""
    global _llm, _llm_error
    if _llm is not None:
        return _llm
    if _llm_error:
        raise RuntimeError(_llm_error)
    if not _adapter_ready():
        _llm_error = f"Run2 adapter missing at {ADAPTER}"
        raise RuntimeError(_llm_error)
    from src.model.normalize_llm import LlmNormalizer

    ncfg = _cfg().get("normalize") or {}
    has_cuda = _has_cuda()
    try:
        _llm = LlmNormalizer.from_pretrained(
            ADAPTER,
            max_new_tokens=int(ncfg.get("max_new_tokens", 256)),
            batch_size=1 if not has_cuda else int(ncfg.get("eval_batch_size", 16)),
            load_in_4bit=bool(ncfg.get("load_in_4bit", True)) and has_cuda,
            compute_logprob=True,
        )
    except Exception as exc:  # noqa: BLE001 — surface load failure to the UI
        _llm_error = str(exc)
        raise RuntimeError(_llm_error) from exc
    return _llm


def _pipeline_key(
    backend: str,
    lid_enabled: bool,
    protect_en_ne: bool,
    confidence_enabled: bool,
    threshold: float,
    abstain_sentence: bool,
) -> tuple[Any, ...]:
    return (
        backend,
        lid_enabled,
        protect_en_ne,
        confidence_enabled,
        round(threshold, 4),
        abstain_sentence,
    )


def get_pipeline(
    backend: str,
    *,
    lid_enabled: bool,
    protect_en_ne: bool,
    confidence_enabled: bool,
    threshold: float,
    abstain_sentence: bool,
) -> NormalizerPipeline:
    if backend not in BACKENDS:
        raise HTTPException(400, f"Unknown backend: {backend}")
    key = _pipeline_key(
        backend, lid_enabled, protect_en_ne, confidence_enabled, threshold, abstain_sentence
    )
    pipe = _pipes.get(key)
    if pipe is not None:
        return pipe

    cfg = _cfg()
    llm = None
    if backend in ("llm", "guarded", "hybrid"):
        llm = _get_llm()

    pipe = NormalizerPipeline(
        backend=backend,  # type: ignore[arg-type]
        adapter_dir=ADAPTER if backend != "rules" else None,
        max_new_tokens=int((cfg.get("normalize") or {}).get("max_new_tokens", 256)),
        batch_size=1 if not _has_cuda() else 8,
        load_in_4bit=False,
        guard_config=cfg.get("guard"),
        llm=llm,
        lid_enabled=lid_enabled,
        protect_en_ne=protect_en_ne,
        confidence_enabled=confidence_enabled,
        confidence_threshold=threshold,
        abstain_sentence=abstain_sentence,
    )
    if backend in ("rules", "guarded", "hybrid"):
        pipe._rules = _get_rules()
    if lid_enabled or protect_en_ne:
        pipe._lid = _get_lid()
    _pipes[key] = pipe
    return pipe


def _load_sentiment() -> list[dict[str, Any]]:
    global _sentiment_rows, _sentiment_by_id
    if _sentiment_rows is not None:
        return _sentiment_rows
    path = SENTIMENT_LLM if SENTIMENT_LLM.exists() else SENTIMENT_GOLD
    rows = list(read_jsonl(path))
    _sentiment_rows = rows
    _sentiment_by_id = {str(r["id"]): r for r in rows}
    return rows


class NormalizeRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)
    backend: Literal["rules", "llm", "guarded", "hybrid"] = "rules"
    lid_enabled: bool = True
    protect_en_ne: bool = True
    confidence_enabled: bool = True
    confidence_threshold: float = Field(0.5, ge=0.0, le=1.0)
    abstain_sentence: bool = True


class LidRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/status")
def status() -> dict[str, Any]:
    cfg = _cfg()
    ncfg = cfg.get("normalize") or {}
    conf = cfg.get("confidence") or {}
    lid = cfg.get("lid") or {}
    sentiment_ready = SENTIMENT_LLM.exists()
    n_sentiment = 0
    if sentiment_ready:
        n_sentiment = sum(1 for _ in SENTIMENT_LLM.open(encoding="utf-8") if _.strip())
    return {
        "project": "Roman Urdu Normalizer",
        "group": "Group 3",
        "members": [
            "Abrar Ali",
            "Sharjeel Anjum",
            "Mian Ahmad Mehmood",
            "Toqir Dar",
        ],
        "progress": {
            "done": [1, 2, 3, 4, 5],
            "pending": [6, 7],
            "sentiment_export_rows": n_sentiment,
        },
        "hardware": {
            "cuda": _has_cuda(),
            "adapter_ready": _adapter_ready(),
            "llm_loaded": _llm is not None,
            "llm_error": _llm_error,
        },
        "defaults": {
            "ui_backend": "rules",
            "config_backend": ncfg.get("backend", "hybrid"),
            "adapter": str(ncfg.get("adapter_dir", "adapters/normalize_qwen15_run2")),
            "lid_enabled": bool(lid.get("enabled", True)),
            "protect_en_ne": bool(lid.get("protect_en_ne", True)),
            "confidence_enabled": bool(conf.get("enabled", True)),
            "confidence_threshold": float(conf.get("threshold", 0.5)),
            "abstain_sentence": bool(conf.get("abstain_sentence", True)),
        },
        "files": {
            "sentiment_gold": SENTIMENT_GOLD.exists(),
            "sentiment_llm": sentiment_ready,
            "eval_run2": EVAL_RUN2.exists(),
        },
    }


@app.get("/api/progress")
def progress() -> dict[str, Any]:
    return {
        "modules": [
            {
                "id": 1,
                "name": "Rule baseline",
                "status": "done",
                "runtime": True,
                "summary": "Lexicon, curated maps, and context rules map noisy Roman Urdu to the project spelling.",
            },
            {
                "id": 2,
                "name": "Gold audit",
                "status": "done",
                "runtime": False,
                "summary": "Human review of Claude social gold: 40/40 agreement. Offline data quality, not a runtime stage.",
            },
            {
                "id": 3,
                "name": "LoRA run2",
                "status": "done",
                "runtime": True,
                "summary": "Frozen Qwen2.5-1.5B QLoRA. Backends: llm, guarded, hybrid. Beats rules on test_real WER.",
            },
            {
                "id": 4,
                "name": "Word LID",
                "status": "done",
                "runtime": True,
                "summary": "Tags UR / EN / NE / OTH and restores English words and names after normalize.",
            },
            {
                "id": 5,
                "name": "Confidence gate",
                "status": "done",
                "runtime": True,
                "summary": "Keeps original spelling when a token is unsure. Optional sentence abstain at threshold 0.50.",
            },
            {
                "id": 6,
                "name": "Transliteration",
                "status": "pending",
                "runtime": False,
                "summary": "Roman Urdu → Urdu script. Not started.",
            },
            {
                "id": 7,
                "name": "Sentiment F1",
                "status": "pending",
                "runtime": False,
                "summary": "Downstream sentiment comparison. The 19,417-row run2 LLM export is ready as input.",
            },
        ],
        "pipeline": [
            "normalize (rules | llm | guarded | hybrid)",
            "LID tag UR/EN/NE/OTH",
            "protect EN/NE surface forms",
            "confidence gate / sentence abstain",
        ],
        "sentiment_export": {
            "rows": 19417,
            "path": "results/sentiment/social_sentiment_run2_llm.jsonl",
            "ready": SENTIMENT_LLM.exists(),
        },
    }


@app.get("/api/examples")
def examples() -> dict[str, Any]:
    curated = [
        {
            "id": "demo-1",
            "source": "demo",
            "noisy": "mujhy kl ghr jana h please Nawaz movie dekhni hai",
            "gold": None,
        },
        {"id": "demo-2", "source": "uci", "noisy": "sahi bt h", "gold": None},
        {
            "id": "demo-3",
            "source": "demo",
            "noisy": "please Nawaz movie dekhni hai",
            "gold": None,
        },
    ]
    gold: list[dict[str, Any]] = []
    for split, n in (("test_social", 4), ("test_real", 3), ("test_social_uci", 2)):
        path = ROOT / "dataset" / "data" / "v4" / f"{split}.jsonl"
        if not path.exists():
            continue
        taken = 0
        for row in read_jsonl(path):
            noisy = str(row.get("noisy") or row.get("text") or "")
            if 8 <= len(noisy) <= 90:
                gold.append(
                    {
                        "id": row.get("id"),
                        "source": split,
                        "noisy": noisy,
                        "gold": row.get("normalized"),
                    }
                )
                taken += 1
            if taken >= n:
                break
    return {"examples": curated + gold}


@app.post("/api/normalize")
def normalize(req: NormalizeRequest) -> dict[str, Any]:
    text = req.text.strip()
    if not text:
        raise HTTPException(400, "Text is empty")
    if req.backend != "rules" and not _adapter_ready():
        raise HTTPException(400, "Run2 adapter is not available. Use backend=rules.")

    t0 = time.time()
    with _lock:
        try:
            pipe = get_pipeline(
                req.backend,
                lid_enabled=req.lid_enabled,
                protect_en_ne=req.protect_en_ne,
                confidence_enabled=req.confidence_enabled,
                threshold=req.confidence_threshold,
                abstain_sentence=req.abstain_sentence,
            )
            rules_only = _get_rules().normalize(text)
            result = pipe.normalize(text)
        except RuntimeError as exc:
            raise HTTPException(503, str(exc)) from exc
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(500, f"Normalize failed: {exc}") from exc

    payload = _jsonable(result)
    payload["rules_preview"] = {
        "normalized_text": rules_only["normalized_text"],
        "tokens": _jsonable(rules_only.get("tokens", [])),
    }
    payload["elapsed_ms"] = round((time.time() - t0) * 1000, 1)
    payload["requested_backend"] = req.backend
    return payload


@app.post("/api/lid")
def lid_tag(req: LidRequest) -> dict[str, Any]:
    preds = _get_lid().predict_text(req.text.strip())
    return {
        "text": req.text,
        "lid": [
            {"word": p.word, "lang": p.lang, "probability": p.probability, "how": p.how}
            for p in preds
        ],
    }


@app.get("/api/eval")
def eval_summary() -> dict[str, Any]:
    if not EVAL_RUN2.exists():
        raise HTTPException(404, "results/eval/run2/summary.json not found")
    run2 = json.loads(EVAL_RUN2.read_text(encoding="utf-8"))
    return {
        "run2": run2,
        "module2": {
            "sample": 40,
            "agreement": 1.0,
            "note": "Human vs Claude social gold: 40/40.",
        },
        "module5_rules": [
            {
                "split": "test_social",
                "n": 297,
                "wer_before": 0.1006,
                "wer_after": 0.1014,
                "ece": 0.0501,
                "keep_pct": 7.1,
            },
            {
                "split": "test_real",
                "n": 394,
                "wer_before": 0.2279,
                "wer_after": 0.2279,
                "ece": 0.0916,
                "keep_pct": 8.5,
            },
            {
                "split": "dev",
                "n": 4831,
                "wer_before": 0.2235,
                "wer_after": 0.2235,
                "ece": 0.1461,
                "keep_pct": 18.7,
            },
        ],
        "guidance": {
            "test_social": "rules",
            "test_real": "llm",
            "default": "hybrid",
        },
    }


@app.get("/api/eval/errors")
def eval_errors(
    split: str = Query("test_social"),
    backend: str = Query("rules"),
    limit: int = Query(8, ge=1, le=30),
) -> dict[str, Any]:
    path = ROOT / "results" / "eval" / "run2" / f"pred_{split}_{backend}.jsonl"
    if not path.exists():
        raise HTTPException(404, f"No predictions for {split}/{backend}")
    rows = list(read_jsonl(path))
    ranked = sorted(rows, key=lambda r: float(r.get("wer") or 0), reverse=True)
    misses = [r for r in ranked if float(r.get("wer") or 0) > 0][:limit]
    hits = [r for r in rows if float(r.get("wer") or 0) == 0][:limit]
    return {"split": split, "backend": backend, "n": len(rows), "misses": misses, "hits": hits}


@app.get("/api/dataset")
def dataset_stats() -> dict[str, Any]:
    if not STATS_PATH.exists():
        raise HTTPException(404, "dataset stats missing")
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    splits = {}
    for name in (
        "train",
        "dev",
        "test_real",
        "test_social",
        "test_social_uci",
        "test_synth_iid",
        "test_synth_ood",
    ):
        path = ROOT / "dataset" / "data" / "v4" / f"{name}.jsonl"
        if path.exists():
            splits[name] = sum(1 for line in path.open(encoding="utf-8") if line.strip())
    return {"stats": stats, "splits": splits}


@app.get("/api/dataset/sample")
def dataset_sample(
    split: str = Query("test_social"),
    limit: int = Query(12, ge=1, le=40),
) -> dict[str, Any]:
    try:
        rows = load_split(split)
    except FileNotFoundError as exc:
        raise HTTPException(404, str(exc)) from exc
    slim = []
    for row in rows[:limit]:
        slim.append(
            {
                "id": row.get("id"),
                "source": row.get("source"),
                "noisy": row.get("noisy") or row.get("text"),
                "normalized": row.get("normalized"),
                "split": row.get("split", split),
            }
        )
    return {"split": split, "n": len(rows), "rows": slim}


@app.get("/api/sentiment/stats")
def sentiment_stats() -> dict[str, Any]:
    rows = _load_sentiment()
    labels = Counter(str(r.get("label")) for r in rows)
    splits = Counter(str(r.get("split")) for r in rows)
    hit = sum(1 for r in rows if r.get("hit_token_limit"))
    empty = sum(1 for r in rows if not str(r.get("llm_normalized") or "").strip())
    changed = sum(
        1
        for r in rows
        if str(r.get("llm_normalized") or "").strip() != str(r.get("text") or "").strip()
    )
    return {
        "path": (SENTIMENT_LLM if SENTIMENT_LLM.exists() else SENTIMENT_GOLD)
        .relative_to(ROOT)
        .as_posix(),
        "llm_ready": SENTIMENT_LLM.exists(),
        "n": len(rows),
        "labels": dict(labels),
        "splits": dict(splits),
        "hit_token_limit": hit,
        "empty_llm": empty,
        "changed_by_llm": changed,
    }


@app.get("/api/sentiment")
def sentiment_list(
    q: str = Query(""),
    split: str = Query(""),
    label: str = Query(""),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=50),
) -> dict[str, Any]:
    rows = _load_sentiment()
    query = q.strip().lower()
    filtered = []
    for row in rows:
        if split and str(row.get("split")) != split:
            continue
        if label and str(row.get("label")) != label:
            continue
        if query:
            blob = " ".join(
                str(row.get(k) or "")
                for k in ("id", "text", "llm_normalized", "label", "split")
            ).lower()
            if query not in blob:
                continue
        filtered.append(row)
    start = (page - 1) * page_size
    chunk = filtered[start : start + page_size]
    slim = []
    for row in chunk:
        slim.append(
            {
                "id": row.get("id"),
                "split": row.get("split"),
                "label": row.get("label"),
                "text": row.get("text"),
                "llm_normalized": row.get("llm_normalized"),
                "hit_token_limit": bool(row.get("hit_token_limit")),
                "n_words": row.get("n_words"),
            }
        )
    return {
        "page": page,
        "page_size": page_size,
        "total": len(filtered),
        "pages": max(1, (len(filtered) + page_size - 1) // page_size),
        "rows": slim,
    }


@app.get("/api/sentiment/{row_id}")
def sentiment_one(row_id: str) -> dict[str, Any]:
    _load_sentiment()
    assert _sentiment_by_id is not None
    row = _sentiment_by_id.get(row_id)
    if row is None:
        raise HTTPException(404, f"Unknown id: {row_id}")
    return row


def _frontend_index() -> Path:
    dist_index = FRONTEND_DIST / "index.html"
    if dist_index.exists():
        return dist_index
    return FRONTEND / "index.html"


@app.get("/")
def index() -> FileResponse:
    return FileResponse(_frontend_index())


if (FRONTEND_DIST / "assets").exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")
elif FRONTEND.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND), name="static")


@app.get("/{full_path:path}")
def spa(full_path: str) -> FileResponse:
    if full_path.startswith("api"):
        raise HTTPException(404, "Not found")
    dist_file = FRONTEND_DIST / full_path
    if dist_file.is_file():
        return FileResponse(dist_file)
    index_path = _frontend_index()
    if index_path.exists():
        return FileResponse(index_path)
    raise HTTPException(404, "Frontend not built")
