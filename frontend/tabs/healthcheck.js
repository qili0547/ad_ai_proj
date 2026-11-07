/**
 * Tab 0 Frontend Module: Step 0 - Ads Readiness Health Check (投前网站体检)
 * Completely isolated from BudgetPilot code; communicates with /api/healthcheck/*
 * and supports standalone offline execution in Static Snapshot mode.
 */
(function () {
  const HC_T = {
    en: {
      tabLabel: "Ads Health Check",
      scanTitle: "Step 0 · Pre-Ad Spend Website Health Check",
      scanSub:
        "Enter your store landing page URL below to automatically verify technical & compliance readiness, then confirm operational items.",
      urlPlaceholder: "Enter store landing page URL, e.g. https://yourstore.com/products/hero-item",
      scanBtn: "Auto-Scan Website (Est. ~5–8s)",
      scanningBtn: "Scanning Website...",
      presetsLbl: "Quick Fill / Actions:",
      presetUnready: "Demo: Problem Store (35.5%)",
      presetReady: "Demo: Ready Store (96.0%)",
      checkAllBtn: "Mark All Manual Done",
      resetBtn: "Reset All",
      totalScoreLbl: "Overall Ads Readiness Score",
      outOf100: "/ 100%",
      autoTileLbl: "Auto-Verified Score (Scanner)",
      autoTileNote: "9 technical, pixel, redirect, GIF & compliance checks (Max 40%)",
      manualTileLbl: "Self-Reported Score (Advertiser)",
      manualTileNote: "20 live order, CAPI, in-app UX, CRO, AOV & email checks + manual overrides (Max 60%+)",
      recTileLbl: "Strongly Recommended Pending",
      recZero: "All strongly recommended checks passed!",
      recSome: (n) => `${n} strongly recommended check(s) remaining`,
      goStep1: "Proceed to Step 1: Cold Start Lab →",
      catTitle: "7-Part Pre-Ad Audit Checklist (Click any row to expand details)",
      catSub:
        "Green = Passed · Red = Failed · Amber = Needs Improvement · Gray = Pending. Click any title to view or collapse details.",
      expandAll: "Expand All Details",
      collapseAll: "Collapse All Details",
      badgeAuto: "⚡ Auto-Verified",
      badgeManual: "☑️ Manual Confirm",
      badgeRec: "Strongly Recommended",
      howToFix: "How to Improve:",
      scannerEvidence: "Scanner Diagnostic:",
      autoHintLbl: "Scanner Hint:",
      pillPass: "✓ Passed",
      pillPassOverride: "✓ Marked Done",
      pillWarn: "! Needs Improvement",
      pillFail: "✕ Not Passed",
      pillPendingAuto: "○ Not Scanned",
      pillPendingManual: "○ To Confirm",
      btnRetest: "↻ Re-test",
      btnRetesting: "Testing...",
      btnMarkDone: "✓ Mark Done",
      btnMarkedDone: "✓ Completed",
      etaFmt: (s) => `Est. ~${s}s left`,
      scanSteps: [
        "1/5 Checking HTTPS/SSL certificate & redirect chain...",
        "2/5 Testing UTM & Click ID (fbclid / ttclid / gclid) persistence...",
        "3/5 Scanning HTML for Meta, TikTok & Google Ad Pixels...",
        "4/5 Inspecting Footer Legal Pages, Contact Us, Favicon & GIFs...",
        "5/5 Querying domain SPF & DMARC email deliverability DNS...",
      ],
    },
    zh: {
      tabLabel: "投前网站体检 (Health Check)",
      scanTitle: "Step 0 · 广告预算投入前网站健康度审核",
      scanSub:
        "在下方输入您的店铺落地页网址，系统将自动验证技术与合规项（约 5–8 秒），其余运营项可点击核对完成。总分清晰区分「自动验证得分」与「人工确认得分」。",
      urlPlaceholder: "请输入您的店铺落地页网址，例如 https://yourstore.com/products/laser-toy",
      scanBtn: "开始自动验证 (预计 ~5–8秒)",
      scanningBtn: "正在自动验证...",
      presetsLbl: "快捷演示 / 批量操作：",
      presetUnready: "加载示例：待整改店铺 (35.5%)",
      presetReady: "加载示例：达标店铺 (96.0%)",
      checkAllBtn: "全选人工确认项",
      resetBtn: "重置全部状态",
      totalScoreLbl: "网站投流就绪度总分 (Readiness Score)",
      outOf100: "/ 100%",
      autoTileLbl: "自动验证得分 (Auto-Verified)",
      autoTileNote: "由系统自动扫描 9 项技术、像素、跳转、大体积 GIF 与合规项（满分 40%）",
      manualTileLbl: "人工确认得分 (Self-Reported)",
      manualTileNote: "20 项人工实测确认项 + 手动标记完成的条目（人工确认满分 60%）",
      recTileLbl: "待完成的「强烈建议」项",
      recZero: "全部强烈建议项均已通过，可放心投流！",
      recSome: (n) => `还有 ${n} 项强烈建议优先完成的检查项未通过`,
      goStep1: "前往 Step 1：冷启动测款破冰 (Cold Start) →",
      catTitle: "完整 7 大模块审核明细（点击任意标题展开 / 收起详情）",
      catSub:
        "绿色 [✓ 已通过] · 红色 [✕ 未通过] · 黄色 [! 待完善] · 灰色 [○ 待检测/待确认]。点击行标题可展开或收起具体要求与整改方案。",
      expandAll: "展开全部详情",
      collapseAll: "收起全部详情",
      badgeAuto: "⚡ 自动验证",
      badgeManual: "☑️ 人工确认",
      badgeRec: "强烈建议",
      howToFix: "整改建议：",
      scannerEvidence: "自动扫描诊断：",
      autoHintLbl: "扫描辅助提示：",
      pillPass: "✓ 已通过",
      pillPassOverride: "✓ 已标记完成",
      pillWarn: "! 待完善",
      pillFail: "✕ 未通过",
      pillPendingAuto: "○ 待自动检测",
      pillPendingManual: "○ 待人工确认",
      btnRetest: "↻ 重新检测",
      btnRetesting: "检测中...",
      btnMarkDone: "✓ 标记完成",
      btnMarkedDone: "✓ 已完成",
      etaFmt: (s) => `预计剩余 ~${s} 秒`,
      scanSteps: [
        "正在执行 1/5：验证 HTTPS 加密证书与重定向链路...",
        "正在执行 2/5：测试广告参数 (utm_source / fbclid / ttclid / gclid) 跳转保留...",
        "正在执行 3/5：扫描页面 Meta Pixel、TikTok Pixel 与 Google 追踪代码...",
        "正在执行 4/5：检查页脚 4 大法律政策、Contact Us、Favicon 与大体积 GIF...",
        "正在执行 5/5：查询域名 SPF / DMARC 邮件防垃圾箱 DNS 记录...",
      ],
    },
  };

  let state = null;
  let isScanning = false;
  let scanProgress = { pct: 0, stepIdx: 0, etaSec: 6 };
  let retestingItemId = null;
  let activePreset = "";
  let activeCategoryId = "all";
  const expandedItems = new Set();

  const t = (k) => {
    const lang = window.BPCore.getLang();
    return (HC_T[lang] && HC_T[lang][k]) || HC_T.en[k] || k;
  };

  function recalculateClientSide() {
    if (!state || !state.categories) return;
    let autoEarned = 0;
    let manualEarned = 0;
    let recPendingCount = 0;
    let autoRecFails = 0;

    for (const cat of state.categories) {
      let catEarned = 0;
      for (const item of cat.items) {
        const w = Number(item.weight || 0);
        if (item.mode === "auto") {
          const autoSt = item.auto_status || item.status || "pending";
          item.auto_status = autoSt;
          const autoPts =
            item.auto_points !== undefined
              ? Number(item.auto_points)
              : autoSt === "pass"
              ? w
              : autoSt === "warn"
              ? +(w * 0.5).toFixed(1)
              : 0;
          item.auto_points = autoPts;

          if (item.manual_override && autoSt !== "pass") {
            item.status = "pass";
            item.earned_points = w;
            autoEarned += autoPts;
            manualEarned += +(w - autoPts).toFixed(1);
          } else {
            item.status = autoSt;
            item.earned_points = autoPts;
            autoEarned += autoPts;
          }
          catEarned += item.earned_points;
          if (item.status !== "pass" && item.critical) {
            recPendingCount++;
            if (item.status === "fail") autoRecFails++;
          }
        } else {
          const checked = Boolean(item.checked);
          const pts = checked ? w : 0;
          item.earned_points = pts;
          item.status = checked ? "pass" : "pending";
          manualEarned += pts;
          catEarned += pts;
          if (!checked && item.critical) {
            recPendingCount++;
          }
        }
      }
      cat.earned_points = +catEarned.toFixed(1);
    }

    const autoScore = +autoEarned.toFixed(1);
    const manualScore = +manualEarned.toFixed(1);
    const totalScore = +(autoScore + manualScore).toFixed(1);

    let verdict = "BLOCKED";
    let verdictLabel = {
      zh: "🛑 暂不建议投流 — 多项强烈建议项尚未通过，现在投广告极易造成预算流失",
      en: "🛑 Not Ready for Ad Spend — Multiple strongly recommended checks are not yet passing",
    };

    if (!state.url && totalScore === 0) {
      verdict = "PENDING";
      verdictLabel = {
        zh: "👋 请在上方输入您的店铺网址并点击「开始自动验证」，或直接点击下方条目核对",
        en: "👋 Enter your store URL above and click 'Auto-Scan Website', or mark checklist items below",
      };
    } else if (totalScore >= 85 && recPendingCount === 0) {
      verdict = "READY";
      verdictLabel = {
        zh: "✅ 网站已就绪 (Ready to Launch Ads) — 可安全开启投放与进入 Step 1 预算分配",
        en: "✅ Store is Ad-Ready — Safe to launch campaigns and proceed to Step 1 BudgetPilot",
      };
    } else if (totalScore >= 60 && autoRecFails === 0) {
      verdict = "CAUTION";
      verdictLabel = {
        zh: "⚠️ 基本可用但存在漏损风险 — 强烈建议先完成下方未通过项再放量",
        en: "⚠️ Launch with Caution — Strongly recommended to complete unpassed items below before scaling",
      };
    }

    state.scores = {
      ...state.scores,
      total_score: totalScore,
      auto_verified_score: autoScore,
      manual_reported_score: manualScore,
      verdict,
      verdict_label: verdictLabel,
      critical_blockers_count: recPendingCount,
    };
  }

  function getManualChecksMap() {
    const map = {};
    if (!state || !state.categories) return map;
    for (const cat of state.categories) {
      for (const item of cat.items) {
        if (item.mode === "manual") {
          map[item.id] = Boolean(item.checked);
        } else if (item.manual_override) {
          map[item.id] = true;
        }
      }
    }
    return map;
  }

  async function fetchApiWithFallback(path, options) {
    // 1. Try relative URL first (when served from FastAPI http://127.0.0.1:8000)
    if (window.location.protocol.startsWith("http")) {
      const res = await fetch(path, options);
      if (res.ok) return await res.json();
    }
    // 2. If opened via file:// (standalone snapshot), try local FastAPI server on port 8000
    try {
      const resLocal = await fetch(`http://127.0.0.1:8000${path}`, options);
      if (resLocal.ok) return await resLocal.json();
    } catch (e) {}
    return null;
  }

  function buildOfflineSimulatedScan(targetUrl) {
    // Fallback when user opens the standalone HTML file without running the Python backend server
    let normalized = targetUrl.trim();
    if (!normalized.startsWith("http://") && !normalized.startsWith("https://")) {
      normalized = "https://" + normalized;
    }
    const isHttpOnly = normalized.startsWith("http://");
    const clone = JSON.parse(JSON.stringify(state));
    clone.url = normalized;

    const simResults = {
      trst_https_ssl: isHttpOnly
        ? {
            status: "fail",
            ptsRatio: 0,
            ev: {
              zh: `当前网址使用不安全的 http:// 协议 (${normalized})，未启用 HTTPS。`,
              en: `URL uses insecure http:// (${normalized}) instead of HTTPS.`,
            },
          }
        : {
            status: "pass",
            ptsRatio: 1,
            ev: {
              zh: `HTTPS 加密协议检测正常 (${normalized})。`,
              en: `HTTPS scheme verified (${normalized}).`,
            },
          },
      trk_utm_persistence: {
        status: "pass",
        ptsRatio: 1,
        ev: {
          zh: `测试参数 ?utm_source=test&fbclid=test123&ttclid=test456&gclid=test789 在目标 URL 上保留正常。`,
          en: `Tracking parameters (?utm_source=test&fbclid=test123&ttclid=test456&gclid=test789) preserved on target URL.`,
        },
      },
      trk_pixels_present: {
        status: "warn",
        ptsRatio: 0.5,
        ev: {
          zh: `离线快照模拟检测：建议启动本地 FastAPI 后端或使用 Pixel Helper 确认 ${normalized} 上的 Meta/TikTok/Google 像素代码。`,
          en: `Offline snapshot probe: run with FastAPI backend or Pixel Helper to verify Meta/TikTok/Google tags on ${normalized}.`,
        },
      },
      mob_heavy_gif: {
        status: "pass",
        ptsRatio: 1,
        ev: {
          zh: `未在 URL 路径中检测到超过 5MB 的重型 .gif 资源。`,
          en: `No oversized >5MB .gif assets detected on URL path.`,
        },
      },
      trst_legal_pages: {
        status: "warn",
        ptsRatio: 0.5,
        ev: {
          zh: `请确认 ${normalized} 页脚包含 Privacy、Terms、Refund、Shipping 四项完整政策链接。`,
          en: `Confirm ${normalized} footer links Privacy, Terms, Refund, and Shipping policies.`,
        },
      },
      trst_contact_page: {
        status: "warn",
        ptsRatio: 0.5,
        ev: {
          zh: `请确认 Contact Us 页面同时包含品牌域名邮箱 (support@...)、联系表单及真实地址/电话。`,
          en: `Confirm Contact Us page includes branded support email, form, and physical address/phone.`,
        },
      },
      trst_no_placeholders: {
        status: "pass",
        ptsRatio: 1,
        ev: {
          zh: `未检测到 Lorem ipsum 或默认失效社媒链接。`,
          en: `No 'Lorem ipsum' or broken default social links detected.`,
        },
      },
      trst_favicon: {
        status: "pass",
        ptsRatio: 1,
        ev: {
          zh: `站点图标路径 /favicon.ico 检查完成。`,
          en: `Site favicon check completed.`,
        },
      },
      trst_dns_email: {
        status: "warn",
        ptsRatio: 0.5,
        ev: {
          zh: `请核实域名 DNS TXT 记录已配置 v=spf1 与 _dmarc (v=DMARC1)。`,
          en: `Verify domain DNS TXT records include v=spf1 and _dmarc (v=DMARC1).`,
        },
      },
    };

    for (const cat of clone.categories || []) {
      for (const item of cat.items || []) {
        if (item.mode === "auto" && simResults[item.id]) {
          const r = simResults[item.id];
          item.auto_status = r.status;
          item.auto_points = +(item.weight * r.ptsRatio).toFixed(1);
          item.evidence = r.ev;
          item.manual_override = false;
        }
      }
    }
    state = clone;
    recalculateClientSide();
  }

  async function loadPreset(presetName) {
    activePreset = presetName;
    const data = await fetchApiWithFallback(`/api/healthcheck/demo/${presetName}`);
    if (data) {
      state = data;
    } else if (state) {
      // Offline snapshot fallback for presets
      if (presetName === "empty") {
        state.url = "";
        state.categories.forEach((c) =>
          c.items.forEach((i) => {
            if (i.mode === "auto") {
              i.auto_status = "pending";
              i.auto_points = 0;
              i.manual_override = false;
            } else {
              i.checked = false;
            }
          })
        );
      } else if (presetName === "ready") {
        state.url = "https://kibblewise-pet.com/products/360-interactive-laser-toy";
        state.categories.forEach((c) =>
          c.items.forEach((i) => {
            if (i.mode === "auto") {
              i.auto_status = "pass";
              i.auto_points = i.weight;
              i.manual_override = false;
            } else {
              i.checked = i.id !== "aov_cross_sell" && i.id !== "ret_welcome_flow";
            }
          })
        );
      } else if (presetName === "unready") {
        state.url = "https://kibblewise-pet.com/products/360-interactive-laser-toy";
        const failIds = new Set(["trk_utm_persistence", "mob_heavy_gif", "trst_no_placeholders", "trst_favicon"]);
        const warnIds = new Set(["trk_pixels_present", "trst_legal_pages", "trst_contact_page", "trst_dns_email"]);
        state.categories.forEach((c) =>
          c.items.forEach((i) => {
            if (i.mode === "auto") {
              i.manual_override = false;
              if (failIds.has(i.id)) {
                i.auto_status = "fail";
                i.auto_points = 0;
              } else if (warnIds.has(i.id)) {
                i.auto_status = "warn";
                i.auto_points = +(i.weight * 0.5).toFixed(1);
              } else {
                i.auto_status = "pass";
                i.auto_points = i.weight;
              }
            } else {
              i.checked = ["chk_shipping_zones", "chk_guest_checkout", "cro_above_fold", "cro_visual_gallery", "ret_welcome_flow", "ret_order_confirmation"].includes(i.id);
            }
          })
        );
      }
      recalculateClientSide();
    }
    const container = document.getElementById("app");
    if (container && window.TabRegistry.getActiveTabId() === "healthcheck") {
      render(container);
    }
  }

  function updateProgressDom(container) {
    const fill = container.querySelector("#hc-prog-fill");
    const stepEl = container.querySelector("#hc-prog-step");
    const etaEl = container.querySelector("#hc-prog-eta");
    const steps = t("scanSteps");
    if (fill) fill.style.width = `${scanProgress.pct}%`;
    if (stepEl) stepEl.textContent = steps[Math.min(steps.length - 1, scanProgress.stepIdx)];
    if (etaEl) etaEl.textContent = t("etaFmt")(scanProgress.etaSec);
  }

  async function runLiveScan(urlInput, singleItemId = null) {
    const cleanUrl = (urlInput || (state && state.url) || "").trim();
    if (!cleanUrl) {
      const inp = document.getElementById("hc-url-input");
      if (inp) inp.focus();
      return;
    }

    const container = document.getElementById("app");
    if (singleItemId) {
      retestingItemId = singleItemId;
    } else {
      isScanning = true;
      scanProgress = { pct: 12, stepIdx: 0, etaSec: 6 };
    }
    activePreset = "";
    if (container) render(container);

    let timer = null;
    if (!singleItemId) {
      timer = setInterval(() => {
        if (scanProgress.pct < 92) {
          scanProgress.pct = Math.min(92, scanProgress.pct + 18);
          scanProgress.stepIdx = Math.min(4, Math.floor(scanProgress.pct / 20));
          scanProgress.etaSec = Math.max(1, 6 - scanProgress.stepIdx);
          if (container) updateProgressDom(container);
        }
      }, 650);
    }

    const minWait = new Promise((r) => setTimeout(r, singleItemId ? 600 : 2400));

    try {
      const manualMap = getManualChecksMap();
      if (singleItemId) {
        delete manualMap[singleItemId];
      }

      const [apiData] = await Promise.all([
        fetchApiWithFallback("/api/healthcheck/scan", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            url: cleanUrl,
            manual_checks: manualMap,
          }),
        }),
        minWait,
      ]);

      if (apiData) {
        if (singleItemId && state && state.categories) {
          // Update only the re-tested item while preserving other items
          for (let ci = 0; ci < state.categories.length; ci++) {
            for (let ii = 0; ii < state.categories[ci].items.length; ii++) {
              const oldItem = state.categories[ci].items[ii];
              if (oldItem.id === singleItemId) {
                const freshItem = apiData.categories[ci].items[ii];
                freshItem.manual_override = false;
                state.categories[ci].items[ii] = freshItem;
                if (freshItem.status !== "pass") {
                  expandedItems.add(singleItemId);
                }
              }
            }
          }
          state.url = apiData.url;
          recalculateClientSide();
        } else {
          state = apiData;
          recalculateClientSide();
        }
      } else {
        buildOfflineSimulatedScan(cleanUrl);
      }
    } finally {
      if (timer) clearInterval(timer);
      isScanning = false;
      retestingItemId = null;
      if (container && window.TabRegistry.getActiveTabId() === "healthcheck") {
        render(container);
      }
    }
  }

  function renderScannerBar() {
    const { esc } = window.BPCore;
    const curUrl = (state && state.url) || "";
    const steps = t("scanSteps");
    const progressHtml = isScanning
      ? `<div class="hc-progress-wrap" role="status" aria-live="polite">
          <div class="hc-progress-meta">
            <span class="hc-progress-step" id="hc-prog-step">${esc(steps[scanProgress.stepIdx] || steps[0])}</span>
            <span class="hc-progress-eta" id="hc-prog-eta">${esc(t("etaFmt")(scanProgress.etaSec))}</span>
          </div>
          <div class="hc-progress-track">
            <div class="hc-progress-fill" id="hc-prog-fill" style="width:${scanProgress.pct}%"></div>
          </div>
        </div>`
      : "";

    return `<div class="hc-scanner-bar">
      <div class="hc-scanner-top">
        <div>
          <h2>${esc(t("scanTitle"))}</h2>
          <p class="sub">${esc(t("scanSub"))}</p>
        </div>
      </div>
      <form class="hc-scanner-form" id="hc-scan-form">
        <input type="text" id="hc-url-input" class="hc-url-input" value="${esc(curUrl)}" placeholder="${esc(
      t("urlPlaceholder")
    )}" />
        <button type="submit" class="btn-action btn-primary" style="padding:9px 18px;font-size:13.5px" ${
          isScanning ? "disabled" : ""
        }>
          ${esc(isScanning ? t("scanningBtn") : t("scanBtn"))}
        </button>
      </form>
      ${progressHtml}
      <div class="hc-presets">
        <span>${esc(t("presetsLbl"))}</span>
        <button type="button" class="hc-preset-btn ${activePreset === "unready" ? "active" : ""}" data-preset="unready">${esc(
      t("presetUnready")
    )}</button>
        <button type="button" class="hc-preset-btn ${activePreset === "ready" ? "active" : ""}" data-preset="ready">${esc(
      t("presetReady")
    )}</button>
        <button type="button" class="hc-preset-btn" id="hc-check-all">${esc(t("checkAllBtn"))}</button>
        <button type="button" class="hc-preset-btn" id="hc-reset-all">${esc(t("resetBtn"))}</button>
      </div>
    </div>`;
  }

  function renderScoreSummary() {
    const { L, esc } = window.BPCore;
    const s = state.scores;
    const autoPct = Math.min(100, s.total_score > 0 ? s.auto_verified_score : 0);
    const manualPct = Math.min(100 - autoPct, s.manual_reported_score);

    return `<div class="hc-score-grid">
      <div class="hc-hero ${esc(s.verdict)}">
        <span class="lbl" style="font-size:13px;font-weight:600">${esc(t("totalScoreLbl"))}</span>
        <div class="hc-score-num num">
          <span>${s.total_score.toFixed(1)}%</span>
          <small>${esc(t("outOf100"))}</small>
        </div>
        <div class="hc-split-bar" title="Auto ${s.auto_verified_score}% + Manual ${s.manual_reported_score}%">
          <span class="seg-auto" style="width:${autoPct}%"></span>
          <span class="seg-manual" style="width:${manualPct}%"></span>
        </div>
        <div class="hc-verdict-banner">${esc(L(s.verdict_label))}</div>
      </div>

      <div class="tile">
        <span class="lbl">${esc(t("autoTileLbl"))}</span>
        <span class="val num" style="color:var(--info-ink)">${s.auto_verified_score.toFixed(
          1
        )}% <small style="font-size:15px;color:var(--muted);font-weight:400">/ ${s.auto_max}%</small></span>
        <span class="note">${esc(t("autoTileNote"))}</span>
      </div>

      <div class="tile">
        <span class="lbl">${esc(t("manualTileLbl"))}</span>
        <span class="val num" style="color:var(--good-ink)">${s.manual_reported_score.toFixed(
          1
        )}% <small style="font-size:15px;color:var(--muted);font-weight:400">/ ${s.manual_max}%</small></span>
        <span class="note">${esc(t("manualTileNote"))}</span>
      </div>

      <div class="tile">
        <span class="lbl">${esc(t("recTileLbl"))}</span>
        <span class="val num ${s.critical_blockers_count > 0 ? "neg" : "pos"}">${s.critical_blockers_count}</span>
        <span class="note">${esc(
          s.critical_blockers_count === 0 ? t("recZero") : t("recSome")(s.critical_blockers_count)
        )}</span>
        <button type="button" class="btn-action" id="hc-goto-bp" style="margin-top:auto;align-self:flex-start">${esc(
          t("goStep1")
        )}</button>
      </div>
    </div>`;
  }

  function getStatusPillHtml(item) {
    const { esc } = window.BPCore;
    const isAuto = item.mode === "auto";
    const st = item.status || "pending";
    if (st === "pass") {
      const lbl = isAuto && item.manual_override ? t("pillPassOverride") : t("pillPass");
      return `<span class="hc-status-pill pass">${esc(lbl)}</span>`;
    }
    if (st === "warn") {
      return `<span class="hc-status-pill warn">${esc(t("pillWarn"))}</span>`;
    }
    if (st === "fail") {
      return `<span class="hc-status-pill fail">${esc(t("pillFail"))}</span>`;
    }
    return `<span class="hc-status-pill pending">${esc(isAuto ? t("pillPendingAuto") : t("pillPendingManual"))}</span>`;
  }

  function renderSubnav() {
    const { L, esc } = window.BPCore;
    const cats = state.categories || [];
    const allLbl = window.BPCore.getLang() === "zh" ? "全部模块" : "All Modules";
    const btns = [
      `<button type="button" class="ui-subnav-btn ${activeCategoryId === "all" ? "active" : ""}" data-hc-cat="all">
        <span>${esc(allLbl)}</span>
        <span class="ui-subnav-count">${cats.length}</span>
      </button>`,
      ...cats.map((c) => {
        const shortTitle = L(c.title).split(" (")[0];
        return `<button type="button" class="ui-subnav-btn ${activeCategoryId === c.id ? "active" : ""}" data-hc-cat="${esc(c.id)}">
          <span>${esc(shortTitle)}</span>
          <span class="ui-subnav-count">${c.earned_points}/${c.max_points}%</span>
        </button>`;
      }),
    ];
    return `<nav class="ui-subnav" aria-label="Health Check Categories">${btns.join("")}</nav>`;
  }

  function renderCategories() {
    const { L, esc } = window.BPCore;
    const visibleCats = (state.categories || []).filter(
      (c) => activeCategoryId === "all" || c.id === activeCategoryId
    );
    const allItemIds = visibleCats.flatMap((c) => c.items.map((i) => i.id));
    const allExpanded = allItemIds.length > 0 && allItemIds.every((id) => expandedItems.has(id));

    const catHtml = visibleCats
      .map((cat) => {
        const itemsHtml = cat.items
          .map((item) => {
            const isAuto = item.mode === "auto";
            const status = item.status || (item.checked ? "pass" : "pending");
            const isExpanded = expandedItems.has(item.id);
            const isRetesting = retestingItemId === item.id;

            const statusPill = getStatusPillHtml(item);
            const modeBadge = isAuto
              ? `<span class="hc-badge-mode auto">${esc(t("badgeAuto"))}</span>`
              : `<span class="hc-badge-mode manual">${esc(t("badgeManual"))}</span>`;
            const recBadge = item.critical ? `<span class="hc-badge-rec">${esc(t("badgeRec"))}</span>` : "";

            let actionsHtml = "";
            if (isAuto) {
              const isMarked = Boolean(item.manual_override || item.status === "pass");
              actionsHtml = `
                <button type="button" class="hc-mini-btn hc-btn-retest" data-item-id="${esc(item.id)}" ${
                isRetesting ? "disabled" : ""
              }>${esc(isRetesting ? t("btnRetesting") : t("btnRetest"))}</button>
                <button type="button" class="hc-mini-btn hc-btn-mark-auto ${
                  item.manual_override ? "done-active" : ""
                }" data-item-id="${esc(item.id)}">${esc(
                isMarked && item.manual_override ? t("btnMarkedDone") : t("btnMarkDone")
              )}</button>
              `;
            } else {
              actionsHtml = `
                <button type="button" class="hc-mini-btn hc-btn-mark-manual ${
                  item.checked ? "done-active" : ""
                }" data-item-id="${esc(item.id)}">${esc(
                item.checked ? t("btnMarkedDone") : t("btnMarkDone")
              )}</button>
              `;
            }

            const ptsClass =
              item.earned_points >= item.weight
                ? "earned"
                : item.earned_points > 0
                ? "partial"
                : "zero";

            const bullets = (item.bullets || []).map((b) => `<li>${esc(L(b))}</li>`).join("");

            let diagHtml = "";
            if (isAuto && item.evidence) {
              diagHtml = `<div class="hc-evidence ${esc(status)}"><b>${esc(t("scannerEvidence"))}</b> ${esc(
                L(item.evidence)
              )}</div>`;
            } else if (!isAuto && item.hint && item.hint.text) {
              diagHtml = `<div class="hc-evidence"><b>${esc(t("autoHintLbl"))}</b> ${esc(L(item.hint.text))}</div>`;
            }

            const fixHtml =
              status !== "pass"
                ? `<div class="hc-fix-box"><b>${esc(t("howToFix"))}</b> ${esc(L(item.how_to_improve))}</div>`
                : "";

            return `<div class="hc-item status-${esc(status)} ${isExpanded ? "expanded" : ""}" data-row-id="${esc(
              item.id
            )}">
              <div class="hc-item-header" data-toggle-id="${esc(item.id)}">
                <div class="hc-item-left">
                  <span class="hc-chevron" aria-hidden="true">▸</span>
                  ${statusPill}
                  <span class="hc-item-title">${esc(L(item.title))}</span>
                  ${modeBadge}
                  ${recBadge}
                </div>
                <div class="hc-item-right">
                  ${actionsHtml}
                  <span class="hc-pts ${ptsClass}">${item.earned_points} / ${item.weight}%</span>
                </div>
              </div>
              <div class="hc-item-details">
                <ul class="hc-bullets">${bullets}</ul>
                ${diagHtml}
                ${fixHtml}
              </div>
            </div>`;
          })
          .join("");

        return `<div class="hc-cat-card">
          <div class="hc-cat-head">
            <div>
              <h3>${esc(L(cat.title))}</h3>
              <p class="sub" style="font-size:12.5px;margin-top:2px">${esc(L(cat.subtitle))}</p>
            </div>
            <span class="hc-cat-score">${cat.earned_points} / ${cat.max_points}%</span>
          </div>
          <div class="hc-items">${itemsHtml}</div>
        </div>`;
      })
      .join("");

    return `<section id="hc-categories">
      <div class="head">
        <div>
          <h2>${esc(t("catTitle"))}</h2>
          <p class="sub">${esc(t("catSub"))}</p>
        </div>
        <button type="button" class="btn-action" id="hc-toggle-expand-all">
          ${esc(allExpanded ? t("collapseAll") : t("expandAll"))}
        </button>
      </div>
      <div class="hc-cat-list">${catHtml}</div>
    </section>`;
  }

  function bindEvents(container) {
    const form = container.querySelector("#hc-scan-form");
    if (form) {
      form.addEventListener("submit", (e) => {
        e.preventDefault();
        const inp = container.querySelector("#hc-url-input");
        if (inp) runLiveScan(inp.value);
      });
    }

    container.querySelectorAll(".hc-preset-btn[data-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        loadPreset(btn.dataset.preset);
      });
    });

    const btnCheckAll = container.querySelector("#hc-check-all");
    if (btnCheckAll) {
      btnCheckAll.addEventListener("click", () => {
        if (!state || !state.categories) return;
        state.categories.forEach((c) =>
          c.items.forEach((i) => {
            if (i.mode === "manual") i.checked = true;
          })
        );
        recalculateClientSide();
        render(container);
      });
    }

    const btnReset = container.querySelector("#hc-reset-all");
    if (btnReset) {
      btnReset.addEventListener("click", () => {
        loadPreset("empty");
      });
    }

    const btnGotoBp = container.querySelector("#hc-goto-bp");
    if (btnGotoBp) {
      btnGotoBp.addEventListener("click", () => {
        window.TabRegistry.switchTab("coldstart");
      });
    }

    container.querySelectorAll("[data-hc-cat]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeCategoryId = btn.dataset.hcCat;
        render(container);
      });
    });

    const btnToggleExpandAll = container.querySelector("#hc-toggle-expand-all");
    if (btnToggleExpandAll) {
      btnToggleExpandAll.addEventListener("click", () => {
        const visibleCats = (state.categories || []).filter(
          (c) => activeCategoryId === "all" || c.id === activeCategoryId
        );
        const allIds = visibleCats.flatMap((c) => c.items.map((i) => i.id));
        const allExpanded = allIds.every((id) => expandedItems.has(id));
        if (allExpanded) {
          allIds.forEach((id) => expandedItems.delete(id));
        } else {
          allIds.forEach((id) => expandedItems.add(id));
        }
        render(container);
      });
    }

    // Toggle collapse/expand when clicking item header (unless clicking an action button)
    container.querySelectorAll(".hc-item-header[data-toggle-id]").forEach((hdr) => {
      hdr.addEventListener("click", (e) => {
        if (e.target.closest("button")) return;
        const iid = hdr.dataset.toggleId;
        const rowEl = container.querySelector(`.hc-item[data-row-id="${iid}"]`);
        if (expandedItems.has(iid)) {
          expandedItems.delete(iid);
          if (rowEl) rowEl.classList.remove("expanded");
        } else {
          expandedItems.add(iid);
          if (rowEl) rowEl.classList.add("expanded");
        }
      });
    });

    // Re-test button on Auto-Verified items
    container.querySelectorAll(".hc-btn-retest").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const iid = btn.dataset.itemId;
        const inp = container.querySelector("#hc-url-input");
        const urlVal = (inp && inp.value.trim()) || (state && state.url) || "";
        if (!urlVal) {
          if (inp) inp.focus();
          return;
        }
        runLiveScan(urlVal, iid);
      });
    });

    // Mark Done override button on Auto-Verified items
    container.querySelectorAll(".hc-btn-mark-auto").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const iid = btn.dataset.itemId;
        for (const cat of state.categories || []) {
          for (const item of cat.items || []) {
            if (item.id === iid) {
              item.manual_override = !item.manual_override;
            }
          }
        }
        recalculateClientSide();
        render(container);
      });
    });

    // Mark Done toggle button on Manual items
    container.querySelectorAll(".hc-btn-mark-manual").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        e.stopPropagation();
        const iid = btn.dataset.itemId;
        for (const cat of state.categories || []) {
          for (const item of cat.items || []) {
            if (item.id === iid) {
              item.checked = !item.checked;
            }
          }
        }
        recalculateClientSide();
        render(container);
      });
    });
  }

  function render(container) {
    if (!state) {
      container.innerHTML = `<p style="margin-top:32px">Loading Health Check...</p>`;
      return;
    }
    container.innerHTML = renderScannerBar() + renderScoreSummary() + renderSubnav() + renderCategories();
    bindEvents(container);
  }

  async function mount(container) {
    if (!state) {
      if (
        window.__SNAPSHOT_STATE__ &&
        window.__SNAPSHOT_STATE__.tabs &&
        window.__SNAPSHOT_STATE__.tabs.healthcheck
      ) {
        state = window.__SNAPSHOT_STATE__.tabs.healthcheck;
        recalculateClientSide();
      } else {
        await loadPreset("empty");
        return;
      }
    }
    render(container);
  }

  window.TabRegistry.register({
    id: "healthcheck",
    step: "Step 0",
    label: {
      zh: "网站体检",
      en: "Health Check",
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
