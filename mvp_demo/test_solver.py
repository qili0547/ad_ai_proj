"""
RFC-001 MVP Verification Checklist as tests.  Run:  python test_solver.py   (or pytest)
"""
from pathlib import Path

import numpy as np

import macro_solver as ms

HERE = Path(__file__).parent


def cfg():
    c, _, _ = ms.load(HERE / "BudgetPilot_Demo.xlsx")
    return c


SIGNALS = {"lost_is_7d": 0.38, "meta_freq_7d": 2.0, "freq_cap": 3.5, "creatives_exhausted": False}


def test_damping_when_meta_marginal_is_zero():
    """Inject Meta mROAS = 0: the cut must be exactly -15.0%, never deeper."""
    c = cfg()
    d = ms.decide_channel("meta", 900.0, np.zeros(4000), np.zeros(4000), c, SIGNALS)
    assert abs(d["target"] / 900.0 - 1 - (-0.15)) < 1e-12
    assert d["constraints"] == ["MAX_STEP_DAMPING_15_PERCENT"]


def test_capital_preserved_when_every_channel_is_saturated():
    """All channels below breakeven: total spend falls, gap is capital_preserved_usd, nothing gets increased."""
    c = cfg()
    current = {"google_nonbrand": 350.0, "meta": 900.0, "tiktok": 250.0, "google_brand": 60.0}
    decisions = {ch: ms.decide_channel(ch, current[ch], np.full(4000, 0.5), np.full(4000, current[ch] * 0.3), c, SIGNALS)
                 for ch in ms.CHANNELS}
    p = ms.apply_portfolio(decisions, current, c)
    assert all(decisions[ch]["target"] < current[ch] for ch in ms.CHANNELS)
    assert p["new_total"] < p["current_total"]
    assert abs(p["capital_preserved_usd"] - (p["current_total"] - p["new_total"])) < 1e-9
    assert "CAPITAL_PRESERVATION_TRIGGERED" in p["constraints"]


def test_google_increase_capped_by_search_headroom():
    c = cfg()
    sig = dict(SIGNALS, lost_is_7d=0.05)  # almost no unserved searches
    d = ms.decide_channel("google_nonbrand", 350.0, np.full(4000, 3.0), np.full(4000, 700.0), c, sig)
    assert d["target"] <= 350.0 / 0.95 + 1e-9
    assert "SEARCH_IS_SATURATED" in d["constraints"]


def test_uncertain_channel_holds():
    c = cfg()
    be = 1 / c["gross_margin"]
    draws = np.r_[np.full(2000, be * 1.2), np.full(2000, be * 0.8)]  # 50% chance profitable
    d = ms.decide_channel("tiktok", 250.0, draws, np.full(4000, 350.0), c, SIGNALS)
    assert d["target"] == 250.0 and d["constraints"] == ["LOW_CONFIDENCE_HOLD"]


def test_full_run_passes_checklist_and_blocks_missing_fields():
    c, fact, adv = ms.load(HERE / "BudgetPilot_Demo.xlsx")
    res = ms.solve(c, fact, adv)
    assert all(i["pass"] for i in res["audit"]["checklist"])
    assert "google_brand" not in ms.CHANNELS  # brand search is never a regressor
    for ch in res["channels"]:
        assert abs(ch["delta_pct"]) <= 0.15 + 1e-9
    res["channels"][0]["binding_constraint"] = ""
    y = fact["shopify_net_sales"].to_numpy(float)
    try:
        ms.checklist(res, c, y, fact)
    except RuntimeError:
        return
    raise AssertionError("checklist did not block a card with no binding constraint")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS  {name}")
