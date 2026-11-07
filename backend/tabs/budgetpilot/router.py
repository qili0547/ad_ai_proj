"""FastAPI router for Step 1: BudgetPilot Daily Action Card (/api/budgetpilot)."""
from __future__ import annotations

from typing import Any, Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from .service import get_cached_or_solve, run_solver

router = APIRouter()


class SolveRequest(BaseModel):
    gsheet_id: Optional[str] = None
    xlsx_path: Optional[str] = None


@router.get("/data")
def get_budgetpilot_data() -> dict[str, Any]:
    """Return the current BudgetPilot Action Card payload."""
    try:
        return get_cached_or_solve()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to load BudgetPilot data: {exc}") from exc


@router.post("/solve")
def solve_budgetpilot(req: SolveRequest) -> dict[str, Any]:
    """Re-run the BudgetPilot solver (with optional Google Sheet ID or local xlsx path)."""
    try:
        return run_solver(xlsx_path=req.xlsx_path, gsheet_id=req.gsheet_id)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Solver execution failed: {exc}") from exc

