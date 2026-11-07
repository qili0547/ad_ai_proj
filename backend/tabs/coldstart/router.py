"""FastAPI router for Step 1: Cold Start Lab (/api/coldstart)."""
from __future__ import annotations

from typing import Any, Optional

from fastapi import APIRouter
from pydantic import BaseModel, Field

from .engine import get_coldstart_state

router = APIRouter()


class ColdStartEvaluateRequest(BaseModel):
    aov: float = 55.0
    gross_margin_pct: float = 65.0
    test_adsets: int = 4
    google_promo_credit: float = 500.0
    early_metrics: Optional[dict[str, float]] = None
    graduation_checks: dict[str, bool] = Field(default_factory=dict)


@router.get("/default")
def get_default_coldstart() -> dict[str, Any]:
    """Return the default Step 1 Cold Start state."""
    return get_coldstart_state()


@router.post("/evaluate")
def evaluate_coldstart(req: ColdStartEvaluateRequest) -> dict[str, Any]:
    """Recalculate Cold Start unit economics, funnel health monitor, and graduation progress."""
    return get_coldstart_state(
        aov=req.aov,
        gross_margin_pct=req.gross_margin_pct,
        test_adsets=req.test_adsets,
        google_promo_credit=req.google_promo_credit,
        early_metrics=req.early_metrics,
        graduation_checks=req.graduation_checks,
    )

