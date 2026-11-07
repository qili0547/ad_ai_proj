"""
Standalone HTML Snapshot Builder for BudgetPilot Agency OS.
Bundles the multi-tab frontend shell (HTML + CSS + JS modules) together with the
live state of all registered tabs (Step 0 Health Check + Step 1 BudgetPilot + future tabs)
into a single self-contained .html file that can be shared with clients or opened via file://.
"""
from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parents[1]
FRONTEND_DIR = ROOT_DIR / "frontend"


def build_snapshot_html(state: dict[str, Any]) -> str:
    """Inline all local CSS and JS assets into frontend/index.html and embed window.__SNAPSHOT_STATE__."""
    index_path = FRONTEND_DIR / "index.html"
    html = index_path.read_text(encoding="utf-8")

    # 1. Inline local <link rel="stylesheet" href="/styles/..."> or relative href
    def _inline_css(match: re.Match[str]) -> str:
        href = match.group(1).lstrip("/")
        css_file = (FRONTEND_DIR / href).resolve()
        if css_file.exists() and FRONTEND_DIR.resolve() in css_file.parents:
            css_content = css_file.read_text(encoding="utf-8")
            return f"<style data-inlined=\"{href}\">\n{css_content}\n</style>"
        return match.group(0)

    html = re.sub(
        r'<link\s+rel=["\']stylesheet["\']\s+href=["\']((?:/?styles/)[^"\']+)["\']\s*/?>',
        _inline_css,
        html,
    )

    # 2. Prepare embedded snapshot payload script
    snapshot_meta = {
        "is_snapshot": True,
        "exported_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "active_tab": state.get("active_tab", "healthcheck"),
        "lang": state.get("lang", "zh"),
        "tabs": state.get("tabs", {}),
    }
    safe_json = json.dumps(snapshot_meta, ensure_ascii=False).replace("</", "<\\/")
    state_script = f"<script id=\"__snapshot_state__\">\nwindow.__SNAPSHOT_STATE__ = {safe_json};\n</script>\n"

    # 3. Inline local <script src="/core/..."> and <script src="/tabs/...">
    def _inline_js(match: re.Match[str]) -> str:
        src = match.group(1).lstrip("/")
        js_file = (FRONTEND_DIR / src).resolve()
        if js_file.exists() and FRONTEND_DIR.resolve() in js_file.parents:
            js_content = js_file.read_text(encoding="utf-8").replace("</script>", "<\\/script>")
            return f"<script data-inlined=\"{src}\">\n{js_content}\n</script>"
        return match.group(0)

    html = re.sub(
        r'<script\s+src=["\']((?:/?(?:core|tabs)/)[^"\']+)["\']\s*>\s*</script>',
        _inline_js,
        html,
    )

    # Inject state script right before the first inlined script
    first_script_idx = html.find("<script")
    if first_script_idx != -1:
        html = html[:first_script_idx] + state_script + html[first_script_idx:]
    else:
        html = html.replace("</body>", f"{state_script}</body>")

    return html

