/**
 * Tab 1 Frontend Module: Step 1 - BudgetPilot Daily Action Card (每日预算调仓)
 * Completely isolated from Step 0 Health Check; communicates with /api/budgetpilot/*
 * and supports standalone offline execution in Static Snapshot mode.
 */
(function () {
  const BP_T = {
    en: {
      badge: "Sample data",
      card: "Daily Action Card",
      reSolveBtn: "Re-run Solver",
      solvingBtn: "Solving...",
      window: (a, b, n) => `${n} days of Shopify and ad data, ${a} to ${b}`,
      heroLbl: "Extra gross profit from today's changes",
      perDay: "/day",
      heroNote: (lo, hi) => `90% range ${lo} to ${hi}. Model estimate once the new budgets settle.`,
      tSpend: "Paid ad spend",
      tSpendNote: (b) => `Google brand held at ${b}/day on top`,
      tCash: "Kept as cash",
      tCashNote: (v) => `About ${v} over 30 days`,
      tMer: "Blended MER",
      tMerNote: (a, l) => `Last 7 days actual ${a}. Model: ${l} once all channels reach target`,
      tClaim: "Platform over-claim",
      tClaimNote: "Ad platforms' reported sales vs. all Shopify sales, last 7 days",
      actH: "Today's actions",
      actSub: "Each change shows the number behind it, the rule that limited it, and why we did not go further.",
      up: "Raise",
      down: "Cut",
      hold: "Hold",
      rPlat: "Platform says",
      rAvg: "True average",
      rNext: "Next $1",
      rTip: "ROAS measured against Shopify net sales. The bar on the next-dollar row is the 90% range.",
      be: "Breakeven",
      pProf: (p) => `${p} chance the next dollar is profitable`,
      limited: "Rule",
      portH: "Total budget",
      todoH: "To do in the ad accounts today",
      todoSub: "About 2 minutes. Ticks are saved in this browser only.",
      gBudgets: "Channel budgets",
      gAdv: "Meta advertorials",
      tdSet: (c, v, f) => `Set ${c} daily budget to ${v} (now ${f})`,
      tdKeep: (c, v) => `Leave ${c} at ${v}/day`,
      tdOff: (id, t) => `Switch off ${id} "${t}"`,
      tdPause: (id, t) => `Pause ${id} "${t}"`,
      tdAlloc: (id, t, v) => `Set ${id} "${t}" to ${v}/day`,
      insH: "What the data says",
      sev: { critical: "Losing money", warn: "Watch", opportunity: "Opportunity", info: "Note" },
      curH: "Where each channel's profit peaks",
      curSub:
        "Daily gross profit each channel adds after paying for its own ads, at every spend level. The shaded band is the 90% range. Past the peak, extra spend loses money.",
      lgNow: "Current spend",
      lgToday: "Today's budget",
      lgPeak: "Profit peak",
      peak: "Peak",
      axSpend: "Daily spend",
      axProfit: "Profit after ad cost, $/day",
      tipSpend: "Spend",
      tipProfit: "Profit after ads",
      tipRange: "90% range",
      raceH: "Advertorial race on Meta",
      raceSub: (b) =>
        `How today's ${b} Meta budget is split across pre-sell articles. Bars show the 95% range of each article's ROAS. An article is switched off when even the top of its range is below breakeven.`,
      act: { SCALE: "Scale", KEEP: "Keep", EXPLORE: "Explore", PAUSE: "Pause", KILL: "Switch off" },
      raceMeta: (v, c, r, o, s, d) => `${v} views · ${c} click out · ${r} buy · ${o} orders · ${s} spent in ${d} days`,
      ofMeta: "of Meta budget",
      newTag: "New AI draft",
      raceNote: (e) =>
        `${e} of the Meta budget is reserved for new articles. The rest follows each article's probability of being the best (Thompson sampling). Articles that rarely win are paused rather than run at a few dollars a day.`,
      tipCtr: "Click-out rate",
      tipCvr: "Checkout rate",
      tipBest: "Chance it's the best",
      tipAbove: "Chance above breakeven",
      tipCI: "ROAS 95% range",
      planH: "The next 30 days",
      planSub:
        "If the plan is followed, each budget moves at most 15% a day until it reaches its target. Channels on hold stay put until the data is clearer.",
      glideH: "Daily budget by channel",
      glideCap: "Next 10 days",
      cumH: "Extra gross profit, cumulative",
      cumCap: (m, lo, hi) => `${m} expected by day 30 (90% range ${lo} to ${hi})`,
      day: "Day",
      today: "Today",
      histH: "Last 30 days",
      truthH: "What the platforms claimed vs. what Shopify booked",
      truthCap:
        "Platform-reported sales add up to more than the store actually sold, so we fit everything to Shopify net sales instead.",
      lgShop: "Shopify net sales",
      lgClaim: "Sum of platform-reported sales",
      spendH: "Daily ad spend by channel",
      spendCap: "The previous agency scaled Meta by about 50% in weeks two and three.",
      brand: "Google brand",
      audH: "Audit trail",
      audSub:
        "Every number above comes from these fitted parameters. Each one has a physical meaning, so the model can be checked by hand.",
      thCh: "Channel",
      thP: "Parameter",
      thMean: "What it means",
      thPrior: "Benchmark prior",
      thFit: "Fitted (90% range)",
      mean: {
        V: "Ceiling: most incremental sales per day the channel can drive",
        K: "Spend at which half the ceiling is reached",
        half_life: "Days until an ad dollar's effect halves",
      },
      unit: { V: "$/day", K: "$/day", half_life: "days" },
      fitH: "Model fit",
      fR2: "Variance explained (R²)",
      fMape: "Average daily error",
      fDays: "Days of data",
      fDraws: "Posterior draws",
      fBrand: "Brand-search sales (kept in; brand ads get no credit)",
      fBase: "Non-paid baseline",
      fRun: "Solve time",
      chkH: "Verification checklist",
      glH: "Rules applied today",
      foot: (r) =>
        `Sample data for a fictional store; figures are illustrative. Model: geometric adstock with a Hill saturation curve (shape fixed at 1) per channel, fitted to Shopify net sales with industry-benchmark priors. Uncertainty comes from 4,000 posterior draws. Advertorials use a two-stage Beta-Bernoulli model (click-out, then checkout). Solved in ${r}s.`,
      noData: "Loading BudgetPilot Action Card...",
    },
    zh: {
      badge: "示例数据",
      card: "每日行动卡片",
      reSolveBtn: "重新运行求解器",
      solvingBtn: "求解中...",
      window: (a, b, n) => `基于 ${a} 至 ${b} 共 ${n} 天的 Shopify 与广告数据`,
      heroLbl: "今日调整带来的额外毛利",
      perDay: "/天",
      heroNote: (lo, hi) => `90% 区间 ${lo} 至 ${hi}。预算稳定后的模型估计值。`,
      tSpend: "付费广告花费",
      tSpendNote: (b) => `另有 Google 品牌词维持 ${b}/天`,
      tCash: "留存为现金",
      tCashNote: (v) => `30 天约 ${v}`,
      tMer: "全店 MER",
      tMerNote: (a, l) => `近 7 天实际 ${a}。模型：各渠道到位后 ${l}`,
      tClaim: "平台自报虚高",
      tClaimNote: "近 7 天广告平台自报销售额 / Shopify 全店销售额",
      actH: "今日行动",
      actSub: "每项调整都附带依据数字、触发的约束，以及为什么没有做得更多。",
      up: "加预算",
      down: "减预算",
      hold: "维持",
      rPlat: "平台自报",
      rAvg: "真实平均",
      rNext: "下一块钱",
      rTip: "ROAS 以 Shopify 净销售额为准。下一块钱一行的横条为 90% 区间。",
      be: "保本线",
      pProf: (p) => `下一块钱盈利的概率 ${p}`,
      limited: "约束",
      portH: "总预算",
      todoH: "今日广告后台操作清单",
      todoSub: "约 2 分钟。勾选状态仅保存在本浏览器。",
      gBudgets: "渠道预算",
      gAdv: "Meta 软文",
      tdSet: (c, v, f) => `将 ${c} 日预算设为 ${v}（当前 ${f}）`,
      tdKeep: (c, v) => `${c} 维持 ${v}/天`,
      tdOff: (id, t) => `关停 ${id}《${t}》`,
      tdPause: (id, t) => `暂停 ${id}《${t}》`,
      tdAlloc: (id, t, v) => `${id}《${t}》设为 ${v}/天`,
      insH: "数据洞察",
      sev: { critical: "正在亏钱", warn: "需关注", opportunity: "机会", info: "提示" },
      curH: "各渠道的利润峰值在哪里",
      curSub:
        "在不同花费水平下，渠道扣除自身广告费后每天贡献的毛利。阴影为 90% 区间。越过峰值后，多花的钱都在亏损。",
      lgNow: "当前花费",
      lgToday: "今日预算",
      lgPeak: "利润峰值",
      peak: "峰值",
      axSpend: "日花费",
      axProfit: "扣除广告费后的毛利，$/天",
      tipSpend: "花费",
      tipProfit: "扣广告费后毛利",
      tipRange: "90% 区间",
      raceH: "Meta 软文赛马",
      raceSub: (b) =>
        `今日 ${b} 的 Meta 预算在各篇预售软文间的分配。横条为各软文 ROAS 的 95% 区间；若区间上限仍低于保本线，立即关停。`,
      act: { SCALE: "放量", KEEP: "保持", EXPLORE: "探索", PAUSE: "暂停", KILL: "关停" },
      raceMeta: (v, c, r, o, s, d) => `${v} 次浏览 · 出站率 ${c} · 购买率 ${r} · ${o} 单 · ${d} 天花费 ${s}`,
      ofMeta: "Meta 预算占比",
      newTag: "AI 新稿",
      raceNote: (e) =>
        `${e} 的 Meta 预算留给新软文试错，其余按各软文“成为最优”的概率分配（汤普森采样）。很少胜出的软文直接暂停，而不是每天只跑几美元。`,
      tipCtr: "出站点击率",
      tipCvr: "结账购买率",
      tipBest: "成为最优的概率",
      tipAbove: "高于保本线的概率",
      tipCI: "ROAS 95% 区间",
      planH: "未来 30 天",
      planSub: "按计划执行时，每个渠道每天最多调整 15%，直至到达目标。维持中的渠道在数据更明确之前保持不动。",
      glideH: "各渠道日预算",
      glideCap: "未来 10 天",
      cumH: "累计额外毛利",
      cumCap: (m, lo, hi) => `预计第 30 天累计 ${m}（90% 区间 ${lo} 至 ${hi}）`,
      day: "第",
      today: "今天",
      histH: "过去 30 天",
      truthH: "平台自报 vs. Shopify 实际入账",
      truthCap: "各平台自报销售额加总超过店铺实际成交，因此所有模型一律以 Shopify 净销售额为准。",
      lgShop: "Shopify 净销售额",
      lgClaim: "各平台自报销售额合计",
      spendH: "各渠道每日广告花费",
      spendCap: "上一家代投在第二、三周把 Meta 预算拉高了约 50%。",
      brand: "Google 品牌词",
      audH: "审计底稿",
      audSub: "以上所有数字均来自下列拟合参数。每个参数都有明确的物理含义，可以人工复核。",
      thCh: "渠道",
      thP: "参数",
      thMean: "含义",
      thPrior: "行业基准先验",
      thFit: "拟合值（90% 区间）",
      mean: {
        V: "天花板：该渠道每天最多能带来的增量销售额",
        K: "达到一半天花板时的日花费",
        half_life: "广告效果衰减一半所需天数",
      },
      unit: { V: "$/天", K: "$/天", half_life: "天" },
      fitH: "模型拟合",
      fR2: "解释方差（R²）",
      fMape: "日均误差",
      fDays: "数据天数",
      fDraws: "后验抽样次数",
      fBrand: "品牌词成交（保留在真值中，不归功品牌词广告）",
      fBase: "非付费基线",
      fRun: "求解耗时",
      chkH: "上线验证清单",
      glH: "今日触发的规则",
      foot: (r) =>
        `虚构店铺的示例数据，数字仅作演示。模型：各渠道几何 Adstock + Hill 饱和曲线（形状参数固定为 1），以行业基准为先验、拟合 Shopify 净销售额；不确定性来自 4,000 次后验抽样。软文采用两级 Beta-Bernoulli 模型（出站点击、结账购买）。求解耗时 ${r} 秒。`,
      noData: "正在加载 BudgetPilot 数据...",
    },
  };

  const GLOSS = {
    MAX_STEP_DAMPING_15_PERCENT: {
      en: "No channel moves more than 15% in a day. Bigger jumps reset the platform's delivery learning and push up CPMs.",
      zh: "单渠道单日调整不超过 15%。幅度过大会打乱平台学习期、推高 CPM。",
    },
    HOLD_WITHIN_NOISE_BAND: {
      en: "The best budget is within 5% of today's. Changes that small are inside the data's day-to-day noise.",
      zh: "最优预算与当前差距不足 5%，属于数据日常波动。",
    },
    LOW_CONFIDENCE_HOLD: {
      en: "We move money only when we are at least 80% sure of the direction. Below that, the channel holds and waits for more data.",
      zh: "只有在方向把握不低于 80% 时才调仓；否则维持不动，等待更多数据。",
    },
    SEARCH_IS_SATURATED: {
      en: "Google can only spend more if there are searches it is missing. The increase is capped at the unserved search volume.",
      zh: "Google 只有在存在流失搜索时才值得加预算，增量以未覆盖的搜索量为上限。",
    },
    CREATIVE_FATIGUE_FEEDBACK: {
      en: "When audiences see Meta ads too often or no article is clearly profitable, Meta budget cannot go up.",
      zh: "当 Meta 频次过高或没有明确盈利的软文时，禁止增加 Meta 预算。",
    },
    BUDGET_CAP: {
      en: "Total spend never exceeds the ceiling you set.",
      zh: "总花费不超过客户设定的上限。",
    },
    CAPITAL_PRESERVATION_TRIGGERED: {
      en: "Money taken out of one channel is kept as cash unless another channel can use it profitably today.",
      zh: "从某渠道撤出的资金，除非其他渠道今天能盈利地使用，否则留存为现金。",
    },
    OPTIMUM_REACHED: {
      en: "The channel reaches its profit-maximizing budget today.",
      zh: "该渠道今日即到达利润最优预算。",
    },
  };

  const COLOR = {
    google_nonbrand: "var(--c-google)",
    meta: "var(--c-meta)",
    tiktok: "var(--c-tiktok)",
    google_brand: "var(--c-brand)",
  };

  let D = null;
  let isSolving = false;
  let activeBpSection = "all"; // "all" | "actions" | "curves" | "race" | "audit"
  const completedTodoIds = new Set();

  const t = (k) => {
    const lang = window.BPCore.getLang();
    return BP_T[lang][k];
  };

  function lin(d0, d1, r0, r1) {
    return (v) => r0 + ((v - d0) / (d1 - d0)) * (r1 - r0);
  }
  function niceStep(span, n) {
    const raw = span / n;
    const mag = 10 ** Math.floor(Math.log10(raw));
    for (const m of [1, 2, 2.5, 5, 10]) if (m * mag >= raw) return m * mag;
    return 10 * mag;
  }
  function ticks(a, b, n = 4) {
    const s = niceStep(b - a, n);
    const out = [];
    for (let v = Math.ceil(a / s) * s; v <= b + 1e-9; v += s) out.push(+v.toFixed(6));
    return out;
  }
  function path(xs, ys) {
    return xs.map((x, i) => (i ? "L" : "M") + x.toFixed(1) + "," + ys[i].toFixed(1)).join("");
  }
  function band(xs, lo, hi) {
    return (
      path(xs, hi) +
      xs
        .slice()
        .reverse()
        .map((x, i) => "L" + x.toFixed(1) + "," + lo[lo.length - 1 - i].toFixed(1))
        .join("") +
      "Z"
    );
  }

  function chName(id) {
    const { L } = window.BPCore;
    return id === "google_brand" ? t("brand") : L(D.channels.find((c) => c.id === id).label);
  }

  function crosshair(svg, xs, series, html) {
    const { $, showTip, hideTip } = window.BPCore;
    if (!svg) return;
    const ov = $(".ov", svg);
    const xh = $(".xh", svg);
    const vbw = svg.viewBox.baseVal.width;
    const dots = series.map((s) => {
      const c = document.createElementNS("http://www.w3.org/2000/svg", "circle");
      c.setAttribute("r", 4.5);
      c.setAttribute("style", `fill:${s.color};stroke:var(--surface);stroke-width:2;opacity:0;pointer-events:none`);
      svg.appendChild(c);
      return c;
    });
    const move = (e) => {
      const r = svg.getBoundingClientRect();
      const px = ((e.clientX - r.left) * vbw) / r.width;
      let bi = 0;
      xs.forEach((x, i) => {
        if (Math.abs(x - px) < Math.abs(xs[bi] - px)) bi = i;
      });
      xh.setAttribute("x1", xs[bi]);
      xh.setAttribute("x2", xs[bi]);
      xh.style.opacity = 1;
      dots.forEach((d, k) => {
        d.setAttribute("cx", xs[bi]);
        d.setAttribute("cy", series[k].ys[bi]);
        d.style.opacity = 1;
      });
      showTip(html(bi), e);
    };
    ov.addEventListener("pointermove", move);
    ov.addEventListener("pointerleave", () => {
      xh.style.opacity = 0;
      dots.forEach((d) => (d.style.opacity = 0));
      hideTip();
    });
  }

  function subbar() {
    const { esc } = window.BPCore;
    const isSnap = Boolean(window.__SNAPSHOT_STATE__);
    return `<div class="bp-subbar">
      <div class="bp-crumb">
        <b>${esc(t("card"))} · ${esc(D.meta.card_date)}</b>
        <span>${esc(D.meta.store)}</span>
        <span>${esc(t("window")(D.meta.data_from, D.meta.data_through, D.meta.n_days))}</span>
      </div>
      <div style="display:flex;gap:8px;align-items:center">
        <span class="badge">${esc(t("badge"))}</span>
        ${
          isSnap
            ? ""
            : `<button type="button" class="btn-action" id="bp-resolve-btn" ${isSolving ? "disabled" : ""}>${esc(
                isSolving ? t("solvingBtn") : t("reSolveBtn")
              )}</button>`
        }
      </div>
    </div>`;
  }

  function summary() {
    const { esc, usd, sUsd, pct, sPct } = window.BPCore;
    const p = D.portfolio;
    const k = D.kpis;
    const [lo, med, hi] = p.profit_lift_today;
    const merNow = k.mer_model_now[1];
    const merDest = k.mer_model_destination[1];
    return `<div class="summary">
      <div class="hero"><span class="lbl">${esc(t("heroLbl"))}</span>
        <span class="big">${sUsd(med)}<small>${t("perDay")}</small></span>
        <span class="note">${esc(t("heroNote")(usd(lo), usd(hi)))}</span></div>
      <div class="tile"><span class="lbl">${esc(t("tSpend"))}</span>
        <span class="val num">${usd(p.current_total)}<span class="arrow">→</span>${usd(p.new_total)}</span>
        <span class="note">${esc(t("tSpendNote")(usd(p.google_brand_spend)))}</span></div>
      <div class="tile"><span class="lbl">${esc(t("tCash"))}</span>
        <span class="val pos">${usd(p.capital_preserved_usd)}<small style="font-size:14px;font-weight:500">${t(
          "perDay"
        )}</small></span>
        <span class="note">${esc(t("tCashNote")(usd(p.capital_preserved_usd * 30)))}</span></div>
      <div class="tile"><span class="lbl">${esc(t("tMer"))}</span>
        <span class="val">${merNow.toFixed(2)}<span class="arrow">→</span>${merDest.toFixed(2)}</span>
        <span class="note">${esc(t("tMerNote")(k.mer_7d.toFixed(2), sPct(merDest / merNow - 1)))}</span></div>
      <div class="tile"><span class="lbl">${esc(t("tClaim"))}</span>
        <span class="val neg">${pct(k.platform_claimed_7d / k.shopify_net_7d)}</span>
        <span class="note">${esc(t("tClaimNote"))}</span></div>
    </div>`;
  }

  function roasStrip(c, maxX) {
    const { esc, xx } = window.BPCore;
    const X = (v) => Math.min(100, (v / maxX) * 100).toFixed(2) + "%";
    const be = D.meta.breakeven_mroas;
    const col = COLOR[c.id];
    const row = (label, v, inner) =>
      `<span class="rl">${esc(label)}</span><div class="track"><span class="be" style="left:${X(
        be
      )}"></span>${inner}</div><span class="rv num">${xx(v)}</span>`;
    const axis = [0, 1, 2, 3, 4, 5]
      .filter((v) => v <= maxX)
      .map((v) => (Math.abs(v - be) < 0.35 ? "" : `<span style="left:${X(v)}">${v}x</span>`))
      .join("");
    return `<div class="roas" title="${esc(t("rTip"))}">
      ${row(t("rPlat"), c.platform_roas, `<span class="dot hollow" style="left:${X(c.platform_roas)}"></span>`)}
      ${row(
        t("rAvg"),
        c.avg_true_roas,
        `<span class="dot" style="left:${X(c.avg_true_roas)};background:var(--ink-2)"></span>`
      )}
      ${row(
        t("rNext"),
        c.instantaneous_mroas,
        `<span class="ci" style="left:${X(c.mroas_ci90[0])};width:calc(${X(c.mroas_ci90[1])} - ${X(
          c.mroas_ci90[0]
        )});background:color-mix(in srgb, ${col} 35%, transparent)"></span><span class="dot" style="left:${X(
          c.instantaneous_mroas
        )};background:${col}"></span>`
      )}
      <div class="axisrow">${axis}<span class="bel" style="left:${X(be)}">${esc(t("be"))} ${xx(be)}</span></div>
    </div>`;
  }

  function actions() {
    const { L, esc, usd, sUsd, pct, sPct } = window.BPCore;
    const maxX =
      Math.ceil(
        Math.max(...D.channels.flatMap((c) => [c.platform_roas, c.mroas_ci90[1], c.avg_true_roas])) * 2 + 0.3
      ) / 2;
    const cards = D.channels
      .map((c) => {
        const dir = c.direction;
        const arrow = dir === "up" ? "↑" : dir === "down" ? "↓" : "=";
        const deltaTxt =
          dir === "hold"
            ? ""
            : `<span class="delta num ${dir === "up" ? "pos" : "neg"}">${sUsd(c.delta)} (${sPct(c.delta_pct)})</span>`;
        return `<article class="card">
        <div class="card-top"><span class="chan"><i class="sw" style="background:${COLOR[c.id]}"></i>${esc(
          L(c.label)
        )}</span>
          <span class="pill ${dir}">${arrow} ${esc(t(dir))}${
          dir === "hold" ? "" : " " + pct(Math.abs(c.delta_pct))
        }</span></div>
        <div class="budget num">${dir === "hold" ? "" : `<span class="from">${usd(c.current)}</span>`}<span class="to">${usd(
          c.target
        )}</span><span class="per">${t("perDay")}</span>${deltaTxt}</div>
        ${roasStrip(c, maxX)}
        <p class="why">${esc(L(c.cfo_explanation))}</p>
        <p class="whynot">${esc(L(c.why_not))}</p>
        <div class="meta-line"><span>${esc(t("limited"))}</span><span class="code">${
          c.binding_constraint
        }</span><span>${esc(t("pProf")(pct(c.p_profitable)))}</span></div>
      </article>`;
      })
      .join("");

    const p = D.portfolio;
    const tot = p.current_total;
    const segs =
      D.channels
        .map(
          (c) =>
            `<span style="width:${(c.target / tot) * 100}%;background:${COLOR[c.id]}" title="${esc(L(c.label))} ${usd(
              c.target
            )}"></span>`
        )
        .join("") +
      (p.capital_preserved_usd > 0.5
        ? `<span style="width:${
            (p.capital_preserved_usd / tot) * 100
          }%;background:repeating-linear-gradient(135deg, var(--good) 0 2px, transparent 2px 6px)" title="${esc(
            t("tCash")
          )} ${usd(p.capital_preserved_usd)}"></span>`
        : "");
    const legend =
      D.channels
        .map((c) => `<span><i style="background:${COLOR[c.id]}"></i>${esc(L(c.label))} ${usd(c.target)}</span>`)
        .join("") +
      (p.capital_preserved_usd > 0.5
        ? `<span><i style="background:repeating-linear-gradient(135deg, var(--good) 0 2px, transparent 2px 5px)"></i>${esc(
            t("tCash")
          )} ${usd(p.capital_preserved_usd)}</span>`
        : "");
    const portfolio = `<div class="panel portfolio">
      <div class="card-top"><h3>${esc(t("portH"))}</h3>${p.constraints
      .map((k) => `<span class="code">${k}</span>`)
      .join("")}</div>
      <div class="bar" role="img" aria-label="${esc(L(p.text))}">${segs}</div>
      <div class="legend">${legend}</div>
      <p class="why">${esc(L(p.text))}</p>
      <p class="whynot">${esc(L(p.why_not))}</p>
    </div>`;

    let todoItems = [];
    D.channels.forEach((c, idx) => {
      const id = `todo-ch-${idx}`;
      const txt =
        c.direction === "hold"
          ? t("tdKeep")(L(c.label), usd(c.target))
          : t("tdSet")(L(c.label), usd(c.target), usd(c.current));
      todoItems.push({ id, group: t("gBudgets"), text: txt });
    });
    const order = { KILL: 0, PAUSE: 1, SCALE: 2, KEEP: 3, EXPLORE: 4 };
    D.advertorials
      .slice()
      .sort((a, b) => order[a.action] - order[b.action])
      .forEach((a) => {
        const ti = L(a.title);
        const txt =
          a.action === "KILL"
            ? t("tdOff")(a.id, ti)
            : a.action === "PAUSE"
            ? t("tdPause")(a.id, ti)
            : t("tdAlloc")(a.id, ti, usd(a.budget));
        todoItems.push({ id: `todo-adv-${a.id}`, group: t("gAdv"), text: txt });
      });

    const isZh = window.BPCore.getLang() === "zh";
    const doneBtnTxt = isZh ? "✓ 已完成" : "✓ Done";
    const markBtnTxt = isZh ? "✓ 标记完成" : "✓ Mark Done";
    const doneCount = todoItems.filter((it) => completedTodoIds.has(it.id)).length;

    const todoRowsHtml = todoItems
      .map((it) => {
        const isDone = completedTodoIds.has(it.id);
        const st = isDone ? "pass" : "pending";
        return `<div class="hc-item status-${st}">
          <div class="hc-item-header" data-bp-todo="${esc(it.id)}">
            <div class="hc-item-left">
              <span class="hc-status-pill ${st}">${isDone ? "✓" : "○"}</span>
              <span class="hc-item-title" style="${isDone ? "text-decoration:line-through;color:var(--muted)" : ""}">${esc(
          it.text
        )}</span>
              <span class="hc-badge-mode manual">${esc(it.group)}</span>
            </div>
            <div class="hc-item-right">
              <button type="button" class="hc-mini-btn ${isDone ? "done-active" : ""}" data-bp-todo="${esc(it.id)}">
                ${esc(isDone ? doneBtnTxt : markBtnTxt)}
              </button>
            </div>
          </div>
        </div>`;
      })
      .join("");

    const todo = `<div class="hc-cat-card">
      <div class="hc-cat-head">
        <div>
          <h3>${esc(t("todoH"))}</h3>
          <p class="sub" style="font-size:12.5px;margin-top:2px">${esc(t("todoSub"))}</p>
        </div>
        <span class="hc-cat-score">${doneCount} / ${todoItems.length}</span>
      </div>
      <div class="hc-items">${todoRowsHtml}</div>
    </div>`;

    return `<section id="actions"><div class="head"><div><h2>${esc(t("actH"))}</h2><p class="sub">${esc(
      t("actSub")
    )}</p></div></div>
      <div class="cards">${cards}</div><div class="below">${portfolio}${todo}</div></section>`;
  }

  function insights() {
    const { L, esc } = window.BPCore;
    return `<section id="insights"><div class="head"><h2>${esc(t("insH"))}</h2></div><div class="insights">
      ${D.insights
        .map((i) => `<div class="ins"><span class="sev ${i.severity}">${esc(t("sev")[i.severity])}</span><p>${esc(L(i))}</p></div>`)
        .join("")}
    </div></section>`;
  }

  function profitCurve(c) {
    const { L, esc, usd, kfmt } = window.BPCore;
    const W = 360;
    const H = 220;
    const m = { l: 46, r: 14, t: 18, b: 34 };
    const xs = c.curve.x;
    const lo = c.curve.lo;
    const med = c.curve.med;
    const hi = c.curve.hi;
    const ymin = Math.min(0, ...lo);
    const ymax = Math.max(...hi);
    const yt = ticks(ymin, ymax, 4);
    const y0 = Math.min(ymin, yt[0]);
    const y1 = Math.max(ymax, yt[yt.length - 1]);
    const X = lin(0, xs[xs.length - 1], m.l, W - m.r);
    const Y = lin(y0, y1, H - m.b, m.t);
    const xt = ticks(0, xs[xs.length - 1], 4);
    const px = xs.map(X);
    const col = COLOR[c.id];
    const interp = (v) => {
      for (let i = 1; i < xs.length; i++)
        if (xs[i] >= v) {
          const f = (v - xs[i - 1]) / (xs[i] - xs[i - 1]);
          return med[i - 1] + f * (med[i] - med[i - 1]);
        }
      return med[med.length - 1];
    };
    const cur = c.current;
    const tgt = c.target;
    const pk = c.x_opt;
    let g = "";
    yt.forEach((v) => {
      g += `<line class="${v === 0 ? "base" : "grid"}" x1="${m.l}" x2="${W - m.r}" y1="${Y(v)}" y2="${Y(
        v
      )}"/><text x="${m.l - 6}" y="${Y(v) + 3.5}" text-anchor="end">${v < 0 ? "−" : ""}$${kfmt(Math.abs(v))}</text>`;
    });
    xt.forEach((v) => {
      g += `<text x="${X(v)}" y="${H - m.b + 16}" text-anchor="middle">$${kfmt(v)}</text>`;
    });
    g += `<text x="${W - m.r}" y="${H - 4}" text-anchor="end">${esc(t("axSpend"))} →</text>`;
    g += `<path d="${band(px, lo.map(Y), hi.map(Y))}" style="fill:${col};fill-opacity:.13"/>`;
    g += `<path d="${path(px, med.map(Y))}" style="fill:none;stroke:${col};stroke-width:2;stroke-linejoin:round"/>`;
    const pkY = Y(interp(pk));
    g += `<line x1="${X(pk)}" x2="${X(pk)}" y1="${pkY}" y2="${m.t - 2}" style="stroke:var(--ink-2);stroke-width:1"/>`;
    g += `<text x="${X(pk)}" y="${m.t - 6}" text-anchor="${X(pk) > W - 70 ? "end" : "middle"}" class="lbl-ink">${esc(
      t("peak")
    )} ${usd(pk)}</text>`;
    g += `<rect x="${X(pk) - 4}" y="${pkY - 4}" width="8" height="8" transform="rotate(45 ${X(
      pk
    )} ${pkY})" style="fill:var(--ink);stroke:var(--surface);stroke-width:2"/>`;
    g += `<circle cx="${X(cur)}" cy="${Y(interp(cur))}" r="5" style="fill:var(--surface);stroke:var(--ink);stroke-width:2"/>`;
    if (Math.abs(tgt - cur) > 1) {
      g += `<path d="M${X(cur)},${Y(interp(cur))} L${X(tgt)},${Y(
        interp(tgt)
      )}" style="stroke:var(--ink);stroke-width:1.5;fill:none" marker-end="url(#arr-${c.id})"/>`;
      g += `<circle cx="${X(tgt)}" cy="${Y(
        interp(tgt)
      )}" r="5" style="fill:${col};stroke:var(--surface);stroke-width:2"/>`;
    }
    g += `<line class="xh" x1="0" x2="0" y1="${m.t}" y2="${H - m.b}"/><rect class="ov" x="${m.l}" y="${m.t}" width="${
      W - m.l - m.r
    }" height="${H - m.t - m.b}"/>`;
    return `<div class="chart-card"><div class="card-top"><span class="chan"><i class="sw" style="background:${col}"></i>${esc(
      L(c.label)
    )}</span><span class="pill ${c.direction}">${c.direction === "up" ? "↑" : c.direction === "down" ? "↓" : "="} ${esc(
      t(c.direction)
    )}</span></div>
      <svg class="ch" id="pc-${c.id}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(L(c.label))}">
        <defs><marker id="arr-${
          c.id
        }" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 Z" style="fill:var(--ink)"/></marker></defs>${g}</svg>
      <div class="cap">${esc(t("axProfit"))}</div></div>`;
  }

  function curves() {
    const { esc } = window.BPCore;
    return `<section id="curves"><div class="head"><div><h2>${esc(t("curH"))}</h2><p class="sub">${esc(
      t("curSub")
    )}</p></div>
      <div class="legend"><span><i style="background:var(--surface);border:2px solid var(--ink);border-radius:50%"></i>${esc(
        t("lgNow")
      )}</span><span><i style="background:var(--ink-2);border-radius:50%"></i>${esc(
      t("lgToday")
    )}</span><span><i style="background:var(--ink);transform:rotate(45deg) scale(.8);border-radius:1px"></i>${esc(
      t("lgPeak")
    )}</span></div></div>
      <div class="multiples">${D.channels.map(profitCurve).join("")}</div></section>`;
  }

  function bindCurves(root) {
    const { $, L, esc, usd, trow } = window.BPCore;
    D.channels.forEach((c) => {
      const svg = $("#pc-" + c.id, root);
      const W = 360;
      const m = { l: 46, r: 14 };
      const xs = c.curve.x;
      const X = lin(0, xs[xs.length - 1], m.l, W - m.r);
      const ys = [];
      const H = 220;
      const mt = 18;
      const mb = 34;
      const lo = c.curve.lo;
      const hi = c.curve.hi;
      const med = c.curve.med;
      const ymin = Math.min(0, ...lo);
      const ymax = Math.max(...hi);
      const yt = ticks(ymin, ymax, 4);
      const Y = lin(Math.min(ymin, yt[0]), Math.max(ymax, yt[yt.length - 1]), H - mb, mt);
      med.forEach((v) => ys.push(Y(v)));
      crosshair(
        svg,
        xs.map(X),
        [{ ys, color: COLOR[c.id] }],
        (i) =>
          `<div class="tt">${esc(L(c.label))}</div>${trow(t("tipSpend"), usd(xs[i]) + t("perDay"))}${trow(
            t("tipProfit"),
            usd(med[i])
          )}${trow(t("tipRange"), usd(lo[i]) + " – " + usd(hi[i]))}`
      );
    });
  }

  function race() {
    const { L, esc, usd, pct, xx } = window.BPCore;
    const be = D.meta.breakeven_mroas;
    const maxX = Math.ceil(Math.max(...D.advertorials.map((a) => a.roas.hi)) * 2) / 2;
    const X = (v) => ((v / maxX) * 100).toFixed(2) + "%";
    const colFor = {
      SCALE: "var(--good)",
      EXPLORE: "var(--info)",
      KEEP: "var(--ink-2)",
      PAUSE: "var(--muted)",
      KILL: "var(--crit)",
    };
    const rows = D.advertorials
      .map(
        (a, i) => `<div class="race-row" data-i="${i}">
      <div class="t"><span class="act ${a.action}">${esc(t("act")[a.action])}</span><b>${a.id} · ${esc(L(a.title))}</b>
        <small class="num">${a.source.startsWith("AI") ? esc(t("newTag")) + " · " : ""}${esc(
          t("raceMeta")(
            a.lp_views.toLocaleString("en-US"),
            pct(a.ctr_adv, 1),
            pct(a.cvr_site, 1),
            a.purchases,
            usd(a.spend),
            a.days_live
          )
        )}</small></div>
      <div class="track"><span class="be" style="left:${X(be)}"></span>
        <span class="ci" style="left:${X(a.roas.lo)};width:calc(${X(a.roas.hi)} - ${X(
          a.roas.lo
        )});height:6px;margin-top:-3px;border-radius:3px;background:color-mix(in srgb, ${
          colFor[a.action]
        } 40%, transparent)"></span>
        <span class="dot" style="left:${X(a.roas.med)};background:${colFor[a.action]}"></span></div>
      <div class="alloc num"><b>${
        a.budget > 0.5 ? usd(a.budget) + `<small style="display:inline;font-weight:400">${t("perDay")}</small>` : "—"
      }</b><small>${pct(a.share)} ${esc(t("ofMeta"))}</small></div>
    </div>`
      )
      .join("");
    const axis =
      ticks(0, maxX, 4)
        .map((v) => (Math.abs(v - be) < 0.3 ? "" : `<span style="left:${X(v)}">${v}x</span>`))
        .join("") + `<span class="bel" style="left:${X(be)}">${esc(t("be"))} ${xx(be)}</span>`;
    return `<section id="race"><div class="head"><div><h2>${esc(t("raceH"))}</h2><p class="sub">${esc(
      t("raceSub")(usd(D.micro_feedback.meta_budget))
    )}</p></div></div>
      <div class="panel race">${rows}<div class="race-axis"><div class="axisrow">${axis}</div></div>
      <p class="sub" style="font-size:12.5px;margin-top:10px">${esc(
        t("raceNote")(pct(D.advertorials.filter((a) => a.action === "EXPLORE").reduce((s, a) => s + a.share, 0)))
      )}</p></div></section>`;
  }

  function bindRace(root) {
    const { $$, pct, xx, showTip, hideTip, trow } = window.BPCore;
    $$(".race-row", root).forEach((row) => {
      const a = D.advertorials[+row.dataset.i];
      row.addEventListener("pointermove", (e) =>
        showTip(
          `<div class="tt">${a.id}</div>${trow(t("tipCI"), xx(a.roas.lo) + " – " + xx(a.roas.hi))}${trow(
            t("tipAbove"),
            pct(a.p_above_breakeven)
          )}${trow(t("tipBest"), a.mature && !a.killed ? pct(a.p_best) : "—")}${trow(
            t("tipCtr"),
            pct(a.ctr_adv, 1)
          )}${trow(t("tipCvr"), pct(a.cvr_site, 1))}`,
          e
        )
      );
      row.addEventListener("pointerleave", hideTip);
    });
  }

  function lineFrame(W, H, m, xDom, yDom, xtickFn, ytickFmt, ytN = 4) {
    const X = lin(xDom[0], xDom[1], m.l, W - m.r);
    const yt = ticks(yDom[0], yDom[1], ytN);
    const y0 = Math.min(yDom[0], yt[0]);
    const y1 = Math.max(yDom[1], yt[yt.length - 1]);
    const Y = lin(y0, y1, H - m.b, m.t);
    let g = "";
    yt.forEach((v) => {
      g += `<line class="${v === y0 ? "base" : "grid"}" x1="${m.l}" x2="${W - m.r}" y1="${Y(v)}" y2="${Y(
        v
      )}"/><text x="${m.l - 6}" y="${Y(v) + 3.5}" text-anchor="end">${ytickFmt(v)}</text>`;
    });
    g += xtickFn(X, H - m.b + 16);
    return {
      X,
      Y,
      g,
      close: `<line class="xh" x1="0" x2="0" y1="${m.t}" y2="${H - m.b}"/><rect class="ov" x="${m.l}" y="${
        m.t
      }" width="${W - m.l - m.r}" height="${H - m.t - m.b}"/>`,
    };
  }

  function plan() {
    const { getLang, L, esc, usd, sUsd, kfmt } = window.BPCore;
    const lang = getLang();
    const W = 520;
    const H = 250;
    const m = { l: 46, r: 120, t: 12, b: 30 };
    const n = D.channels[0].glide.length;
    const ymax = Math.max(...D.channels.flatMap((c) => c.glide)) * 1.08;
    const f = lineFrame(
      W,
      H,
      m,
      [0, n - 1],
      [0, ymax],
      (X, y) =>
        [0, 2, 4, 6, 8, 10]
          .filter((d) => d < n)
          .map(
            (d) =>
              `<text x="${X(d)}" y="${y}" text-anchor="middle">${
                d === 0 ? esc(t("today")) : lang === "zh" ? `第${d}天` : `${t("day")} ${d}`
              }</text>`
          )
          .join(""),
      (v) => "$" + kfmt(v)
    );
    let g = f.g;
    const ends = D.channels.map((c) => ({ c, y: f.Y(c.glide[n - 1]) })).sort((a, b) => a.y - b.y);
    ends[0].ly = ends[0].y;
    for (let i = 1; i < ends.length; i++) ends[i].ly = Math.max(ends[i].y, ends[i - 1].ly + 14);
    D.channels.forEach((c) => {
      g += `<path d="${path(
        c.glide.map((_, i) => f.X(i)),
        c.glide.map(f.Y)
      )}" style="fill:none;stroke:${COLOR[c.id]};stroke-width:2;stroke-linejoin:round"/><circle cx="${f.X(
        n - 1
      )}" cy="${f.Y(c.glide[n - 1])}" r="4" style="fill:${COLOR[c.id]};stroke:var(--surface);stroke-width:2"/>`;
    });
    ends.forEach((e) => {
      g += `<text x="${f.X(n - 1) + 10}" y="${e.ly + 4}" class="lbl-2">${esc(
        L(e.c.label).replace(" (non-brand)", "").replace("（非品牌词）", "")
      )} ${usd(e.c.glide[n - 1])}</text>`;
    });
    const glide = `<svg class="ch" id="glide" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t("glideH"))}">${g}${
      f.close
    }</svg>`;

    const cum = D.projection.cum_lift;
    const N = cum.med.length;
    const days = cum.med.map((_, i) => i + 1);
    const W2 = 520;
    const m2 = { l: 52, r: 70, t: 12, b: 30 };
    const f2 = lineFrame(
      W2,
      H,
      m2,
      [1, N],
      [Math.min(0, ...cum.lo), Math.max(...cum.hi)],
      (X, y) =>
        [1, 10, 20, 30]
          .map((d) => `<text x="${X(d)}" y="${y}" text-anchor="middle">${lang === "zh" ? `第${d}天` : `${t("day")} ${d}`}</text>`)
          .join(""),
      (v) => (v < 0 ? "−$" : "$") + kfmt(Math.abs(v))
    );
    const px = days.map(f2.X);
    let g2 = f2.g;
    if (Math.min(...cum.lo) < 0)
      g2 += `<line class="base" x1="${m2.l}" x2="${W2 - m2.r}" y1="${f2.Y(0)}" y2="${f2.Y(0)}"/>`;
    g2 += `<path d="${band(px, cum.lo.map(f2.Y), cum.hi.map(f2.Y))}" style="fill:var(--good);fill-opacity:.12"/>`;
    g2 += `<path d="${path(px, cum.med.map(f2.Y))}" style="fill:none;stroke:var(--good);stroke-width:2"/>`;
    g2 += `<circle cx="${px[N - 1]}" cy="${f2.Y(
      cum.med[N - 1]
    )}" r="4.5" style="fill:var(--good);stroke:var(--surface);stroke-width:2"/><text x="${px[N - 1] + 9}" y="${
      f2.Y(cum.med[N - 1]) + 4
    }" class="lbl-ink">${sUsd(cum.med[N - 1])}</text>`;
    const cumSvg = `<svg class="ch" id="cum" viewBox="0 0 ${W2} ${H}" role="img" aria-label="${esc(t("cumH"))}">${g2}${
      f2.close
    }</svg>`;

    return `<section id="plan"><div class="head"><div><h2>${esc(t("planH"))}</h2><p class="sub">${esc(
      t("planSub")
    )}</p></div></div>
      <div class="two">
        <div class="chart-card"><h3>${esc(t("glideH"))}</h3><div class="legend">${D.channels
      .map((c) => `<span><i class="line" style="background:${COLOR[c.id]}"></i>${esc(L(c.label))}</span>`)
      .join("")}</div>${glide}<div class="cap">${esc(t("glideCap"))}</div></div>
        <div class="chart-card"><h3>${esc(t("cumH"))}</h3><div class="cap">${esc(
      t("cumCap")(sUsd(cum.med[N - 1]), usd(cum.lo[N - 1]), usd(cum.hi[N - 1]))
    )}</div>${cumSvg}</div>
      </div></section>`;
  }

  function bindPlan(root) {
    const { $, getLang, L, esc, usd, sUsd, trow } = window.BPCore;
    const lang = getLang();
    const W = 520;
    const H = 250;
    const m = { l: 46, r: 120, t: 12, b: 30 };
    const n = D.channels[0].glide.length;
    const ymax = Math.max(...D.channels.flatMap((c) => c.glide)) * 1.08;
    const f = lineFrame(W, H, m, [0, n - 1], [0, ymax], () => "", (v) => v);
    const xs = D.channels[0].glide.map((_, i) => f.X(i));
    crosshair(
      $("#glide", root),
      xs,
      D.channels.map((c) => ({ ys: c.glide.map(f.Y), color: COLOR[c.id] })),
      (i) =>
        `<div class="tt">${i === 0 ? esc(t("today")) : lang === "zh" ? `第${i}天` : `${t("day")} ${i}`}</div>` +
        D.channels.map((c) => trow(L(c.label), usd(c.glide[i]), COLOR[c.id])).join("")
    );
    const cum = D.projection.cum_lift;
    const N = cum.med.length;
    const m2 = { l: 52, r: 70, t: 12, b: 30 };
    const f2 = lineFrame(520, H, m2, [1, N], [Math.min(0, ...cum.lo), Math.max(...cum.hi)], () => "", (v) => v);
    crosshair(
      $("#cum", root),
      cum.med.map((_, i) => f2.X(i + 1)),
      [{ ys: cum.med.map(f2.Y), color: "var(--good)" }],
      (i) =>
        `<div class="tt">${lang === "zh" ? `第${i + 1}天` : `${t("day")} ${i + 1}`}</div>${trow(
          t("cumH"),
          sUsd(cum.med[i])
        )}${trow(t("tipRange"), usd(cum.lo[i]) + " – " + usd(cum.hi[i]))}`
    );
  }

  function historySection() {
    const { esc, kfmt } = window.BPCore;
    const tr = D.trend;
    const n = tr.dates.length;
    const W = 520;
    const H = 250;
    const md = (d) => d.slice(5).replace("-", "/");
    const xt = (X, y) =>
      [0, 7, 14, 21, n - 1].map((i) => `<text x="${X(i)}" y="${y}" text-anchor="middle">${md(tr.dates[i])}</text>`).join("");
    const m = { l: 46, r: 16, t: 12, b: 30 };
    const all = tr.net_sales.concat(tr.platform_claimed);
    const f = lineFrame(W, H, m, [0, n - 1], [Math.min(...all) * 0.9, Math.max(...all) * 1.04], xt, (v) => "$" + kfmt(v));
    const px = tr.dates.map((_, i) => f.X(i));
    let g = f.g;
    g += `<path d="${band(
      px,
      tr.net_sales.map(f.Y),
      tr.platform_claimed.map(f.Y)
    )}" style="fill:var(--c-claim);fill-opacity:.08"/>`;
    g += `<path d="${path(px, tr.platform_claimed.map(f.Y))}" style="fill:none;stroke:var(--c-claim);stroke-width:2"/>`;
    g += `<path d="${path(px, tr.net_sales.map(f.Y))}" style="fill:none;stroke:var(--c-truth);stroke-width:2"/>`;
    const truth = `<svg class="ch" id="truth" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t("truthH"))}">${g}${
      f.close
    }</svg>`;

    const keys = ["google_brand", "google_nonbrand", "meta", "tiktok"];
    const tot = tr.dates.map((_, i) => keys.reduce((s, k) => s + tr.spend[k][i], 0));
    const f2 = lineFrame(W, H, m, [-0.5, n - 0.5], [0, Math.max(...tot) * 1.05], xt, (v) => "$" + kfmt(v));
    const bw = Math.min(24, (W - m.l - m.r) / n - 2);
    let g2 = f2.g;
    tr.dates.forEach((_, i) => {
      let acc = 0;
      keys.forEach((k, j) => {
        const v = tr.spend[k][i];
        const yTop = f2.Y(acc + v);
        const yBot = f2.Y(acc);
        const gap = j === 0 ? 0 : 2;
        const h = Math.max(0, yBot - yTop - gap);
        const top = j === keys.length - 1;
        g2 += top
          ? `<path d="M${f2.X(i) - bw / 2},${yBot - gap} V${yTop + 2} Q${f2.X(i) - bw / 2},${yTop} ${
              f2.X(i) - bw / 2 + 2
            },${yTop} H${f2.X(i) + bw / 2 - 2} Q${f2.X(i) + bw / 2},${yTop} ${f2.X(i) + bw / 2},${yTop + 2} V${
              yBot - gap
            } Z" style="fill:${COLOR[k]}"/>`
          : `<rect x="${f2.X(i) - bw / 2}" y="${yTop}" width="${bw}" height="${h}" style="fill:${COLOR[k]}"/>`;
        acc += v;
      });
    });
    g2 += `<rect class="ov" x="${m.l}" y="${m.t}" width="${W - m.l - m.r}" height="${H - m.t - m.b}"/>`;
    const spend = `<svg class="ch" id="spend" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(
      t("spendH")
    )}">${g2}<line class="xh" x1="0" x2="0" y1="0" y2="0"/></svg>`;

    return `<section id="history"><div class="head"><h2>${esc(t("histH"))}</h2></div><div class="two">
      <div class="chart-card"><h3>${esc(t("truthH"))}</h3><div class="legend"><span><i class="line" style="background:var(--c-truth)"></i>${esc(
      t("lgShop")
    )}</span><span><i class="line" style="background:var(--c-claim)"></i>${esc(
      t("lgClaim")
    )}</span></div>${truth}<div class="cap">${esc(t("truthCap"))}</div></div>
      <div class="chart-card"><h3>${esc(t("spendH"))}</h3><div class="legend">${keys
      .slice()
      .reverse()
      .map((k) => `<span><i style="background:${COLOR[k]}"></i>${esc(chName(k))}</span>`)
      .join("")}</div>${spend}<div class="cap">${esc(t("spendCap"))}</div></div>
    </div></section>`;
  }

  function bindHistory(root) {
    const { $, usd, showTip, hideTip, trow } = window.BPCore;
    const tr = D.trend;
    const n = tr.dates.length;
    const W = 520;
    const H = 250;
    const m = { l: 46, r: 16, t: 12, b: 30 };
    const all = tr.net_sales.concat(tr.platform_claimed);
    const f = lineFrame(W, H, m, [0, n - 1], [Math.min(...all) * 0.9, Math.max(...all) * 1.04], () => "", (v) => v);
    crosshair(
      $("#truth", root),
      tr.dates.map((_, i) => f.X(i)),
      [
        { ys: tr.net_sales.map(f.Y), color: "var(--c-truth)" },
        { ys: tr.platform_claimed.map(f.Y), color: "var(--c-claim)" },
      ],
      (i) =>
        `<div class="tt">${tr.dates[i]}</div>${trow(t("lgShop"), usd(tr.net_sales[i]), "var(--c-truth)")}${trow(
          t("lgClaim"),
          usd(tr.platform_claimed[i]),
          "var(--c-claim)"
        )}`
    );
    const keys = ["tiktok", "meta", "google_nonbrand", "google_brand"];
    const svg = $("#spend", root);
    if (!svg) return;
    $(".ov", svg).addEventListener("pointermove", (e) => {
      const r = svg.getBoundingClientRect();
      const px = ((e.clientX - r.left) * W) / r.width;
      const i = Math.max(0, Math.min(n - 1, Math.round(((px - m.l) / (W - m.l - m.r)) * n - 0.5)));
      showTip(
        `<div class="tt">${tr.dates[i]}</div>` + keys.map((k) => trow(chName(k), usd(tr.spend[k][i]), COLOR[k])).join(""),
        e
      );
    });
    $(".ov", svg).addEventListener("pointerleave", hideTip);
  }

  function audit() {
    const { L, esc, usd, pct } = window.BPCore;
    const rows = D.channels
      .flatMap((c) =>
        ["V", "K", "half_life"].map((k, j) => {
          const p = c.params[k];
          const f = (v) => (k === "half_life" ? v.toFixed(1) : usd(v));
          return `<tr>${
            j === 0
              ? `<td rowspan="3"><span class="chan"><i class="sw" style="background:${COLOR[c.id]}"></i>${esc(
                  L(c.label)
                )}</span></td>`
              : ""
          }
            <td class="mono">${k === "half_life" ? "θ" : k}</td><td>${esc(
            t("mean")[k]
          )} <span style="color:var(--muted)">(${t("unit")[k]})</span></td>
            <td class="r num">${f(p.prior)}</td><td class="r num"><b style="font-weight:500">${f(
            p.med
          )}</b> <span style="color:var(--muted)">(${f(p.lo)}–${f(p.hi)})</span></td></tr>`;
        })
      )
      .join("");
    const a = D.audit;
    const used = new Set(D.channels.flatMap((c) => c.constraints).concat(D.portfolio.constraints));
    const gloss = [...used]
      .map((k) => `<div><span class="code" style="align-self:flex-start">${k}</span><p>${esc(L(GLOSS[k] || { en: k, zh: k }))}</p></div>`)
      .join("");
    return `<section id="audit"><div class="head"><div><h2>${esc(t("audH"))}</h2><p class="sub">${esc(
      t("audSub")
    )}</p></div></div>
      <div class="panel tbl-wrap"><table><thead><tr><th>${esc(t("thCh"))}</th><th>${esc(t("thP"))}</th><th>${esc(
      t("thMean")
    )}</th><th class="r">${esc(t("thPrior"))}</th><th class="r">${esc(
      t("thFit")
    )}</th></tr></thead><tbody>${rows}</tbody></table></div>
      <div class="below" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
        <div class="panel"><h3 style="margin-bottom:10px">${esc(t("fitH"))}</h3><dl class="kv num" style="margin:0">
          <dt>${esc(t("fR2"))}</dt><dd>${a.r2.toFixed(2)}</dd><dt>${esc(t("fMape"))}</dt><dd>${pct(a.mape, 1)}</dd>
          <dt>${esc(t("fDays"))}</dt><dd>${D.meta.n_days}</dd><dt>${esc(t("fDraws"))}</dt><dd>${a.draws.toLocaleString(
      "en-US"
    )}</dd>
          <dt>${esc(t("fBrand"))}</dt><dd>${usd(a.brand_search_revenue_usd)}</dd><dt>${esc(t("fBase"))}</dt><dd>${usd(
      a.base.med
    )}${t("perDay")}</dd>
          <dt>${esc(t("fRun"))}</dt><dd>${D.meta.runtime_sec}s</dd></dl></div>
        <div class="panel"><h3 style="margin-bottom:10px">${esc(t("chkH"))}</h3><ul class="checks">${a.checklist
      .map(
        (c) =>
          `<li><span class="ok" aria-label="pass">${c.pass ? "✓" : "✕"}</span><span>${esc(L(c.name))}</span></li>`
      )
      .join("")}</ul></div>
        <div class="panel"><h3 style="margin-bottom:10px">${esc(t("glH"))}</h3><div class="gloss">${gloss}</div></div>
      </div></section>`;
  }

  function renderBpSubnav() {
    const { esc } = window.BPCore;
    const isZh = window.BPCore.getLang() === "zh";
    const items = [
      { id: "all", label: isZh ? "全部模块" : "All Modules", count: "4" },
      { id: "actions", label: isZh ? "1. 今日调仓与待办" : "1. Actions & To-Do", count: `${D.channels.length}` },
      { id: "curves", label: isZh ? "2. 洞察与利润曲线" : "2. Insights & Curves", count: `${D.insights.length}` },
      { id: "race", label: isZh ? "3. Meta 软文赛马" : "3. Advertorial Race", count: `${D.advertorials.length}` },
      { id: "audit", label: isZh ? "4. 30天推演与审计" : "4. 30d Plan & Audit", count: "R² " + D.audit.r2.toFixed(2) },
    ];
    return `<nav class="ui-subnav" aria-label="BudgetPilot Modules">
      ${items
        .map(
          (it) => `<button type="button" class="ui-subnav-btn ${activeBpSection === it.id ? "active" : ""}" data-bp-sec="${it.id}">
          <span>${esc(it.label)}</span>
          <span class="ui-subnav-count">${esc(it.count)}</span>
        </button>`
        )
        .join("")}
    </nav>`;
  }

  function bindBpEvents(root) {
    root.querySelectorAll("[data-bp-sec]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeBpSection = btn.dataset.bpSec;
        render(root);
      });
    });

    root.querySelectorAll("[data-bp-todo]").forEach((el) => {
      el.addEventListener("click", (e) => {
        if (el.classList.contains("hc-item-header") && e.target.closest("button")) return;
        const id = el.dataset.bpTodo;
        if (completedTodoIds.has(id)) {
          completedTodoIds.delete(id);
        } else {
          completedTodoIds.add(id);
        }
        render(root);
      });
    });
  }

  function render(container) {
    const { esc } = window.BPCore;
    if (!D) {
      container.innerHTML = `<p style="margin-top:40px">${esc(t("noData"))}</p>`;
      return;
    }
    const showAct = activeBpSection === "all" || activeBpSection === "actions";
    const showCur = activeBpSection === "all" || activeBpSection === "curves";
    const showRace = activeBpSection === "all" || activeBpSection === "race";
    const showAud = activeBpSection === "all" || activeBpSection === "audit";

    container.innerHTML =
      subbar() +
      summary() +
      renderBpSubnav() +
      (showAct ? actions() : "") +
      (showCur ? insights() + curves() : "") +
      (showRace ? race() : "") +
      (showAud ? plan() + historySection() + audit() : "") +
      `<footer>${esc(t("foot")(D.meta.runtime_sec))}</footer>`;

    if (showCur) bindCurves(container);
    if (showRace) bindRace(container);
    if (showAud) {
      bindPlan(container);
      bindHistory(container);
    }
    bindBpEvents(container);

    const resolveBtn = container.querySelector("#bp-resolve-btn");
    if (resolveBtn) {
      resolveBtn.addEventListener("click", async () => {
        isSolving = true;
        render(container);
        try {
          const res = await fetch("/api/budgetpilot/solve", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({}),
          });
          if (res.ok) {
            D = await res.json();
          }
        } catch (e) {}
        isSolving = false;
        render(container);
      });
    }
  }

  async function mount(container) {
    if (!D) {
      if (
        window.__SNAPSHOT_STATE__ &&
        window.__SNAPSHOT_STATE__.tabs &&
        window.__SNAPSHOT_STATE__.tabs.budgetpilot
      ) {
        D = window.__SNAPSHOT_STATE__.tabs.budgetpilot;
      } else {
        try {
          const res = await fetch("/api/budgetpilot/data");
          if (res.ok) {
            D = await res.json();
          }
        } catch (e) {}
      }
    }
    render(container);
  }

  window.TabRegistry.register({
    id: "budgetpilot",
    step: "Step 2",
    label: {
      zh: "每日调仓",
      en: "BudgetPilot",
    },
    mount,
    getState() {
      return D;
    },
    setState(newData) {
      D = newData;
    },
  });
})();

