"""
End-to-end API tests for FastAPI backend (/api/tabs, /api/healthcheck/*, /api/budgetpilot/*, /api/snapshot).
"""
from __future__ import annotations

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_serve_index_and_tabs():
    r_idx = client.get("/")
    assert r_idx.status_code == 200
    assert "BudgetPilot OS" in r_idx.text
    assert "/tabs/healthcheck.js" in r_idx.text
    assert "/tabs/coldstart.js" in r_idx.text
    assert "/tabs/budgetpilot.js" in r_idx.text
    assert "/tabs/backtest.js" in r_idx.text

    r_tabs = client.get("/api/tabs")
    assert r_tabs.status_code == 200
    tabs = r_tabs.json()["tabs"]
    tab_ids = [t["id"] for t in tabs]
    assert tab_ids == ["healthcheck", "coldstart", "budgetpilot", "backtest"]

    r_bt = client.get("/api/backtest/status")
    assert r_bt.status_code == 200
    assert r_bt.json()["status"] == "work_in_progress"


def test_healthcheck_endpoints():
    r_chk = client.get("/api/healthcheck/checklist")
    assert r_chk.status_code == 200
    assert r_chk.json()["total_max_score"] == 100

    r_demo = client.get("/api/healthcheck/demo/unready")
    assert r_demo.status_code == 200
    data = r_demo.json()
    assert "scores" in data
    assert data["scores"]["auto_max"] == 40
    assert data["scores"]["manual_max"] == 60


def test_budgetpilot_endpoint():
    r_bp = client.get("/api/budgetpilot/data")
    assert r_bp.status_code == 200
    data = r_bp.json()
    assert "meta" in data
    assert "channels" in data
    assert "advertorials" in data
    assert "audit" in data
    assert all(c["pass"] for c in data["audit"]["checklist"])


def test_snapshot_export_bundles_all_assets_and_states():
    r_snap = client.post(
        "/api/snapshot",
        json={"active_tab": "healthcheck", "lang": "zh", "tabs": {}},
    )
    assert r_snap.status_code == 200
    html = r_snap.text
    assert "window.__SNAPSHOT_STATE__ =" in html
    assert 'data-inlined="styles/main.css"' in html
    assert 'data-inlined="styles/healthcheck.css"' in html
    assert 'data-inlined="styles/coldstart.css"' in html
    assert 'data-inlined="styles/budgetpilot.css"' in html
    assert 'data-inlined="styles/backtest.css"' in html
    assert 'data-inlined="tabs/healthcheck.js"' in html
    assert 'data-inlined="tabs/coldstart.js"' in html
    assert 'data-inlined="tabs/budgetpilot.js"' in html
    assert 'data-inlined="tabs/backtest.js"' in html
    assert 'id: "backtest"' in html
    # Ensure all four tabs' state payloads are embedded in the standalone snapshot
    assert '"healthcheck"' in html
    assert '"coldstart"' in html
    assert '"budgetpilot"' in html
    assert '"backtest"' in html

