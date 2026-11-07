"""FastAPI router for Step 3: Backtest Validation (/api/backtest) — Work in Progress placeholder."""
from __future__ import annotations

from typing import Any

from fastapi import APIRouter

router = APIRouter()


def get_backtest_placeholder_state() -> dict[str, Any]:
    """Return default Work-in-Progress state for Step 3 Backtest Validation."""
    return {
        "status": "work_in_progress",
        "step": "Step 3",
        "badge": {
            "zh": "WORK IN PROGRESS · 模块开发中",
            "en": "WORK IN PROGRESS · UNDER CONSTRUCTION",
        },
        "title": {
            "zh": "Step 3 · 回测验证 (Backtest Validation)",
            "en": "Step 3 · Backtest Validation",
        },
        "subtitle": {
            "zh": "基于历史投放序列的滚动重放（Rolling-Origin Replay）与反事实收益验证（Counterfactual Lift Verification）模块正在开发中。",
            "en": "Rolling-origin historical replay and counterfactual lift verification are currently work in progress.",
        },
    }


@router.get("/status")
def get_backtest_status() -> dict[str, Any]:
    """Return status metadata for Step 3 Backtest Validation."""
    return get_backtest_placeholder_state()

