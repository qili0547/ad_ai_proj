"""
Automated external website scanner for Step 0: Ads Readiness Health Check.
Inspects a store / product landing page URL for all externally verifiable items:
  1. trst_https_ssl        - HTTPS reachability & valid SSL/TLS certificate
  2. trst_legal_pages      - Footer Privacy, Terms, Refund/Return, Shipping policy links & HTTP status
  3. trst_contact_page     - Contact Us page reachability + email, form, and address/phone signals
  4. trst_no_placeholders  - No 'Lorem ipsum', 'Talk about your brand', facebook.com/shopify, or 404 footer links
  5. trst_favicon          - Custom Favicon link & reachability
  6. trk_pixels_present    - Meta Pixel (fbq/fbevents.js), TikTok Pixel (ttq), Google Ads/GA4/GTM tags
  7. mob_heavy_gif         - Detects oversized .gif files (>2MB) vs <video autoplay loop muted playsinline>
  8. trk_utm_persistence   - Verifies ?utm_source=test&fbclid=test123&ttclid=test456&gclid=test789 survive redirects
  9. trst_dns_email        - Queries DNS TXT records for SPF (v=spf1) and DMARC (_dmarc, v=DMARC1)
Also extracts helpful HTML hints to assist advertiser manual verification items.
"""
from __future__ import annotations

import asyncio
import re
import time
from typing import Any
from urllib.parse import parse_qs, urlencode, urljoin, urlparse, urlunparse

import dns.resolver
import httpx
from bs4 import BeautifulSoup

from .checklist import evaluate_report

USER_AGENT = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1 "
    "(BudgetPilot-HealthCheck/1.0)"
)

TEST_QUERY_PARAMS = {
    "utm_source": "test",
    "fbclid": "test123",
    "ttclid": "test456",
    "gclid": "test789",
}

PLACEHOLDER_PATTERNS = [
    (r"lorem\s+ipsum", "Lorem ipsum placeholder text"),
    (r"talk\s+about\s+your\s+brand", "'Talk about your brand' default Shopify theme text"),
    (r"share\s+information\s+about\s+your\s+brand", "Default Shopify theme brand blurb"),
    (r"your\s+store\s+name", "'Your store name' placeholder"),
    (r"example\.com", "example.com placeholder link/email"),
]

DEFAULT_SOCIAL_PATTERNS = [
    r"facebook\.com/shopify",
    r"instagram\.com/shopify",
    r"twitter\.com/shopify",
    r"x\.com/shopify",
    r"tiktok\.com/@shopify",
    r"pinterest\.com/shopify",
]


def normalize_url(raw_url: str) -> str:
    url = (raw_url or "").strip()
    if not url:
        raise ValueError("URL cannot be empty")
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


def extract_root_domain(hostname: str) -> str:
    host = (hostname or "").lower().strip(".")
    if host.startswith("www."):
        host = host[4:]
    parts = host.split(".")
    if len(parts) > 2 and parts[-2] in {"co", "com", "org", "net", "gov", "edu"} and len(parts[-1]) == 2:
        return ".".join(parts[-3:])
    if len(parts) > 2:
        return ".".join(parts[-2:])
    return host


def _append_query_params(url: str, extra: dict[str, str]) -> str:
    parsed = urlparse(url)
    qs = parse_qs(parsed.query, keep_blank_values=True)
    for k, v in extra.items():
        qs[k] = [v]
    new_query = urlencode(qs, doseq=True)
    return urlunparse(parsed._replace(query=new_query))


def _check_dns_spf_dmarc(hostname: str) -> dict[str, Any]:
    """Query SPF and DMARC TXT records for the root domain."""
    root = extract_root_domain(hostname)
    if not root or root in {"localhost", "127.0.0.1"}:
        return {
            "status": "warn",
            "score_ratio": 0.5,
            "evidence": {
                "en": f"Local/test host ({root}); DNS SPF/DMARC lookup skipped.",
                "zh": f"本地或测试域名 ({root})，已跳过公网 DNS SPF/DMARC 查询。",
            },
            "details": [],
        }

    resolver = dns.resolver.Resolver()
    resolver.timeout = 3.0
    resolver.lifetime = 3.5

    spf_record = None
    dmarc_record = None

    try:
        answers = resolver.resolve(root, "TXT")
        for rdata in answers:
            txt = "".join(s.decode("utf-8", errors="ignore") if isinstance(s, bytes) else str(s) for s in rdata.strings)
            if "v=spf1" in txt.lower():
                spf_record = txt
                break
    except Exception:
        spf_record = None

    try:
        answers = resolver.resolve(f"_dmarc.{root}", "TXT")
        for rdata in answers:
            txt = "".join(s.decode("utf-8", errors="ignore") if isinstance(s, bytes) else str(s) for s in rdata.strings)
            if "v=dmarc1" in txt.lower():
                dmarc_record = txt
                break
    except Exception:
        dmarc_record = None

    if spf_record and dmarc_record:
        return {
            "status": "pass",
            "score_ratio": 1.0,
            "evidence": {
                "en": f"Both SPF and DMARC records verified on {root}.",
                "zh": f"域名 {root} 已同时配置有效的 SPF 与 DMARC 记录。",
            },
            "details": [f"SPF: {spf_record[:90]}", f"DMARC: {dmarc_record[:90]}"],
        }
    elif spf_record or dmarc_record:
        found = "SPF" if spf_record else "DMARC"
        missing = "DMARC (_dmarc)" if spf_record else "SPF (v=spf1)"
        return {
            "status": "warn",
            "score_ratio": 0.5,
            "evidence": {
                "en": f"{found} record found on {root}, but {missing} is missing (risk of emails landing in Spam).",
                "zh": f"域名 {root} 已配置 {found}，但缺少 {missing} 记录（弃购/订单邮件易进垃圾箱）。",
            },
            "details": [f"SPF: {spf_record or 'MISSING'}", f"DMARC: {dmarc_record or 'MISSING'}"],
        }
    else:
        return {
            "status": "fail",
            "score_ratio": 0.0,
            "evidence": {
                "en": f"Neither SPF nor DMARC TXT records found on {root}.",
                "zh": f"域名 {root} 未检测到 SPF 与 DMARC 记录，自动邮件极易进入垃圾箱。",
            },
            "details": [f"Domain checked: {root}"],
        }


async def _head_or_get_status(client: httpx.AsyncClient, url: str) -> tuple[int, dict[str, str]]:
    try:
        resp = await client.head(url, follow_redirects=True, timeout=6.0)
        if resp.status_code == 405 or resp.status_code >= 400:
            resp = await client.get(url, follow_redirects=True, timeout=6.0)
        return resp.status_code, {k.lower(): v for k, v in resp.headers.items()}
    except Exception:
        return 0, {}


async def scan_store(
    raw_url: str,
    manual_checks: dict[str, bool] | None = None,
    transport: httpx.AsyncBaseTransport | None = None,
    dns_override: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """
    Perform an automated external health check scan on raw_url and combine with manual_checks.
    Supports custom httpx transport & dns_override for deterministic unit testing.
    """
    t0 = time.perf_counter()
    url = normalize_url(raw_url)
    parsed_init = urlparse(url)
    hostname = parsed_init.hostname or ""

    client_kwargs: dict[str, Any] = {
        "headers": {"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml"},
        "follow_redirects": True,
        "timeout": 10.0,
    }
    if transport is not None:
        client_kwargs["transport"] = transport

    auto_results: dict[str, dict[str, Any]] = {}
    manual_hints: dict[str, dict[str, Any]] = {}

    async with httpx.AsyncClient(**client_kwargs) as client:
        # 1. Fetch main page + measure TTFB
        try:
            req_start = time.perf_counter()
            resp = await client.get(url)
            ttfb_ms = int((time.perf_counter() - req_start) * 1000)
            final_url = str(resp.url)
            final_parsed = urlparse(final_url)
            html = resp.text or ""
            status_code = resp.status_code
        except Exception as exc:
            # If site is completely unreachable, mark all auto checks as failed with clear diagnostics
            err_msg = str(exc)
            for iid in (
                "trst_https_ssl",
                "trk_pixels_present",
                "trk_utm_persistence",
                "mob_heavy_gif",
                "trst_legal_pages",
                "trst_contact_page",
                "trst_no_placeholders",
                "trst_favicon",
                "trst_dns_email",
            ):
                auto_results[iid] = {
                    "status": "fail",
                    "score_ratio": 0.0,
                    "evidence": {
                        "en": f"Could not connect to {url}: {err_msg}",
                        "zh": f"无法连接至网站 {url}：{err_msg}",
                    },
                    "details": [],
                }
            return evaluate_report(
                url=url,
                auto_results=auto_results,
                manual_checks=manual_checks,
                manual_hints={},
                scan_meta={"reachable": False, "error": err_msg, "elapsed_sec": round(time.perf_counter() - t0, 2)},
            )

        # --- Check 1: HTTPS / SSL (trst_https_ssl) ---
        is_https = final_parsed.scheme == "https"
        if is_https and 200 <= status_code < 400:
            auto_results["trst_https_ssl"] = {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": f"Valid HTTPS connection established ({final_url}, HTTP {status_code}).",
                    "zh": f"HTTPS 加密连接正常（{final_url}，状态码 {status_code}）。",
                },
                "details": [f"Final URL: {final_url}"],
            }
        else:
            auto_results["trst_https_ssl"] = {
                "status": "fail",
                "score_ratio": 0.0,
                "evidence": {
                    "en": f"Insecure scheme ({final_parsed.scheme}://) or HTTP error ({status_code}).",
                    "zh": f"未启用安全的 HTTPS 协议（当前为 {final_parsed.scheme}://）或状态码异常 ({status_code})。",
                },
                "details": [f"Final URL: {final_url}", f"HTTP Status: {status_code}"],
            }

        # --- Check 2: UTM & Click ID Persistence (trk_utm_persistence) ---
        test_utm_url = _append_query_params(url, TEST_QUERY_PARAMS)
        try:
            utm_resp = await client.get(test_utm_url)
            landed_qs = parse_qs(urlparse(str(utm_resp.url)).query)
            kept = [k for k, v in TEST_QUERY_PARAMS.items() if landed_qs.get(k) == [v]]
            dropped = [k for k in TEST_QUERY_PARAMS if k not in kept]
            if not dropped:
                auto_results["trk_utm_persistence"] = {
                    "status": "pass",
                    "score_ratio": 1.0,
                    "evidence": {
                        "en": "All 4 tracking parameters (utm_source, fbclid, ttclid, gclid) survived redirects.",
                        "zh": "全部 4 个追踪参数（utm_source, fbclid, ttclid, gclid）在重定向后完整保留。",
                    },
                    "details": [f"Tested URL: {test_utm_url}", f"Landed URL: {utm_resp.url}"],
                }
            elif kept:
                auto_results["trk_utm_persistence"] = {
                    "status": "warn",
                    "score_ratio": len(kept) / 4.0,
                    "evidence": {
                        "en": f"Redirect stripped {', '.join(dropped)} (kept: {', '.join(kept)}).",
                        "zh": f"跳转过程中丢失了参数：{', '.join(dropped)}（仅保留：{', '.join(kept)}）。",
                    },
                    "details": [f"Landed URL: {utm_resp.url}"],
                }
            else:
                auto_results["trk_utm_persistence"] = {
                    "status": "fail",
                    "score_ratio": 0.0,
                    "evidence": {
                        "en": f"All tracking parameters (utm_source, fbclid, ttclid, gclid) were stripped during redirect to {utm_resp.url}!",
                        "zh": f"严重问题：跳转到 {utm_resp.url} 后所有广告追踪参数 (utm_source/fbclid/ttclid/gclid) 均被剥离丢失！",
                    },
                    "details": [f"Tested: {test_utm_url}", f"Landed: {utm_resp.url}"],
                }
        except Exception as exc:
            auto_results["trk_utm_persistence"] = {
                "status": "warn",
                "score_ratio": 0.5,
                "evidence": {
                    "en": f"Could not complete UTM redirect test: {exc}",
                    "zh": f"UTM 跳转测试异常：{exc}",
                },
                "details": [],
            }

        soup = BeautifulSoup(html, "html.parser")
        lower_html = html.lower()
        visible_text = soup.get_text(" ", strip=True)
        lower_text = visible_text.lower()

        # --- Check 3: Ad Pixels Present (trk_pixels_present) ---
        has_meta = any(
            pat in lower_html
            for pat in ("connect.facebook.net", "fbevents.js", "fbq(", "facebook-jssdk", "shopify.analytics")
        ) and ("fbq(" in lower_html or "fbevents.js" in lower_html or "facebook_pixel" in lower_html)
        has_tiktok = any(pat in lower_html for pat in ("analytics.tiktok.com", "ttq.load", "ttq.page", "tiktok_pixel"))
        has_google = any(
            pat in lower_html
            for pat in ("googletagmanager.com/gtag/js", "googletagmanager.com/gtm.js", "gtag(", "aw-", "gtm-")
        )

        detected_pixels = []
        if has_meta:
            detected_pixels.append("Meta Pixel")
        if has_tiktok:
            detected_pixels.append("TikTok Pixel")
        if has_google:
            detected_pixels.append("Google (Ads/GA4/GTM)")

        if len(detected_pixels) >= 2:
            auto_results["trk_pixels_present"] = {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": f"Detected client tracking tags: {', '.join(detected_pixels)}.",
                    "zh": f"已检测到广告追踪代码：{', '.join(detected_pixels)}。",
                },
                "details": detected_pixels,
            }
        elif len(detected_pixels) == 1:
            missing_px = [p for p in ("Meta Pixel", "TikTok Pixel", "Google Tag") if not any(p.split()[0] in d for d in detected_pixels)]
            auto_results["trk_pixels_present"] = {
                "status": "warn",
                "score_ratio": 0.5,
                "evidence": {
                    "en": f"Only {detected_pixels[0]} detected; missing {', '.join(missing_px)}.",
                    "zh": f"仅检测到 {detected_pixels[0]}，尚未检测到 {', '.join(missing_px)}。",
                },
                "details": detected_pixels,
            }
        else:
            auto_results["trk_pixels_present"] = {
                "status": "fail",
                "score_ratio": 0.0,
                "evidence": {
                    "en": "No Meta Pixel, TikTok Pixel, or Google gtag/GTM detected in page HTML.",
                    "zh": "页面源码中未检测到任何 Meta Pixel、TikTok Pixel 或 Google (gtag/GTM) 追踪代码！",
                },
                "details": [],
            }

        # --- Check 4: Heavy GIFs vs Compressed Video (mob_heavy_gif) ---
        gif_urls: list[str] = []
        for img in soup.find_all(["img", "source"]):
            for attr in ("src", "data-src", "srcset"):
                val = img.get(attr, "")
                if ".gif" in val.lower():
                    first_url = val.split(",")[0].strip().split(" ")[0]
                    full_gif = urljoin(final_url, first_url)
                    if full_gif not in gif_urls:
                        gif_urls.append(full_gif)

        videos = soup.find_all("video")
        optimized_videos = 0
        for v in videos:
            if v.has_attr("playsinline") or v.has_attr("webkit-playsinline") or v.has_attr("muted"):
                optimized_videos += 1

        heavy_gifs: list[str] = []
        warn_gifs: list[str] = []
        for g_url in gif_urls[:6]:
            st, hdrs = await _head_or_get_status(client, g_url)
            clen = int(hdrs.get("content-length", "0") or 0)
            mb = clen / (1024 * 1024)
            if mb >= 5.0:
                heavy_gifs.append(f"{g_url.split('/')[-1].split('?')[0]} ({mb:.1f} MB)")
            elif mb >= 2.0:
                warn_gifs.append(f"{g_url.split('/')[-1].split('?')[0]} ({mb:.1f} MB)")

        if heavy_gifs:
            auto_results["mob_heavy_gif"] = {
                "status": "fail",
                "score_ratio": 0.0,
                "evidence": {
                    "en": f"Found {len(heavy_gifs)} oversized GIF(s) > 5MB ({', '.join(heavy_gifs)}) that will freeze mobile in-app browsers.",
                    "zh": f"检测到 {len(heavy_gifs)} 个超过 5MB 的大体积 GIF（{', '.join(heavy_gifs)}），在移动蜂窝网络下会导致应用内浏览器卡死！",
                },
                "details": heavy_gifs,
            }
        elif warn_gifs:
            auto_results["mob_heavy_gif"] = {
                "status": "warn",
                "score_ratio": 0.5,
                "evidence": {
                    "en": f"Found GIF(s) between 2MB–5MB ({', '.join(warn_gifs)}). Convert to <video playsinline> MP4/WebM.",
                    "zh": f"检测到 2MB–5MB 的较大 GIF（{', '.join(warn_gifs)}），建议压缩为 <video playsinline> MP4/WebM。",
                },
                "details": warn_gifs,
            }
        else:
            vid_note_en = f"{len(videos)} <video> tag(s) found ({optimized_videos} with mobile playsinline/muted)." if videos else "No heavy GIFs detected."
            vid_note_zh = f"未发现大体积 GIF，且检测到 {len(videos)} 个 <video> 标签（{optimized_videos} 个已配置 playsinline/muted）。" if videos else "未发现超过 2MB 的笨重 GIF 文件。"
            auto_results["mob_heavy_gif"] = {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {"en": vid_note_en, "zh": vid_note_zh},
                "details": [f"GIFs checked: {len(gif_urls)}", f"Videos found: {len(videos)}"],
            }

        # --- Collect All Links for Legal, Contact & Placeholder Checks ---
        all_anchors = soup.find_all("a", href=True)
        policy_Patterns = {
            "Privacy Policy": (r"privacy", r"隐私"),
            "Terms of Service": (r"terms", r"tos", r"服务条款", r"使用条款"),
            "Refund / Return Policy": (r"refund", r"return", r"退款", r"退货"),
            "Shipping Policy": (r"shipping", r"delivery", r"物流", r"配送", r"运费"),
        }
        found_policies: dict[str, str] = {}
        contact_link: str | None = None
        default_social_hits: list[str] = []

        for a in all_anchors:
            href = (a.get("href") or "").strip()
            text = (a.get_text(" ", strip=True) or "").strip()
            combined = f"{href} {text}".lower()

            for p_name, pats in policy_Patterns.items():
                if p_name not in found_policies and any(re.search(p, combined) for p in pats):
                    found_policies[p_name] = urljoin(final_url, href)

            if not contact_link and any(re.search(p, combined) for p in (r"contact", r"联系我们", r"联系客服", r"support")):
                if not href.startswith("mailto:") and not href.startswith("tel:"):
                    contact_link = urljoin(final_url, href)

            for s_pat in DEFAULT_SOCIAL_PATTERNS:
                if re.search(s_pat, href.lower()):
                    default_social_hits.append(href)

        # --- Check 5: Footer Legal Policy Pages (trst_legal_pages) ---
        broken_policies: list[str] = []
        verified_policies: list[str] = []
        for p_name, p_url in found_policies.items():
            st, _ = await _head_or_get_status(client, p_url)
            if 200 <= st < 400:
                verified_policies.append(p_name)
            else:
                broken_policies.append(f"{p_name} (HTTP {st or 'ERR'})")

        missing_policies = [p for p in policy_Patterns if p not in found_policies]
        if len(verified_policies) == 4:
            auto_results["trst_legal_pages"] = {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "All 4 legal pages (Privacy, Terms, Refund, Shipping) are linked and return HTTP 200.",
                    "zh": "页脚 4 大法律政策页面（隐私、服务条款、退款、物流政策）均已链接且可正常访问。",
                },
                "details": verified_policies,
            }
        elif len(verified_policies) >= 2:
            issues = missing_policies + broken_policies
            auto_results["trst_legal_pages"] = {
                "status": "warn",
                "score_ratio": len(verified_policies) / 4.0,
                "evidence": {
                    "en": f"Found {len(verified_policies)}/4 legal pages; missing or broken: {', '.join(issues)}.",
                    "zh": f"已检测到 {len(verified_policies)}/4 项法律条款，缺失或无法访问：{', '.join(issues)}。",
                },
                "details": [f"Verified: {', '.join(verified_policies)}", f"Issues: {', '.join(issues)}"],
            }
        else:
            issues = missing_policies + broken_policies
            auto_results["trst_legal_pages"] = {
                "status": "fail",
                "score_ratio": len(verified_policies) / 4.0,
                "evidence": {
                    "en": f"Missing critical footer policy links ({', '.join(issues)}). High risk of Meta/GMC account suspension!",
                    "zh": f"页脚缺失关键法律条款链接（{', '.join(issues)}），极易触发 Google Merchant Center 与 Meta 机器审核封户！",
                },
                "details": issues,
            }

        # --- Check 6: Contact Us Page & Multiple Contact Methods (trst_contact_page) ---
        contact_text = lower_text
        contact_html = lower_html
        contact_status_ok = False
        if contact_link:
            try:
                c_resp = await client.get(contact_link, timeout=6.0)
                if 200 <= c_resp.status_code < 400:
                    contact_status_ok = True
                    contact_html += "\n" + (c_resp.text or "").lower()
                    contact_text += "\n" + BeautifulSoup(c_resp.text or "", "html.parser").get_text(" ", strip=True).lower()
            except Exception:
                contact_status_ok = False

        emails = set(re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", contact_text))
        emails = {e for e in emails if not e.endswith((".png", ".jpg", ".webp", ".svg", "example.com", "yourdomain.com", "sentry.io"))}
        has_form = "<form" in contact_html and ("contact" in contact_html or "email" in contact_html or "message" in contact_html)
        has_phone_or_addr = bool(
            re.search(r"(\+\d{1,3}[\s.-]?\(?\d{2,4}\)?[\s.-]?\d{3,4}[\s.-]?\d{3,4})|(address|suite|street|avenue|road|blvd|地址|电话|tel:)", contact_text)
        )

        contact_methods = []
        if emails:
            contact_methods.append(f"Email ({next(iter(emails))})")
        if has_form:
            contact_methods.append("Contact Form")
        if has_phone_or_addr:
            contact_methods.append("Address/Phone")

        if (contact_status_ok or len(contact_methods) >= 2) and len(contact_methods) >= 2:
            auto_results["trst_contact_page"] = {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": f"Contact information verified ({', '.join(contact_methods)}).",
                    "zh": f"“联系我们”及多种联系方式已验证通过（{', '.join(contact_methods)}）。",
                },
                "details": ([f"Contact URL: {contact_link}"] if contact_link else []) + contact_methods,
            }
        elif contact_link or contact_methods:
            auto_results["trst_contact_page"] = {
                "status": "warn",
                "score_ratio": 0.5,
                "evidence": {
                    "en": f"Partial contact info found ({', '.join(contact_methods) or 'Contact link only'}). Add branded email + form + address/phone for GMC compliance.",
                    "zh": f"联系方式不完整（当前仅检测到：{', '.join(contact_methods) or '联系链接'}），建议补齐品牌邮箱 + 表单 + 营业地址/电话。",
                },
                "details": contact_methods,
            }
        else:
            auto_results["trst_contact_page"] = {
                "status": "fail",
                "score_ratio": 0.0,
                "evidence": {
                    "en": "No 'Contact Us' page link or customer support email/form found.",
                    "zh": "未检测到“联系我们 (Contact Us)”页面链接或客服邮箱/联系表单。",
                },
                "details": [],
            }

        # --- Check 7: Zero Placeholders or Dead Links (trst_no_placeholders) ---
        placeholder_hits: list[str] = []
        for pat, desc in PLACEHOLDER_PATTERNS:
            if re.search(pat, lower_text):
                placeholder_hits.append(desc)
        for s_hit in set(default_social_hits):
            placeholder_hits.append(f"Unconfigured social link ({s_hit})")

        if not placeholder_hits and not broken_policies:
            auto_results["trst_no_placeholders"] = {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "No 'Lorem ipsum', default Shopify theme text, or broken policy/social links found.",
                    "zh": "未发现 Lorem ipsum 测试文案、默认模板文案或指向 facebook.com/shopify 的死链。",
                },
                "details": [],
            }
        else:
            all_bad = placeholder_hits + [f"Broken link: {b}" for b in broken_policies]
            auto_results["trst_no_placeholders"] = {
                "status": "fail",
                "score_ratio": 0.0,
                "evidence": {
                    "en": f"Detected {len(all_bad)} placeholder or broken link issue(s): {'; '.join(all_bad)}.",
                    "zh": f"检测到 {len(all_bad)} 处模板残留文案或死链问题：{'; '.join(all_bad)}。",
                },
                "details": all_bad,
            }

        # --- Check 8: Custom Favicon (trst_favicon) ---
        icon_tag = soup.find("link", rel=lambda r: r and any("icon" in x.lower() for x in (r if isinstance(r, list) else [r])))
        icon_href = icon_tag.get("href") if icon_tag else None
        if icon_href and not icon_href.strip().startswith("data:,"):
            icon_url = urljoin(final_url, icon_href)
            st, _ = await _head_or_get_status(client, icon_url)
            if 200 <= st < 400:
                auto_results["trst_favicon"] = {
                    "status": "pass",
                    "score_ratio": 1.0,
                    "evidence": {
                        "en": f"Custom Favicon configured and reachable ({icon_url}).",
                        "zh": f"已配置自定义品牌网站图标 Favicon（{icon_url}）。",
                    },
                    "details": [icon_url],
                }
            else:
                auto_results["trst_favicon"] = {
                    "status": "fail",
                    "score_ratio": 0.0,
                    "evidence": {
                        "en": f"Favicon tag points to an unreachable file ({icon_url}, HTTP {st}).",
                        "zh": f"Favicon 图标链接无法访问（{icon_url}，状态码 {st}）。",
                    },
                    "details": [icon_url],
                }
        else:
            # Fallback check /favicon.ico
            fav_fallback = urljoin(final_url, "/favicon.ico")
            st, hdrs = await _head_or_get_status(client, fav_fallback)
            if 200 <= st < 400 and int(hdrs.get("content-length", "100") or 100) > 0:
                auto_results["trst_favicon"] = {
                    "status": "warn",
                    "score_ratio": 0.5,
                    "evidence": {
                        "en": "No explicit <link rel='icon'> in HTML head (using default /favicon.ico fallback).",
                        "zh": "HTML 头部未显式声明 <link rel='icon'>，建议在主题设置中上传自定义品牌 Favicon。",
                    },
                    "details": [fav_fallback],
                }
            else:
                auto_results["trst_favicon"] = {
                    "status": "fail",
                    "score_ratio": 0.0,
                    "evidence": {
                        "en": "Missing custom website Favicon (shows blank globe icon in browser tabs).",
                        "zh": "未配置自定义网站图标 Favicon（浏览器标签页将显示空白地球图标，降低信任感）。",
                    },
                    "details": [],
                }

        # --- Check 9: DNS SPF & DMARC (trst_dns_email) ---
        if dns_override is not None:
            auto_results["trst_dns_email"] = dns_override
        else:
            auto_results["trst_dns_email"] = await asyncio.to_thread(_check_dns_spf_dmarc, final_parsed.hostname or hostname)

        # --- Smart HTML Hints for Manual Checklist Items ---
        html_kb = round(len(html.encode("utf-8")) / 1024, 1)
        manual_hints["mob_page_speed"] = {
            "text": {
                "en": f"Auto-probe: initial HTML responded in {ttfb_ms} ms ({html_kb} KB). Please confirm mobile LCP < 2.5s in PageSpeed Insights.",
                "zh": f"自动探测：首包响应耗时 {ttfb_ms} ms（HTML 大小 {html_kb} KB）。请结合 PageSpeed Insights 确认移动端 LCP < 2.5 秒。",
            }
        }
        has_free_ship = bool(re.search(r"(free\s+shipping|免运费|包邮|满.*免邮)", lower_text))
        manual_hints["chk_shipping_transparency"] = {
            "text": {
                "en": "Auto-hint: 'Free Shipping' text detected on page. Confirm threshold is shown in cart drawer too."
                if has_free_ship
                else "Auto-hint: No 'Free Shipping' mention detected in page text.",
                "zh": "页面文本已检测到“免运费 / Free Shipping”字样，请确认侧滑购物车内也同步显示。"
                if has_free_ship
                else "自动提示：当前页面正文中未检测到“Free Shipping / 免运费”门槛提示。",
            }
        }
        has_faq = bool(soup.find("details") or re.search(r"(faq|frequently\s+asked|常见疑问|常见问题)", lower_text))
        manual_hints["cro_faq_objections"] = {
            "text": {
                "en": "Auto-hint: FAQ / expandable <details> section detected on page. Confirm all 5 pet-owner objections are answered."
                if has_faq
                else "Auto-hint: No <details> accordion or FAQ heading detected on page.",
                "zh": "已检测到折叠面板或 FAQ 区域，请核对是否完整覆盖眼睛安全、噪音、30天退款、摆放位置、发货时效 5 大问题。"
                if has_faq
                else "自动提示：页面中未检测到 <details> 折叠面板或 FAQ 标题。",
            }
        }
        has_bundle = bool(re.search(r"(bundle|quantity|most\s+popular|save\s+\d+%|2x|3x|套装|立省|多件)", lower_text))
        manual_hints["aov_quantity_breaks"] = {
            "text": {
                "en": "Auto-hint: Bundle / quantity discount keywords detected on page."
                if has_bundle
                else "Auto-hint: No '2x / 3x / Save % / Most Popular' bundle keywords detected on page.",
                "zh": "页面已检测到多件阶梯折扣 (2x/3x/Save %/套装) 相关文案，请确认选择器交互正常。"
                if has_bundle
                else "自动提示：页面未检测到 1x / 2x / 3x 阶梯捆绑折扣文案。",
            }
        }

    elapsed = round(time.perf_counter() - t0, 2)
    return evaluate_report(
        url=final_url,
        auto_results=auto_results,
        manual_checks=manual_checks,
        manual_hints=manual_hints,
        scan_meta={
            "reachable": True,
            "status_code": status_code,
            "ttfb_ms": ttfb_ms,
            "elapsed_sec": elapsed,
            "scanned_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        },
    )


def get_demo_preset(preset: str = "unready") -> dict[str, Any]:
    """
    Return realistic pre-populated Step 0 Health Check reports for instant demo & comparison:
      - 'empty':   Clean blank URL state ready for user input (0% score, all items pending)
      - 'unready': Kibblewise store BEFORE fixes (35.5% score, strongly recommended items failing)
      - 'ready':   Kibblewise store AFTER fixes (96.0% score, ad-ready)
    """
    if preset == "empty":
        return evaluate_report(
            url="",
            auto_results={},
            manual_checks={},
            manual_hints={},
            scan_meta={"preset": "empty", "reachable": None},
        )

    if preset == "ready":
        url = "https://kibblewise-pet.com/products/360-interactive-laser-toy"
        auto_results = {
            "trst_https_ssl": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "Valid HTTPS connection established (HTTP 200, TLS 1.3).",
                    "zh": "HTTPS 加密连接正常（状态码 200，TLS 1.3 证书有效）。",
                },
                "details": ["Final URL: https://kibblewise-pet.com/products/360-interactive-laser-toy"],
            },
            "trk_pixels_present": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "Detected client tracking tags: Meta Pixel, TikTok Pixel, Google (Ads/GA4/GTM).",
                    "zh": "已检测到完整追踪代码：Meta Pixel, TikTok Pixel, Google (Ads/GA4/GTM)。",
                },
                "details": ["Meta Pixel (fbq)", "TikTok Pixel (ttq)", "Google GTM/gtag"],
            },
            "trk_utm_persistence": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "All 4 tracking parameters (utm_source, fbclid, ttclid, gclid) survived redirects.",
                    "zh": "全部 4 个追踪参数（utm_source, fbclid, ttclid, gclid）在重定向后完整保留。",
                },
                "details": ["?utm_source=test&fbclid=test123&ttclid=test456&gclid=test789 -> preserved 4/4"],
            },
            "mob_heavy_gif": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "No heavy GIFs detected. Found 3 <video autoplay loop muted playsinline> clips (avg 1.8 MB).",
                    "zh": "未发现大体积 GIF；已使用 3 个 <video autoplay loop muted playsinline> 压缩视频（平均 1.8 MB）。",
                },
                "details": ["hero-cat-chase.mp4 (1.7 MB)", "360-trajectory.mp4 (1.9 MB)"],
            },
            "trst_legal_pages": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "All 4 legal pages (Privacy, Terms, Refund, Shipping) are linked in footer and return HTTP 200.",
                    "zh": "页脚 4 大法律政策页面（隐私、服务条款、退款、物流政策）均已链接且返回 HTTP 200。",
                },
                "details": ["Privacy Policy", "Terms of Service", "Refund Policy", "Shipping Policy"],
            },
            "trst_contact_page": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "Contact page verified: support@kibblewise-pet.com + Contact Form + Delaware business address & phone.",
                    "zh": "“联系我们”页面已验证：含品牌邮箱 support@kibblewise-pet.com、联系表单及营业地址/电话。",
                },
                "details": ["Email: support@kibblewise-pet.com", "Contact Form", "Address & Phone present"],
            },
            "trst_no_placeholders": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "Zero 'Lorem ipsum' blocks, default theme text, or broken social/footer links.",
                    "zh": "未发现任何 Lorem ipsum 测试文本、默认模板文案或失效社媒死链。",
                },
                "details": [],
            },
            "trst_favicon": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "Custom brand Favicon configured and reachable (/cdn/shop/files/favicon-64x64.png).",
                    "zh": "已上传并配置自定义品牌网站图标 Favicon (/cdn/shop/files/favicon-64x64.png)。",
                },
                "details": [],
            },
            "trst_dns_email": {
                "status": "pass",
                "score_ratio": 1.0,
                "evidence": {
                    "en": "Both SPF (v=spf1 include:shops.shopify.com include:klaviyo.com ~all) and DMARC (v=DMARC1; p=quarantine) verified.",
                    "zh": "域名已同时配置有效的 SPF 与 DMARC (p=quarantine) 记录，确保弃购挽回邮件高送达率。",
                },
                "details": ["SPF: v=spf1 include:shops.shopify.com ~all", "DMARC: v=DMARC1; p=quarantine;"],
            },
        }
        manual_checks = {
            "chk_real_order": True,
            "chk_shipping_zones": True,
            "chk_discount_codes": True,
            "chk_guest_checkout": True,
            "chk_shipping_transparency": True,
            "trk_capi_dedup": True,
            "trk_funnel_events": True,
            "mob_inapp_browser": True,
            "mob_delayed_popup": True,
            "mob_page_speed": True,
            "cro_above_fold": True,
            "cro_visual_gallery": True,
            "cro_faq_objections": True,
            "cro_social_proof": True,
            "aov_quantity_breaks": True,
            "aov_cross_sell": False,  # Leave 1-2 minor items unchecked (95% total)
            "aov_free_ship_bar": True,
            "ret_abandoned_cart": True,
            "ret_welcome_flow": False,
            "ret_order_confirmation": True,
        }
        manual_hints = {
            "mob_page_speed": {
                "text": {
                    "en": "Auto-probe: initial HTML responded in 210 ms (48.2 KB). Mobile LCP verified at 1.9s.",
                    "zh": "自动探测：首包响应 210 ms（HTML 48.2 KB）。移动端 LCP 实测 1.9 秒 (< 2.5s)。",
                }
            },
            "chk_shipping_transparency": {
                "text": {
                    "en": "Auto-hint: 'Free Shipping on orders over $35' badge detected on product page & cart drawer.",
                    "zh": "已检测到“满 $35 免运费 (Free Shipping over $35)”透明提示。",
                }
            },
        }
        return evaluate_report(
            url=url,
            auto_results=auto_results,
            manual_checks=manual_checks,
            manual_hints=manual_hints,
            scan_meta={
                "preset": "ready",
                "reachable": True,
                "status_code": 200,
                "ttfb_ms": 210,
                "elapsed_sec": 0.42,
                "scanned_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            },
        )

    # Default preset: "unready" (typical store before Step 0 audit)
    url = "https://kibblewise-pet.com/products/360-interactive-laser-toy"
    auto_results = {
        "trst_https_ssl": {
            "status": "pass",
            "score_ratio": 1.0,
            "evidence": {
                "en": "Valid HTTPS connection established (HTTP 200).",
                "zh": "HTTPS 加密连接正常（状态码 200）。",
            },
            "details": [],
        },
        "trk_pixels_present": {
            "status": "warn",
            "score_ratio": 0.5,
            "evidence": {
                "en": "Only Meta Pixel detected; missing TikTok Pixel (ttq) and Google Ads/GA4 (gtag).",
                "zh": "仅检测到 Meta Pixel，缺失 TikTok Pixel (ttq) 与 Google Ads/GA4 跟踪代码。",
            },
            "details": ["Detected: Meta Pixel", "Missing: TikTok Pixel, Google gtag/GTM"],
        },
        "trk_utm_persistence": {
            "status": "fail",
            "score_ratio": 0.0,
            "evidence": {
                "en": "Geo-currency redirect (kibblewise-pet.com -> us.kibblewise-pet.com) stripped fbclid, ttclid, and gclid!",
                "zh": "严重问题：多国货币重定向跳转时剥离丢失了 fbclid、ttclid 和 gclid 参数，将导致广告平台归因完全失效！",
            },
            "details": [
                "Tested: ?utm_source=test&fbclid=test123&ttclid=test456&gclid=test789",
                "Landed: https://kibblewise-pet.com/products/360-interactive-laser-toy?currency=USD (0/4 kept)",
            ],
        },
        "mob_heavy_gif": {
            "status": "fail",
            "score_ratio": 0.0,
            "evidence": {
                "en": "Found 2 oversized GIFs on product page: cat-chase-demo.gif (16.4 MB), laser-modes.gif (11.2 MB). Mobile in-app browsers will stall!",
                "zh": "落地页发现 2 个超大体积 GIF：cat-chase-demo.gif (16.4 MB)、laser-modes.gif (11.2 MB)，在 IG/TikTok 应用内浏览器下会导致严重卡顿跳出！",
            },
            "details": ["cat-chase-demo.gif (16.4 MB)", "laser-modes.gif (11.2 MB)"],
        },
        "trst_legal_pages": {
            "status": "warn",
            "score_ratio": 0.5,
            "evidence": {
                "en": "Found 2/4 legal pages (Privacy, Terms); missing Refund/Return Policy and Shipping Policy in footer.",
                "zh": "页脚仅检测到 2/4 项政策（隐私、服务条款），缺失《退款/退货政策》与《物流政策》链接。",
            },
            "details": ["Missing: Refund/Return Policy, Shipping Policy"],
        },
        "trst_contact_page": {
            "status": "warn",
            "score_ratio": 0.5,
            "evidence": {
                "en": "Contact form found, but missing branded support@domain email and physical business address/phone (required for Google Merchant Center).",
                "zh": "仅检测到留言表单，缺失品牌域名邮箱 (support@...) 及营业地址/电话（投放 Google 购物广告必填项，否则易封号）。",
            },
            "details": ["Found: Contact Form", "Missing: Branded email, Business address & phone"],
        },
        "trst_no_placeholders": {
            "status": "fail",
            "score_ratio": 0.0,
            "evidence": {
                "en": "Detected 'Talk about your brand' default theme text in footer and social icon pointing to facebook.com/shopify.",
                "zh": "页脚残留默认主题文本 \"Talk about your brand\"，且社媒图标仍指向默认的 facebook.com/shopify。",
            },
            "details": ["'Talk about your brand' text block", "Unconfigured social link: https://facebook.com/shopify"],
        },
        "trst_favicon": {
            "status": "fail",
            "score_ratio": 0.0,
            "evidence": {
                "en": "Missing custom website Favicon (shows default blank globe icon).",
                "zh": "未上传自定义网站图标 Favicon（浏览器显示默认地球空白图标）。",
            },
            "details": [],
        },
        "trst_dns_email": {
            "status": "warn",
            "score_ratio": 0.5,
            "evidence": {
                "en": "SPF record found, but _dmarc.kibblewise-pet.com TXT record is missing (abandoned cart emails risk landing in Spam).",
                "zh": "已配置 SPF，但缺失 _dmarc TXT 记录（弃购挽回与订单确认邮件极易被 Gmail/Yahoo 拦截进垃圾箱）。",
            },
            "details": ["SPF: v=spf1 include:shops.shopify.com ~all", "DMARC: MISSING"],
        },
    }
    manual_checks = {
        "chk_real_order": False,
        "chk_shipping_zones": True,
        "chk_discount_codes": False,
        "chk_guest_checkout": True,
        "chk_shipping_transparency": False,
        "trk_capi_dedup": False,
        "trk_funnel_events": False,
        "mob_inapp_browser": False,
        "mob_delayed_popup": False,
        "mob_page_speed": False,
        "cro_above_fold": True,
        "cro_visual_gallery": True,
        "cro_faq_objections": False,
        "cro_social_proof": False,
        "aov_quantity_breaks": False,
        "aov_cross_sell": False,
        "aov_free_ship_bar": False,
        "ret_abandoned_cart": False,
        "ret_welcome_flow": True,
        "ret_order_confirmation": True,
    }
    manual_hints = {
        "mob_page_speed": {
            "text": {
                "en": "Auto-probe: 27.6 MB of uncompressed GIFs detected on page; estimated mobile LCP > 6.2s (target < 2.5s).",
                "zh": "自动探测：页面包含 27.6 MB 未压缩 GIF 动图，预计移动端 LCP > 6.2 秒（远超 2.5 秒红线）。",
            }
        },
        "cro_faq_objections": {
            "text": {
                "en": "Auto-hint: No FAQ accordion detected answering Class 1/2 eye safety or motor decibel level.",
                "zh": "自动提示：未检测到解答“激光眼睛安全认证 (Class 1/2)”与“静音马达分贝”的 FAQ 折叠面板。",
            }
        },
        "aov_quantity_breaks": {
            "text": {
                "en": "Auto-hint: Only single-unit ($24.99) option detected; no 2x / 3x quantity bundle selector found.",
                "zh": "自动提示：当前仅提供单件 ($24.99) 购买，未配置 2x（立省15%+免邮）/ 3x（立省25%）阶梯捆绑选项。",
            }
        },
    }
    return evaluate_report(
        url=url,
        auto_results=auto_results,
        manual_checks=manual_checks,
        manual_hints=manual_hints,
        scan_meta={
            "preset": "unready",
            "reachable": True,
            "status_code": 200,
            "ttfb_ms": 640,
            "elapsed_sec": 0.58,
            "scanned_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        },
    )

