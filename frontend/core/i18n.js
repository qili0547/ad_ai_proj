/**
 * Shared internationalization (EN / 中文), formatting utilities, and tooltip helpers
 * for the BudgetPilot Agency OS frontend shell and all tab modules.
 */
(function () {
  let currentLang = "zh";
  try {
    if (window.__SNAPSHOT_STATE__ && window.__SNAPSHOT_STATE__.lang) {
      currentLang = window.__SNAPSHOT_STATE__.lang;
    } else {
      currentLang =
        localStorage.getItem("bp-lang") ||
        ((navigator.language || "").toLowerCase().startsWith("en") ? "en" : "zh");
    }
  } catch (e) {}

  const listeners = [];

  const SHELL_T = {
    en: {
      exportSnap: "Export Static Snapshot",
      exporting: "Exporting...",
      snapMode: "Static Snapshot (Read-Only Link)",
      liveMode: "Live OS",
    },
    zh: {
      exportSnap: "导出静态快照 (.html)",
      exporting: "正在导出...",
      snapMode: "静态快照模式（可离线分享）",
      liveMode: "实时系统",
    },
  };

  function getLang() {
    return currentLang;
  }

  function setLang(newLang) {
    if (newLang !== "en" && newLang !== "zh") return;
    currentLang = newLang;
    try {
      localStorage.setItem("bp-lang", currentLang);
    } catch (e) {}
    document.documentElement.lang = currentLang === "zh" ? "zh-CN" : "en";
    listeners.forEach((fn) => fn(currentLang));
  }

  function onLangChange(fn) {
    listeners.push(fn);
  }

  function L(obj) {
    if (!obj) return "";
    if (typeof obj === "string") return obj;
    return obj[currentLang] ?? obj.en ?? obj.zh ?? "";
  }

  function shellT(key) {
    return (SHELL_T[currentLang] && SHELL_T[currentLang][key]) || SHELL_T.en[key] || key;
  }

  const esc = (s) =>
    String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  const usd = (v, d = 0) =>
    (v < 0 ? "−" : "") +
    "$" +
    Math.abs(Number(v || 0)).toLocaleString("en-US", {
      minimumFractionDigits: d,
      maximumFractionDigits: d,
    });

  const sUsd = (v) =>
    (v >= 0 ? "+" : "−") + "$" + Math.abs(Math.round(Number(v || 0))).toLocaleString("en-US");

  const pct = (v, d = 0) => (Number(v || 0) * 100).toFixed(d) + "%";
  const sPct = (v) => (v >= 0 ? "+" : "−") + Math.abs(Number(v || 0) * 100).toFixed(0) + "%";
  const xx = (v) => Number(v || 0).toFixed(2) + "x";
  const kfmt = (v) =>
    Math.abs(v) >= 1000
      ? (v / 1000).toFixed(Math.abs(v) >= 10000 ? 0 : 1).replace(/\.0$/, "") + "k"
      : String(Math.round(v));

  function showTip(html, e) {
    const tip = document.getElementById("tip");
    if (!tip) return;
    tip.innerHTML = html;
    tip.hidden = false;
    const w = tip.offsetWidth;
    const h = tip.offsetHeight;
    let x = e.clientX + 14;
    let y = e.clientY + 14;
    if (x + w > window.innerWidth - 8) x = e.clientX - w - 14;
    if (y + h > window.innerHeight - 8) y = e.clientY - h - 14;
    tip.style.left = Math.max(8, x) + "px";
    tip.style.top = Math.max(8, y) + "px";
  }

  function hideTip() {
    const tip = document.getElementById("tip");
    if (tip) tip.hidden = true;
  }

  const trow = (label, val, color) =>
    `<div class="tr"><span>${color ? `<i class="sw" style="background:${color}"></i>` : ""}${esc(label)}</span><b>${val}</b></div>`;

  window.BPCore = {
    getLang,
    setLang,
    onLangChange,
    L,
    shellT,
    esc,
    $,
    $$,
    usd,
    sUsd,
    pct,
    sPct,
    xx,
    kfmt,
    showTip,
    hideTip,
    trow,
  };
})();

