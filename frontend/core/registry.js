/**
 * Extensible Tab Registry for BudgetPilot Agency OS.
 * Adding a new tab in the future only requires calling:
 *   window.TabRegistry.register({
 *     id: "my_tab",
 *     step: "Step 2",
 *     label: { zh: "新功能模块", en: "New Module" },
 *     mount(container) { ... },
 *     getState() { ... },
 *     setState(data) { ... }
 *   });
 */
(function () {
  const tabs = new Map();
  let activeTabId = null;

  function register(tabDef) {
    if (!tabDef || !tabDef.id) {
      throw new Error("Tab definition requires a unique 'id'");
    }
    tabs.set(tabDef.id, tabDef);
    if (!activeTabId) {
      activeTabId = tabDef.id;
    }
  }

  function getTabs() {
    return Array.from(tabs.values());
  }

  function getActiveTabId() {
    return activeTabId;
  }

  function renderTabBar() {
    const nav = document.getElementById("tab-nav");
    if (!nav) return;
    const { L, esc } = window.BPCore;
    nav.innerHTML = getTabs()
      .map((t) => {
        const isSelected = t.id === activeTabId;
        const stepBadge = t.step ? `<span class="step-tag">${esc(t.step)}</span>` : "";
        return `<button type="button" role="tab" class="tab-btn" data-tab-id="${esc(t.id)}" aria-selected="${isSelected}">${stepBadge}<span>${esc(L(t.label))}</span></button>`;
      })
      .join("");

    nav.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        switchTab(btn.dataset.tabId);
      });
    });
  }

  async function switchTab(tabId, updateHash = true) {
    if (!tabs.has(tabId)) return;
    window.BPCore.hideTip();
    activeTabId = tabId;
    if (updateHash) {
      try {
        history.replaceState(null, "", `#${tabId}`);
      } catch (e) {}
    }
    renderTabBar();
    const container = document.getElementById("app");
    if (!container) return;
    const tab = tabs.get(tabId);
    await tab.mount(container);
  }

  async function rerenderActive() {
    renderTabBar();
    const container = document.getElementById("app");
    if (!container || !activeTabId || !tabs.has(activeTabId)) return;
    await tabs.get(activeTabId).mount(container);
  }

  function collectAllStates() {
    const out = {};
    for (const [id, tab] of tabs.entries()) {
      if (typeof tab.getState === "function") {
        out[id] = tab.getState();
      }
    }
    return out;
  }

  function restoreAllStates(snapshotTabs) {
    if (!snapshotTabs) return;
    for (const [id, tab] of tabs.entries()) {
      if (snapshotTabs[id] && typeof tab.setState === "function") {
        tab.setState(snapshotTabs[id]);
      }
    }
  }

  window.TabRegistry = {
    register,
    getTabs,
    getActiveTabId,
    renderTabBar,
    switchTab,
    rerenderActive,
    collectAllStates,
    restoreAllStates,
  };
})();

