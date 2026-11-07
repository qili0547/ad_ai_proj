/**
 * Client-side Snapshot Exporter for BudgetPilot Agency OS.
 * Exports a single standalone .html file containing all tabs, styles, scripts,
 * and current tab states (Step 0 Health Check + Step 1 BudgetPilot) for sharing.
 */
(function () {
  function triggerDownload(htmlContent, filename) {
    const blob = new Blob([htmlContent], { type: "text/html;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(() => {
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }, 200);
  }

  async function exportStaticSnapshot() {
    const btn = document.getElementById("btn-snapshot");
    const { getLang, shellT } = window.BPCore;
    if (btn) {
      btn.disabled = true;
      btn.textContent = shellT("exporting");
    }

    const payload = {
      active_tab: window.TabRegistry.getActiveTabId(),
      lang: getLang(),
      tabs: window.TabRegistry.collectAllStates(),
    };

    const dateStr = new Date().toISOString().slice(0, 10);
    const filename = `BudgetPilot_Snapshot_${dateStr}.html`;

    try {
      if (!window.__SNAPSHOT_STATE__) {
        const res = await fetch("/api/snapshot", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
        if (res.ok) {
          const html = await res.text();
          triggerDownload(html, filename);
          return;
        }
      }
      // Fallback for offline / already-in-snapshot mode: serialize current DOM with updated state
      const stateJson = JSON.stringify({
        is_snapshot: true,
        exported_at: new Date().toISOString(),
        ...payload,
      }).replace(/<\//g, "<\\/");
      const clone = document.documentElement.cloneNode(true);
      const existingStateScript = clone.querySelector("#__snapshot_state__");
      if (existingStateScript) {
        existingStateScript.textContent = `window.__SNAPSHOT_STATE__ = ${stateJson};`;
      } else {
        const sc = document.createElement("script");
        sc.id = "__snapshot_state__";
        sc.textContent = `window.__SNAPSHOT_STATE__ = ${stateJson};`;
        clone.querySelector("head").appendChild(sc);
      }
      triggerDownload("<!DOCTYPE html>\n" + clone.outerHTML, filename);
    } finally {
      if (btn) {
        btn.disabled = false;
        btn.textContent = shellT("exportSnap");
      }
    }
  }

  window.BPSnapshot = {
    exportStaticSnapshot,
  };
})();

