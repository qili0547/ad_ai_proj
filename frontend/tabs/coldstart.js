/**
 * Tab 1 Frontend Module: Step 1 - Cold Start Lab (冷启动测款)
 * Unified with Step 0 & Step 2 Design Language:
 *   - Layer 1: Top Control Bar + 4-Card Hero Summary Grid (.hc-score-grid)
 *   - Layer 2: Unified Sub-Navigation Bar (.ui-subnav)
 *   - Layer 3: Unified Category Cards (.hc-cat-card) & Collapsible Rows (.hc-item)
 */
(function () {
  const CS_T = {
    en: {
      topTitle: "Step 1 · Cold Start Launchpad (Day 1–14: Zero-to-One)",
      topSub:
        "Before you have 30 days of data for Step 2 (BudgetPilot), use this launchpad to calculate your breakeven red lines, copy our zero-mental-burden Google & Meta setup, and diagnose early funnel metrics.",
      presetsLbl: "Quick Presets:",
      presetStd: "Standard DTC ($55 AOV · 65% Margin)",
      presetHigh: "High-Ticket ($120 AOV · 70% Margin)",
      heroLbl: "Breakeven CPA (Max Profitable Cost / Order)",
      perOrder: "/ order",
      heroVerdict: (roas, cogs) => `Breakeven ROAS = ${roas} · Unit COGS = ${cogs}`,
      tileStopLbl: "Single-Ad '0-Sale' Stop-Loss Line",
      tileStopNote: (soft, hold) =>
        `Pause ad set if 0 sales here · Check ATC at ${soft} (Protect if < ${hold})`,
      tilePoolLbl: "14-Day Net Out-of-Pocket Budget",
      tilePoolNote: (gross, credit) =>
        `Total 14d ad value ${gross} minus ${credit} Google credit`,
      tileGradLbl: "Cold Start Graduation Progress",
      tileGradNote: (done, tot) =>
        done === tot
          ? "All 4 graduation criteria met—ready for Step 2!"
          : `${done} of ${tot} graduation milestones completed`,
      goStep2: "Proceed to Step 2: BudgetPilot →",
      subAll: "All Modules",
      subCalc: "1. Budget & Split",
      subPlaybook: "2. $500 Credit & Setup",
      subMonitor: "3. Funnel Monitor & Dictionary",
      subGrad: "4. Graduation Gate",
      cat1Title: "1. Unit Economics & Channel Budget Calculator",
      cat1Sub: "Tap − / + or drag sliders to adjust AOV, margin, test ad sets, and Google promo credit.",
      slAov: "Product AOV ($)",
      slMargin: "Gross Margin (%)",
      slAdsets: "Meta Test Ad Sets (ABO)",
      slCredit: "Google Promo Credit ($)",
      splitTitle: "Recommended Daily Budget Split",
      splitMeta: (v, n, per) => `Meta ABO: ${v}/day (${n} sets × ${per})`,
      splitGoogle: (v) => `Google Search/Shopping: ${v}/day`,
      cat2Title: "2. Zero-Mental-Burden Ad Setup & $500 Credit Playbook",
      cat2Sub: "Click any row to expand exact setup steps, or mark items done as you configure your accounts.",
      pbAll: "All Guides",
      pbPerk: "🎁 $500 Credit & Warmup",
      pbGoogle: "🟦 Google Search Setup",
      pbMeta: "🟧 Meta ABO Setup",
      cat3Title: "3. Early Funnel Health Monitor & Metrics Dictionary",
      cat3Sub:
        "Enter your Day 3–7 numbers below. Click any of the 7 metric rows to expand its plain-language meaning & troubleshooting guide.",
      sampleLbl: "Load Sample Data:",
      sampleHealthy: "Sample: Healthy Funnel",
      sampleLeakyLp: "Sample: Landing Page Leak",
      sampleBadHook: "Sample: Weak Video Hook",
      inSpend: "Ad Spend ($)",
      inImpr: "Impressions",
      inViews3s: "3s Video Views",
      inClicks: "Link Clicks",
      inAtc: "Add to Carts",
      inPurch: "Purchases",
      pillPass: "✓ Healthy",
      pillWarn: "! Watch",
      pillFail: "✕ Bottleneck",
      targetLbl: "Target:",
      glossMeaningLbl: "Plain-Language Meaning:",
      glossFixLbl: "How to Improve:",
      cat4Title: "4. Cold Start Graduation Checklist (Hand-off to Step 2)",
      cat4Sub: "Confirm these 4 milestones before moving to Step 2 (BudgetPilot) for daily marginal ROAS optimization.",
      expandAll: "Expand All Details",
      collapseAll: "Collapse All Details",
      btnMarkDone: "✓ Mark Done",
      btnMarkedDone: "✓ Done",
    },
    zh: {
      topTitle: "Step 1 · 冷启动测款破冰工作台 (Day 1–14 从零到一)",
      topSub:
        "在积累满 30 天数据进入 Step 2 (BudgetPilot) 之前，帮您算清盈亏止损红线、零心理负担领完 Google $500 赠金完成开户设置，并诊断早期漏斗数据。",
      presetsLbl: "快捷预设：",
      presetStd: "常规标品 ($55 客单 · 65% 毛利)",
      presetHigh: "高客单精品 ($120 客单 · 70% 毛利)",
      heroLbl: "保本 CPA (每单最高盈亏平衡获客成本)",
      perOrder: "/ 单",
      heroVerdict: (roas, cogs) => `保本 ROAS = ${roas} · 单均货本与运费 = ${cogs}`,
      tileStopLbl: "单广告组「0单必关」止损红线",
      tileStopNote: (soft, hold) =>
        `花到此数仍 0 单立即关停 · 花到 ${soft} 查加购 (<${hold} 保护期别动)`,
      tilePoolLbl: "14 天实付测试总预算 (扣赠金后)",
      tilePoolNote: (gross, credit) =>
        `14天总投放额 ${gross}（已自动抵扣 Google 赠金 ${credit}）`,
      tileGradLbl: "冷启动毕业达标进度",
      tileGradNote: (done, tot) =>
        done === tot
          ? "4 项冷启动毕业标准已全部达成，可进入 Step 2！"
          : `已完成 ${done} / ${tot} 项毕业标准`,
      goStep2: "前往 Step 2：每日预算调仓 →",
      subAll: "全部模块",
      subCalc: "1. 算预算与分配",
      subPlaybook: "2. 领$500赠金与建计划",
      subMonitor: "3. 看盘体检与词典",
      subGrad: "4. 毕业核对清单",
      cat1Title: "1. 盈亏红线与测款预算调节器",
      cat1Sub: "手机端可直接点击「− / +」按钮或拖动滑块，实时重算上方 3 大红线数字与渠道日预算。",
      slAov: "产品客单价 AOV ($)",
      slMargin: "产品毛利率 (%)",
      slAdsets: "Meta 测款广告组数 (ABO)",
      slCredit: "Google 新户满返赠金 ($)",
      splitTitle: "Day 1–14 每日预算双渠道分配建议",
      splitMeta: (v, n, per) => `Meta ABO 测款: ${v}/天 (${n}组 × ${per})`,
      splitGoogle: (v) => `Google 搜索/标准购物: ${v}/天`,
      cat2Title: "2. 零心理负担开户设置与 $500 赠金抄作业清单",
      cat2Sub: "点击任意条目展开/收起具体设置步骤，配好一项可点击右侧「✓ 标记完成」。",
      pbAll: "全部指南",
      pbPerk: "🎁 领 $500 赠金与防封",
      pbGoogle: "🟦 Google 搜索设置",
      pbMeta: "🟧 Meta 测款设置",
      cat3Title: "3. 早期漏斗看盘体检与指标大白话词典（二合一）",
      cat3Sub:
        "填入前 3–7 天数据或点击样本预设。点击下方任意指标行，即可展开它的「大白话含义 + 异常调优动作」。",
      sampleLbl: "一键填入样本：",
      sampleHealthy: "样本：健康达标漏斗",
      sampleLeakyLp: "样本：广告好但落地页漏水",
      sampleBadHook: "样本：视频前3秒留不住人",
      inSpend: "已花广告费 ($)",
      inImpr: "曝光量 (Impressions)",
      inViews3s: "3秒播放量 (3s Views)",
      inClicks: "链接点击量 (Link Clicks)",
      inAtc: "加购次数 (Add to Cart)",
      inPurch: "成交单数 (Purchases)",
      pillPass: "✓ 正常达标",
      pillWarn: "! 临界观察",
      pillFail: "✕ 漏水瓶颈",
      targetLbl: "健康基准:",
      glossMeaningLbl: "📖 大白话含义：",
      glossFixLbl: "🛠️ 异常怎么调：",
      cat4Title: "4. 冷启动毕业门槛核对清单 (Step 1 → Step 2)",
      cat4Sub: "点击行展开详情说明，确认达标后点击右侧「✓ 标记完成」，即可移交至 Step 2 每日调仓。",
      expandAll: "展开全部详情",
      collapseAll: "收起全部详情",
      btnMarkDone: "✓ 标记完成",
      btnMarkedDone: "✓ 已完成",
    },
  };

  const CARD_TO_GLOSSARY = {
    cpm: "m_cpm",
    hook_rate: "m_hook",
    ctr: "m_ctr",
    cpc: "m_cpc",
    atc_rate: "m_atc",
    cvr: "m_cvr",
    cpa: "m_cpa",
  };

  let state = null;
  let activeSection = "all"; // "all" | "calc" | "playbook" | "monitor" | "grad"
  let activePbFilter = "all"; // "all" | "perk_credits" | "google_setup" | "meta_setup"
  let activeSample = "healthy";
  const expandedRows = new Set(["pk_google_500", "m_cpa"]);
  const completedPlaybookIds = new Set();

  function t(key) {
    const lang = window.BPCore.getLang();
    return (CS_T[lang] && CS_T[lang][key]) || CS_T.en[key] || key;
  }

  function recomputeState() {
    if (!state) return;
    const inp = state.calculator.inputs;
    const aov = Math.max(10, Math.min(500, Number(inp.aov || 55)));
    const marginPct = Math.min(90, Math.max(20, Number(inp.gross_margin_pct || 65)));
    const margin = marginPct / 100.0;
    const nAdsets = Math.max(1, Math.min(15, Number(inp.test_adsets || 4)));
    const promo = Math.max(0, Math.min(1000, Number(inp.google_promo_credit ?? 500)));

    const breakevenCpa = +(aov * margin).toFixed(2);
    const cogs = +(aov - breakevenCpa).toFixed(2);
    const breakevenRoas = +(1.0 / margin).toFixed(2);

    const noiseHold = Math.round(breakevenCpa * 0.8);
    const softKill = Math.round(breakevenCpa * 1.5);
    const hardKill = Math.round(breakevenCpa * 2.2);

    const dailyPerAdset = Math.max(20, Math.round(softKill / 3.0 / 5.0) * 5);
    const dailyMeta = Math.round(dailyPerAdset * nAdsets);
    const dailyGoogle = Math.max(25, Math.round((dailyMeta * 0.42) / 5.0) * 5);
    const dailyTotal = dailyMeta + dailyGoogle;

    const total14d = dailyTotal * 14;
    const meta14d = dailyMeta * 14;
    const google14d = dailyGoogle * 14;
    const appliedCredit = Math.min(promo, google14d);
    const netPocket = Math.max(0, total14d - appliedCredit);
    const metaShare = +(dailyMeta / dailyTotal).toFixed(2);
    const googleShare = +(1.0 - metaShare).toFixed(2);

    state.calculator = {
      inputs: { aov, gross_margin_pct: marginPct, test_adsets: nAdsets, google_promo_credit: promo },
      breakeven_cpa: breakevenCpa,
      cogs_per_order: cogs,
      breakeven_roas: breakevenRoas,
      stop_loss: { noise_hold_usd: noiseHold, soft_kill_usd: softKill, hard_kill_usd: hardKill },
      budget_plan: {
        daily_per_adset_usd: dailyPerAdset,
        daily_meta_usd: dailyMeta,
        daily_google_usd: dailyGoogle,
        daily_total_usd: dailyTotal,
        total_14d_usd: total14d,
        meta_14d_usd: meta14d,
        google_14d_usd: google14d,
        applied_google_credit_usd: appliedCredit,
        net_out_of_pocket_14d_usd: netPocket,
        meta_share: metaShare,
        google_share: googleShare,
      },
    };

    const m = state.monitor.inputs;
    const spend = Math.max(0, Number(m.spend || 0));
    const impr = Math.max(1, Number(m.impressions || 1));
    const views3s = Math.max(0, Number(m.views_3s || 0));
    const clicks = Math.max(0, Number(m.link_clicks || 0));
    const atcs = Math.max(0, Number(m.add_to_carts || 0));
    const purchases = Math.max(0, Number(m.purchases || 0));

    const cpm = (spend / impr) * 1000;
    const hook = views3s / impr;
    const ctr = clicks / impr;
    const cpc = clicks > 0 ? spend / clicks : 0;
    const atcRate = clicks > 0 ? atcs / clicks : 0;
    const cvr = clicks > 0 ? purchases / clicks : 0;
    const cpa = purchases > 0 ? spend / purchases : null;
    const roas = spend > 0 ? (purchases * aov) / spend : 0;

    const cpmSt = cpm <= 28 ? "pass" : cpm <= 38 ? "warn" : "fail";
    const hookSt = hook >= 0.25 ? "pass" : hook >= 0.19 ? "warn" : "fail";
    const ctrSt = ctr >= 0.012 ? "pass" : ctr >= 0.008 ? "warn" : "fail";
    const cpcSt = cpc > 0 && cpc <= 1.85 ? "pass" : cpc > 0 && cpc <= 2.6 ? "warn" : "fail";
    const atcSt = atcRate >= 0.05 ? "pass" : atcRate >= 0.032 ? "warn" : "fail";
    const cvrSt = cvr >= 0.018 ? "pass" : cvr >= 0.01 ? "warn" : "fail";
    let cpaSt = "warn";
    let cpaFmt = "";
    let cpaDiag = {};
    if (cpa !== null) {
      cpaSt = cpa <= breakevenCpa ? "pass" : cpa <= breakevenCpa * 1.25 ? "warn" : "fail";
      cpaFmt = `$${cpa.toFixed(2)} (ROAS ${roas.toFixed(2)}x)`;
      cpaDiag = {
        pass: {
          zh: `实付 CPA ($${cpa.toFixed(2)}) 低于保本线 ($${breakevenCpa.toFixed(2)})，单单净赚毛利！`,
          en: `Actual CPA ($${cpa.toFixed(2)}) beats Breakeven ($${breakevenCpa.toFixed(2)})—profitable!`,
        },
        warn: {
          zh: `实付 CPA ($${cpa.toFixed(2)}) 略高于保本线 ($${breakevenCpa.toFixed(2)})，可加 2x 捆绑提客单价。`,
          en: `CPA ($${cpa.toFixed(2)}) slightly above Breakeven ($${breakevenCpa.toFixed(2)}); add 2x bundles.`,
        },
        fail: {
          zh: `实付 CPA ($${cpa.toFixed(2)}) 超出保本线 ($${breakevenCpa.toFixed(2)})，请先修标红环节。`,
          en: `CPA ($${cpa.toFixed(2)}) exceeds Breakeven ($${breakevenCpa.toFixed(2)}); fix red stages first.`,
        },
      }[cpaSt];
    } else {
      cpaSt = spend < breakevenCpa * 1.5 ? "warn" : "fail";
      cpaFmt = `0 单 ($${spend.toFixed(0)})`;
      cpaDiag =
        cpaSt === "warn"
          ? {
              zh: `当前 0 单，花费 ($${spend.toFixed(0)}) 未到止损线 ($${(breakevenCpa * 1.5).toFixed(0)})，继续观察。`,
              en: `0 sales yet, spend ($${spend.toFixed(0)}) is below 1.5x stop-loss ($${(breakevenCpa * 1.5).toFixed(0)}).`,
            }
          : {
              zh: `已花 $${spend.toFixed(0)} 仍 0 单（已超止损线），请立即关停低效素材！`,
              en: `Spent $${spend.toFixed(0)} with 0 sales (past stop-loss)—pause losing ads!`,
            };
    }

    const diagMap = {
      cpm: {
        pass: { zh: "曝光成本健康，受众宽度合适。", en: "Healthy auction cost and audience size." },
        warn: { zh: "曝光略贵，检查是否叠加过多窄兴趣词。", en: "Slightly high CPM; avoid narrow interest stacking." },
        fail: { zh: "CPM 过高 (>$38)！请改用 Broad 通投并优化视频前3秒。", en: "CPM too high (>$38)! Use Broad targeting & stronger hook." },
      }[cpmSt],
      hook_rate: {
        pass: { zh: "黄金前 3 秒抓人能力优秀！", en: "Strong 3-second thumbstop hook!" },
        warn: { zh: "前 3 秒吸引力中等，可测试大字痛点字幕开头。", en: "Moderate hook; test bolder visual/caption in first 3s." },
        fail: { zh: "前 3 秒严重划走 (<19%)！请直接换视频前 3 秒画面。", en: "Weak hook (<19%)! Swap the first 3 seconds immediately." },
      }[hookSt],
      ctr: {
        pass: { zh: "广告种草与点击引导非常有力。", en: "Strong ad desire and click-through intent." },
        warn: { zh: "点击率尚可，可在后半段强化卖点对比与 CTA。", en: "Acceptable CTR; strengthen benefit & CTA." },
        fail: { zh: "出站点击率过低 (<0.8%)！观众只看不点，需加明确利益点。", en: "Low CTR (<0.8%)! Viewers watch but don't click; add clear CTA." },
      }[ctrSt],
      cpc: {
        pass: { zh: "进店流量成本控制良好。", en: "Healthy visitor acquisition cost." },
        warn: { zh: "单次点击略贵，提升 CTR 可直接拉低 CPC。", en: "Slightly high CPC; boosting CTR lowers CPC." },
        fail: { zh: "点击成本过高 (>$2.60)！挤压后端转化容错空间。", en: "CPC too high (>$2.60)! Leaves little room for checkout." },
      }[cpcSt],
      atc_rate: {
        pass: { zh: "落地页首屏与价格锚点承接良好！", en: "Landing page above-the-fold converts clicks well!" },
        warn: { zh: "加购率偏弱 (3.2%–5%)，建议强化首屏评价与包邮提示。", en: "Below-target ATC%; highlight reviews & free shipping." },
        fail: { zh: "落地页严重漏水 (<3.2%)！客户进站不加购，请修落地页首屏，别错怪广告！", en: "Landing page leak (<3.2%)! Fix LP speed & offer—don't blame the ad!" },
      }[atcSt],
      cvr: {
        pass: { zh: "网站结账转化链路顺畅！", en: "Strong checkout conversion rate!" },
        warn: { zh: "转化率处于临界区，检查免邮门槛与快捷支付。", en: "Borderline CVR; check shipping threshold & express pay." },
        fail: { zh: "加购后未成交 (<1%)！请检查结账页是否弹出高额运费或报错。", en: "Low CVR (<1%)! Check for surprise shipping fees at checkout." },
      }[cvrSt],
      cpa: cpaDiag,
    };

    const fmtMap = {
      cpm: `$${cpm.toFixed(2)}`,
      hook_rate: `${(hook * 100).toFixed(1)}%`,
      ctr: `${(ctr * 100).toFixed(2)}%`,
      cpc: clicks > 0 ? `$${cpc.toFixed(2)}` : "—",
      atc_rate: `${(atcRate * 100).toFixed(1)}%`,
      cvr: `${(cvr * 100).toFixed(2)}%`,
      cpa: cpaFmt,
    };
    const stMap = {
      cpm: cpmSt,
      hook_rate: hookSt,
      ctr: ctrSt,
      cpc: cpcSt,
      atc_rate: atcSt,
      cvr: cvrSt,
      cpa: cpaSt,
    };

    for (const card of state.monitor.cards) {
      card.value_fmt = fmtMap[card.id];
      card.status = stMap[card.id];
      card.diagnosis = diagMap[card.id];
      if (card.id === "cpa") {
        card.benchmark = `≤ $${breakevenCpa.toFixed(2)}`;
      }
    }

    let passed = 0;
    for (const g of state.graduation.items) {
      if (g.checked) passed += 1;
    }
    state.graduation.passed_count = passed;
    state.graduation.progress_pct = Math.round((passed / state.graduation.total_count) * 100);
    state.graduation.ready_for_step2 = passed === state.graduation.total_count;
  }

  /* Layer 1A: Top Control Header (Matches Step 0 .hc-scanner-bar) */
  function renderTopBar() {
    const { esc } = window.BPCore;
    return `<div class="hc-scanner-bar">
      <div class="hc-scanner-top">
        <div>
          <h2>${esc(t("topTitle"))}</h2>
          <p class="sub">${esc(t("topSub"))}</p>
        </div>
      </div>
      <div class="hc-presets">
        <span>${esc(t("presetsLbl"))}</span>
        <button type="button" class="hc-preset-btn" data-cs-preset="std">${esc(t("presetStd"))}</button>
        <button type="button" class="hc-preset-btn" data-cs-preset="high">${esc(t("presetHigh"))}</button>
      </div>
    </div>`;
  }

  /* Layer 1B: 4-Card Summary Grid (Matches Step 0 .hc-score-grid & Step 2 .summary) */
  function renderScoreSummary() {
    const { esc, usd } = window.BPCore;
    const c = state.calculator;
    const sl = c.stop_loss;
    const bp = c.budget_plan;
    const g = state.graduation;

    return `<div class="hc-score-grid">
      <div class="hc-hero ACCENT">
        <span class="lbl" style="font-size:13px;font-weight:600;opacity:.9">${esc(t("heroLbl"))}</span>
        <div class="hc-score-num num">
          <span>${usd(c.breakeven_cpa, 2)}</span>
          <small>${esc(t("perOrder"))}</small>
        </div>
        <div class="hc-split-bar" title="Meta ${Math.round(bp.meta_share * 100)}% / Google ${Math.round(bp.google_share * 100)}%">
          <span class="seg-auto" style="width:${bp.meta_share * 100}%;background:var(--c-meta)"></span>
          <span class="seg-manual" style="width:${bp.google_share * 100}%;background:var(--c-google)"></span>
        </div>
        <div class="hc-verdict-banner">${esc(
          t("heroVerdict")(c.breakeven_roas.toFixed(2) + "x", usd(c.cogs_per_order, 2))
        )}</div>
      </div>

      <div class="tile">
        <span class="lbl">${esc(t("tileStopLbl"))}</span>
        <span class="val num neg">${usd(sl.hard_kill_usd)} <small style="font-size:13px;color:var(--muted);font-weight:400">(0 sales)</small></span>
        <span class="note">${esc(t("tileStopNote")(usd(sl.soft_kill_usd), usd(sl.noise_hold_usd)))}</span>
      </div>

      <div class="tile">
        <span class="lbl">${esc(t("tilePoolLbl"))}</span>
        <span class="val num pos">${usd(bp.net_out_of_pocket_14d_usd)}</span>
        <span class="note">${esc(t("tilePoolNote")(usd(bp.total_14d_usd), usd(bp.applied_google_credit_usd)))}</span>
      </div>

      <div class="tile">
        <span class="lbl">${esc(t("tileGradLbl"))}</span>
        <span class="val num ${g.ready_for_step2 ? "pos" : ""}">${g.passed_count} / ${g.total_count}</span>
        <span class="note">${esc(t("tileGradNote")(g.passed_count, g.total_count))}</span>
        <button type="button" class="btn-action" id="cs-goto-step2" style="margin-top:auto;align-self:flex-start">${esc(
          t("goStep2")
        )}</button>
      </div>
    </div>`;
  }

  /* Layer 2: Unified Sub-Navigation Bar (.ui-subnav) */
  function renderSubnav() {
    const { esc } = window.BPCore;
    const g = state.graduation;
    const totalPb = (state.playbook || []).reduce((acc, grp) => acc + grp.cards.length, 0);
    const items = [
      { id: "all", label: t("subAll"), count: "4" },
      { id: "calc", label: t("subCalc"), count: usdShort(state.calculator.budget_plan.daily_total_usd) + "/d" },
      { id: "playbook", label: t("subPlaybook"), count: `${completedPlaybookIds.size}/${totalPb}` },
      { id: "monitor", label: t("subMonitor"), count: "7" },
      { id: "grad", label: t("subGrad"), count: `${g.passed_count}/${g.total_count}` },
    ];
    return `<nav class="ui-subnav" aria-label="Cold Start Modules">
      ${items
        .map(
          (it) => `<button type="button" class="ui-subnav-btn ${activeSection === it.id ? "active" : ""}" data-cs-sec="${it.id}">
          <span>${esc(it.label)}</span>
          <span class="ui-subnav-count">${esc(it.count)}</span>
        </button>`
        )
        .join("")}
    </nav>`;
  }

  function usdShort(v) {
    return "$" + Math.round(v || 0);
  }

  /* Module 1: Touch-Friendly Budget & Split Calculator Card (.hc-cat-card) */
  function renderCalcCard() {
    const { esc, usd, pct } = window.BPCore;
    const c = state.calculator;
    const inp = c.inputs;
    const bp = c.budget_plan;

    const sliderDefs = [
      { id: "aov", label: t("slAov"), valFmt: usd(inp.aov), val: inp.aov, min: 15, max: 250, step: 5 },
      {
        id: "gross_margin_pct",
        label: t("slMargin"),
        valFmt: `${inp.gross_margin_pct}%`,
        val: inp.gross_margin_pct,
        min: 30,
        max: 85,
        step: 5,
      },
      { id: "test_adsets", label: t("slAdsets"), valFmt: `${inp.test_adsets}`, val: inp.test_adsets, min: 2, max: 10, step: 1 },
      {
        id: "google_promo_credit",
        label: t("slCredit"),
        valFmt: usd(inp.google_promo_credit),
        val: inp.google_promo_credit,
        min: 0,
        max: 1000,
        step: 100,
      },
    ];

    const slidersHtml = sliderDefs
      .map(
        (s) => `<div class="cs-slider-box">
        <div class="cs-slider-top">
          <label for="cs-sl-${s.id}">${esc(s.label)}</label>
          <span class="cs-slider-val">${esc(s.valFmt)}</span>
        </div>
        <div class="cs-stepper-ctrl">
          <button type="button" class="cs-step-adj" data-step-key="${s.id}" data-step-delta="${-s.step}" aria-label="Decrease">−</button>
          <input type="range" id="cs-sl-${s.id}" class="cs-range" data-sl-key="${s.id}" min="${s.min}" max="${s.max}" step="${s.step}" value="${s.val}" />
          <button type="button" class="cs-step-adj" data-step-key="${s.id}" data-step-delta="${s.step}" aria-label="Increase">+</button>
        </div>
      </div>`
      )
      .join("");

    return `<div class="hc-cat-card">
      <div class="hc-cat-head">
        <div>
          <h3>${esc(t("cat1Title"))}</h3>
          <p class="sub" style="font-size:12.5px;margin-top:2px">${esc(t("cat1Sub"))}</p>
        </div>
        <span class="hc-cat-score">${usd(bp.daily_total_usd)} / day</span>
      </div>
      <div class="cs-calc-body">${slidersHtml}</div>
      <div class="cs-alloc-strip">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
          <b style="font-size:13px">${esc(t("splitTitle"))}</b>
          <span class="mono" style="color:var(--ink-2)">14d Total: ${usd(bp.total_14d_usd)}</span>
        </div>
        <div class="cs-split-bar">
          <span class="bar-meta" style="width:${bp.meta_share * 100}%"></span>
          <span class="bar-google" style="width:${bp.google_share * 100}%"></span>
        </div>
        <div class="legend" style="margin-top:2px">
          <span><i style="background:var(--c-meta)"></i>${esc(
            t("splitMeta")(usd(bp.daily_meta_usd), inp.test_adsets, usd(bp.daily_per_adset_usd))
          )} (${pct(bp.meta_share)})</span>
          <span><i style="background:var(--c-google)"></i>${esc(t("splitGoogle")(usd(bp.daily_google_usd)))} (${pct(
      bp.google_share
    )})</span>
        </div>
      </div>
    </div>`;
  }

  /* Module 2: Ad Setup & $500 Credit Playbook (.hc-cat-card with unified .hc-item rows) */
  function renderPlaybookCard() {
    const { L, esc } = window.BPCore;
    const grps = (state.playbook || []).filter((g) => activePbFilter === "all" || g.id === activePbFilter);
    const allCards = grps.flatMap((g) => g.cards.map((c) => ({ ...c, groupBadge: g.badge })));

    const rowsHtml = allCards
      .map((card) => {
        const isDone = completedPlaybookIds.has(card.id);
        const isExp = expandedRows.has(card.id);
        const rowStatus = isDone
          ? "pass"
          : card.tag_type === "fail"
          ? "fail"
          : card.tag_type === "warn"
          ? "warn"
          : "pass";
        const pillClass = isDone
          ? "pass"
          : card.tag_type === "fail"
          ? "fail"
          : card.tag_type === "warn"
          ? "warn"
          : "pass";
        const bullets = (card.bullets || []).map((b) => `<li>${esc(L(b))}</li>`).join("");

        return `<div class="hc-item status-${rowStatus} ${isExp ? "expanded" : ""}" data-cs-row="${esc(card.id)}">
          <div class="hc-item-header" data-cs-toggle="${esc(card.id)}">
            <div class="hc-item-left">
              <span class="hc-chevron" aria-hidden="true">▸</span>
              <span class="hc-status-pill ${pillClass}">${esc(isDone ? t("btnMarkedDone") : L(card.tag))}</span>
              <span class="hc-item-title">${esc(L(card.title))}</span>
              <span class="hc-badge-mode manual">${esc(L(card.groupBadge))}</span>
            </div>
            <div class="hc-item-right">
              <button type="button" class="hc-mini-btn ${isDone ? "done-active" : ""}" data-pb-done="${esc(card.id)}">
                ${esc(isDone ? t("btnMarkedDone") : t("btnMarkDone"))}
              </button>
            </div>
          </div>
          <div class="hc-item-details">
            <ul class="hc-bullets">${bullets}</ul>
          </div>
        </div>`;
      })
      .join("");

    const totalPb = (state.playbook || []).reduce((acc, grp) => acc + grp.cards.length, 0);

    return `<div class="hc-cat-card">
      <div class="hc-cat-head">
        <div>
          <h3>${esc(t("cat2Title"))}</h3>
          <p class="sub" style="font-size:12.5px;margin-top:2px">${esc(t("cat2Sub"))}</p>
        </div>
        <span class="hc-cat-score">${completedPlaybookIds.size} / ${totalPb}</span>
      </div>
      <div class="cs-monitor-bar" style="padding:10px 16px">
        <div class="hc-presets">
          <button type="button" class="hc-preset-btn ${activePbFilter === "all" ? "active" : ""}" data-pb-filter="all">${esc(
      t("pbAll")
    )}</button>
          <button type="button" class="hc-preset-btn ${
            activePbFilter === "perk_credits" ? "active" : ""
          }" data-pb-filter="perk_credits">${esc(t("pbPerk"))}</button>
          <button type="button" class="hc-preset-btn ${
            activePbFilter === "google_setup" ? "active" : ""
          }" data-pb-filter="google_setup">${esc(t("pbGoogle"))}</button>
          <button type="button" class="hc-preset-btn ${
            activePbFilter === "meta_setup" ? "active" : ""
          }" data-pb-filter="meta_setup">${esc(t("pbMeta"))}</button>
        </div>
      </div>
      <div class="hc-items">${rowsHtml}</div>
    </div>`;
  }

  /* Module 3: Early Funnel Health Monitor & Dictionary (.hc-cat-card with unified .hc-item rows) */
  function renderMonitorCard() {
    const { L, esc } = window.BPCore;
    const mi = state.monitor.inputs;
    const glossById = {};
    for (const g of state.glossary || []) {
      glossById[g.id] = g;
    }

    const cards = state.monitor.cards || [];
    const passCount = cards.filter((c) => c.status === "pass").length;

    const rowsHtml = cards
      .map((mc) => {
        const rowId = "mon_" + mc.id;
        const isExp = expandedRows.has(rowId) || expandedRows.has(CARD_TO_GLOSSARY[mc.id]);
        const pillTxt =
          mc.status === "pass" ? t("pillPass") : mc.status === "warn" ? t("pillWarn") : t("pillFail");
        const gItem = glossById[CARD_TO_GLOSSARY[mc.id]];

        return `<div class="hc-item status-${esc(mc.status)} ${isExp ? "expanded" : ""}" data-cs-row="${esc(rowId)}">
          <div class="hc-item-header" data-cs-toggle="${esc(rowId)}">
            <div class="hc-item-left">
              <span class="hc-chevron" aria-hidden="true">▸</span>
              <span class="hc-status-pill ${esc(mc.status)}">${esc(pillTxt)}</span>
              <span class="hc-item-title">${esc(L(mc.label))}</span>
              <span style="font-size:12.5px;color:var(--ink-2)">— ${esc(L(mc.diagnosis))}</span>
            </div>
            <div class="hc-item-right">
              <span class="hc-badge-mode auto">${esc(t("targetLbl"))} ${esc(mc.benchmark)}</span>
              <span class="hc-pts ${mc.status === "pass" ? "earned" : mc.status === "warn" ? "partial" : "zero"}" style="font-size:14px;min-width:70px">${esc(
          mc.value_fmt
        )}</span>
            </div>
          </div>
          <div class="hc-item-details">
            ${
              gItem
                ? `<div class="hc-evidence"><b>${esc(t("glossMeaningLbl"))}</b> ${esc(L(gItem.plain_meaning))}</div>
                   <div class="hc-fix-box"><b>${esc(t("glossFixLbl"))}</b> ${esc(L(gItem.if_abnormal))}</div>`
                : ""
            }
          </div>
        </div>`;
      })
      .join("");

    return `<div class="hc-cat-card">
      <div class="hc-cat-head">
        <div>
          <h3>${esc(t("cat3Title"))}</h3>
          <p class="sub" style="font-size:12.5px;margin-top:2px">${esc(t("cat3Sub"))}</p>
        </div>
        <span class="hc-cat-score">${passCount} / ${cards.length} 达标</span>
      </div>
      <div class="cs-monitor-bar">
        <div class="hc-presets">
          <span>${esc(t("sampleLbl"))}</span>
          <button type="button" class="hc-preset-btn ${activeSample === "healthy" ? "active" : ""}" data-m-sample="healthy">${esc(
      t("sampleHealthy")
    )}</button>
          <button type="button" class="hc-preset-btn ${activeSample === "leaky_lp" ? "active" : ""}" data-m-sample="leaky_lp">${esc(
      t("sampleLeakyLp")
    )}</button>
          <button type="button" class="hc-preset-btn ${activeSample === "bad_hook" ? "active" : ""}" data-m-sample="bad_hook">${esc(
      t("sampleBadHook")
    )}</button>
        </div>
        <div class="cs-input-row">
          <div class="cs-field">
            <label for="cs-in-spend">${esc(t("inSpend"))}</label>
            <input type="number" id="cs-in-spend" data-m-key="spend" value="${mi.spend}" min="0" step="10" />
          </div>
          <div class="cs-field">
            <label for="cs-in-impr">${esc(t("inImpr"))}</label>
            <input type="number" id="cs-in-impr" data-m-key="impressions" value="${mi.impressions}" min="1" step="500" />
          </div>
          <div class="cs-field">
            <label for="cs-in-views">${esc(t("inViews3s"))}</label>
            <input type="number" id="cs-in-views" data-m-key="views_3s" value="${mi.views_3s}" min="0" step="100" />
          </div>
          <div class="cs-field">
            <label for="cs-in-clicks">${esc(t("inClicks"))}</label>
            <input type="number" id="cs-in-clicks" data-m-key="link_clicks" value="${mi.link_clicks}" min="0" step="10" />
          </div>
          <div class="cs-field">
            <label for="cs-in-atc">${esc(t("inAtc"))}</label>
            <input type="number" id="cs-in-atc" data-m-key="add_to_carts" value="${mi.add_to_carts}" min="0" step="1" />
          </div>
          <div class="cs-field">
            <label for="cs-in-purch">${esc(t("inPurch"))}</label>
            <input type="number" id="cs-in-purch" data-m-key="purchases" value="${mi.purchases}" min="0" step="1" />
          </div>
        </div>
      </div>
      <div class="hc-items">${rowsHtml}</div>
    </div>`;
  }

  /* Module 4: Cold Start Graduation Checklist (.hc-cat-card with unified .hc-item rows) */
  function renderGradCard() {
    const { L, esc } = window.BPCore;
    const g = state.graduation;

    const rowsHtml = (g.items || [])
      .map((item) => {
        const st = item.checked ? "pass" : "pending";
        const isExp = expandedRows.has(item.id);
        return `<div class="hc-item status-${st} ${isExp ? "expanded" : ""}" data-cs-row="${esc(item.id)}">
          <div class="hc-item-header" data-cs-toggle="${esc(item.id)}">
            <div class="hc-item-left">
              <span class="hc-chevron" aria-hidden="true">▸</span>
              <span class="hc-status-pill ${st}">${esc(item.checked ? t("btnMarkedDone") : "○ Pending")}</span>
              <span class="hc-item-title">${esc(L(item.title))}</span>
            </div>
            <div class="hc-item-right">
              <button type="button" class="hc-mini-btn ${item.checked ? "done-active" : ""}" data-grad-id="${esc(item.id)}">
                ${esc(item.checked ? t("btnMarkedDone") : t("btnMarkDone"))}
              </button>
            </div>
          </div>
          <div class="hc-item-details">
            <div class="hc-evidence">${esc(L(item.detail))}</div>
          </div>
        </div>`;
      })
      .join("");

    return `<div class="hc-cat-card">
      <div class="hc-cat-head">
        <div>
          <h3>${esc(t("cat4Title"))}</h3>
          <p class="sub" style="font-size:12.5px;margin-top:2px">${esc(t("cat4Sub"))}</p>
        </div>
        <span class="hc-cat-score">${g.passed_count} / ${g.total_count} (${g.progress_pct}%)</span>
      </div>
      <div class="hc-items">${rowsHtml}</div>
    </div>`;
  }

  function renderModulesSection() {
    const showCalc = activeSection === "all" || activeSection === "calc";
    const showPb = activeSection === "all" || activeSection === "playbook";
    const showMon = activeSection === "all" || activeSection === "monitor";
    const showGrad = activeSection === "all" || activeSection === "grad";

    return `<section>
      <div class="hc-cat-list">
        ${showCalc ? renderCalcCard() : ""}
        ${showPb ? renderPlaybookCard() : ""}
        ${showMon ? renderMonitorCard() : ""}
        ${showGrad ? renderGradCard() : ""}
      </div>
    </section>`;
  }

  function bindEvents(container) {
    // Quick Presets in Top Bar
    container.querySelectorAll("[data-cs-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const p = btn.dataset.csPreset;
        if (p === "std") {
          state.calculator.inputs = { aov: 55, gross_margin_pct: 65, test_adsets: 4, google_promo_credit: 500 };
        } else if (p === "high") {
          state.calculator.inputs = { aov: 120, gross_margin_pct: 70, test_adsets: 4, google_promo_credit: 500 };
        }
        recomputeState();
        render(container);
      });
    });

    // Sub-navigation filter buttons
    container.querySelectorAll("[data-cs-sec]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeSection = btn.dataset.csSec;
        render(container);
      });
    });

    // Sliders & Touch-Friendly − / + Stepper Buttons
    container.querySelectorAll("[data-sl-key]").forEach((el) => {
      el.addEventListener("input", () => {
        const k = el.dataset.slKey;
        state.calculator.inputs[k] = Number(el.value);
        recomputeState();
        render(container);
      });
    });

    container.querySelectorAll("[data-step-key]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const k = btn.dataset.stepKey;
        const delta = Number(btn.dataset.stepDelta || 0);
        state.calculator.inputs[k] = Number(state.calculator.inputs[k] || 0) + delta;
        recomputeState();
        render(container);
      });
    });

    // Playbook platform filter pills
    container.querySelectorAll("[data-pb-filter]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activePbFilter = btn.dataset.pbFilter;
        render(container);
      });
    });

    // Playbook Mark Done buttons
    container.querySelectorAll("[data-pb-done]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const id = btn.dataset.pbDone;
        if (completedPlaybookIds.has(id)) {
          completedPlaybookIds.delete(id);
        } else {
          completedPlaybookIds.add(id);
        }
        render(container);
      });
    });

    // Monitor Sample Presets
    container.querySelectorAll("[data-m-sample]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const s = btn.dataset.mSample;
        activeSample = s;
        if (s === "healthy") {
          state.monitor.inputs = {
            spend: 240,
            impressions: 10500,
            views_3s: 3150,
            link_clicks: 155,
            add_to_carts: 10,
            purchases: 4,
          };
        } else if (s === "leaky_lp") {
          state.monitor.inputs = {
            spend: 210,
            impressions: 9200,
            views_3s: 2950,
            link_clicks: 165,
            add_to_carts: 3,
            purchases: 0,
          };
        } else if (s === "bad_hook") {
          state.monitor.inputs = {
            spend: 180,
            impressions: 7800,
            views_3s: 1050,
            link_clicks: 42,
            add_to_carts: 3,
            purchases: 1,
          };
        }
        recomputeState();
        render(container);
      });
    });

    container.querySelectorAll("[data-m-key]").forEach((inp) => {
      inp.addEventListener("change", () => {
        const k = inp.dataset.mKey;
        state.monitor.inputs[k] = Number(inp.value || 0);
        recomputeState();
        render(container);
      });
    });

    // Graduation Mark Done buttons
    container.querySelectorAll("[data-grad-id]").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const id = btn.dataset.gradId;
        for (const item of state.graduation.items || []) {
          if (item.id === id) item.checked = !item.checked;
        }
        recomputeState();
        render(container);
      });
    });

    // Unified Row Expand/Collapse (.hc-item-header[data-cs-toggle])
    container.querySelectorAll("[data-cs-toggle]").forEach((hdr) => {
      hdr.addEventListener("click", (e) => {
        if (e.target.closest("button")) return;
        const id = hdr.dataset.csToggle;
        const row = container.querySelector(`[data-cs-row="${id}"]`);
        if (expandedRows.has(id)) {
          expandedRows.delete(id);
          if (row) row.classList.remove("expanded");
        } else {
          expandedRows.add(id);
          if (row) row.classList.add("expanded");
        }
      });
    });

    const btnStep2 = container.querySelector("#cs-goto-step2");
    if (btnStep2) {
      btnStep2.addEventListener("click", () => {
        window.TabRegistry.switchTab("budgetpilot");
      });
    }
  }

  function render(container) {
    if (!state) {
      container.innerHTML = `<p style="margin-top:32px">Loading Cold Start Lab...</p>`;
      return;
    }
    container.innerHTML =
      renderTopBar() + renderScoreSummary() + renderSubnav() + renderModulesSection();
    bindEvents(container);
  }

  async function mount(container) {
    if (!state) {
      if (
        window.__SNAPSHOT_STATE__ &&
        window.__SNAPSHOT_STATE__.tabs &&
        window.__SNAPSHOT_STATE__.tabs.coldstart
      ) {
        state = window.__SNAPSHOT_STATE__.tabs.coldstart;
      } else {
        try {
          const res = await fetch("/api/coldstart/default");
          if (res.ok) {
            state = await res.json();
          }
        } catch (e) {}
      }
    }
    render(container);
  }

  window.TabRegistry.register({
    id: "coldstart",
    step: "Step 1",
    label: {
      zh: "冷启动测款",
      en: "Cold Start",
    },
    mount,
    getState() {
      return state;
    },
    setState(newData) {
      state = newData;
    },
  });
})();
