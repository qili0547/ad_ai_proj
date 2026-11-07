"""
macro_solver.py - BudgetPilot Phase-1 single-file solver (RFC-001, Module 1-4).

    python macro_solver.py                        # reads BudgetPilot_Demo.xlsx next to this file
    python macro_solver.py --xlsx other.xlsx
    python macro_solver.py --gsheet-id <ID>       # Google Sheet shared as "anyone with the link can view"

Pipeline (RFC section 6):
    Step A  fit to Shopify net sales only (ground truth). Brand search is a harvest channel, not a cause:
            its spend is not a regressor and its revenue is not subtracted. Existing brand demand lands in
            the baseline; brand searches that Meta/TikTok create rise and fall with their spend and are
            credited to them.
    Step B  geometric adstock + single-shape Hill curve per channel, MAP fit with benchmark priors,
            Laplace posterior for uncertainty
    Step C  instantaneous mROAS = dR/dx vs breakeven 1/margin, then constraints:
            hold band, confidence hold, 15% damping, search-IS headroom, frequency cap, budget cap,
            capital preservation (freed money is never force-fed to another channel)
    Step D  Beta-Bernoulli two-stage advertorial race, Thompson allocation, 95% kill rule

Outputs: Action_Card / Advertorial_Plan / Audit_Log tabs written back to the workbook,
         output/action_card.json and output/dashboard.html.
"""
import argparse
import io
import json
import time
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.signal import lfilter

HERE = Path(__file__).parent
CHANNELS = ["google_nonbrand", "meta", "tiktok"]
LABEL = {
    "google_nonbrand": {"en": "Google Search (non-brand)", "zh": "Google 搜索（非品牌词）"},
    "meta": {"en": "Meta", "zh": "Meta"},
    "tiktok": {"en": "TikTok", "zh": "TikTok"},
}
REPORTED_COL = {"google_nonbrand": "google_reported_conv_value", "meta": "meta_reported_conv_value",
                "tiktok": "tiktok_reported_conv_value"}
CONSTRAINT_PLAIN = {
    "MAX_STEP_DAMPING_15_PERCENT": {"en": "the 15% daily change limit", "zh": "单日 15% 调整上限"},
    "SEARCH_IS_SATURATED": {"en": "no unserved searches left to buy", "zh": "已无可购买的搜索展示"},
    "BUDGET_CAP": {"en": "your daily budget ceiling", "zh": "日预算上限"},
    "OPTIMUM_REACHED": {"en": "it reaches its profit-maximizing level", "zh": "已达利润最优点"},
}
N_DRAWS = 4000
RNG = np.random.default_rng(7)


# --------------------------------------------------------------------------- load
def load(xlsx=None, gsheet_id=None):
    if gsheet_id:
        url = f"https://docs.google.com/spreadsheets/d/{gsheet_id}/export?format=xlsx"
        src = io.BytesIO(urllib.request.urlopen(url, timeout=30).read())
    else:
        src = xlsx
    sheets = pd.read_excel(src, sheet_name=None)
    cfg = {}
    for k, v in zip(sheets["Config"]["key"], sheets["Config"]["value"]):
        try:
            v = float(v)
        except (TypeError, ValueError):
            pass
        cfg[str(k)] = v
    fact = sheets["Fact_Daily_Data"].copy()
    fact["date"] = pd.to_datetime(fact["date"]).dt.strftime("%Y-%m-%d")
    return cfg, fact.sort_values("date").reset_index(drop=True), sheets["Fact_Advertorial"].copy()


# --------------------------------------------------------------------------- model
def adstock(x, half_life):
    """Normalized geometric adstock: steady state equals spend, so V and K stay in $/day."""
    lam = 0.5 ** (1.0 / half_life)
    return lfilter([1 - lam], [1, -lam], x, zi=[lam * x[0]])[0]


def hill(a, V, K):
    return V * a / (a + K)


def mroas(x, V, K):
    return V * K / (x + K) ** 2


class ChannelModel:
    """theta = [log base, log sigma, (log V, log K, log half_life) x channel]."""

    def __init__(self, spend, y, cfg):
        self.spend, self.y = spend, y
        self.sd = cfg["prior.sd_log"]
        self.mu = [np.log(cfg["prior.base"]), None]
        for c in CHANNELS:
            self.mu += [np.log(cfg[f"prior.{c}.V"]), np.log(cfg[f"prior.{c}.K"]), np.log(cfg[f"prior.{c}.half_life"])]

    def unpack(self, th):
        base, sigma = np.exp(th[0]), np.exp(th[1])
        ch = {c: dict(zip(("V", "K", "half_life"), np.exp(th[2 + 3 * i: 5 + 3 * i]))) for i, c in enumerate(CHANNELS)}
        return base, sigma, ch

    def predict(self, th):
        base, _, ch = self.unpack(th)
        contrib = {c: hill(adstock(self.spend[c], p["half_life"]), p["V"], p["K"]) for c, p in ch.items()}
        return base + sum(contrib.values()), contrib

    def neg_log_post(self, th):
        pred, _ = self.predict(th)
        sigma = np.exp(th[1])
        nll = len(self.y) * th[1] + 0.5 * np.sum((self.y - pred) ** 2) / sigma ** 2
        prior = 0.5 * ((th[0] - self.mu[0]) / 0.5) ** 2
        prior += sum(0.5 * ((th[i] - self.mu[i]) / self.sd) ** 2 for i in range(2, len(th)))
        return nll + prior

    def fit(self):
        start = np.array([self.mu[0], np.log(0.05 * self.y.mean())] + self.mu[2:])
        bounds = [(0, 12), (0, 12)] + [(np.log(50), np.log(1e5)), (np.log(10), np.log(1e5)), (np.log(0.3), np.log(10))] * len(CHANNELS)
        best = None
        for k in range(6):
            s0 = start if k == 0 else start + RNG.normal(0, 0.3, len(start))
            r = minimize(self.neg_log_post, s0, method="L-BFGS-B", bounds=bounds)
            if best is None or r.fun < best.fun:
                best = r
        self.map = best.x
        H = numerical_hessian(self.neg_log_post, self.map)
        w, U = np.linalg.eigh(H)
        cov = U @ np.diag(1 / np.maximum(w, 1e-6)) @ U.T
        self.draws = RNG.multivariate_normal(self.map, cov, N_DRAWS)
        return self


def numerical_hessian(f, x, h=1e-3):
    n = len(x)
    H = np.zeros((n, n))
    E = np.eye(n) * h
    for i in range(n):
        for j in range(i, n):
            H[i, j] = H[j, i] = (f(x + E[i] + E[j]) - f(x + E[i] - E[j]) - f(x - E[i] + E[j]) + f(x - E[i] - E[j])) / (4 * h * h)
    return H


def q(a, p=(5, 50, 95)):
    return [float(v) for v in np.percentile(a, p)]


# --------------------------------------------------------------------------- decisions (Step C)
def decide_channel(c, x, mroas_draws, xopt_draws, cfg, signals):
    """Pure decision rule, testable with injected posteriors. Returns target spend + active constraints."""
    be = 1 / cfg["gross_margin"]
    d = cfg["damping_max_step"]
    p_prof = float(np.mean(mroas_draws > be))
    x_opt = float(np.median(xopt_draws))
    raw = x_opt / x - 1
    cons = []
    if abs(raw) < cfg["hold_band"]:
        target, cons = x, ["HOLD_WITHIN_NOISE_BAND"]
    elif (raw > 0 and p_prof < cfg["confidence_hold_high"]) or (raw < 0 and p_prof > cfg["confidence_hold_low"]):
        target, cons = x, ["LOW_CONFIDENCE_HOLD"]
    else:
        step = float(np.clip(raw, -d, d))
        if step != raw:
            cons.append("MAX_STEP_DAMPING_15_PERCENT")
        target = x * (1 + step)
        if c == "google_nonbrand" and step > 0:
            cap = x / (1 - min(signals["lost_is_7d"], 0.95))
            if target > cap:
                target = cap
                cons.append("SEARCH_IS_SATURATED")
        if c == "meta" and step > 0 and (signals["meta_freq_7d"] > cfg["meta_frequency_cap"] or signals.get("creatives_exhausted")):
            target = x
            cons.append("CREATIVE_FATIGUE_FEEDBACK")
        if not cons:
            cons.append("OPTIMUM_REACHED")
    return {"target": float(target), "x_opt": x_opt, "raw_step": raw, "p_profitable": p_prof, "constraints": cons}


def apply_portfolio(decisions, current, cfg):
    """Budget ceiling + capital preservation. Never pushes a channel above its own decision."""
    cap = cfg["max_daily_budget"] - current.get("google_brand", 0)
    total = sum(v["target"] for v in decisions.values())
    if total > cap:
        ups = {c: v["target"] - current[c] for c, v in decisions.items() if v["target"] > current[c]}
        excess = total - cap
        for c, u in ups.items():
            decisions[c]["target"] -= excess * u / sum(ups.values())
            decisions[c]["constraints"].append("BUDGET_CAP")
    cur_total = sum(current[c] for c in decisions)
    new_total = sum(v["target"] for v in decisions.values())
    preserved = max(0.0, cur_total - new_total)
    flags = ["CAPITAL_PRESERVATION_TRIGGERED"] if preserved > 0.5 else []
    return {"current_total": cur_total, "new_total": new_total, "capital_preserved_usd": preserved, "constraints": flags}


# --------------------------------------------------------------------------- advertorial race (Step D)
def advertorial_race(adv, cfg, meta_budget, n=20000):
    be = 1 / cfg["gross_margin"]
    a_ctr, b_ctr = cfg["prior.ctr_mean"] * cfg["prior.ctr_strength"], (1 - cfg["prior.ctr_mean"]) * cfg["prior.ctr_strength"]
    a_cvr, b_cvr = cfg["prior.cvr_mean"] * cfg["prior.cvr_strength"], (1 - cfg["prior.cvr_mean"]) * cfg["prior.cvr_strength"]
    lvl = cfg["kill_credible_level"]
    lo_p, hi_p = (1 - lvl) / 2 * 100, (1 + lvl) / 2 * 100
    rows, samples = [], []
    for r in adv.itertuples():
        ctr = RNG.beta(a_ctr + r.outbound_clicks, b_ctr + r.lp_views - r.outbound_clicks, n)
        cvr = RNG.beta(a_cvr + r.purchases, b_cvr + r.outbound_clicks - r.purchases, n)
        cpv = r.spend / r.lp_views
        roas = ctr * cvr * cfg["aov"] / cpv
        samples.append(roas)
        ci = np.percentile(roas, [lo_p, 50, hi_p])
        rows.append({
            "id": r.advertorial_id, "title": {"en": r.title_en, "zh": r.title_zh}, "source": r.source,
            "days_live": int(r.days_live), "spend": float(r.spend), "lp_views": int(r.lp_views),
            "clicks": int(r.outbound_clicks), "purchases": int(r.purchases),
            "ctr_adv": float(np.median(ctr)), "cvr_site": float(np.median(cvr)),
            "roas": {"lo": float(ci[0]), "med": float(ci[1]), "hi": float(ci[2])},
            "p_above_breakeven": float(np.mean(roas > be)),
            "killed": bool(ci[2] < be), "mature": bool(r.lp_views >= cfg["min_views_mature"]),
        })
    S = np.array(samples)
    alive = np.array([not r["killed"] for r in rows])
    mature = np.array([r["mature"] for r in rows]) & alive
    explore = alive & ~np.array([r["mature"] for r in rows])
    explore_share = cfg["explore_share"] if explore.any() else 0.0
    p_best = np.zeros(len(rows))
    if mature.any():
        idx = np.where(mature)[0]
        winners = idx[np.argmax(S[idx], axis=0)]
        p_best[idx] = np.bincount(winners, minlength=len(rows))[idx] / n
    share = np.where(mature, p_best * (1 - explore_share), 0.0)
    share[explore] = explore_share / explore.sum()
    if not mature.any() and explore.any():
        share[explore] = 1 / explore.sum()
    top = int(np.argmax(np.where(mature, share, -1))) if mature.any() else -1
    # Thompson shares under 3% are not runnable ad sets: pause them (not proven bad) and give the share to the leader
    paused = mature & (share < 0.03)
    paused[top] = False
    if top >= 0:
        share[top] += share[paused].sum()
    share[paused] = 0.0
    for i, r in enumerate(rows):
        r["p_best"] = float(p_best[i])
        r["share"] = float(share[i])
        r["budget"] = float(share[i] * meta_budget)
        r["action"] = ("KILL" if r["killed"] else "EXPLORE" if explore[i] else "SCALE" if i == top
                       else "PAUSE" if paused[i] else "KEEP")
    exhausted = not any(r["p_above_breakeven"] > 0.5 for r in rows if r["mature"] and not r["killed"])
    return rows, exhausted


# --------------------------------------------------------------------------- CFO translation (Module 3)
def money(v):
    return f"${v:,.0f}"


def channel_text(c, x, d, med, be, margin, signals, preserved_note):
    L = LABEL[c]
    t, m = d["target"], med["mroas"]
    delta, pct = t - x, (t / x - 1) * 100
    gp = m * margin
    main = d["constraints"][0]
    if abs(delta) < 1:
        act_en, act_zh = f"Keep {L['en']} at {money(x)}/day.", f"{L['zh']} 维持 {money(x)}/天。"
    elif delta > 0:
        act_en = f"Raise {L['en']} by {money(delta)}/day (+{pct:.0f}%) to {money(t)}."
        act_zh = f"{L['zh']} 日预算上调 {money(delta)}（+{pct:.0f}%）至 {money(t)}。"
    else:
        act_en = f"Cut {L['en']} by {money(-delta)}/day ({pct:.0f}%) to {money(t)}."
        act_zh = f"{L['zh']} 日预算下调 {money(-delta)}（{pct:.0f}%）至 {money(t)}。"
    why_en = (f"Each extra $1 here brings back ${m:.2f} of Shopify net sales, which is ${gp:.2f} of gross profit. "
              f"Breakeven is ${be:.2f}.")
    why_zh = f"在该渠道每多花 $1，带回 ${m:.2f} 的 Shopify 净销售额，折合毛利 ${gp:.2f}。保本线为 ${be:.2f}。"
    if m < be:
        why_en += f" The last dollars lose ${1 - gp:.2f} each."
        why_zh += f"最后投入的每 $1 亏损 ${1 - gp:.2f}。"
    if c == "google_nonbrand":
        why_en += f" You are losing {signals['lost_is_7d']:.0%} of eligible search impressions because the budget runs out."
        why_zh += f"目前因预算不足流失 {signals['lost_is_7d']:.0%} 的搜索展示份额。"
    if c == "meta":
        why_en += f" Frequency is {signals['meta_freq_7d']:.1f} (cap {signals['freq_cap']:.1f})."
        why_zh += f"频次 {signals['meta_freq_7d']:.1f}（上限 {signals['freq_cap']:.1f}）。"

    xo = d["x_opt"]
    days = int(np.ceil(abs(np.log(xo / x)) / np.log(1.15))) if xo > 0 and abs(xo / x - 1) > 0.15 else 1
    if main == "MAX_STEP_DAMPING_15_PERCENT":
        verb_en, verb_zh = ("raise", "上调") if delta > 0 else ("cut", "下调")
        wn_en = (f"Why not {verb_en} straight to the profit-maximizing {money(xo)}/day? A single-day change over 15% can reset the "
                 f"platform's delivery learning and spike CPMs. At 15% per day we get there in about {days} days.")
        wn_zh = (f"为什么不直接{verb_zh}到利润最优的 {money(xo)}/天？单日调整超过 15% 会打乱平台学习期、推高 CPM。"
                 f"按每天 15% 的节奏，约 {days} 天到位。")
        if c == "google_nonbrand" and delta > 0:
            head = x / (1 - signals["lost_is_7d"])
            wn_en += f" Search demand is not the limit: unserved impressions would support about {money(head)}/day."
            wn_zh += f"搜索需求不是瓶颈：未覆盖的展示量可承接约 {money(head)}/天。"
    elif main == "HOLD_WITHIN_NOISE_BAND":
        wn_en = (f"Why not change it? The profit-maximizing level ({money(xo)}/day) is within 5% of today's spend. "
                 f"A move that small is inside the day-to-day noise of the data.")
        wn_zh = f"为什么不调整？利润最优预算（{money(xo)}/天）与当前差距不足 5%，属于数据日常波动范围。"
    elif main == "LOW_CONFIDENCE_HOLD" and d["raw_step"] < 0:
        wn_en = (f"Why not cut toward {money(xo)}/day? We are only {1 - d['p_profitable']:.0%} sure the last dollars lose money, "
                 f"and we cut only at 80% or more. We wait for more days of data.")
        wn_zh = (f"为什么不向 {money(xo)}/天 下调？最后投入的钱在亏损的把握只有 {1 - d['p_profitable']:.0%}，"
                 f"而下调需要至少 80% 的把握。等待更多数据。")
    elif main == "LOW_CONFIDENCE_HOLD":
        wn_en = (f"Why not raise toward {money(xo)}/day? We are only {d['p_profitable']:.0%} sure the next dollar is profitable, "
                 f"and we add budget only at 80% or more. We wait for more days of data.")
        wn_zh = (f"为什么不向 {money(xo)}/天 上调？下一块钱盈利的把握只有 {d['p_profitable']:.0%}，"
                 f"而加预算需要至少 80% 的把握。等待更多数据。")
    elif main == "SEARCH_IS_SATURATED":
        wn_en = "Why not more? Google is already showing for nearly all eligible searches; more budget cannot buy more impressions."
        wn_zh = "为什么不加更多？Google 已覆盖几乎所有可展示搜索，再加预算也买不到更多展示。"
    elif main == "CREATIVE_FATIGUE_FEEDBACK":
        wn_en = "Why not raise it? Audiences are seeing the ads too often and no advertorial is clearly profitable, so more budget would buy fatigue."
        wn_zh = "为什么不加预算？受众频次过高且没有明确盈利的软文，加预算只会加剧疲劳。"
    else:
        wn_en = "The recommended budget is the profit-maximizing level; no guardrail was needed."
        wn_zh = "推荐预算即利润最优点，无需触发护栏。"
    return {"action": {"en": act_en, "zh": act_zh}, "why": {"en": why_en, "zh": why_zh},
            "why_not": {"en": wn_en, "zh": wn_zh}}


# --------------------------------------------------------------------------- main solve
def solve(cfg, fact, adv):
    t0 = time.time()
    margin = cfg["gross_margin"]
    be = 1 / margin

    # Step A: ground truth = Shopify net sales, nothing subtracted. Google brand spend is deliberately
    # not a regressor, so brand search gets no credit of its own; see module docstring.
    y = fact["shopify_net_sales"].to_numpy(float)
    brand_rev_total = float(fact["google_brand_conv_value"].sum())
    spend = {c: fact[f"spend_{c}"].to_numpy(float) for c in CHANNELS}
    assert "google_brand" not in spend

    # Step B: fit
    model = ChannelModel(spend, y, cfg).fit()
    pred, _ = model.predict(model.map)
    r2 = 1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)
    mape = float(np.mean(np.abs(y - pred) / y))
    D = model.draws
    post = {c: {"V": np.exp(D[:, 2 + 3 * i]), "K": np.exp(D[:, 3 + 3 * i]), "half_life": np.exp(D[:, 4 + 3 * i])}
            for i, c in enumerate(CHANNELS)}

    last7 = fact.tail(7)
    first7 = fact.head(7)
    current = {c: float(fact[f"spend_{c}"].tail(3).mean()) for c in CHANNELS}
    current["google_brand"] = float(fact["spend_google_brand"].tail(3).mean())
    signals = {"lost_is_7d": float(last7["google_lost_is_budget"].mean()),
               "meta_freq_7d": float(last7["meta_frequency"].mean()), "freq_cap": cfg["meta_frequency_cap"]}

    # Step D first: the micro race feeds back into the macro Meta decision
    adv_rows_probe, exhausted = advertorial_race(adv, cfg, current["meta"])
    signals["creatives_exhausted"] = exhausted

    # Step C: decisions
    decisions, med = {}, {}
    for c in CHANNELS:
        V, K = post[c]["V"], post[c]["K"]
        x = current[c]
        m_d = mroas(x, V, K)
        xopt_d = np.maximum(np.sqrt(V * K * margin) - K, 0)
        decisions[c] = decide_channel(c, x, m_d, xopt_d, cfg, signals)
        med[c] = {"mroas": float(np.median(m_d)), "mroas_ci": q(m_d), "avg_roas": float(np.median(hill(x, V, K) / x))}
    portfolio = apply_portfolio(decisions, current, cfg)
    meta_target = decisions["meta"]["target"]
    adv_rows, _ = advertorial_race(adv, cfg, meta_target)

    # Profit accounting (steady state) with posterior uncertainty
    def profit(c, x):
        return margin * hill(x, post[c]["V"], post[c]["K"]) - x

    lift_today = sum(profit(c, decisions[c]["target"]) - profit(c, current[c]) for c in CHANNELS)

    # Glide path: 15%/day toward each channel's destination for 30 days
    dest = {}
    for c in CHANNELS:
        dd = decisions[c]
        if dd["constraints"][0] in ("HOLD_WITHIN_NOISE_BAND", "LOW_CONFIDENCE_HOLD", "CREATIVE_FATIGUE_FEEDBACK"):
            dest[c] = current[c]
        else:
            dest[c] = dd["x_opt"]
            if c == "google_nonbrand":
                dest[c] = min(dest[c], current[c] / (1 - signals["lost_is_7d"]))
    H = 30
    paths = {c: [current[c]] for c in CHANNELS}
    for _ in range(H):
        for c in CHANNELS:
            x = paths[c][-1]
            paths[c].append(float(np.clip(dest[c], x * 0.85, x * 1.15)))
    daily = sum(np.stack([profit(c, xx) for xx in paths[c][1:]], axis=1) - profit(c, current[c])[:, None] for c in CHANNELS)
    cum = np.cumsum(daily, axis=1)
    full_lift = sum(profit(c, dest[c]) - profit(c, current[c]) for c in CHANNELS)

    # MER now vs. at destination (model-based, steady state)
    base_d = np.exp(D[:, 0])
    def sales(xs):  # base already contains existing brand-search demand
        return base_d + sum(hill(xs[c], post[c]["V"], post[c]["K"]) for c in CHANNELS)
    spend_now = sum(current[c] for c in CHANNELS) + current["google_brand"]
    spend_dest = sum(dest[c] for c in CHANNELS) + current["google_brand"]
    mer_now_model = sales(current) / spend_now
    mer_dest_model = sales(dest) / spend_dest

    # ---- assemble channel cards (the audit quadruple + curves)
    channels = []
    for c in CHANNELS:
        x, d = current[c], decisions[c]
        txt = channel_text(c, x, d, med[c], be, margin, signals, None)
        V, K = post[c]["V"], post[c]["K"]
        grid = np.linspace(0, max(2.0 * x, 1.4 * max(d["x_opt"], x)), 61)
        P = margin * V[:, None] * grid[None, :] / (grid[None, :] + K[:, None]) - grid[None, :]
        rep = float(last7[REPORTED_COL[c]].sum() / last7[f"spend_{c}"].sum())
        channels.append({
            "id": c, "label": LABEL[c], "current": x, "target": d["target"], "delta": d["target"] - x,
            "delta_pct": d["target"] / x - 1, "x_opt": d["x_opt"], "destination": dest[c],
            "instantaneous_mroas": med[c]["mroas"], "mroas_ci90": [med[c]["mroas_ci"][0], med[c]["mroas_ci"][2]],
            "p_profitable": d["p_profitable"], "avg_true_roas": med[c]["avg_roas"], "platform_roas": rep,
            "binding_constraint": d["constraints"][0], "constraints": d["constraints"],
            "direction": "up" if d["target"] - x > 1 else "down" if d["target"] - x < -1 else "hold",
            "cfo_explanation": txt["why"], "action_text": txt["action"], "why_not": txt["why_not"],
            "profit_today_delta": float(np.median(profit(c, d["target"]) - profit(c, x))),
            "curve": {"x": grid.round(1).tolist(), **{k: np.percentile(P, p, axis=0).round(1).tolist()
                                                        for k, p in (("lo", 5), ("med", 50), ("hi", 95))}},
            "params": {k: {"med": q(post[c][k])[1], "lo": q(post[c][k])[0], "hi": q(post[c][k])[2],
                           "prior": cfg[f"prior.{c}.{k}"]} for k in ("V", "K", "half_life")},
            "glide": [round(v, 1) for v in paths[c][:11]],
        })

    # ---- portfolio text (Instruction 4) + counterfactual "why not reallocate"
    pres = portfolio["capital_preserved_usd"]
    reasons_en, reasons_zh = [], []
    for ch in channels:
        if ch["direction"] == "up":
            plain = CONSTRAINT_PLAIN.get(ch["binding_constraint"], {"en": "its own optimum", "zh": "自身最优点"})
            reasons_en.append(f"{ch['label']['en']} already gets its largest safe step today ({plain['en']})")
            reasons_zh.append(f"{ch['label']['zh']} 今日已加到安全上限（{plain['zh']}）")
        elif ch["binding_constraint"] == "LOW_CONFIDENCE_HOLD" and ch["instantaneous_mroas"] >= be:
            reasons_en.append(f"{ch['label']['en']}'s next dollar likely returns ${ch['instantaneous_mroas']:.2f}, but we are only "
                              f"{ch['p_profitable']:.0%} sure it beats breakeven")
            reasons_zh.append(f"{ch['label']['zh']} 下一块钱预计带回 ${ch['instantaneous_mroas']:.2f}，但超过保本线的把握只有 {ch['p_profitable']:.0%}")
        elif ch["instantaneous_mroas"] < be:
            reasons_en.append(f"{ch['label']['en']}'s next dollar returns ${ch['instantaneous_mroas']:.2f}, below the ${be:.2f} breakeven")
            reasons_zh.append(f"{ch['label']['zh']} 下一块钱只带回 ${ch['instantaneous_mroas']:.2f}，低于保本线 ${be:.2f}")
        else:
            reasons_en.append(f"{ch['label']['en']} is at its profit-maximizing level")
            reasons_zh.append(f"{ch['label']['zh']} 已处于利润最优点")
    if pres > 0.5:
        p_en = (f"Total ad spend goes from {money(portfolio['current_total'])} to {money(portfolio['new_total'])}/day. "
                f"The {money(pres)} freed up is not moved to another channel. It stays in your bank account.")
        p_zh = (f"广告总花费由 {money(portfolio['current_total'])} 调整为 {money(portfolio['new_total'])}/天。"
                f"释放出的 {money(pres)} 不转投其他渠道，直接留存为现金。")
    else:
        p_en = f"Total ad spend goes from {money(portfolio['current_total'])} to {money(portfolio['new_total'])}/day."
        p_zh = f"广告总花费由 {money(portfolio['current_total'])} 调整为 {money(portfolio['new_total'])}/天。"
    portfolio.update({
        "google_brand_spend": current["google_brand"],
        "text": {"en": p_en, "zh": p_zh},
        "why_not": {"en": "Why not spend it elsewhere? " + "; ".join(reasons_en) + ".",
                    "zh": "为什么不花到其他渠道？" + "；".join(reasons_zh) + "。"},
        "profit_lift_today": q(lift_today), "profit_lift_full": q(full_lift),
        "all_channels_below_breakeven": all(ch["instantaneous_mroas"] < be for ch in channels),
    })

    # ---- insights
    claimed = float(sum(last7[REPORTED_COL[c]].sum() for c in CHANNELS) + last7["google_brand_conv_value"].sum())
    truth = float(last7["shopify_net_sales"].sum())
    spend7 = float(sum(last7[f"spend_{c}"].sum() for c in CHANNELS) + last7["spend_google_brand"].sum())
    demand = lambda df: float((df["spend_google_nonbrand"] / (1 - df["google_lost_is_budget"])).mean())
    mer = lambda df: float(df["shopify_net_sales"].sum() / sum(df[f"spend_{c}"].sum() for c in CHANNELS + ["google_brand"]))
    meta_c = next(ch for ch in channels if ch["id"] == "meta")
    killed = [a for a in adv_rows if a["action"] == "KILL"]
    insights = [
        {"kind": "truth", "severity": "warn",
         "en": f"Ad platforms claimed {money(claimed)} in sales last week. Your Shopify store took {money(truth)} in total, "
               f"including organic and email. The platforms claim {claimed / truth:.0%} of everything you sold.",
         "zh": f"上周各广告平台自报成交 {money(claimed)}，而 Shopify 实际总净销售额仅 {money(truth)}（含自然流量与邮件）。"
               f"平台自报金额相当于全店销售额的 {claimed / truth:.0%}。"},
        {"kind": "marginal", "severity": "critical",
         "en": f"Meta reports {meta_c['platform_roas']:.1f}x ROAS. Measured against Shopify, its true average is "
               f"{meta_c['avg_true_roas']:.1f}x, and the next dollar returns only {meta_c['instantaneous_mroas']:.2f}x. "
               f"Averages hide that the last ~{money(meta_c['current'] - meta_c['x_opt'])}/day of Meta spend loses money.",
         "zh": f"Meta 后台显示 ROAS {meta_c['platform_roas']:.1f}x；以 Shopify 为准的真实平均回报为 {meta_c['avg_true_roas']:.1f}x，"
               f"而下一块钱只带回 {meta_c['instantaneous_mroas']:.2f}x。平均值掩盖了最后约 {money(meta_c['current'] - meta_c['x_opt'])}/天 的 Meta 花费在亏钱。"},
        {"kind": "spillover", "severity": "opportunity",
         "en": f"As Meta scaled from {money(first7['spend_meta'].mean())} to {money(last7['spend_meta'].mean())}/day, the Google budget needed to "
               f"cover every eligible search grew from {money(demand(first7))} to {money(demand(last7))}/day. Social ads are creating searches, "
               f"and {signals['lost_is_7d']:.0%} of them go unanswered because the Google budget runs out.",
         "zh": f"Meta 日花费从 {money(first7['spend_meta'].mean())} 提升到 {money(last7['spend_meta'].mean())} 期间，覆盖全部可展示搜索所需的 Google 预算"
               f"从 {money(demand(first7))} 增至 {money(demand(last7))}/天。社媒正在激发搜索需求，但其中 {signals['lost_is_7d']:.0%} 因 Google 预算耗尽而流失。"},
    ]
    if killed:
        k = killed[0]
        insights.append({
            "kind": "creative", "severity": "critical",
            "en": f"\"{k['title']['en']}\" has spent {money(k['spend'])}. We are {cfg['kill_credible_level']:.0%} sure its ROAS is below "
                  f"{be:.2f}x (at best {k['roas']['hi']:.2f}x). Switch it off today.",
            "zh": f"软文《{k['title']['zh']}》已花费 {money(k['spend'])}，有 {cfg['kill_credible_level']:.0%} 把握其 ROAS 低于 {be:.2f}x"
                  f"（最乐观 {k['roas']['hi']:.2f}x），今日关停。"})
    insights.append({
        "kind": "frequency", "severity": "warn" if signals["meta_freq_7d"] > 0.85 * cfg["meta_frequency_cap"] else "info",
        "en": f"Meta frequency climbed from {first7['meta_frequency'].mean():.1f} to {signals['meta_freq_7d']:.1f} in 30 days "
              f"(fatigue cap {cfg['meta_frequency_cap']:.1f}). New advertorials get {cfg['explore_share']:.0%} of Meta budget to refresh the pool.",
        "zh": f"Meta 频次 30 天内由 {first7['meta_frequency'].mean():.1f} 升至 {signals['meta_freq_7d']:.1f}（疲劳上限 {cfg['meta_frequency_cap']:.1f}）。"
              f"新软文获得 {cfg['explore_share']:.0%} 的 Meta 预算用于素材更新。"})

    result = {
        "meta": {"store": cfg["store_name"], "currency": cfg["currency"], "card_date": (pd.Timestamp(fact["date"].iloc[-1]) + pd.Timedelta(days=1)).strftime("%Y-%m-%d"),
                 "data_from": fact["date"].iloc[0], "data_through": fact["date"].iloc[-1], "n_days": len(fact),
                 "gross_margin": margin, "breakeven_mroas": be, "aov": cfg["aov"], "damping": cfg["damping_max_step"],
                 "generated_at": time.strftime("%Y-%m-%d %H:%M"), "runtime_sec": None},
        "kpis": {"mer_30d": mer(fact), "mer_7d": mer(last7), "baseline_mer": cfg["baseline_mer"],
                 "mer_model_now": q(mer_now_model), "mer_model_destination": q(mer_dest_model),
                 "platform_claimed_7d": claimed, "shopify_net_7d": truth, "spend_7d": spend7,
                 "lost_is_7d": signals["lost_is_7d"], "meta_freq_7d": signals["meta_freq_7d"]},
        "portfolio": portfolio,
        "channels": channels,
        "advertorials": adv_rows,
        "micro_feedback": {"creatives_exhausted": exhausted, "meta_budget": meta_target},
        "insights": insights,
        "projection": {"cum_lift": {k: np.percentile(cum, p, axis=0).round(0).tolist() for k, p in (("lo", 5), ("med", 50), ("hi", 95))}},
        "trend": {
            "dates": fact["date"].tolist(),
            "spend": {c: fact[f"spend_{c}"].round(0).tolist() for c in CHANNELS + ["google_brand"]},
            "net_sales": fact["shopify_net_sales"].round(0).tolist(),
            "platform_claimed": (sum(fact[REPORTED_COL[c]] for c in CHANNELS) + fact["google_brand_conv_value"]).round(0).tolist(),
            "fitted": pred.round(0).tolist(),
        },
        "audit": {"r2": float(r2), "mape": mape, "brand_search_revenue_usd": brand_rev_total, "draws": N_DRAWS,
                  "base": {"med": q(np.exp(D[:, 0]))[1], "prior": cfg["prior.base"]}},
    }
    result["audit"]["checklist"] = checklist(result, cfg, y_used=y, fact=fact)
    result["meta"]["runtime_sec"] = round(time.time() - t0, 2)
    return result


# --------------------------------------------------------------------------- MVP verification gate (RFC checklist)
def checklist(res, cfg, y_used, fact):
    d = cfg["damping_max_step"]
    brand_ok = np.allclose(y_used, fact["shopify_net_sales"]) and "google_brand" not in CHANNELS
    damp_ok = all(abs(c["delta_pct"]) <= d + 1e-9 for c in res["channels"])
    p = res["portfolio"]
    pres_ok = abs(p["capital_preserved_usd"] - max(0, p["current_total"] - p["new_total"])) < 1e-6 and \
        all(c["target"] <= max(c["current"], c["x_opt"]) + 1e-6 for c in res["channels"])
    fields_ok = all(c.get("instantaneous_mroas") is not None and c.get("binding_constraint") and
                    c.get("cfo_explanation", {}).get("en") and c.get("cfo_explanation", {}).get("zh") for c in res["channels"])
    items = [
        {"id": "truth", "name": {"en": "Model fit to Shopify net sales only; brand search gets no credit of its own", "zh": "真值去水：仅对齐 Shopify 净销售额，品牌词不单独计功"}, "pass": bool(brand_ok)},
        {"id": "damping", "name": {"en": "No channel moves more than ±15% today", "zh": "阻尼截断：单渠道调整未超过 ±15%"}, "pass": bool(damp_ok)},
        {"id": "preserve", "name": {"en": "Freed budget is kept as cash, never force-fed to another channel", "zh": "净沉淀：释放预算留存为现金，未强行塞给其他渠道"}, "pass": bool(pres_ok)},
        {"id": "whitebox", "name": {"en": "Every card has mROAS, binding constraint and plain-language reason", "zh": "白盒解释：每张卡片含 mROAS、活跃约束与白话归因"}, "pass": bool(fields_ok)},
    ]
    failed = [i["id"] for i in items if not i["pass"]]
    if failed:
        raise RuntimeError(f"MVP checklist failed, output blocked: {failed}")
    return items


# --------------------------------------------------------------------------- outputs
def write_outputs(res, xlsx_out):
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    (out / "action_card.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    tpl = (HERE / "dashboard_template.html").read_text(encoding="utf-8")
    payload = json.dumps(res, ensure_ascii=False).replace("</", "<\\/")
    (out / "dashboard.html").write_text(tpl.replace("/*__BUDGETPILOT_DATA__*/null", payload), encoding="utf-8")

    card = pd.DataFrame([{
        "card_date": res["meta"]["card_date"], "channel": c["label"]["en"], "action": c["direction"].upper(),
        "current_budget": round(c["current"], 2), "new_budget": round(c["target"], 2), "delta_usd": round(c["delta"], 2),
        "delta_pct": round(c["delta_pct"], 4), "instantaneous_mroas": round(c["instantaneous_mroas"], 3),
        "breakeven_mroas": round(res["meta"]["breakeven_mroas"], 3), "p_profitable": round(c["p_profitable"], 3),
        "binding_constraint": c["binding_constraint"], "cfo_explanation": c["cfo_explanation"]["en"],
        "why_not": c["why_not"]["en"], "cfo_explanation_zh": c["cfo_explanation"]["zh"], "why_not_zh": c["why_not"]["zh"],
    } for c in res["channels"]])
    p = res["portfolio"]
    card.loc[len(card)] = {"card_date": res["meta"]["card_date"], "channel": "PORTFOLIO", "action": "PRESERVE" if p["capital_preserved_usd"] > 0.5 else "-",
                           "current_budget": round(p["current_total"], 2), "new_budget": round(p["new_total"], 2),
                           "delta_usd": round(p["new_total"] - p["current_total"], 2), "binding_constraint": ", ".join(p["constraints"]) or "-",
                           "cfo_explanation": p["text"]["en"], "why_not": p["why_not"]["en"],
                           "cfo_explanation_zh": p["text"]["zh"], "why_not_zh": p["why_not"]["zh"]}
    advp = pd.DataFrame([{"advertorial_id": a["id"], "title": a["title"]["en"], "action": a["action"],
                          "meta_budget_share": round(a["share"], 4), "daily_budget": round(a["budget"], 2),
                          "ctr_adv": round(a["ctr_adv"], 4), "cvr_site": round(a["cvr_site"], 4),
                          "roas_ci95_low": round(a["roas"]["lo"], 3), "roas_median": round(a["roas"]["med"], 3),
                          "roas_ci95_high": round(a["roas"]["hi"], 3), "p_best": round(a["p_best"], 3)} for a in res["advertorials"]])
    audit = pd.DataFrame([{"channel": c["id"], "param": k, "meaning": {"V": "ceiling $/day", "K": "half-saturation spend $/day", "half_life": "days"}[k],
                           "prior": v["prior"], "posterior_median": round(v["med"], 2), "ci90_low": round(v["lo"], 2), "ci90_high": round(v["hi"], 2)}
                          for c in res["channels"] for k, v in c["params"].items()])
    try:
        mode = dict(mode="a", if_sheet_exists="replace") if Path(xlsx_out).exists() else dict(mode="w")
        with pd.ExcelWriter(xlsx_out, engine="openpyxl", **mode) as xw:
            card.to_excel(xw, sheet_name="Action_Card", index=False)
            advp.to_excel(xw, sheet_name="Advertorial_Plan", index=False)
            audit.to_excel(xw, sheet_name="Audit_Log", index=False)
    except PermissionError:
        print(f"! {xlsx_out} is open in another program; skipped sheet write-back")
    return card


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--xlsx", default=str(HERE / "BudgetPilot_Demo.xlsx"))
    ap.add_argument("--gsheet-id")
    a = ap.parse_args()
    cfg, fact, adv = load(a.xlsx, a.gsheet_id)
    res = solve(cfg, fact, adv)
    card = write_outputs(res, HERE / "BudgetPilot_Output.xlsx" if a.gsheet_id else a.xlsx)
    pd.set_option("display.width", 200)
    print(f"\nDaily Action Card {res['meta']['card_date']}  ({res['meta']['store']})  solved in {res['meta']['runtime_sec']}s")
    print(card[["channel", "action", "current_budget", "new_budget", "delta_pct", "instantaneous_mroas", "binding_constraint"]].to_string(index=False))
    for adv_row in res["advertorials"]:
        print(f"  {adv_row['id']} {adv_row['action']:8s} ${adv_row['budget']:7.0f}/day  ROAS95%=[{adv_row['roas']['lo']:.2f}, {adv_row['roas']['hi']:.2f}]")
    print(f"Model fit R2={res['audit']['r2']:.3f}  MAPE={res['audit']['mape']:.1%}  checklist: all pass")


if __name__ == "__main__":
    main()
