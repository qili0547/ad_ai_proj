# BudgetPilot OS · 智能投流与增长操作系统

BudgetPilot OS 是一个面向独立站（Shopify DTC）与广告代理商的模块化全链路投流操作系统，涵盖从 **投前网站体检 (Step 0)**、**冷启动测款破冰 (Step 1)**、**每日边际收益预算调仓 (Step 2)** 到 **历史回测验证 (Step 3)** 的完整闭环。

---

## 🚀 1. 快速开始（3 行命令启动）

### 1.1 环境要求
* **Python 3.10+**（推荐 Python 3.11 / 3.12）

### 1.2 安装依赖
在项目根目录下运行：
```bash
pip install -r requirements.txt
```

### 1.3 一键启动本地服务
```bash
uvicorn backend.main:app --reload --port 8000
```
启动后在浏览器访问：
* **主应用界面**：[http://127.0.0.1:8000](http://127.0.0.1:8000)
* **FastAPI 自动接口文档 (Swagger UI)**：[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

> 💡 **免启动离线预览**：如果只需要看前端界面与交互，可直接用浏览器双击打开 [`mvp_demo/output/BudgetPilot_OS_Snapshot.html`](mvp_demo/output/BudgetPilot_OS_Snapshot.html)（单文件内嵌全部 4 个 Step 的 CSS、JS 与默认状态）。

---

## 🧪 2. 运行自动化测试

项目包含完整的后端 API 测试、网站扫描器测试、冷启动计算引擎测试与数学求解器测试：

```bash
# 运行全部 API 与模块单元测试
pytest tests/ -v

# 运行 Step 2 核心贝叶斯 + Hill 饱和曲线数学求解器测试
python mvp_demo/test_solver.py
```

---

## 🗂️ 3. 项目目录与前后端分工架构

为了方便多人并行协作、互不干扰，项目严格遵循 **「1 个 Step Tab = 1 个独立后端子包 + 1 个独立前端脚本 + 1 个独立样式文件」** 的解耦规范：

```text
ad_ai_proj/
├── backend/                        # FastAPI 后端服务
│   ├── main.py                     # 后端主入口：挂载各 Tab 路由与静态资源
│   ├── snapshot.py                 # 离线单文件 HTML 快照打包器 (/api/snapshot)
│   └── tabs/                       # 【后端各 Step 独立模块】
│       ├── healthcheck/            # Step 0 · 投前网站体检 (/api/healthcheck/*)
│       │   ├── checklist.py        # 7 大类 29 项投前检查标准与权重配置
│       │   ├── scanner.py          # 自动扫描引擎 (HTTPS/Pixel/UTM/法务页/GIF/DNS)
│       │   └── router.py           # FastAPI 路由接口
│       ├── coldstart/              # Step 1 · 冷启动测款破冰 (/api/coldstart/*)
│       │   ├── engine.py           # 盈亏红线计算、$500 赠金与开户指南、漏斗体检与词典
│       │   └── router.py           # FastAPI 路由接口
│       ├── budgetpilot/            # Step 2 · 每日预算调仓 (/api/budgetpilot/*)
│       │   ├── service.py          # 调用 mvp_demo 核心求解器并缓存结果
│       │   └── router.py           # FastAPI 路由接口
│       └── backtest/               # Step 3 · 回测验证 (/api/backtest/*，开发中 WIP)
│           └── router.py           # FastAPI 路由接口
│
├── frontend/                       # 模块化无构建前端 (原生 ES6 + 响应式 CSS)
│   ├── index.html                  # 外壳页面（顶部导航栏 + #app 容器）
│   ├── core/                       # 前端核心底座（一般无需修改）
│   │   ├── i18n.js                 # 中/英文切换与金额/百分比格式化工具 (window.BPCore)
│   │   ├── registry.js             # Tab 注册中心与状态管理 (window.TabRegistry)
│   │   ├── snapshot.js             # 前端一键导出静态快照逻辑 (window.BPSnapshot)
│   │   └── app.js                  # 页面初始化引导脚本
│   ├── styles/                     # 【前端各 Step 独立样式】
│   │   ├── main.css                # 全局变量、手机端自适应顶部导航栏、通用组件样式
│   │   ├── healthcheck.css         # Step 0 样式与跨模块通用可折叠列表样式 (.hc-*)
│   │   ├── coldstart.css           # Step 1 冷启动滑块与分配条样式 (.cs-*)
│   │   ├── budgetpilot.css         # Step 2 每日调仓与图表样式 (.bp-*)
│   │   └── backtest.css            # Step 3 回测验证样式 (.bt-*)
│   └── tabs/                       # 【前端各 Step 独立交互逻辑】
│       ├── healthcheck.js          # Step 0 · 网站体检前端模块
│       ├── coldstart.js            # Step 1 · 冷启动测款前端模块
│       ├── budgetpilot.js          # Step 2 · 每日预算调仓前端模块
│       └── backtest.js             # Step 3 · 回测验证前端模块 (WIP)
│
├── mvp_demo/                       # Step 2 底层数学求解器与模拟数据生成
│   ├── macro_solver.py             # Adstock + Hill 饱和曲线 + Thompson Sampling 求解器
│   ├── generate_data.py            # 30 天跨渠道与软文模拟数据生成
│   ├── test_solver.py              # 求解器数学性质与边界条件测试
│   └── output/                     # 求解输出 JSON 与离线静态快照 HTML
│
├── tests/                          # Pytest 自动化测试套件
│   ├── test_api.py                 # 端到端路由与静态快照打包测试
│   ├── test_healthcheck.py         # Step 0 自动扫描与计分逻辑测试
│   └── test_coldstart.py           # Step 1 冷启动计算器与早期指标诊断测试
│
├── Petmimi/                        # 品牌案例参考资料目录
└── requirements.txt                # Python 依赖包列表
```

---

## 🤝 4. 多人协作开发指南：如何开发或新增一个 Step 模块？

当两位或多位合作者同时开发时，请按各自负责的 `Step` 修改对应目录下的文件，即可避免 Git 合并冲突：

### 场景 A：合作者接着开发 `Step 3 · 回测验证 (backtest)`
只需要修改以下 3 个专属文件，不会影响 Step 0 / 1 / 2 的任何代码：
1. **后端接口与回测逻辑**：[`backend/tabs/backtest/router.py`](backend/tabs/backtest/router.py)（可在 `backend/tabs/backtest/` 下新建 `engine.py`）
2. **前端页面渲染与事件**：[`frontend/tabs/backtest.js`](frontend/tabs/backtest.js)
3. **前端专属样式**：[`frontend/styles/backtest.css`](frontend/styles/backtest.css)

### 场景 B：未来如果要新增 `Step 4`
只需 3 步：
1. **新建后端模块**：在 `backend/tabs/新模块名/router.py` 创建 `APIRouter`，并在 [`backend/main.py`](backend/main.py) 中 `app.include_router(...)` 注册。
2. **新建前端模块**：在 `frontend/tabs/新模块名.js` 中调用 `window.TabRegistry.register({ id, step, label, mount, getState, setState })`。
3. **引入脚本**：在 [`frontend/index.html`](frontend/index.html) 中加入一行 `<script src="/tabs/新模块名.js"></script>`（静态快照打包器会自动识别并内联）。

---

## 🎨 5. 全站统一的 UI 组件规范

为保证 `Step 0`、`Step 1`、`Step 2`、`Step 3` 在电脑端与手机端的交互一致性，开发子模块时请复用以下三层结构（样式定义在 `main.css` 与 `healthcheck.css`）：
1. **第 1 层 · 顶部 4 宫格北极星指标卡 (`.hc-score-grid` / `.summary`)**：左侧 1 张主结论卡 (`.hc-hero`) + 右侧 3 张副指标卡 (`.tile`)。
2. **第 2 层 · 模块分段切换栏 (`.ui-subnav` + `.ui-subnav-btn`)**：支持切换查看「全部模块」或单独聚焦某一个子模块，手机端自动排布为 2 列网格。
3. **第 3 层 · 统一可折叠列表卡 (`.hc-cat-card`) 与明细行 (`.hc-item`)**：
   * 每一行包含：左侧 `▸` 展开箭头 + 状态胶囊 (`.hc-status-pill.pass/.warn/.fail/.pending`) + 标题；右侧为核心数值或 `✓ 标记完成` 按钮 (`.hc-mini-btn`)。
   * 点击行标题切换 `.expanded` 类，展开下方的 `.hc-item-details` 详情抽屉。

