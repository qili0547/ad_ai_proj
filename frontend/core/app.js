/**
 * Main Application Shell Bootstrapper for BudgetPilot Agency OS.
 * Initializes language controls, snapshot export button, and mounts the active tab.
 */
(function () {
  function syncShellControls() {
    const { getLang, shellT } = window.BPCore;
    const lang = getLang();

    document.querySelectorAll(".seg button[data-lang]").forEach((btn) => {
      btn.setAttribute("aria-pressed", String(btn.dataset.lang === lang));
    });

    const snapBtn = document.getElementById("btn-snapshot");
    if (snapBtn && !snapBtn.disabled) {
      snapBtn.textContent = shellT("exportSnap");
    }

    const modeBadge = document.getElementById("mode-badge");
    if (modeBadge) {
      const isSnap = Boolean(window.__SNAPSHOT_STATE__);
      modeBadge.textContent = isSnap ? shellT("snapMode") : shellT("liveMode");
      modeBadge.className = isSnap ? "badge snap" : "badge";
    }
  }

  function init() {
    const { setLang, onLangChange } = window.BPCore;

    if (window.__SNAPSHOT_STATE__ && window.__SNAPSHOT_STATE__.tabs) {
      window.TabRegistry.restoreAllStates(window.__SNAPSHOT_STATE__.tabs);
    }

    document.querySelectorAll(".seg button[data-lang]").forEach((btn) => {
      btn.addEventListener("click", () => {
        setLang(btn.dataset.lang);
      });
    });

    const snapBtn = document.getElementById("btn-snapshot");
    if (snapBtn) {
      snapBtn.addEventListener("click", () => {
        window.BPSnapshot.exportStaticSnapshot();
      });
    }

    onLangChange(() => {
      syncShellControls();
      window.TabRegistry.rerenderActive();
    });

    syncShellControls();

    // Determine initial tab from hash, snapshot state, or default to first registered tab (Step 0)
    const hashTab = (window.location.hash || "").replace(/^#/, "");
    const snapTab = window.__SNAPSHOT_STATE__ && window.__SNAPSHOT_STATE__.active_tab;
    const allTabs = window.TabRegistry.getTabs().map((t) => t.id);

    let initialTab = allTabs[0] || "healthcheck";
    if (hashTab && allTabs.includes(hashTab)) {
      initialTab = hashTab;
    } else if (snapTab && allTabs.includes(snapTab)) {
      initialTab = snapTab;
    }

    window.TabRegistry.switchTab(initialTab, false);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();

