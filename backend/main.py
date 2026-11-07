"""
Main FastAPI application for BudgetPilot Agency OS.
Provides modular tab APIs:
  - /api/healthcheck/*  (Step 0: Pre-Ad Spend Website Health Check)
  - /api/budgetpilot/*  (Step 1: Daily Budget Allocation & Advertorial Bandit)
  - /api/snapshot       (Export self-contained static HTML snapshot)
And serves the modular multi-tab frontend from /frontend.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from .snapshot import build_snapshot_html
from .tabs.backtest.router import (
    get_backtest_placeholder_state,
    router as backtest_router,
)
from .tabs.budgetpilot.router import router as budgetpilot_router
from .tabs.budgetpilot.service import get_cached_or_solve
from .tabs.coldstart.engine import get_coldstart_state
from .tabs.coldstart.router import router as coldstart_router
from .tabs.healthcheck.router import router as healthcheck_router
from .tabs.healthcheck.scanner import get_demo_preset

ROOT_DIR = Path(__file__).resolve().parents[1]
FRONTEND_DIR = ROOT_DIR / "frontend"

app = FastAPI(
    title="BudgetPilot Agency OS",
    description="Modular Multi-Tab Tech-Enabled Ad Agency Operating System (Step 0 Health Check + Step 1 Cold Start + Step 2 BudgetPilot + Step 3 Backtest)",
    version="2.2.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register modular tab routers (To add a new tab in the future: include its router here)
app.include_router(healthcheck_router, prefix="/api/healthcheck", tags=["Step 0: Health Check"])
app.include_router(coldstart_router, prefix="/api/coldstart", tags=["Step 1: Cold Start"])
app.include_router(budgetpilot_router, prefix="/api/budgetpilot", tags=["Step 2: BudgetPilot"])
app.include_router(backtest_router, prefix="/api/backtest", tags=["Step 3: Backtest Validation"])


class SnapshotRequest(BaseModel):
    active_tab: str = "healthcheck"
    lang: str = "zh"
    tabs: dict[str, Any] = Field(default_factory=dict)


@app.get("/api/tabs")
def list_registered_tabs() -> dict[str, Any]:
    """Return metadata for available backend tab modules."""
    return {
        "tabs": [
            {
                "id": "healthcheck",
                "step": "Step 0",
                "api_prefix": "/api/healthcheck",
                "title": {"zh": "Step 0 · 网站体检", "en": "Step 0 · Health Check"},
            },
            {
                "id": "coldstart",
                "step": "Step 1",
                "api_prefix": "/api/coldstart",
                "title": {"zh": "Step 1 · 冷启动测款", "en": "Step 1 · Cold Start"},
            },
            {
                "id": "budgetpilot",
                "step": "Step 2",
                "api_prefix": "/api/budgetpilot",
                "title": {"zh": "Step 2 · 每日调仓", "en": "Step 2 · BudgetPilot"},
            },
            {
                "id": "backtest",
                "step": "Step 3",
                "api_prefix": "/api/backtest",
                "title": {"zh": "Step 3 · 回测验证", "en": "Step 3 · Backtest"},
            },
        ]
    }


@app.post("/api/snapshot", response_class=HTMLResponse)
def export_snapshot(req: SnapshotRequest) -> HTMLResponse:
    """
    Build a standalone, single-file HTML snapshot containing all frontend assets and tab states.
    If any tab state is omitted by the caller, populate sensible defaults so all tabs work offline.
    """
    tabs_state = dict(req.tabs or {})
    if "healthcheck" not in tabs_state or not tabs_state["healthcheck"]:
        tabs_state["healthcheck"] = get_demo_preset("empty")
    if "coldstart" not in tabs_state or not tabs_state["coldstart"]:
        tabs_state["coldstart"] = get_coldstart_state()
    if "budgetpilot" not in tabs_state or not tabs_state["budgetpilot"]:
        tabs_state["budgetpilot"] = get_cached_or_solve()
    if "backtest" not in tabs_state or not tabs_state["backtest"]:
        tabs_state["backtest"] = get_backtest_placeholder_state()

    html = build_snapshot_html(
        {
            "active_tab": req.active_tab,
            "lang": req.lang,
            "tabs": tabs_state,
        }
    )
    return HTMLResponse(content=html)


# Mount static frontend directories
if (FRONTEND_DIR / "styles").exists():
    app.mount("/styles", StaticFiles(directory=str(FRONTEND_DIR / "styles")), name="styles")
if (FRONTEND_DIR / "core").exists():
    app.mount("/core", StaticFiles(directory=str(FRONTEND_DIR / "core")), name="core")
if (FRONTEND_DIR / "tabs").exists():
    app.mount("/tabs", StaticFiles(directory=str(FRONTEND_DIR / "tabs")), name="tabs")


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(str(FRONTEND_DIR / "index.html"))

