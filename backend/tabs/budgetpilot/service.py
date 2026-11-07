"""
Service layer for Step 1: BudgetPilot Daily Action Card.
Wraps mvp_demo/macro_solver.py cleanly without duplicating solver math.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Optional

ROOT_DIR = Path(__file__).resolve().parents[3]
MVP_DIR = ROOT_DIR / "mvp_demo"
if str(MVP_DIR) not in sys.path:
    sys.path.insert(0, str(MVP_DIR))

import macro_solver  # noqa: E402


def get_cached_or_solve() -> dict[str, Any]:
    """Return cached action_card.json if available, otherwise run the solver on demo data."""
    cached_path = MVP_DIR / "output" / "action_card.json"
    if cached_path.exists():
        try:
            return json.loads(cached_path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return run_solver()


def run_solver(xlsx_path: Optional[str] = None, gsheet_id: Optional[str] = None) -> dict[str, Any]:
    """Load data from Excel or Google Sheet, execute macro_solver.solve(), and persist outputs."""
    target_xlsx = xlsx_path or str(MVP_DIR / "BudgetPilot_Demo.xlsx")
    cfg, fact, adv = macro_solver.load(xlsx=target_xlsx if not gsheet_id else None, gsheet_id=gsheet_id)
    res = macro_solver.solve(cfg, fact, adv)
    out_xlsx = str(MVP_DIR / "BudgetPilot_Output.xlsx") if gsheet_id else target_xlsx
    macro_solver.write_outputs(res, out_xlsx)
    return res

