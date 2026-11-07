/**
 * Tab 3 Frontend Module: Step 3 - Backtest Validation (回测验证) — Work in Progress Placeholder
 * Independent frontend module registered with window.TabRegistry.
 */
(function () {
  let state = null;

  function render(container) {
    const { L, esc } = window.BPCore;
    const title = (state && state.title) || {
      zh: "Step 3 · 回测验证 (Work in Progress)",
      en: "Step 3 · Backtest Validation (Work in Progress)",
    };
    const subtitle = (state && state.subtitle) || {
      zh: "模块留白开发中 —— 后续将在此处接入历史投放序列回测与策略收益对比验证。",
      en: "Work in progress — Historical backtest replay and strategy lift validation will be added here.",
    };
    const badge = (state && state.badge) || {
      zh: "WORK IN PROGRESS · 模块开发中",
      en: "WORK IN PROGRESS · UNDER CONSTRUCTION",
    };

    container.innerHTML = `
      <div class="bt-root">
        <section class="bt-wip-canvas" aria-label="Backtest Validation Work in Progress">
          <div class="bt-wip-pill">
            <span class="bt-wip-dot"></span>
            <span>${esc(L(badge))}</span>
          </div>
          <h1 class="bt-wip-title">${esc(L(title))}</h1>
          <p class="bt-wip-sub">${esc(L(subtitle))}</p>
        </section>
      </div>
    `;
  }

  async function mount(container) {
    if (!state) {
      if (
        window.__SNAPSHOT_STATE__ &&
        window.__SNAPSHOT_STATE__.tabs &&
        window.__SNAPSHOT_STATE__.tabs.backtest
      ) {
        state = window.__SNAPSHOT_STATE__.tabs.backtest;
      } else {
        try {
          const res = await fetch("/api/backtest/status");
          if (res.ok) {
            state = await res.json();
          }
        } catch (e) {}
      }
      if (!state) {
        state = { status: "work_in_progress", step: "Step 3" };
      }
    }
    render(container);
  }

  window.TabRegistry.register({
    id: "backtest",
    step: "Step 3",
    label: {
      zh: "回测验证",
      en: "Backtest",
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
