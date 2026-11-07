"""
BudgetPilot Phase-1 demo: simulate the Google Sheet an operator would fill in.

Creates BudgetPilot_Demo.xlsx (upload to / open in Google Sheets) with tabs:
  Config            key/value settings + industry-benchmark priors
  Fact_Daily_Data   30 days of the morning-check numbers
  Fact_Advertorial  14-day cumulative funnel per Meta pre-sell advertorial
  Action_Card       left empty; macro_solver.py writes it back

The store is fictional ("Kibblewise", smart pet feeder, AOV $149, ~$45k/mo spend).
Data is generated from known "true" saturation curves so the solver's recovery
can be checked (ground truth goes to output/ground_truth.json, never to the sheet).
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
rng = np.random.default_rng(20260927)

DAYS = 30
END = "2026-09-26"  # yesterday; today's card is for 2026-09-27
AOV = 149.0
BASE = 800.0  # organic + email + returning customers, $/day

# True daily response: R(x) = V * A / (A + K), A = normalized geometric adstock of spend
TRUTH = {
    "meta":            {"V": 5000.0, "K": 1200.0, "half_life": 2.0},
    "google_nonbrand": {"V": 4000.0, "K": 600.0,  "half_life": 1.0},
    "tiktok":          {"V": 1800.0, "K": 350.0,  "half_life": 3.0},
}
# How much each platform over-claims vs. true incremental sales
CLAIM_INFLATION = {"meta": 1.50, "google_nonbrand": 1.35, "tiktok": 1.30}
META_BRAND_HALO = 0.15  # share of Meta's true effect that converts through a Google brand search


def adstock(x, half_life):
    lam = 0.5 ** (1.0 / half_life)
    a = np.empty_like(x)
    a[0] = x[0]
    for t in range(1, len(x)):
        a[t] = (1 - lam) * x[t] + lam * a[t - 1]
    return a


def jitter(n, pct):
    return 1 + rng.normal(0, pct, n)


def spend_paths():
    d = np.arange(DAYS)
    # Meta: previous agency scaled it from ~$620 to ~$900/day in weeks 2-3
    meta = np.where(d < 10, 620, np.where(d < 23, 620 + (d - 9) * 22, 900)).astype(float)
    meta *= jitter(DAYS, 0.05)
    # Google non-brand: budget-limited; previous agency tested a push week and a cut week while Meta was flat
    google = np.select([d < 2, d < 7, d < 22, d < 27], [320, 460, 340, 235], 355).astype(float)
    google *= jitter(DAYS, 0.05)
    # TikTok: a few flighting tests
    tiktok = np.select([d < 8, d < 16, d < 23], [170, 340, 200], 250).astype(float)
    tiktok *= jitter(DAYS, 0.07)
    brand = 62 * jitter(DAYS, 0.08)
    return {"meta": meta, "google_nonbrand": google, "tiktok": tiktok, "google_brand": brand}


def main():
    dates = pd.date_range(end=END, periods=DAYS)
    s = spend_paths()
    resp = {}
    for c, p in TRUTH.items():
        a = adstock(s[c], p["half_life"])
        resp[c] = p["V"] * a / (a + p["K"])
    # Brand search = people who already know the brand (would buy anyway) + people Meta ads sent to search.
    # Meta's total effect is unchanged; META_BRAND_HALO of it lands as brand-search orders that Google claims.
    brand_organic = s["google_brand"] * 4.9 * jitter(DAYS, 0.10)
    brand_rev = brand_organic + META_BRAND_HALO * resp["meta"]
    true_sales = BASE + brand_organic + sum(resp.values())
    net_sales = true_sales * jitter(DAYS, 0.03)
    orders = np.round(net_sales / (AOV * jitter(DAYS, 0.03))).astype(int)

    # Search spill-over: Meta/TikTok create demand that shows up as search volume
    search_demand = 470 + 0.11 * s["meta"] + 0.08 * s["tiktok"]
    lost_is = np.clip(1 - s["google_nonbrand"] / search_demand + rng.normal(0, 0.015, DAYS), 0.02, 0.9)
    freq = 1.55 + 0.0015 * s["meta"] + 0.012 * np.arange(DAYS) + rng.normal(0, 0.05, DAYS)

    fact = pd.DataFrame({
        "date": dates.strftime("%Y-%m-%d"),
        "spend_google_brand": s["google_brand"].round(2),
        "spend_google_nonbrand": s["google_nonbrand"].round(2),
        "spend_meta": s["meta"].round(2),
        "spend_tiktok": s["tiktok"].round(2),
        "shopify_net_sales": net_sales.round(2),
        "shopify_orders": orders,
        "google_lost_is_budget": lost_is.round(3),
        "meta_frequency": freq.round(2),
        "google_brand_conv_value": brand_rev.round(2),
        "google_reported_conv_value": (resp["google_nonbrand"] * CLAIM_INFLATION["google_nonbrand"] * jitter(DAYS, 0.08)).round(2),
        "meta_reported_conv_value": (resp["meta"] * CLAIM_INFLATION["meta"] * jitter(DAYS, 0.08)).round(2),
        "tiktok_reported_conv_value": (resp["tiktok"] * CLAIM_INFLATION["tiktok"] * jitter(DAYS, 0.10)).round(2),
    })

    # Meta advertorial race, last 14 days. cpv = cost per landing-page view.
    advs = [
        # id, title_en, title_zh, days_live, lp_views, cpv, ctr_true, cvr_true, is_new
        ("ADV-01", "Why vets warn against free-feeding", "兽医为什么反对自由采食", 14, 7600, 0.55, 0.180, 0.055, False),
        ("ADV-02", "I tracked my cat's weight for 90 days", "我记录了猫咪 90 天的体重", 14, 6200, 0.55, 0.150, 0.050, False),
        ("ADV-03", "5 smart feeders tested side by side", "5 款智能喂食器横评", 14, 5000, 0.55, 0.120, 0.040, False),
        ("ADV-04", "The 3 a.m. meow problem, solved", "凌晨三点猫叫的解决方案", 2, 700, 0.55, 0.200, 0.060, True),
        ("ADV-05", "Portion control for multi-cat homes", "多猫家庭的分量控制", 2, 500, 0.55, 0.100, 0.030, True),
        ("ADV-06", "Vacation-proof feeding", "出门旅行也不怕断粮", 10, 3200, 0.55, 0.135, 0.046, False),
    ]
    adv_rows = []
    for aid, en, zh, days, views, cpv, ctr, cvr, new in advs:
        clicks = rng.binomial(views, ctr)
        purch = rng.binomial(clicks, cvr)
        adv_rows.append({
            "advertorial_id": aid, "title_en": en, "title_zh": zh,
            "source": "AI-generated (new)" if new else "Live",
            "days_live": days, "spend": round(views * cpv * float(jitter(1, 0.04)[0]), 2),
            "lp_views": views, "outbound_clicks": int(clicks), "purchases": int(purch),
        })
    adv = pd.DataFrame(adv_rows)

    config = pd.DataFrame([
        ("store_name", "Kibblewise Smart Feeder (sample store)", "Fictional demo brand"),
        ("currency", "USD", ""),
        ("aov", AOV, "Average order value, Shopify net"),
        ("gross_margin", 0.55, "After COGS, shipping, payment fees. Breakeven mROAS = 1 / margin"),
        ("max_daily_budget", 1700, "Client's hard ceiling ($50k / month)"),
        ("damping_max_step", 0.15, "Max single-day budget change per channel"),
        ("hold_band", 0.05, "Moves smaller than this are noise -> hold"),
        ("confidence_hold_low", 0.20, "If P(mROAS > breakeven) is between low and high -> hold"),
        ("confidence_hold_high", 0.80, ""),
        ("explore_share", 0.12, "Share of Meta budget reserved for new advertorials"),
        ("min_views_mature", 1500, "Advertorials below this many LP views are still in exploration"),
        ("kill_credible_level", 0.95, "Kill if the upper bound of this credible interval < breakeven"),
        ("meta_frequency_cap", 3.5, "Above this, Meta increases are blocked (creative fatigue)"),
        ("lost_is_target", 0.10, "Target Google Search Lost IS (budget)"),
        ("baseline_mer", 3.40, "Pre-engagement 30-day blended MER used for revenue share"),
        # Industry-benchmark priors (Bayesian humility). Deliberately not equal to the truth.
        ("prior.meta.V", 4600, "Ceiling: max incremental net sales / day"),
        ("prior.meta.K", 1100, "Spend at which half the ceiling is reached"),
        ("prior.meta.half_life", 2.0, "Days until an ad dollar's effect halves"),
        ("prior.google_nonbrand.V", 3600, ""),
        ("prior.google_nonbrand.K", 560, ""),
        ("prior.google_nonbrand.half_life", 1.0, ""),
        ("prior.tiktok.V", 1650, ""),
        ("prior.tiktok.K", 330, ""),
        ("prior.tiktok.half_life", 2.5, ""),
        ("prior.base", 1000, "Non-paid baseline sales / day, incl. people who already search the brand"),
        ("prior.sd_log", 0.45, "Prior width (log scale) for all curve parameters"),
        ("prior.ctr_mean", 0.12, "Benchmark advertorial click-out rate"),
        ("prior.ctr_strength", 20, "Pseudo-observations behind the CTR prior"),
        ("prior.cvr_mean", 0.035, "Benchmark site conversion rate from advertorial"),
        ("prior.cvr_strength", 60, ""),
    ], columns=["key", "value", "note"])

    out = HERE / "BudgetPilot_Demo.xlsx"
    with pd.ExcelWriter(out, engine="openpyxl") as xw:
        config.to_excel(xw, sheet_name="Config", index=False)
        fact.to_excel(xw, sheet_name="Fact_Daily_Data", index=False)
        adv.to_excel(xw, sheet_name="Fact_Advertorial", index=False)
        pd.DataFrame({"note": ["Run macro_solver.py to fill this tab"]}).to_excel(xw, sheet_name="Action_Card", index=False)
    (HERE / "output").mkdir(exist_ok=True)
    truth = {c: dict(p, mroas_at_last_spend=p["V"] * p["K"] / (s[c][-1] + p["K"]) ** 2) for c, p in TRUTH.items()}
    (HERE / "output" / "ground_truth.json").write_text(json.dumps({"base_incl_organic_brand": BASE + float(brand_organic.mean()), "meta_brand_halo": META_BRAND_HALO, "channels": truth}, indent=2))
    print(f"Wrote {out}")
    print(fact.tail(3).to_string(index=False))


if __name__ == "__main__":
    main()
