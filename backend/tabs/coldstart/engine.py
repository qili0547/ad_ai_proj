"""
Engine for Step 1: Cold Start Lab (冷启动测款与破冰模块).
Provides 4 core capabilities:
  1. Visual Unit Economics & Test Ammo Calculator (保本 CPA/ROAS、单素材零单止损红线、14天冷启动预算与渠道切分)
  2. Zero-Mental-Burden Ad Setup & Perks Playbook (Google $500 赠金、Google Search & Meta 傻瓜式设置、必关吞金开关)
  3. Early Metrics Health Monitor & Interactive Glossary (冷启动初期核心指标正常度体检 + 10大指标白话词典)
  4. Cold Start Graduation Gate & Prior Hand-off (冷启动毕业进度条 -> 衔接 Step 2 BudgetPilot)
"""
from __future__ import annotations

from typing import Any

SETUP_PLAYBOOK: list[dict[str, Any]] = [
    {
        "id": "perk_credits",
        "badge": {"zh": "💰 必领官方羊毛", "en": "💰 Free Ad Credits"},
        "title": {
            "zh": "开户第一步：先领 Google Ads $500 官方赠金 + Meta 防封卡设置",
            "en": "Step 1: Claim Google Ads $500 Promo Credit & Meta Anti-Ban Warmup",
        },
        "summary": {
            "zh": "白拿 $500 测试弹药，避免新账户第一天因风控或绑卡问题被封。",
            "en": "Unlock $500 in free Google test budget and prevent day-1 Meta account locks.",
        },
        "cards": [
            {
                "id": "google_500_credit",
                "tag": {"zh": "立省 $500", "en": "Save $500"},
                "tag_type": "pass",
                "title": {
                    "zh": "Google Ads 新户「满 $500 返 $500」官方赠金 (Promo Credit)",
                    "en": "Google Ads New Advertiser '$500 Spend -> $500 Credit' Offer",
                },
                "bullets": [
                    {
                        "zh": "领取方式：通过 Shopify 后台的「Google & YouTube」官方渠道插件创建并绑定全新的 Google Ads 账户（或访问 Google Ads 官网新户促销页），系统会自动挂载新户优惠码（通常有三档：满 $500 返 $500 / 满 $1,000 返 $1,000 / 满 $1,500 返 $1,500，冷启动选 $500 档最稳）。",
                        "en": "How to claim: Create your new Google Ads account directly inside Shopify's official 'Google & YouTube' app (or via the Google Ads new-account promo page). Select the 'Spend $500, Get $500' tier for the easiest cold-start qualification.",
                    },
                    {
                        "zh": "生效规则：自首个广告产生曝光起 60 天内累计消耗满 $500（不含税），Google 会在 5–7 个工作日内将 $500 赠金直接充入账户（可在 Tools -> Billing -> Promotions 查看进度条）。",
                        "en": "How it works: Spend $500 within 60 days of your first impression. Google automatically credits $500 to your Billing -> Promotions balance within ~5 days to offset future spend.",
                    },
                    {
                        "zh": "避坑提醒：绑卡必须使用与公司/个人账单地址一致的实体信用卡（勿用虚拟黑卡），且前 14 天不要频繁更换付款卡，否则会触发 Suspicious Payment 封户。",
                        "en": "Pro tip: Use a real physical credit card matching your billing address (avoid disposable virtual cards) and do not swap cards during the first 14 days to avoid 'Suspicious Payment' suspensions.",
                    },
                ],
            },
            {
                "id": "meta_account_warmup",
                "tag": {"zh": "防封必看", "en": "Anti-Ban"},
                "tag_type": "warn",
                "title": {
                    "zh": "Meta (Facebook / Instagram) 新户防封与账单阈值 (Billing Threshold) 须知",
                    "en": "Meta New Ad Account Warmup & Billing Threshold Rules",
                },
                "bullets": [
                    {
                        "zh": "开启双重验证 (2FA)：在商务管理平台 (Business Manager -> Security Center) 强制开启管理员 2FA，并在 Domains 中完成独立站域名 DNS TXT 验证。",
                        "en": "Enable 2FA & Domain Verification: Turn on Two-Factor Authentication in Business Manager Security Center and verify your store domain via DNS TXT.",
                    },
                    {
                        "zh": "小额多次扣款机制：Meta 新户初始账单门槛通常只有 $2~$10（每花几美金就会刷一次卡）。请确保信用卡额度充足且未开启海外高频小额拒付拦截，连续扣款成功 5–10 次后门槛会自动升至 $50->$250。",
                        "en": "Small initial billing thresholds: New Meta accounts charge your card every $2–$10 at first. Ensure your bank does not block frequent small charges; after 5–10 clean charges, your threshold rises automatically.",
                    },
                    {
                        "zh": "首周预算平滑原则：前 3 天日预算起步建议 $40–$80/天，切勿第一天设 $30、第二天直接拉到 $500，剧烈跳变极易触发风控人工审核。",
                        "en": "Smooth day-1 budgets: Start at $40–$80/day total for the first 3 days. Never jump from $30 to $500 overnight on a brand-new account.",
                    },
                ],
            },
        ],
    },
    {
        "id": "google_setup",
        "badge": {"zh": "🟦 Google 抄作业设置", "en": "🟦 Google Setup Blueprint"},
        "title": {
            "zh": "Google Ads 冷启动零负担设置（选什么 Campaign、怎么出价、关哪 3 个吞金开关）",
            "en": "Google Ads Cold-Start Setup (Campaign Type, Bidding & 3 Money-Trap Switches to Turn OFF)",
        },
        "summary": {
            "zh": "核心原则：0 转化期只买“精准高购买意向词”，绝不开 PMax 喂垃圾网盟流量。",
            "en": "Core rule: With 0 conversion history, buy only high-intent exact/phrase searches—never start with PMax.",
        },
        "cards": [
            {
                "id": "google_campaign_type",
                "tag": {"zh": "Campaign 类型", "en": "Campaign Type"},
                "tag_type": "pass",
                "title": {
                    "zh": "选什么广告类型？✅ 选 Search (搜索) + Standard Shopping (标准购物) · 🚫 别选 PMax",
                    "en": "Which Campaign Type? ✅ Search + Standard Shopping · 🚫 Do NOT start with PMax",
                },
                "bullets": [
                    {
                        "zh": "✅ 必开 1 — Search (高意向搜索广告)：只投包含购买意图的词组匹配 (Phrase Match \"...\") 和完全匹配 (Exact Match [...])，例如 [automatic cat laser toy]、\"interactive laser toy for indoor cats\"。",
                        "en": "✅ Start with Search (High-Intent Phrase & Exact Match): Target bottom-of-funnel keywords like [automatic cat laser toy] and \"interactive laser toy for indoor cats\".",
                    },
                    {
                        "zh": "✅ 必开 2 — Standard Shopping (标准购物广告)：直接展示产品图+价格，点击意图极高且 CPC 通常比搜索词便宜 30%–50%。",
                        "en": "✅ Pair with Standard Shopping: Shows product image + price upfront; high buyer intent with 30%–50% lower CPCs than text search.",
                    },
                    {
                        "zh": "🚫 为什么冷启动严禁开 Performance Max (PMax)？PMax 是全自动黑盒，在账户没有 30–50 个真实 Purchase 转化前，算法不知道谁是买家，会把预算大量浪费在低质 YouTube/Display 游戏应用展示和已有品牌词上！",
                        "en": "🚫 Why avoid Performance Max (PMax) in Cold Start? Without 30–50 historical purchases, PMax dumps budget into low-quality Display/YouTube placements and cannibalizes brand searches.",
                    },
                ],
            },
            {
                "id": "google_bidding",
                "tag": {"zh": "Bidding 出价策略", "en": "Bidding Strategy"},
                "tag_type": "info",
                "title": {
                    "zh": "选什么出价策略？✅ 前 15 单用 Maximize Clicks (设 CPC 上限) → 满 15 单切 Maximize Conversions",
                    "en": "Which Bidding Strategy? ✅ Maximize Clicks (with Max CPC Cap) -> Switch to Maximize Conversions after 15 sales",
                },
                "bullets": [
                    {
                        "zh": "阶段 1（0–15 单破冰期）：Bidding 选「Maximize Clicks (尽可能争取更多点击)」，并务必勾选「Set a maximum cost per click bid limit (设置最高 CPC 上限 = $1.50 ~ $2.50)」，防止单次点击被系统竞价到 $8–$15！",
                        "en": "Phase 1 (0–15 orders): Choose 'Maximize Clicks' and check 'Set a maximum CPC bid limit' ($1.50–$2.50) so Google never charges $10+ for a single click.",
                    },
                    {
                        "zh": "阶段 2（累积 15–30 单后）：Pixel 已有足够购买人群画像，此时将出价策略切换为「Maximize Conversions (尽可能提高转化次数)」或设定目标 ROAS (tROAS)。",
                        "en": "Phase 2 (After 15–30 orders): Switch bidding to 'Maximize Conversions' (or Target ROAS) once Google Ads has real buyer conversion signals.",
                    },
                ],
            },
            {
                "id": "google_traps",
                "tag": {"zh": "🛡️ 必关吞金开关", "en": "🛡️ Turn OFF Traps"},
                "tag_type": "fail",
                "title": {
                    "zh": "新手必关的 3 个默认“吞金开关” + 必加否定词 (Negative Keywords)",
                    "en": "3 Default Money-Trap Switches You MUST Turn OFF + Negative Keywords",
                },
                "bullets": [
                    {
                        "zh": "❌ 开关 1 — 取消勾选「Include Google Search Partners (搜索网络合作伙伴)」（防杂牌搜索站吃预算）。",
                        "en": "❌ Switch 1 — Uncheck 'Include Google Search Partners' under Networks.",
                    },
                    {
                        "zh": "❌ 开关 2 — 取消勾选「Include Google Display Network (展示广告网络)」（搜索广告里混入展示网盟会白烧钱）。",
                        "en": "❌ Switch 2 — Uncheck 'Include Google Display Network' inside Search campaigns.",
                    },
                    {
                        "zh": "❌ 开关 3 — 展开 Location Options (位置选项)，必须改为「Presence: People in or regularly in your targeted locations (所在地：位于或经常位于目标位置的人)」，严禁选默认的“位于目标位置或对其感兴趣的人”！",
                        "en": "❌ Switch 3 — Under Location Options, select 'Presence: People in or regularly in your targeted locations' (never leave it on 'Presence or interest').",
                    },
                    {
                        "zh": "🛡️ 必加否定词 (Negative Keywords)：建好广告后立即添加否定词：free, cheap, diy, amazon, walmart, temu, aliexpress, manual, repair, instructions, video（拦截白嫖党与找说明书的人）。",
                        "en": "🛡️ Add Day-1 Negative Keywords: Exclude 'free, cheap, diy, amazon, walmart, temu, aliexpress, manual, repair, video' to block non-buyers.",
                    },
                ],
            },
        ],
    },
    {
        "id": "meta_setup",
        "badge": {"zh": "🟧 Meta 抄作业设置", "en": "🟧 Meta Setup Blueprint"},
        "title": {
            "zh": "Meta (Facebook / Instagram) 冷启动零负担设置（ABO 测款结构、出价与通投设置）",
            "en": "Meta Cold-Start Setup (ABO Testing Structure, Bidding & Broad Targeting)",
        },
        "summary": {
            "zh": "核心原则：用 ABO 给每个痛点测试组公平预算，用通投 (Broad) 让视频画面自己找买家。",
            "en": "Core rule: Use ABO so every test angle gets fair spend, and use Broad targeting so creative hooks find your buyers.",
        },
        "cards": [
            {
                "id": "meta_campaign_type",
                "tag": {"zh": "Campaign & 预算", "en": "Campaign & Budget"},
                "tag_type": "pass",
                "title": {
                    "zh": "选什么类型？✅ 选 Sales (销量) + ABO (广告组层级预算) · 🚫 测款期别开 CBO / ASC",
                    "en": "Which Structure? ✅ Sales Objective + ABO (Ad Set Budget) · 🚫 Avoid CBO/ASC for Initial Testing",
                },
                "bullets": [
                    {
                        "zh": "✅ 营销目标 (Objective)：永远选「Sales (销量)」，不要选 Traffic (流量) 或 Engagement (互动)——选流量只会买来爱乱点但不买东西的“点击党”。",
                        "en": "✅ Campaign Objective: Always choose 'Sales' (never 'Traffic' or 'Engagement'—Traffic campaigns optimize for chronic clickers who never buy).",
                    },
                    {
                        "zh": "✅ 预算层级：关闭 Advantage+ Campaign Budget (CBO)，使用「ABO (Ad Set Budget，在广告组层级设日预算 $20–$30/组)」。每个广告组放 2–3 条同一痛点切角的视频/图文。",
                        "en": "✅ Budget Level: Turn OFF Advantage+ Campaign Budget (CBO) and use ABO ($20–$30/day per Ad Set), placing 2–3 creatives of the same pain-point angle inside each Ad Set.",
                    },
                    {
                        "zh": "🚫 为什么冷启动测款不用 CBO？CBO 会根据前 200 次曝光的表象点击率，把 85% 预算全倾斜给单一素材，导致其他潜力成单素材根本没跑够样本就被饿死！",
                        "en": "🚫 Why not CBO during testing? CBO prematurely funnels 80%+ of spend into whichever ad gets cheap early clicks, starving other creatives before they can prove conversion.",
                    },
                ],
            },
            {
                "id": "meta_bidding",
                "tag": {"zh": "Bidding & 优化事件", "en": "Bidding & Event"},
                "tag_type": "info",
                "title": {
                    "zh": "出价与转化事件：✅ Highest Volume (最高转化量) + Purchase (购物)",
                    "en": "Bidding & Conversion Event: ✅ Highest Volume (Lowest Cost) + Purchase",
                },
                "bullets": [
                    {
                        "zh": "✅ 出价策略 (Bid Strategy)：保持默认的「Highest Volume (最高转化量)」，冷启动期切勿设置 Cost Per Result Goal (Cost Cap)，否则在 Pixel 无历史数据时广告根本花不出钱。",
                        "en": "✅ Bid Strategy: Keep default 'Highest Volume' (Lowest Cost). Do not set a Cost Cap during Cold Start or delivery will stall completely.",
                    },
                    {
                        "zh": "✅ 优化转化事件 (Conversion Event)：首选「Purchase (购物)」。注：若日预算极小 (< $40/天) 且连续 3 天 0 单，可建一个辅助组优化「Add to Cart (加购)」快速积累 50 个漏斗信号，但主力出单仍以 Purchase 为准。",
                        "en": "✅ Conversion Event: Optimize for 'Purchase'. (If daily budget is <$40 and you have 0 sales after 3 days, you can briefly test 'Add to Cart' to warm up the pixel, then switch to 'Purchase'.)",
                    },
                    {
                        "zh": "✅ 归因窗口 (Attribution Setting)：保持标准的「7-day click or 1-day view (点击后 7 天或浏览后 1 天)」。",
                        "en": "✅ Attribution Window: Use standard '7-day click or 1-day view'.",
                    },
                ],
            },
            {
                "id": "meta_targeting",
                "tag": {"zh": "🛡️ 受众与版位", "en": "🛡️ Targeting & Placements"},
                "tag_type": "warn",
                "title": {
                    "zh": "受众与版位设置：✅ Broad 宽泛通投（靠素材筛人）+ 关闭 Audience Network",
                    "en": "Targeting & Placements: ✅ Broad Targeting (Let Creative Filter Buyers) + Turn OFF Audience Network",
                },
                "bullets": [
                    {
                        "zh": "✅ 受众设置：选目标投放国家（如美国 US）+ 年龄 21–65+，最多只加 1 个大类词（如 Cats 或 Dogs），甚至完全不填兴趣词（Broad 通投）。不要叠加 5–6 个窄兴趣词，否则 CPM 会飙升到 $50+！",
                        "en": "✅ Targeting: Set Country (e.g., US) + Age 21–65+ Broad (or at most 1 mega-interest like 'Cats' or 'Dogs'). Never stack narrow interests or your CPM will skyrocket.",
                    },
                    {
                        "zh": "❌ 必关版位：在 Placements 中取消勾选「Audience Network」（第三方小游戏激励广告误触极多），仅保留 Facebook & Instagram 的 Feeds、Reels 和 Stories。",
                        "en": "❌ Placements: Uncheck 'Audience Network' (high accidental clicks in mobile games). Keep Facebook & Instagram Feeds, Reels, and Stories.",
                    },
                ],
            },
        ],
    },
]

METRICS_GLOSSARY: list[dict[str, Any]] = [
    {
        "id": "m_cpm",
        "code": "CPM",
        "name": {"zh": "千次曝光成本 (Cost Per 1,000 Impressions)", "en": "CPM (Cost Per 1,000 Impressions)"},
        "healthy_range": {"zh": "$12 – $28 (北美电商大盘)", "en": "$12 – $28 (US DTC Benchmark)"},
        "plain_meaning": {
            "zh": "广告展示 1,000 次收你多少钱。代表你选的市场竞争有多激烈、以及平台觉得你的素材质量好不好。",
            "en": "How much the platform charges to show your ad 1,000 times. Reflects auction competition and creative quality.",
        },
        "if_abnormal": {
            "zh": "若 CPM > $38：说明受众圈得太窄（去掉多余兴趣词改用 Broad 通投），或视频前3秒完播率太差被系统惩罚。",
            "en": "If CPM > $38: Your audience is too narrow (switch to Broad targeting) or your ad engagement is too low.",
        },
    },
    {
        "id": "m_hook",
        "code": "Hook Rate",
        "name": {"zh": "3秒完播率 / 黄金前3秒截停率 (3s Views ÷ Impressions)", "en": "Hook Rate / Thumbstop Ratio (3s Views ÷ Impressions)"},
        "healthy_range": {"zh": "≥ 25% (优秀 ≥ 32%)", "en": "≥ 25% (Strong ≥ 32%)"},
        "plain_meaning": {
            "zh": "刷到你视频的人里，有多少比例停下来看了至少 3 秒。它是衡量视频开头吸引力的第一生死线。",
            "en": "Percentage of people scrolling the feed who stop to watch at least the first 3 seconds of your video.",
        },
        "if_abnormal": {
            "zh": "若 Hook Rate < 20%：无需重拍整条视频，只需把第 0–3 秒换成最具视觉冲击力的画面（如猫咪凌空扑激光点 + 大字痛点字幕）。",
            "en": "If Hook Rate < 20%: Keep the body of the video, but replace the first 3 seconds with a high-motion visual and bold pain-point caption.",
        },
    },
    {
        "id": "m_ctr",
        "code": "Outbound CTR",
        "name": {"zh": "链接点击率 / 出站点击率 (Link Clicks ÷ Impressions)", "en": "Outbound / Link CTR (Link Clicks ÷ Impressions)"},
        "healthy_range": {"zh": "Meta ≥ 1.2% · Google Search ≥ 3.5%", "en": "Meta ≥ 1.2% · Google Search ≥ 3.5%"},
        "plain_meaning": {
            "zh": "看完广告后真正点击链接跳往你网站的比例（注意看后台的 CTR (Link Click-Through Rate)，不要看含点赞评论的 CTR (All)）。",
            "en": "Percentage of impressions that clicked through to your website (always check 'CTR (Link)', not 'CTR (All)').",
        },
        "if_abnormal": {
            "zh": "若 Hook Rate 高但 CTR < 0.8%：说明视频看热闹的人多，但没讲清产品卖点或结尾缺少明确行动号召（如“立享85折+免邮，点击抢购”）。",
            "en": "If Hook is high but CTR < 0.8%: Viewers are entertained but not sold on the product benefit or Call-to-Action (CTA).",
        },
    },
    {
        "id": "m_cpc",
        "code": "CPC (Link)",
        "name": {"zh": "单次链接点击成本 (Spend ÷ Link Clicks)", "en": "CPC (Cost Per Link Click = Spend ÷ Link Clicks)"},
        "healthy_range": {"zh": "$0.70 – $1.80", "en": "$0.70 – $1.80"},
        "plain_meaning": {
            "zh": "每买一个真实访客进店花多少钱（公式上等于 CPM ÷ (1000 × CTR)）。",
            "en": "How much you pay for each visitor landing on your store (mathematically equals CPM ÷ (1000 × CTR)).",
        },
        "if_abnormal": {
            "zh": "若 CPC > $2.50：进店流量太贵！要么通过提高视频 CTR 把点击成本打下来，要么在 Google 中调低 Max CPC 上限。",
            "en": "If CPC > $2.50: Traffic is too expensive. Improve ad CTR or lower your Max CPC cap in Google Search.",
        },
    },
    {
        "id": "m_atc",
        "code": "ATC Rate",
        "name": {"zh": "落地页加购率 (Add to Carts ÷ Link Clicks)", "en": "ATC Rate (Add to Carts ÷ Link Clicks)"},
        "healthy_range": {"zh": "≥ 5.0% (优秀 ≥ 8.0%)", "en": "≥ 5.0% (Strong ≥ 8.0%)"},
        "plain_meaning": {
            "zh": "点进网站的人里有多少比例点了 Add to Cart。这是检验「落地页首屏、价格、评价」是否接得住广告流量的核心指标！",
            "en": "Percentage of ad clicks that add the product to cart. Directly measures whether your landing page fulfills the ad's promise.",
        },
        "if_abnormal": {
            "zh": "若 CTR ≥ 1.2% 但加购率 < 3.5%：千万别关这条好广告！问题出在网站：检查手机加载速度、首屏利益点标题、实拍评价以及是否有大体积 GIF 卡死。",
            "en": "If CTR ≥ 1.2% but ATC < 3.5%: Do NOT kill the ad! Fix your landing page above-the-fold headline, price anchor, reviews, or page speed.",
        },
    },
    {
        "id": "m_cvr",
        "code": "CVR",
        "name": {"zh": "点击购买转化率 (Purchases ÷ Link Clicks)", "en": "CVR (Conversion Rate = Purchases ÷ Link Clicks)"},
        "healthy_range": {"zh": "1.8% – 3.5%", "en": "1.8% – 3.5%"},
        "plain_meaning": {
            "zh": "每 100 个广告点击最终能成交几单。独立站中高客单价通常在 1.5%–3.5% 之间。",
            "en": "Out of 100 ad clicks, how many complete payment. Typical DTC e-commerce ranges from 1.5% to 3.5%.",
        },
        "if_abnormal": {
            "zh": "若加购率高 (≥ 6%) 但转化率 < 1.0%：说明客户在结账最后一步跑了！重点排查隐藏高额运费、不支持快捷支付 (Apple Pay/PayPal) 或折扣码失效。",
            "en": "If ATC ≥ 6% but CVR < 1.0%: Shoppers are abandoning at checkout. Check for surprise shipping fees, missing Apple Pay/PayPal, or broken promo codes.",
        },
    },
    {
        "id": "m_cpa",
        "code": "CPA",
        "name": {"zh": "单次获客/成单成本 (Spend ÷ Purchases)", "en": "CPA (Cost Per Acquisition = Spend ÷ Purchases)"},
        "healthy_range": {"zh": "必须 ≤ 保本 CPA (AOV × 毛利率)", "en": "Must be ≤ Breakeven CPA (AOV × Gross Margin)"},
        "plain_meaning": {
            "zh": "平均花多少广告费才能拿下一笔订单。只要 CPA 小于你的每单毛利（保本 CPA），这笔广告就在净赚现金。",
            "en": "Ad spend required to generate 1 order. Whenever CPA is below your gross profit per order (Breakeven CPA), you are profitable.",
        },
        "if_abnormal": {
            "zh": "若 CPA > 保本 CPA：可通过模块一公式拆解：要么优化素材降低 CPC，要么优化落地页提升 CVR，要么加 2x/3x 阶梯捆绑提高客单价 AOV。",
            "en": "If CPA > Breakeven CPA: Either lower CPC (better creative), raise CVR (better landing page), or raise AOV with 2x/3x quantity bundles.",
        },
    },
    {
        "id": "m_roas_mer",
        "code": "ROAS vs MER",
        "name": {"zh": "广告支出回报率 (ROAS) 与 全店真实盈亏比 (Blended MER)", "en": "Platform ROAS vs. Store-Wide Blended MER"},
        "healthy_range": {"zh": "必须 ≥ 保本 ROAS (1 ÷ 毛利率)", "en": "Must be ≥ Breakeven ROAS (1 ÷ Gross Margin)"},
        "plain_meaning": {
            "zh": "ROAS 是每花 $1 广告带来多少销售额；而 MER = Shopify 全店总净销售额 ÷ 所有平台总广告费。平台后台自报的 ROAS 往往有水分，真实赚钱看 MER！",
            "en": "ROAS is revenue per $1 of ad spend. Blended MER = Total Shopify Net Sales ÷ Total Ad Spend across all channels (the ultimate CFO truth).",
        },
        "if_abnormal": {
            "zh": "当冷启动跑满 14–30 天后，切勿只信广告后台虚高的自归因 ROAS，请进入 Step 2 (BudgetPilot) 用边际 mROAS 调仓。",
            "en": "Once you exit Cold Start (14–30 days), stop relying on inflated platform ROAS and move to Step 2 (BudgetPilot) for marginal mROAS allocation.",
        },
    },
]

GRADUATION_CHECKLIST: list[dict[str, Any]] = [
    {
        "id": "grad_days",
        "title": {
            "zh": "1. 累计连续投放满 14–30 天（覆盖完整工作日与周末转化周期）",
            "en": "1. Completed 14–30 days of continuous delivery (capturing weekday & weekend cycles)",
        },
        "detail": {
            "zh": "拥有足够的时间序列样本，使 Step 2 (BudgetPilot) 的几何 Adstock 滞后效应与 Hill 饱和曲线能够稳定拟合。",
            "en": "Provides enough daily time-series points for Step 2 BudgetPilot's geometric Adstock and Hill saturation curves.",
        },
    },
    {
        "id": "grad_orders",
        "title": {
            "zh": "2. Shopify 独立站累计真实成交 ≥ 30 单（Pixel 跨过冷启动盲区）",
            "en": "2. Accumulated ≥ 30 real Shopify orders (Pixel exited cold-start blindness)",
        },
        "detail": {
            "zh": "Meta 与 Google 的机器学习队列已识别出核心买家画像，且转化方差显著收敛。",
            "en": "Meta and Google algorithms have locked onto buyer demographics and conversion variance has stabilized.",
        },
    },
    {
        "id": "grad_winner",
        "title": {
            "zh": "3. 至少跑出 1–2 组 CPA ≤ 保本红线的胜出视频素材或预售软文",
            "en": "3. Identified at least 1–2 winning creatives/advertorials with CPA ≤ Breakeven",
        },
        "detail": {
            "zh": "已验证产品在冷流量下具备正毛利转化能力，可进入 Step 2 软文赛马矩阵进行放量。",
            "en": "Proves positive unit economics on cold traffic, ready for Step 2 Thompson Sampling scale-up.",
        },
    },
    {
        "id": "grad_search",
        "title": {
            "zh": "4. Google 搜索广告已跑通并记录下「预算流失展示份额 (Search Lost IS)」基准",
            "en": "4. Google Search campaign active with baseline 'Search Lost IS (budget)' recorded",
        },
        "detail": {
            "zh": "确保 Meta/TikTok 种草激发的溢出搜索需求能被 Google 搜索承接并纳入跨渠道预算分配。",
            "en": "Ensures spillover demand from social ads is captured and measurable in Step 2.",
        },
    },
]


def calculate_unit_economics(
    aov: float = 55.0,
    gross_margin_pct: float = 65.0,
    test_adsets: int = 4,
    google_promo_credit: float = 500.0,
) -> dict[str, Any]:
    """Compute breakeven CPA/ROAS, zero-sale stop-loss rules, and 14-day cold start budget plan."""
    aov = max(5.0, float(aov))
    margin_pct = min(95.0, max(10.0, float(gross_margin_pct)))
    margin = margin_pct / 100.0
    n_adsets = max(1, min(20, int(test_adsets)))

    breakeven_cpa = round(aov * margin, 2)
    cogs_per_order = round(aov - breakeven_cpa, 2)
    breakeven_roas = round(1.0 / margin, 2)

    # Zero-sale stop-loss thresholds grounded in Poisson conversion probability:
    # At 0.8x CPA spend, expected conversions at breakeven = 0.8 -> P(0 sales) = exp(-0.8) = 45% (too early to kill!)
    # At 1.5x CPA spend, expected conversions = 1.5 -> P(0 sales) = exp(-1.5) = 22.3% (soft stop-loss / check ATC)
    # At 2.3x CPA spend, expected conversions = 2.3 -> P(0 sales) = exp(-2.3) = 10.0% (90% confidence loser -> hard kill!)
    noise_hold_usd = round(breakeven_cpa * 0.8, 0)
    soft_kill_usd = round(breakeven_cpa * 1.5, 0)
    hard_kill_usd = round(breakeven_cpa * 2.2, 0)

    # Recommended daily budget per ABO test ad set so it reaches ~1.5x CPA within 3 days
    daily_per_adset = max(20.0, round((soft_kill_usd / 3.0) / 5.0) * 5.0)
    daily_meta_usd = round(daily_per_adset * n_adsets, 0)
    daily_google_usd = max(25.0, round((daily_meta_usd * 0.42) / 5.0) * 5.0)
    daily_total_usd = daily_meta_usd + daily_google_usd

    total_14d_usd = round(daily_total_usd * 14, 0)
    meta_14d_usd = round(daily_meta_usd * 14, 0)
    google_14d_usd = round(daily_google_usd * 14, 0)

    applied_credit = min(float(google_promo_credit), google_14d_usd)
    net_pocket_14d_usd = max(0.0, total_14d_usd - applied_credit)

    meta_share = round(daily_meta_usd / daily_total_usd, 2)
    google_share = round(1.0 - meta_share, 2)

    return {
        "inputs": {
            "aov": aov,
            "gross_margin_pct": margin_pct,
            "test_adsets": n_adsets,
            "google_promo_credit": google_promo_credit,
        },
        "breakeven_cpa": breakeven_cpa,
        "cogs_per_order": cogs_per_order,
        "breakeven_roas": breakeven_roas,
        "stop_loss": {
            "noise_hold_usd": noise_hold_usd,
            "soft_kill_usd": soft_kill_usd,
            "hard_kill_usd": hard_kill_usd,
        },
        "budget_plan": {
            "daily_per_adset_usd": daily_per_adset,
            "daily_meta_usd": daily_meta_usd,
            "daily_google_usd": daily_google_usd,
            "daily_total_usd": daily_total_usd,
            "total_14d_usd": total_14d_usd,
            "meta_14d_usd": meta_14d_usd,
            "google_14d_usd": google_14d_usd,
            "applied_google_credit_usd": applied_credit,
            "net_out_of_pocket_14d_usd": net_pocket_14d_usd,
            "meta_share": meta_share,
            "google_share": google_share,
        },
    }


def evaluate_early_metrics(
    raw_metrics: dict[str, float] | None = None,
    breakeven_cpa: float = 35.75,
    aov: float = 55.0,
) -> dict[str, Any]:
    """
    Evaluate early cold-start funnel numbers against DTC benchmarks and diagnose exactly
    which stage of the funnel (Creative Hook, Ad CTR, Landing Page ATC, or Checkout CVR) is healthy or leaking.
    """
    m = raw_metrics or {
        "spend": 240.0,
        "impressions": 10500,
        "views_3s": 2940,
        "link_clicks": 145,
        "add_to_carts": 9,
        "purchases": 3,
    }
    spend = max(0.0, float(m.get("spend", 0)))
    impr = max(1.0, float(m.get("impressions", 1)))
    views_3s = max(0.0, float(m.get("views_3s", 0)))
    clicks = max(0.0, float(m.get("link_clicks", 0)))
    atcs = max(0.0, float(m.get("add_to_carts", 0)))
    purchases = max(0.0, float(m.get("purchases", 0)))

    cpm = (spend / impr) * 1000.0 if impr > 0 else 0.0
    hook_rate = (views_3s / impr) if impr > 0 else 0.0
    ctr = (clicks / impr) if impr > 0 else 0.0
    cpc = (spend / clicks) if clicks > 0 else 0.0
    atc_rate = (atcs / clicks) if clicks > 0 else 0.0
    cvr = (purchases / clicks) if clicks > 0 else 0.0
    cpa = (spend / purchases) if purchases > 0 else None
    roas = ((purchases * aov) / spend) if spend > 0 else 0.0

    cards: list[dict[str, Any]] = []

    # 1. CPM
    cpm_status = "pass" if cpm <= 28.0 else ("warn" if cpm <= 38.0 else "fail")
    cards.append(
        {
            "id": "cpm",
            "code": "CPM",
            "label": {"zh": "千次曝光成本 (CPM)", "en": "CPM (Cost / 1k Impr.)"},
            "value_fmt": f"${cpm:.2f}",
            "benchmark": "$12 – $28",
            "status": cpm_status,
            "diagnosis": {
                "pass": {"zh": "流量曝光成本健康，受众宽度合适。", "en": "Healthy auction cost and audience size."},
                "warn": {"zh": "曝光成本略高，检查是否叠加了过多窄兴趣词。", "en": "Slightly high CPM; avoid narrow interest stacking."},
                "fail": {"zh": "CPM 过高 (>$38)！请改为 Broad 通投并提升视频前3秒完播率。", "en": "CPM too high (>$38)! Switch to Broad targeting and improve creative hook."},
            }[cpm_status],
        }
    )

    # 2. Hook Rate
    hook_status = "pass" if hook_rate >= 0.25 else ("warn" if hook_rate >= 0.19 else "fail")
    cards.append(
        {
            "id": "hook_rate",
            "code": "Hook Rate",
            "label": {"zh": "3秒完播率 (Hook Rate)", "en": "3s Hook Rate"},
            "value_fmt": f"{hook_rate * 100:.1f}%",
            "benchmark": "≥ 25.0%",
            "status": hook_status,
            "diagnosis": {
                "pass": {"zh": "黄金前 3 秒抓人能力优秀！", "en": "Strong 3-second thumbstop hook!"},
                "warn": {"zh": "前 3 秒吸引力中等，可测试更大字号的痛点字幕开头。", "en": "Moderate hook; test a bolder visual/caption in the first 3 seconds."},
                "fail": {"zh": "前 3 秒流失严重 (<19%)！用户直接划走，请立即更换视频开头画面。", "en": "Weak hook (<19%)! Scroll-past rate is too high; swap the first 3 seconds."},
            }[hook_status],
        }
    )

    # 3. Outbound CTR
    ctr_status = "pass" if ctr >= 0.012 else ("warn" if ctr >= 0.008 else "fail")
    cards.append(
        {
            "id": "ctr",
            "code": "Outbound CTR",
            "label": {"zh": "链接点击率 (Link CTR)", "en": "Outbound Link CTR"},
            "value_fmt": f"{ctr * 100:.2f}%",
            "benchmark": "≥ 1.20%",
            "status": ctr_status,
            "diagnosis": {
                "pass": {"zh": "广告种草与点击引导非常有力。", "en": "Strong ad desire and click-through intent."},
                "warn": {"zh": "点击率尚可，可在视频后半段强化痛点对比与限时折扣号召。", "en": "Acceptable CTR; strengthen product benefit & CTA in the second half."},
                "fail": {"zh": "出站点击率过低 (<0.8%)！观众只看不点，需在视频和文案中明确利益点与 CTA。", "en": "Low CTR (<0.8%)! Viewers watch but don't click; add a clear benefit & CTA."},
            }[ctr_status],
        }
    )

    # 4. CPC
    cpc_status = "pass" if (0 < cpc <= 1.85) else ("warn" if (0 < cpc <= 2.60) else "fail")
    cards.append(
        {
            "id": "cpc",
            "code": "CPC",
            "label": {"zh": "单次点击成本 (CPC)", "en": "Cost Per Click (CPC)"},
            "value_fmt": f"${cpc:.2f}" if clicks > 0 else "—",
            "benchmark": "$0.70 – $1.85",
            "status": cpc_status,
            "diagnosis": {
                "pass": {"zh": "进店流量成本控制良好。", "en": "Healthy visitor acquisition cost."},
                "warn": {"zh": "单次点击略贵，提升 CTR 可直接拉低 CPC。", "en": "Slightly high CPC; boosting CTR will lower CPC."},
                "fail": {"zh": "点击成本过高 (>$2.60)！会严重挤压后端转化容错空间。", "en": "CPC too high (>$2.60)! Leaves very little room for checkout conversion."},
            }[cpc_status],
        }
    )

    # 5. ATC Rate
    atc_status = "pass" if atc_rate >= 0.05 else ("warn" if atc_rate >= 0.032 else "fail")
    cards.append(
        {
            "id": "atc_rate",
            "code": "ATC Rate",
            "label": {"zh": "落地页加购率 (ATC %)", "en": "Add-to-Cart Rate"},
            "value_fmt": f"{atc_rate * 100:.1f}%",
            "benchmark": "≥ 5.0%",
            "status": atc_status,
            "diagnosis": {
                "pass": {"zh": "落地页首屏与价格锚点承接良好！", "en": "Landing page above-the-fold and pricing convert clicks well!"},
                "warn": {"zh": "加购率偏弱 (3.2%–5%)，建议强化首屏星级好评与 2x 包邮套装。", "en": "Below-target ATC%; highlight star reviews and 2x free-shipping bundle."},
                "fail": {"zh": "落地页严重漏水 (<3.2%)！客户点进网站却不加购，请回查 Step 0 落地页速度与首屏要素，不要错怪广告！", "en": "Landing page leak (<3.2%)! Visitors click the ad but bounce on page—fix LP speed, price anchor, and trust badges."},
            }[atc_status],
        }
    )

    # 6. CVR
    cvr_status = "pass" if cvr >= 0.018 else ("warn" if cvr >= 0.01 else "fail")
    cards.append(
        {
            "id": "cvr",
            "code": "CVR",
            "label": {"zh": "点击购买转化率 (CVR)", "en": "Purchase CVR"},
            "value_fmt": f"{cvr * 100:.2f}%",
            "benchmark": "1.8% – 3.5%",
            "status": cvr_status,
            "diagnosis": {
                "pass": {"zh": "网站结账转化链路顺畅！", "en": "Strong checkout conversion rate!"},
                "warn": {"zh": "转化率处于临界区，检查侧滑购物车与免邮门槛提示。", "en": "Borderline CVR; check slide-out cart drawer and shipping threshold."},
                "fail": {"zh": "加购后未成交或转化极低 (<1%)！请检查结账页是否弹出高额运费或支付报错。", "en": "Low CVR (<1%)! Check if surprise shipping rates or payment friction block buyers at checkout."},
            }[cvr_status],
        }
    )

    # 7. CPA vs Breakeven
    if cpa is not None:
        cpa_status = "pass" if cpa <= breakeven_cpa else ("warn" if cpa <= breakeven_cpa * 1.25 else "fail")
        cpa_fmt = f"${cpa:.2f} (ROAS {roas:.2f}x)"
        cpa_diag = {
            "pass": {
                "zh": f"实付 CPA (${cpa:.2f}) 低于保本线 (${breakeven_cpa:.2f})，单单净赚毛利！",
                "en": f"Actual CPA (${cpa:.2f}) beats Breakeven (${breakeven_cpa:.2f})—profitable unit economics!",
            },
            "warn": {
                "zh": f"实付 CPA (${cpa:.2f}) 略高于保本线 (${breakeven_cpa:.2f})，可通过 2x 捆绑提升 AOV 或弃购邮件挽回。",
                "en": f"CPA (${cpa:.2f}) is slightly above Breakeven (${breakeven_cpa:.2f}); use bundles & cart recovery emails.",
            },
            "fail": {
                "zh": f"实付 CPA (${cpa:.2f}) 显著高于保本线 (${breakeven_cpa:.2f})，请优先修复上方标红的漏斗环节。",
                "en": f"CPA (${cpa:.2f}) exceeds Breakeven (${breakeven_cpa:.2f}); fix the red bottleneck stage above first.",
            },
        }[cpa_status]
    else:
        cpa_status = "warn" if spend < breakeven_cpa * 1.5 else "fail"
        cpa_fmt = f"0 单 (已花 ${spend:.0f})"
        cpa_diag = (
            {
                "zh": f"当前 0 单，但花费 (${spend:.0f}) 尚未触及 1.5x 止损红线 (${breakeven_cpa * 1.5:.0f})，若前链路指标正常请继续观察。",
                "en": f"0 orders so far, but spend (${spend:.0f}) is below the 1.5x stop-loss line (${breakeven_cpa * 1.5:.0f}).",
            }
            if cpa_status == "warn"
            else {
                "zh": f"已花 ${spend:.0f} 仍为 0 单（已超止损红线），请立即关停低效素材或排查结账故障！",
                "en": f"Spent ${spend:.0f} with 0 sales (past stop-loss threshold)—pause losing ads or check checkout!",
            }
        )

    cards.append(
        {
            "id": "cpa",
            "code": "Actual CPA",
            "label": {"zh": "实付获客成本 (CPA vs 保本线)", "en": "Actual CPA vs. Breakeven"},
            "value_fmt": cpa_fmt,
            "benchmark": f"≤ ${breakeven_cpa:.2f}",
            "status": cpa_status,
            "diagnosis": cpa_diag,
        }
    )

    return {
        "inputs": {
            "spend": spend,
            "impressions": int(impr),
            "views_3s": int(views_3s),
            "link_clicks": int(clicks),
            "add_to_carts": int(atcs),
            "purchases": int(purchases),
        },
        "cards": cards,
    }


def get_coldstart_state(
    aov: float = 55.0,
    gross_margin_pct: float = 65.0,
    test_adsets: int = 4,
    google_promo_credit: float = 500.0,
    early_metrics: dict[str, float] | None = None,
    graduation_checks: dict[str, bool] | None = None,
) -> dict[str, Any]:
    """Assemble full Step 1 Cold Start payload."""
    calc = calculate_unit_economics(aov, gross_margin_pct, test_adsets, google_promo_credit)
    monitor = evaluate_early_metrics(early_metrics, breakeven_cpa=calc["breakeven_cpa"], aov=calc["inputs"]["aov"])

    grad_checks = graduation_checks or {
        "grad_days": False,
        "grad_orders": False,
        "grad_winner": False,
        "grad_search": False,
    }
    grad_items = []
    passed_count = 0
    for g in GRADUATION_CHECKLIST:
        checked = bool(grad_checks.get(g["id"], False))
        if checked:
            passed_count += 1
        grad_items.append({**g, "checked": checked})

    return {
        "calculator": calc,
        "playbook": SETUP_PLAYBOOK,
        "monitor": monitor,
        "glossary": METRICS_GLOSSARY,
        "graduation": {
            "passed_count": passed_count,
            "total_count": len(grad_items),
            "progress_pct": round((passed_count / len(grad_items)) * 100, 0),
            "ready_for_step2": passed_count == len(grad_items),
            "items": grad_items,
        },
    }

