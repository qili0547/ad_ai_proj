"""
Checklist schema, bilingual copy, weights, and scoring engine for Step 0: Ads Readiness Health Check.
Faithfully implements the 7-section Pre-Ad Spend Audit Checklist (广告预算投入前审核清单)
with a 40% Auto-Verified + 60% Manual Self-Reported point distribution (Total = 100%).
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any

CATEGORIES: list[dict[str, Any]] = [
    {
        "id": "cat_checkout",
        "number": 1,
        "title": {
            "zh": "1. 结账、支付与物流（杜绝直接的营收流失）",
            "en": "1. Checkout, Payment & Shipping (Stop Direct Revenue Leakage)",
        },
        "subtitle": {
            "zh": "如果客户想要购买却无法完成支付，您 100% 的广告点击费用都白费了。",
            "en": "If customers want to buy but cannot complete payment, 100% of your ad click spend is wasted.",
        },
        "items": [
            {
                "id": "chk_real_order",
                "mode": "manual",
                "weight": 5,
                "critical": True,
                "title": {
                    "zh": "下一单真实的测试订单（不要只用沙盒测试）",
                    "en": "Place a real live test order (do not rely solely on sandbox mode)",
                },
                "bullets": [
                    {
                        "zh": "在手机端使用信用卡和快捷支付钱包（Apple Pay、Google Pay、PayPal、Shop Pay）完成一次真实的购买。",
                        "en": "Complete a real purchase on mobile using both a credit card and express wallets (Apple Pay, Google Pay, PayPal, Shop Pay).",
                    },
                    {
                        "zh": "验证款项是否确实成功扣款 (captures)，并确认您的支付处理商 (Stripe / Shopify Payments / PayPal) 没有隐藏的“待完成 KYC / 企业验证 (pending KYC / business verification)”冻结状态，以免阻碍实际的资金提现。",
                        "en": "Verify funds are actually captured and confirm your payment processor (Stripe / Shopify Payments / PayPal) has no hidden 'pending KYC / business verification' payout holds.",
                    },
                ],
                "how_to_improve": {
                    "zh": "请用真实手机和银行卡下 1 单实付订单，在支付后台确认状态为 Captured（已扣款）且 Payout 状态正常、无 KYC 审核冻结。",
                    "en": "Place 1 live order on a mobile phone with a real card. Confirm status is 'Captured' and Payouts are active with no pending KYC holds.",
                },
            },
            {
                "id": "chk_shipping_zones",
                "mode": "manual",
                "weight": 4,
                "critical": True,
                "title": {
                    "zh": "核实目标广告投放国家的配送区域和运费",
                    "en": "Verify shipping zones and rates for all target ad countries",
                },
                "bullets": [
                    {
                        "zh": "测试您计划在广告系列中定位的每个国家/州的地址（例如：美国、加拿大、英国、澳大利亚）。",
                        "en": "Test addresses across every country/state you plan to target in ad campaigns (e.g., US, CA, UK, AU).",
                    },
                    {
                        "zh": "确认客户在结账时绝不会看到“您的地址无可用配送方式 (No shipping rates available for your address)”的提示。",
                        "en": "Confirm shoppers never hit 'No shipping rates available for your address' at checkout.",
                    },
                ],
                "how_to_improve": {
                    "zh": "前往后台 Settings -> Shipping and delivery，为所有计划投放的国家/州及重量区间配置兜底运费方案，并用目标国测试邮编逐一验证。",
                    "en": "In Settings -> Shipping and delivery, configure fallback weight/price rates for every targeted country/state and test with sample postal codes.",
                },
            },
            {
                "id": "chk_discount_codes",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "测试所有折扣码",
                    "en": "Test all active discount codes & bundle combinations",
                },
                "bullets": [
                    {
                        "zh": "在购物车/结账页面测试您的欢迎弹窗折扣码（例如：WELCOME10）以及任何广告专属促销码，确保它们能正常生效，且不会与捆绑销售折扣 (bundle discounts) 发生冲突。",
                        "en": "Test welcome pop-up codes (e.g., WELCOME10) and ad-specific promo codes in cart/checkout to ensure they apply properly and do not break bundle discounts.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Shopify 折扣设置中检查 Combinations（叠加规则），确保欢迎码/广告折扣码在单件与多件 Bundle 下要么正常叠加、要么给出清晰提示。",
                    "en": "Check Discount Combinations in your store admin so welcome/ad promo codes work cleanly alongside quantity break or bundle offers.",
                },
            },
            {
                "id": "chk_guest_checkout",
                "mode": "manual",
                "weight": 3,
                "critical": True,
                "title": {
                    "zh": "启用访客结账 (Guest Checkout)",
                    "en": "Enable Guest Checkout (no mandatory account creation)",
                },
                "bullets": [
                    {
                        "zh": "确保不强制要求客户在付款前必须创建账户。",
                        "en": "Ensure customers are never forced to register an account before paying.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Settings -> Checkout -> Customer contact method 中关闭强制登录（取消勾选 Require customers to log in to their account before checkout）。",
                    "en": "In Settings -> Checkout, uncheck 'Require customers to log in to their account before checkout' so cold ad traffic can buy as guests.",
                },
            },
            {
                "id": "chk_shipping_transparency",
                "mode": "manual",
                "weight": 2,
                "critical": False,
                "title": {
                    "zh": "透明的运费和税费门槛",
                    "en": "Transparent shipping rates & free-shipping threshold",
                },
                "bullets": [
                    {
                        "zh": "在产品页面和侧滑购物车上显示运费（或“订单满 $X 免运费 (Free Shipping on orders over $X)”），以免用户在最后的付款步骤被意想不到的运费吓跑。",
                        "en": "Display shipping cost or 'Free Shipping on orders over $X' directly on the product page and slide-out cart drawer to prevent last-step checkout abandonment.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在购买按钮下方及侧滑购物车顶部明确标注运费金额及免邮门槛（如 Free Shipping Over $35），消除结账页惊喜弃单。",
                    "en": "Add a clear shipping policy badge below the Add to Cart button and inside the slide-out cart drawer (e.g., 'Free Shipping on Orders Over $35').",
                },
            },
        ],
    },
    {
        "id": "cat_tracking",
        "number": 2,
        "title": {
            "zh": "2. 转化追踪、像素与归因（喂养广告算法）",
            "en": "2. Conversion Tracking, Pixels & Attribution (Feed the Ad Algorithms)",
        },
        "subtitle": {
            "zh": "没有准确的转化信号，Meta/TikTok/Google 的算法就无法优化广告的展示受众。",
            "en": "Without accurate conversion signals, Meta/TikTok/Google algorithms cannot optimize delivery toward buyers.",
        },
        "items": [
            {
                "id": "trk_pixels_present",
                "mode": "auto",
                "weight": 6,
                "critical": True,
                "title": {
                    "zh": "客户端广告像素代码已部署（Meta / TikTok / Google 代码自动检测）",
                    "en": "Client-side Ad Pixels installed (Meta / TikTok / Google tags auto-detected)",
                },
                "bullets": [
                    {
                        "zh": "自动检测页面是否加载了 Meta Pixel (fbevents.js / fbq)、TikTok Pixel (analytics.tiktok.com / ttq) 或 Google Ads / GA4 / GTM 跟踪代码。",
                        "en": "Automatically scans page HTML and scripts for Meta Pixel (fbevents.js / fbq), TikTok Pixel (analytics.tiktok.com / ttq), and Google Ads / GA4 / GTM tags.",
                    },
                ],
                "how_to_improve": {
                    "zh": "请在店铺中安装官方 Facebook & Instagram、TikTok、Google & YouTube 渠道应用或通过 GTM 部署对应 Pixel，确保落地页源码可检测到追踪脚本。",
                    "en": "Install the official Meta, TikTok, and Google channel apps (or deploy via GTM) so tracking pixels load on your landing page.",
                },
            },
            {
                "id": "trk_capi_dedup",
                "mode": "manual",
                "weight": 4,
                "critical": True,
                "title": {
                    "zh": "已安装服务端 API (Server-Side CAPI) 并配置事件去重",
                    "en": "Server-Side API (CAPI / Events API / Enhanced Conversions) & Event Deduplication",
                },
                "bullets": [
                    {
                        "zh": "Meta：Meta Pixel + 转化 API (CAPI) 已激活，并配置了事件去重 (event_id)。",
                        "en": "Meta: Meta Pixel + Conversions API (CAPI) active with event_id deduplication configured.",
                    },
                    {
                        "zh": "TikTok：TikTok Pixel + Events API 已激活，并已启用高级匹配 (Advanced Matching)。",
                        "en": "TikTok: TikTok Pixel + Events API active with Advanced Matching enabled.",
                    },
                    {
                        "zh": "Google：Google Ads 转化跟踪代码（启用增强型转化 Enhanced Conversions）+ GA4 已关联。",
                        "en": "Google: Google Ads conversion tracking (Enhanced Conversions enabled) linked with GA4.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Meta Events Manager / TikTok Events Manager 中将 Data Sharing 调至 Maximum（开启 CAPI 与 Advanced Matching），并在测试事件工具中确认 Browser 与 Server 事件通过相同 event_id 去重。",
                    "en": "Set Data Sharing to 'Maximum' in Meta/TikTok channel settings, enable Enhanced Conversions in Google Ads, and verify event_id deduplication in Test Events.",
                },
            },
            {
                "id": "trk_funnel_events",
                "mode": "manual",
                "weight": 4,
                "critical": True,
                "title": {
                    "zh": "验证所有漏斗事件是否正确触发（含 AJAX 侧滑购物车）",
                    "en": "Verify all funnel events fire accurately (including AJAX slide-out cart drawer)",
                },
                "bullets": [
                    {
                        "zh": "PageView 和 ViewContent 在产品落地页正常触发，并带有 content_ids、value 和 currency 参数。",
                        "en": "PageView and ViewContent fire on the product landing page with content_ids, value, and currency parameters.",
                    },
                    {
                        "zh": "点击“加入购物车”时触发 AddToCart —— 关键检查：如果网站使用侧滑式 AJAX 购物车抽屉 (slide-out AJAX cart drawer)，请通过 Meta/TikTok Pixel Helper 验证点击“加入购物车”和抽屉内的“去结账 (Checkout)”按钮确实触发 AddToCart 和 InitiateCheckout！",
                        "en": "AddToCart fires on click — Critical check: if using a slide-out AJAX cart drawer, verify via Meta/TikTok Pixel Helper that both 'Add to Cart' and the drawer's 'Checkout' button trigger AddToCart and InitiateCheckout.",
                    },
                    {
                        "zh": "Purchase 在感谢页面 (Thank You page) 上仅触发一次（刷新页面不会重复触发），并传递准确的动态订单金额和货币单位。",
                        "en": "Purchase fires exactly once on the Thank You page (no duplicate fire on page reload) and passes dynamic order value and currency.",
                    },
                ],
                "how_to_improve": {
                    "zh": "使用 Meta Pixel Helper 与 TikTok Pixel Helper 浏览器插件走完 ViewContent -> AddToCart (侧滑抽屉) -> InitiateCheckout -> Purchase 全链路，修复缺失事件或缺失的 value/currency 参数。",
                    "en": "Walk through ViewContent -> AddToCart (AJAX drawer) -> InitiateCheckout -> Purchase with Meta/TikTok Pixel Helper extensions and fix any silent buttons or missing value/currency payloads.",
                },
            },
            {
                "id": "trk_utm_persistence",
                "mode": "auto",
                "weight": 6,
                "critical": True,
                "title": {
                    "zh": "UTM 与点击 ID (Click ID) 持久性测试（自动跳转验证）",
                    "en": "UTM & Click ID (fbclid / ttclid / gclid) redirect persistence test",
                },
                "bullets": [
                    {
                        "zh": "自动访问附带测试参数的落地页 URL：?utm_source=test&fbclid=test123&ttclid=test456&gclid=test789。",
                        "en": "Automatically requests the landing page URL with ?utm_source=test&fbclid=test123&ttclid=test456&gclid=test789.",
                    },
                    {
                        "zh": "确认 http -> https 或 non-www -> www 重定向、货币切换器或国家跳转不会剥离（丢失）这些查询参数。",
                        "en": "Confirms http -> https, non-www -> www redirects, or geo/currency redirects do not strip query parameters.",
                    },
                ],
                "how_to_improve": {
                    "zh": "检查域名 301/302 重定向规则、Cloudflare Page Rules 或 Shopify Markets 自动重定向插件，确保跳转时完整保留原始 Query String (?utm_source=...&fbclid=...)。",
                    "en": "Update your 301/302 redirect rules, Cloudflare rules, or geo-redirect script so query strings (?utm_source=...&fbclid=...) are preserved across all hops.",
                },
            },
        ],
    },
    {
        "id": "cat_mobile",
        "number": 3,
        "title": {
            "zh": "3. 移动端用户体验、应用内浏览器与页面速度（防止立即跳出）",
            "en": "3. Mobile UX, In-App Browsers & Page Speed (Prevent Instant Bounce)",
        },
        "subtitle": {
            "zh": "超过 85% 的宠物玩具广告流量来自移动用户在 Instagram、Facebook 或 TikTok 应用内浏览器 (in-app browser) 中的点击。",
            "en": "Over 85% of paid social traffic comes from mobile users clicking inside the Instagram, Facebook, or TikTok in-app browser.",
        },
        "items": [
            {
                "id": "mob_heavy_gif",
                "mode": "auto",
                "weight": 5,
                "critical": False,
                "title": {
                    "zh": "将笨重的 GIF 替换为压缩的 MP4/WebM 视频（自动扫描大体积 GIF 与视频标签）",
                    "en": "Replace heavy GIFs with compressed MP4/WebM videos (auto-scanned)",
                },
                "bullets": [
                    {
                        "zh": "宠物激光玩具页面非常依赖猫咪/狗狗追逐光点的动态视觉效果。切勿使用 10MB–25MB 的 .gif 文件——在移动蜂窝网络下，它们会让手机浏览器卡死。",
                        "en": "Motion visuals are critical, but never use 10MB–25MB .gif files—they freeze mobile in-app browsers on cellular networks.",
                    },
                    {
                        "zh": "将所有产品演示转换为压缩的 <video autoplay loop muted playsinline> 文件，每个文件大小控制在 1.5MB–3MB 以内。",
                        "en": "Convert all product demos into compressed <video autoplay loop muted playsinline> files under 1.5MB–3MB each.",
                    },
                ],
                "how_to_improve": {
                    "zh": "用 HandBrake 或 FFmpeg 将超过 2MB 的 .gif 动图转为 MP4/WebM (< 3MB)，并使用带有 autoplay loop muted playsinline 属性的 <video> 标签替换。",
                    "en": "Convert any .gif larger than 2MB into compressed MP4/WebM (< 3MB) and embed with <video autoplay loop muted playsinline>.",
                },
            },
            {
                "id": "mob_inapp_browser",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "在实际的应用内浏览器中进行测试 (iOS 和 Android)",
                    "en": "Test inside real In-App Browsers (Instagram & TikTok on iOS and Android)",
                },
                "bullets": [
                    {
                        "zh": "在 Instagram 私信 (DM) 或 TikTok 消息中将产品 URL 发送给自己，并在应用内打开它。",
                        "en": "Send the product URL to yourself in an Instagram DM or TikTok message and open it inside the app.",
                    },
                    {
                        "zh": "检查吸顶/吸底悬浮的“加入购物车”栏、悬浮聊天小部件、Cookie 横幅和折扣弹窗在较小的屏幕上不会重叠或遮挡结账按钮。",
                        "en": "Verify sticky Add-to-Cart bars, chat widgets, cookie banners, and discount pop-ups do not overlap or block the Checkout button on small screens.",
                    },
                ],
                "how_to_improve": {
                    "zh": "调整移动端悬浮元素 z-index 与底部间距，关闭或上移挡住 Sticky Add-to-Cart / Checkout 按钮的在线客服气泡与 Cookie 横幅。",
                    "en": "Adjust mobile z-index and bottom offsets so chat bubbles and cookie banners never cover the sticky Add-to-Cart or Checkout buttons.",
                },
            },
            {
                "id": "mob_delayed_popup",
                "mode": "manual",
                "weight": 2,
                "critical": False,
                "title": {
                    "zh": "延迟入口弹窗 (Entry Pop-ups)",
                    "en": "Delay Entry Pop-ups (8–12s delay or 40% scroll trigger)",
                },
                "bullets": [
                    {
                        "zh": "不要在访客进入页面的第 0 秒就用“邮箱弹窗 + Cookie 横幅 + 聊天窗口”轰炸冷流量广告访客。将欢迎折扣弹窗设置为在停留 8–12 秒或页面滚动 40% 后触发。",
                        "en": "Do not bombard cold traffic at 0 seconds with an email pop-up + cookie banner + chat box. Trigger welcome pop-ups only after 8–12 seconds or 40% scroll.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Klaviyo / Privy / 弹窗插件后台将触发条件从 Immediate 改为 Time on page >= 10s 或 Scroll >= 40%。",
                    "en": "Change your Klaviyo/Privy pop-up trigger from 'Immediately' to 'After 8–12 seconds' or 'After 40% page scroll'.",
                },
            },
            {
                "id": "mob_page_speed",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "页面加载速度检查（移动端 LCP < 2.5 秒）",
                    "en": "Mobile Page Speed check (Largest Contentful Paint LCP < 2.5s)",
                },
                "bullets": [
                    {
                        "zh": "验证移动端的最大内容绘制 (Largest Contentful Paint, LCP) < 2.5 秒（通过 Google PageSpeed Insights 进行测试）。",
                        "en": "Verify mobile Largest Contentful Paint (LCP) is under 2.5 seconds via Google PageSpeed Insights.",
                    },
                ],
                "how_to_improve": {
                    "zh": "压缩首屏 Hero 主图（转为 WebP 且 < 150KB），为首屏主图添加 fetchpriority=\"high\" 并移除未使用的第三方 Shopify 应用脚本。",
                    "en": "Compress your hero image (WebP < 150KB), add fetchpriority='high' on the hero image, and remove unused third-party app scripts.",
                },
            },
        ],
    },
    {
        "id": "cat_cro",
        "number": 4,
        "title": {
            "zh": "4. 宠物激光玩具落地页转化率优化 CRO（将点击转化为买家）",
            "en": "4. Landing Page CRO (Convert Paid Clicks into Buyers)",
        },
        "subtitle": {
            "zh": "宠物主人的购买决策基于情感演示（看到宠物为玩具疯狂），其次是对安全性/耐用性的放心感。",
            "en": "Pet owners buy from emotional proof (seeing pets go crazy for the toy) backed by reassurance on eye safety and durability.",
        },
        "items": [
            {
                "id": "cro_above_fold",
                "mode": "manual",
                "weight": 4,
                "critical": False,
                "title": {
                    "zh": "首屏核心要素（在手机上无需滚动即可看到）",
                    "en": "Above-the-Fold Essentials (visible on mobile without scrolling)",
                },
                "bullets": [
                    {
                        "zh": "清晰的、以利益点为导向的标题（例如：“解放双手的室内猫狗互动运动玩具 (Hands-Free Interactive Exercise for Indoor Cats & Dogs)”）。",
                        "en": "Clear, benefit-driven headline (e.g., 'Hands-Free Interactive Exercise for Indoor Cats & Dogs').",
                    },
                    {
                        "zh": "星级评分 + 评价数量（点击可平滑跳转到评价区域）。",
                        "en": "Star rating + review count (clickable to smooth-scroll down to the review section).",
                    },
                    {
                        "zh": "清晰的价格、对比锚定原价（如果在促销中），以及高对比度的加入购物车 (Add to Cart) 按钮。",
                        "en": "Clear price, compare-at anchor price (if on sale), and a high-contrast Add to Cart button.",
                    },
                ],
                "how_to_improve": {
                    "zh": "精简移动端首屏上方空白和冗长导语，确保手机第一屏内同时露出：利益点标题、星级评价锚点、促销价/原价对比、以及醒目的 Add to Cart 按钮。",
                    "en": "Tighten mobile vertical spacing so the benefit headline, star rating link, sale/compare price, and high-contrast Add to Cart button all appear above the fold.",
                },
            },
            {
                "id": "cro_visual_gallery",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "能解答所有疑问的视觉图库（4 类核心视觉）",
                    "en": "Question-Answering Visual Gallery (4 core visuals)",
                },
                "bullets": [
                    {
                        "zh": "图 1 / 视频 1：清晰的主图 (Hero shot) + 真实猫咪/狗狗玩耍激光的短视频循环播放。",
                        "en": "Image 1 / Video 1: Clean hero shot + short looping clip of real cats/dogs chasing the laser.",
                    },
                    {
                        "zh": "图 2：工作原理（例如：360° 不规则轨迹模式、可调节速度/角度）。",
                        "en": "Image 2: How it works (e.g., 360° unpredictable trajectory patterns, adjustable speed/angle).",
                    },
                    {
                        "zh": "图 3：便捷功能（例如：USB-C 充电对比普通电池、15 分钟自动关闭定时器以防宠物过度疲劳、静音马达）。",
                        "en": "Image 3: Convenience features (USB-C rechargeable vs disposable batteries, 15-min auto-shutoff timer, whisper-quiet motor).",
                    },
                    {
                        "zh": "图 4：尺寸/规格以及包装盒内物品清单 (What's in the box)。",
                        "en": "Image 4: Dimensions/specs and 'What's in the box' checklist graphic.",
                    },
                ],
                "how_to_improve": {
                    "zh": "按顺序补齐产品主图轮播的 4 张核心信息图（实拍互动视频、360° 轨迹原理图、USB-C/静音/定时功能对比图、包装尺寸清单图）。",
                    "en": "Update your product gallery to include all 4 slides in order: Hero + real pet video loop, 360° trajectory diagram, USB-C/timer/quiet motor callouts, and What's in the Box.",
                },
            },
            {
                "id": "cro_faq_objections",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "在页面上解决宠物主人最关心的 5 大顾虑（FAQ 折叠面板）",
                    "en": "Address the Top 5 Pet-Owner Objections (FAQ Accordion)",
                },
                "bullets": [
                    {
                        "zh": "1. “激光对宠物的眼睛安全吗？”（解释 Class 1/2 低功率安全认证和漫反射角度设计）。",
                        "en": "1. 'Is the laser safe for my pet's eyes?' (Explain Class 1/2 low-power safety certification and indirect floor angle).",
                    },
                    {
                        "zh": "2. “马达声音大吗？会吓到胆小的猫咪吗？”（提及分贝级别 / 极静齿轮设计）。",
                        "en": "2. 'Is the motor loud? Will it scare timid cats?' (Mention decibel level / ultra-quiet gear design).",
                    },
                    {
                        "zh": "3. “如果我的猫/狗不理睬它怎么办？”（突出强调您的 30 天无风险退款保证）。",
                        "en": "3. 'What if my cat/dog ignores it?' (Highlight your 30-day risk-free money-back guarantee).",
                    },
                    {
                        "zh": "4. “我应该把它放在哪里？”（给出放置地面与桌面高度的建议）。",
                        "en": "4. 'Where should I place it?' (Provide floor vs. tabletop height recommendations).",
                    },
                    {
                        "zh": "5. “物流需要多久，从哪里发货？”（明确说明订单处理时间 + 配送工作日天数）。",
                        "en": "5. 'How long does shipping take and where does it ship from?' (State exact handling time + transit business days).",
                    },
                ],
                "how_to_improve": {
                    "zh": "在产品详情页添加折叠式 FAQ 面板，逐条写明眼睛安全认证 (Class 1/2)、静音分贝、30 天不玩包退、摆放高度和发货时效。",
                    "en": "Add an expandable FAQ accordion on the product page explicitly answering all 5 objections (Eye safety, Motor noise, 30-day guarantee, Placement, Shipping time).",
                },
            },
            {
                "id": "cro_social_proof",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "真实的社交证明 (Authentic Social Proof)",
                    "en": "Authentic Social Proof (real customer pet photos & videos)",
                },
                "bullets": [
                    {
                        "zh": "包含带有用户上传的自家宠物与玩具同框的照片/视频的客户评价（避免使用明显虚假的速卖通一词机翻评价）。",
                        "en": "Include customer reviews featuring user-uploaded photos/videos of their own pets playing with the toy (delete obvious one-word or machine-translated AliExpress reviews).",
                    },
                ],
                "how_to_improve": {
                    "zh": "清理只有“Good / Fast shipping”的低质机翻评论，置顶 6–10 条带真实居家猫咪/狗狗实拍图和视频的长评。",
                    "en": "Remove generic 'Good item' AliExpress imports and pin 6–10 detailed reviews containing real customer photos and videos of pets with the product.",
                },
            },
        ],
    },
    {
        "id": "cat_aov",
        "number": 5,
        "title": {
            "zh": "5. 单位经济效益与客单价 (AOV) 提升策略（让广告实现盈利）",
            "en": "5. Unit Economics & AOV Boosters (Make Paid Ads Profitable)",
        },
        "subtitle": {
            "zh": "提高平均订单价值 (AOV)，这样您才能承受得起付费广告的单次获客成本 (CPA)。",
            "en": "Raise Average Order Value (AOV) so your gross margin per order can comfortably absorb paid acquisition costs (CPA).",
        },
        "items": [
            {
                "id": "aov_quantity_breaks",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "产品页面上的阶梯折扣 / 多件捆绑销售 (Quantity Breaks / Multi-Unit Bundles)",
                    "en": "On-page Quantity Breaks / Multi-Unit Bundles (1x / 2x Most Popular / 3x)",
                },
                "bullets": [
                    {
                        "zh": "1x 激光玩具 —— 标准价格 (Standard Price)",
                        "en": "1x Laser Toy — Standard Price",
                    },
                    {
                        "zh": "2x 激光玩具（多房间 / 多宠家庭套装 —— 最受欢迎）—— 立省 15% + 免运费",
                        "en": "2x Laser Toys (Multi-Room / Multi-Pet Pack — Most Popular) — Save 15% + Free Shipping",
                    },
                    {
                        "zh": "3x 激光玩具（宠友送礼佳品套装）—— 立省 25% + 免运费",
                        "en": "3x Laser Toys (Gift & Family Pack) — Save 25% + Free Shipping",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Add to Cart 按钮上方配置 1x / 2x (标记 Most Popular，省 15% + 免邮) / 3x (省 25% + 免邮) 阶梯选择器。",
                    "en": "Add a visual 1x / 2x ('Most Popular - Save 15% + Free Shipping') / 3x ('Save 25%') bundle selector directly above the Add to Cart button.",
                },
            },
            {
                "id": "aov_cross_sell",
                "mode": "manual",
                "weight": 2,
                "critical": False,
                "title": {
                    "zh": "购物车内或购后交叉销售 (Cross-Sell)",
                    "en": "In-Cart or Post-Purchase Cross-Sell (high-margin add-ons)",
                },
                "bullets": [
                    {
                        "zh": "提供低成本、高利润的加购项（例如：替换羽毛配件、猫薄荷补充装、延长 1 年质保或优先发货物流保障）。",
                        "en": "Offer low-COGS, high-margin add-ons (e.g., replacement feather attachment, catnip refill, 1-year extended warranty, or priority shipping protection).",
                    },
                ],
                "how_to_improve": {
                    "zh": "在侧滑购物车或结账后 (Post-Purchase One-Click Upsell) 增加一键勾选的配件包、延保或优先发货加购项。",
                    "en": "Add a one-click in-cart toggle or post-purchase upsell for replacement attachments, extended warranty, or shipping protection.",
                },
            },
            {
                "id": "aov_free_ship_bar",
                "mode": "manual",
                "weight": 2,
                "critical": False,
                "title": {
                    "zh": "购物车内的免运费进度条",
                    "en": "In-Cart Free Shipping Progress Bar (set just above 1-unit price)",
                },
                "bullets": [
                    {
                        "zh": "将免运费门槛设置在略高于单件产品价格的位置（例如：如果 1 个玩具是 $24.99，将免运费门槛设为 $35，从而促使客户购买 2 件装或顺手加购一个配件）。",
                        "en": "Set the free-shipping threshold slightly above the single-unit price (e.g., if 1 unit is $24.99, set free shipping at $35 to nudge buyers into the 2-pack or an add-on).",
                    },
                ],
                "how_to_improve": {
                    "zh": "在侧滑购物车顶部添加动态进度条（如“再买 $10.01 即可享受免运费！”），并将门槛设在单件售价的 1.3–1.4 倍处。",
                    "en": "Add a dynamic progress bar inside the cart drawer ('You are $10.01 away from Free Shipping!') with the threshold set ~35% above single-unit price.",
                },
            },
        ],
    },
    {
        "id": "cat_trust",
        "number": 6,
        "title": {
            "zh": "6. 信任度、法律条款与政策合规（防止广告账户被封）",
            "en": "6. Trust, Legal Policies & Compliance (Prevent Ad Account Bans)",
        },
        "subtitle": {
            "zh": "Google Merchant Center 和 Meta 会定期使用自动化机器人抓取页脚链接和联系方式。",
            "en": "Google Merchant Center and Meta bots routinely crawl footer policy links and business contact details.",
        },
        "items": [
            {
                "id": "trst_legal_pages",
                "mode": "auto",
                "weight": 5,
                "critical": True,
                "title": {
                    "zh": "完整的页脚法律条款页面（自动扫描 4 大条款链接与可达性）",
                    "en": "Complete Footer Legal Policy Pages (auto-scanned links & HTTP status)",
                },
                "bullets": [
                    {
                        "zh": "隐私政策 (Privacy Policy)、服务条款 (Terms of Service)、退款/退货政策 (Refund/Return Policy) 和物流政策 (Shipping Policy) 需链接在网站页脚和结账页面中。",
                        "en": "Privacy Policy, Terms of Service, Refund/Return Policy, and Shipping Policy must be linked in the website footer and checkout.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Settings -> Policies 中生成并完善 Privacy、Terms、Refund、Shipping 四项政策，并将其全部挂载到网站 Footer 导航菜单中。",
                    "en": "Publish Privacy Policy, Terms of Service, Refund Policy, and Shipping Policy in store settings and link all four visibly in the footer menu.",
                },
            },
            {
                "id": "trst_contact_page",
                "mode": "auto",
                "weight": 5,
                "critical": True,
                "title": {
                    "zh": "完整的“联系我们 (Contact Us)”页面（自动扫描邮箱/表单/地址电话）",
                    "en": "Complete 'Contact Us' Page (auto-scanned email, form & address/phone)",
                },
                "bullets": [
                    {
                        "zh": "包含至少两种联系方式（品牌域名邮箱，如 support@yourdomain.com + 联系表单，外加营业地址/电话号码——如果投放 Google 购物广告，此项为强制要求）。",
                        "en": "Include at least two contact methods (branded email like support@yourdomain.com + contact form, plus physical address/phone number—mandatory for Google Shopping/GMC).",
                    },
                ],
                "how_to_improve": {
                    "zh": "确保页脚有可访问的 Contact Us 页面，并在页面正文中明确写出品牌域名客服邮箱 (support@...)、真实办公地址、联系电话及留言表单。",
                    "en": "Link a Contact Us page in the footer containing a branded support@domain email, a contact form, a physical business address, and a phone number.",
                },
            },
            {
                "id": "trst_no_placeholders",
                "mode": "auto",
                "weight": 5,
                "critical": True,
                "title": {
                    "zh": "零占位符文本或死链（自动扫描模板残留文案与失效社媒链接）",
                    "en": "Zero Placeholder Text or Dead Links (auto-scanned template text & links)",
                },
                "bullets": [
                    {
                        "zh": "检查确保没有任何 Lorem ipsum 测试文本块、默认主题文本（如 \"Talk about your brand\"），或者页脚中指向 facebook.com/shopify 或 404 页面的社交媒体图标。",
                        "en": "Ensure there are no 'Lorem ipsum' blocks, default theme text ('Talk about your brand'), or footer social icons pointing to facebook.com/shopify or 404 pages.",
                    },
                ],
                "how_to_improve": {
                    "zh": "删除页面中残留的 Lorem ipsum 或 'Talk about your brand' 默认模块，并将页脚社媒图标指向真实的品牌主页（若无则隐藏图标），修复所有 404 链接。",
                    "en": "Remove all 'Lorem ipsum' or 'Talk about your brand' theme placeholders, point social icons to your real brand profiles (or hide unused icons), and fix any 404 footer links.",
                },
            },
            {
                "id": "trst_https_ssl",
                "mode": "auto",
                "weight": 2,
                "critical": True,
                "title": {
                    "zh": "有效的 SSL 证书 (https://)（自动验证加密连接）",
                    "en": "Valid SSL/TLS Certificate (https://) (auto-verified)",
                },
                "bullets": [
                    {
                        "zh": "全站启用有效的 HTTPS 加密证书，且 HTTP 请求自动跳转至 HTTPS。",
                        "en": "Site serves over valid HTTPS with clean certificate chain and automatic HTTP-to-HTTPS redirect.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在域名设置中检查 SSL 证书签发状态，确保根域名与 www 子域名均启用 HTTPS 强制跳转。",
                    "en": "Verify TLS certificate provisioning in your domain settings and force HTTPS redirects on both apex and www domains.",
                },
            },
            {
                "id": "trst_favicon",
                "mode": "auto",
                "weight": 2,
                "critical": False,
                "title": {
                    "zh": "已上传自定义网站图标 Favicon（自动检测图标配置）",
                    "en": "Custom Website Favicon uploaded (auto-detected)",
                },
                "bullets": [
                    {
                        "zh": "已上传自定义网站图标 Favicon（不是空白地球图标或建站平台默认图标）。",
                        "en": "Custom brand Favicon is configured in HTML head and reachable (not a blank globe or default platform icon).",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Online Store -> Themes -> Customize -> Theme settings -> Logo / Favicon 中上传 32x32 或 64x64 的品牌图标。",
                    "en": "Upload a 32x32 or 64x64 brand icon under Theme Settings -> Logo / Favicon.",
                },
            },
            {
                "id": "trst_dns_email",
                "mode": "auto",
                "weight": 4,
                "critical": False,
                "title": {
                    "zh": "域名邮件送达率认证：SPF / DMARC 记录（自动 DNS 查询验证）",
                    "en": "Domain Email Deliverability: SPF & DMARC DNS records (auto-verified)",
                },
                "bullets": [
                    {
                        "zh": "在您的域名上配置了 SPF / DKIM / DMARC 记录，以确保订单确认邮件和弃购挽回邮件不会进入垃圾箱 (Spam)。",
                        "en": "SPF, DKIM, and DMARC records configured on your root domain so order confirmations and abandoned cart emails do not land in Spam.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在域名 DNS 服务商（如 Cloudflare / GoDaddy）后台添加 TXT 记录：根域名配置 v=spf1 ...，以及 _dmarc 子域名配置 v=DMARC1; p=none/quarantine; rua=mailto:...。",
                    "en": "Add DNS TXT records at your registrar: a root TXT record starting with 'v=spf1' and a '_dmarc' TXT record starting with 'v=DMARC1; p=none;'.",
                },
            },
        ],
    },
    {
        "id": "cat_retention",
        "number": 7,
        "title": {
            "zh": "7. 自动化留存与挽回流程（挽救今天未购买的 95% 访客）",
            "en": "7. Automated Retention & Recovery Flows (Rescue the 95% Who Don't Buy Today)",
        },
        "subtitle": {
            "zh": "大多数访客不会在第一次点击时购买；邮件/短信自动化流程可以免费挽回 10%–20% 的流失营收。",
            "en": "Most visitors do not buy on their first click; automated email/SMS flows recover 10%–20% of lost revenue for free.",
        },
        "items": [
            {
                "id": "ret_abandoned_cart",
                "mode": "manual",
                "weight": 3,
                "critical": False,
                "title": {
                    "zh": "放弃购物车 / 放弃结账邮件序列（3 封邮件）",
                    "en": "Abandoned Cart / Abandoned Checkout 3-Email Sequence (1h / 24h / 48h)",
                },
                "bullets": [
                    {
                        "zh": "邮件 1（1 小时后）：贴心的提醒（“您的宠物刚刚分心了吗？已为您保留好购物车商品 (Did your pet get distracted? Your cart is saved)”）。",
                        "en": "Email 1 (After 1 hour): Warm reminder ('Did your pet get distracted? Your cart is saved').",
                    },
                    {
                        "zh": "邮件 2（24 小时后）：解答安全性/质量方面的常见疑问 (FAQ) + 展示客户好评。",
                        "en": "Email 2 (After 24 hours): Answer eye-safety/quality FAQs + showcase customer reviews.",
                    },
                    {
                        "zh": "邮件 3（48 小时后）：小额激励（例如：24 小时内有效的 9 折优惠 [10% off] 或免运费），以促成最终转化。",
                        "en": "Email 3 (After 48 hours): Small incentive (e.g., 10% off or Free Shipping valid for 24 hours) to close the sale.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Klaviyo / Shopify Email 中激活 3 封弃购挽回序列（1h 提醒 -> 24h 信任答疑 -> 48h 限时 10% 折扣码）。",
                    "en": "Activate a 3-step Abandoned Cart/Checkout flow in Klaviyo or Shopify Email (1h reminder -> 24h FAQ/reviews -> 48h 10% off urgency code).",
                },
            },
            {
                "id": "ret_welcome_flow",
                "mode": "manual",
                "weight": 2,
                "critical": False,
                "title": {
                    "zh": "弹窗订阅用户的欢迎流程 (Welcome Flow)",
                    "en": "Pop-up Subscriber Welcome Flow (immediate discount delivery)",
                },
                "bullets": [
                    {
                        "zh": "用户注册后立即发送承诺的折扣码（请务必用您自己的个人邮箱亲自测试一下！）。",
                        "en": "Send the promised discount code immediately upon sign-up (test it yourself with a personal email address!).",
                    },
                ],
                "how_to_improve": {
                    "zh": "用全新的个人邮箱填写一次网站欢迎弹窗，确认 1 分钟内收到欢迎邮件、未进垃圾箱且折扣码可点击自动带入结账。",
                    "en": "Submit a fresh personal email into your welcome pop-up and verify the email arrives within 1 minute in the primary inbox with a working discount code.",
                },
            },
            {
                "id": "ret_order_confirmation",
                "mode": "manual",
                "weight": 2,
                "critical": False,
                "title": {
                    "zh": "订单确认与物流追踪邮件",
                    "en": "Branded Order Confirmation & Shipping Tracking Emails",
                },
                "bullets": [
                    {
                        "zh": "带有您的品牌 Logo、清晰的客服邮箱以及切合实际的物流时效预期，以防止买家产生购后懊悔 (buyer's remorse) 和发起拒付 (chargebacks)。",
                        "en": "Includes your brand logo, clear support email, and realistic delivery timeframe expectations to prevent buyer's remorse and chargebacks.",
                    },
                ],
                "how_to_improve": {
                    "zh": "在 Settings -> Notifications 中为订单确认与发货通知邮件上传品牌 Logo，并在邮件顶部写明预计处理与派送天数及客服邮箱。",
                    "en": "In Settings -> Notifications, customize Order Confirmation and Shipping emails with your logo, support email, and clear processing + transit day expectations.",
                },
            },
        ],
    },
]


def get_checklist_schema() -> dict[str, Any]:
    """Return a deep copy of the checklist categories and summary metadata."""
    cats = deepcopy(CATEGORIES)
    all_items = [item for c in cats for item in c["items"]]
    auto_max = sum(i["weight"] for i in all_items if i["mode"] == "auto")
    manual_max = sum(i["weight"] for i in all_items if i["mode"] == "manual")
    return {
        "total_max_score": auto_max + manual_max,
        "auto_max_score": auto_max,
        "manual_max_score": manual_max,
        "total_items": len(all_items),
        "auto_items_count": sum(1 for i in all_items if i["mode"] == "auto"),
        "manual_items_count": sum(1 for i in all_items if i["mode"] == "manual"),
        "categories": cats,
    }


def evaluate_report(
    url: str,
    auto_results: dict[str, dict[str, Any]],
    manual_checks: dict[str, bool] | None = None,
    manual_hints: dict[str, dict[str, Any]] | None = None,
    scan_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Combine automated scan results with manual check confirmations to produce a complete
    Step 0 Health Check report, including separate Auto-Verified vs. Self-Reported scores
    and a prioritized list of improvements.
    """
    manual_checks = manual_checks or {}
    manual_hints = manual_hints or {}
    schema = get_checklist_schema()

    auto_earned = 0.0
    manual_earned = 0.0
    improvements: list[dict[str, Any]] = []
    critical_blockers: list[dict[str, Any]] = []

    for cat in schema["categories"]:
        cat_earned = 0.0
        cat_max = sum(i["weight"] for i in cat["items"])
        for item in cat["items"]:
            iid = item["id"]
            w = float(item["weight"])
            if item["mode"] == "auto":
                res = auto_results.get(iid, {})
                auto_status = res.get("status", "pending")  # "pass" | "warn" | "fail" | "pending"
                ratio = res.get("score_ratio")
                if ratio is None:
                    ratio = 1.0 if auto_status == "pass" else (0.5 if auto_status == "warn" else 0.0)
                auto_pts = round(w * float(ratio), 1)
                manual_override = bool(manual_checks.get(iid, False) or res.get("manual_override", False))

                if manual_override and auto_status != "pass":
                    status = "pass"
                    pts = w
                    auto_earned += auto_pts
                    manual_earned += round(w - auto_pts, 1)
                else:
                    status = auto_status
                    pts = auto_pts
                    auto_earned += auto_pts

                cat_earned += pts
                item["auto_status"] = auto_status
                item["auto_points"] = auto_pts
                item["manual_override"] = manual_override
                item["status"] = status
                item["earned_points"] = pts
                item["evidence"] = res.get(
                    "evidence",
                    {
                        "en": "Enter your store URL above and click Auto-Scan to verify automatically.",
                        "zh": "请在上方输入店铺网址并点击“开始自动验证”进行检测。",
                    },
                )
                item["details"] = res.get("details", [])
                if status != "pass":
                    imp = {
                        "id": iid,
                        "category_number": cat["number"],
                        "mode": "auto",
                        "status": status,
                        "critical": item["critical"],
                        "weight": item["weight"],
                        "missing_points": round(w - pts, 1),
                        "title": item["title"],
                        "evidence": item["evidence"],
                        "how_to_improve": item["how_to_improve"],
                    }
                    improvements.append(imp)
                    if item["critical"]:
                        critical_blockers.append(imp)
            else:
                checked = bool(manual_checks.get(iid, False))
                pts = w if checked else 0.0
                manual_earned += pts
                cat_earned += pts
                item["checked"] = checked
                item["status"] = "pass" if checked else "pending"
                item["earned_points"] = pts
                if iid in manual_hints:
                    item["hint"] = manual_hints[iid]
                if not checked:
                    imp = {
                        "id": iid,
                        "category_number": cat["number"],
                        "mode": "manual",
                        "status": "pending",
                        "critical": item["critical"],
                        "weight": item["weight"],
                        "missing_points": w,
                        "title": item["title"],
                        "evidence": manual_hints.get(iid, {}).get(
                            "text",
                            {
                                "en": "Awaiting advertiser manual verification.",
                                "zh": "待广告商人工实测勾选确认。",
                            },
                        ),
                        "how_to_improve": item["how_to_improve"],
                    }
                    improvements.append(imp)
                    if item["critical"]:
                        critical_blockers.append(imp)

        cat["earned_points"] = round(cat_earned, 1)
        cat["max_points"] = cat_max

    auto_score = round(auto_earned, 1)
    manual_score = round(manual_earned, 1)
    total_score = round(auto_score + manual_score, 1)

    def _sort_key(x: dict[str, Any]) -> tuple[int, int, float]:
        mode_rank = 0 if x["mode"] == "auto" else 1
        crit_rank = 0 if x["critical"] else 1
        return (crit_rank, mode_rank, -x["missing_points"])

    improvements.sort(key=_sort_key)

    auto_critical_fails = [b for b in critical_blockers if b["mode"] == "auto" and b["status"] == "fail"]
    if not url and total_score == 0:
        verdict = "PENDING"
        verdict_label = {
            "zh": "👋 请在上方输入您的店铺网址并点击「开始自动验证」，或勾选下方清单计算就绪度得分",
            "en": "👋 Enter your store URL above and click 'Auto-Scan Website', or tick checklist items below",
        }
    elif total_score >= 85 and not critical_blockers:
        verdict = "READY"
        verdict_label = {
            "zh": "✅ 网站已就绪 (Ready to Launch Ads) — 可安全开启投放与进入 Step 1 预算分配",
            "en": "✅ Store is Ad-Ready — Safe to launch campaigns and proceed to Step 1 BudgetPilot",
        }
    elif total_score >= 60 and not auto_critical_fails:
        verdict = "CAUTION"
        verdict_label = {
            "zh": "⚠️ 基本可用但存在漏损风险 — 强烈建议先完成下方未通过项再放量",
            "en": "⚠️ Launch with Caution — Strongly recommended to fix unpassed items below before scaling",
        }
    else:
        verdict = "BLOCKED"
        verdict_label = {
            "zh": "🛑 暂不建议投流 — 多项强烈建议项尚未通过，现在投广告极易造成预算流失",
            "en": "🛑 Not Ready for Ad Spend — Multiple strongly recommended checks are not yet passing",
        }

    return {
        "url": url,
        "scan_meta": scan_meta or {},
        "scores": {
            "total_score": total_score,
            "total_max": schema["total_max_score"],
            "auto_verified_score": auto_score,
            "auto_max": schema["auto_max_score"],
            "manual_reported_score": manual_score,
            "manual_max": schema["manual_max_score"],
            "verdict": verdict,
            "verdict_label": verdict_label,
            "critical_blockers_count": len(critical_blockers),
        },
        "improvements": improvements,
        "categories": schema["categories"],
    }
