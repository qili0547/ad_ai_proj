"""FastAPI router for Step 0: Ads Readiness Health Check (/api/healthcheck)."""
from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from .checklist import evaluate_report, get_checklist_schema
from .scanner import get_demo_preset, scan_store

router = APIRouter()


class ScanRequest(BaseModel):
    url: str
    manual_checks: dict[str, bool] = Field(default_factory=dict)


class EvaluateRequest(BaseModel):
    url: str = ""
    auto_results: dict[str, dict[str, Any]] = Field(default_factory=dict)
    manual_checks: dict[str, bool] = Field(default_factory=dict)
    manual_hints: dict[str, dict[str, Any]] = Field(default_factory=dict)
    scan_meta: dict[str, Any] = Field(default_factory=dict)


@router.get("/checklist")
def get_checklist() -> dict[str, Any]:
    """Return the static 7-section checklist schema and scoring weights."""
    return get_checklist_schema()


@router.get("/demo/{preset}")
def get_demo(preset: str = "empty") -> dict[str, Any]:
    """Return a pre-populated Step 0 Health Check report ('empty', 'unready', or 'ready')."""
    if preset not in {"empty", "unready", "ready"}:
        raise HTTPException(status_code=400, detail="Preset must be 'empty', 'unready', or 'ready'")
    return get_demo_preset(preset)


@router.post("/scan")
async def run_scan(req: ScanRequest) -> dict[str, Any]:
    """Scan an external store URL and return auto-verified + manual checklist results."""
    if not req.url or not req.url.strip():
        raise HTTPException(status_code=400, detail="Store URL is required")
    try:
        return await scan_store(req.url, manual_checks=req.manual_checks)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Scan failed: {exc}") from exc


@router.post("/evaluate")
def recalculate_report(req: EvaluateRequest) -> dict[str, Any]:
    """Re-evaluate scores and prioritized improvements when manual checkboxes change."""
    return evaluate_report(
        url=req.url,
        auto_results=req.auto_results,
        manual_checks=req.manual_checks,
        manual_hints=req.manual_hints,
        scan_meta=req.scan_meta,
    )

