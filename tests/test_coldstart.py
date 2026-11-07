"""
Unit and API tests for Step 1 Cold Start module (Unit Economics, Playbook, Funnel Monitor, Graduation Gate).
"""
from __future__ import annotations

from fastapi.testclient import TestClient

from backend.main import app
from backend.tabs.coldstart.engine import (
    calculate_unit_economics,
    evaluate_early_metrics,
)

client = TestClient(app)


def test_calculate_unit_economics_math():
    res = calculate_unit_economics(aov=100.0, gross_margin_pct=60.0, test_adsets=3, google_promo_credit=500.0)
    assert res["breakeven_cpa"] == 60.0
    assert res["cogs_per_order"] == 40.0
    assert res["breakeven_roas"] == 1.67
    assert res["stop_loss"]["noise_hold_usd"] == 48.0
    assert res["stop_loss"]["soft_kill_usd"] == 90.0
    assert res["stop_loss"]["hard_kill_usd"] == 132.0
    bp = res["budget_plan"]
    assert bp["daily_per_adset_usd"] == 30.0
    assert bp["daily_meta_usd"] == 90.0
    assert bp["daily_google_usd"] == 40.0
    assert bp["daily_total_usd"] == 130.0
    assert bp["total_14d_usd"] == 1820.0
    assert round(bp["meta_share"] + bp["google_share"], 2) == 1.0


def test_evaluate_early_metrics_healthy_and_weak_hook():
    healthy = evaluate_early_metrics(
        raw_metrics={
            "spend": 620.0,
            "impressions": 38500,
            "views_3s": 12700,
            "link_clicks": 615,
            "add_to_carts": 52,
            "purchases": 14,
        },
        breakeven_cpa=52.0,
        aov=80.0,
    )
    cards = {c["id"]: c for c in healthy["cards"]}
    assert cards["hook_rate"]["status"] == "pass"
    assert cards["ctr"]["status"] == "pass"
    assert cards["cpa"]["status"] == "pass"

    weak_hook = evaluate_early_metrics(
        raw_metrics={
            "spend": 195.0,
            "impressions": 11200,
            "views_3s": 1850,
            "link_clicks": 78,
            "add_to_carts": 5,
            "purchases": 1,
        },
        breakeven_cpa=52.0,
        aov=80.0,
    )
    weak_cards = {c["id"]: c for c in weak_hook["cards"]}
    assert weak_cards["hook_rate"]["status"] == "fail"
    assert weak_cards["ctr"]["status"] == "fail"
    assert weak_cards["cpa"]["status"] == "fail"


def test_coldstart_api_endpoints():
    r_def = client.get("/api/coldstart/default")
    assert r_def.status_code == 200
    data = r_def.json()
    assert "calculator" in data
    assert "playbook" in data
    assert "monitor" in data
    assert "glossary" in data
    assert "graduation" in data
    assert len(data["glossary"]) >= 7
    assert len(data["graduation"]["items"]) == 4

    r_eval = client.post(
        "/api/coldstart/evaluate",
        json={
            "aov": 120.0,
            "gross_margin_pct": 65.0,
            "test_adsets": 4,
            "google_promo_credit": 500.0,
            "early_metrics": {
                "spend": 500.0,
                "impressions": 25000,
                "views_3s": 8000,
                "link_clicks": 450,
                "add_to_carts": 40,
                "purchases": 10,
            },
            "graduation_checks": {
                "grad_days": True,
                "grad_orders": True,
                "grad_winner": True,
                "grad_search": True,
            },
        },
    )
    assert r_eval.status_code == 200
    ev = r_eval.json()
    assert ev["calculator"]["breakeven_cpa"] == 78.0
    assert ev["monitor"]["inputs"]["purchases"] == 10
    assert ev["graduation"]["ready_for_step2"] is True

