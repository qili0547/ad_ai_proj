"""
Unit tests for Step 0: Ads Readiness Health Check (checklist schema, scoring split, and automated scanner).
"""
from __future__ import annotations

import asyncio
import httpx

from backend.tabs.healthcheck.checklist import evaluate_report, get_checklist_schema
from backend.tabs.healthcheck.scanner import get_demo_preset, scan_store


def test_checklist_schema_weights():
    schema = get_checklist_schema()
    assert schema["total_max_score"] == 100
    assert schema["auto_max_score"] == 40
    assert schema["manual_max_score"] == 60
    assert schema["auto_items_count"] == 9
    assert schema["manual_items_count"] == 20
    assert schema["total_items"] == 29
    assert len(schema["categories"]) == 7


def test_demo_presets_auto_vs_manual_split():
    unready = get_demo_preset("unready")
    assert unready["scores"]["verdict"] == "BLOCKED"
    assert unready["scores"]["auto_max"] == 40
    assert unready["scores"]["manual_max"] == 60
    assert unready["scores"]["total_score"] == round(
        unready["scores"]["auto_verified_score"] + unready["scores"]["manual_reported_score"], 1
    )
    assert len(unready["improvements"]) > 5

    ready = get_demo_preset("ready")
    assert ready["scores"]["auto_verified_score"] == 40.0
    assert ready["scores"]["manual_reported_score"] == 56.0
    assert ready["scores"]["total_score"] == 96.0
    assert ready["scores"]["verdict"] == "READY"
    assert ready["scores"]["critical_blockers_count"] == 0

    empty = get_demo_preset("empty")
    assert empty["url"] == ""
    assert empty["scores"]["total_score"] == 0.0
    assert empty["scores"]["verdict"] == "PENDING"


def test_auto_item_manual_override_credits_self_reported():
    # When an auto check fails (0 pts), marking it done via manual_checks credits its points to manual_reported_score
    rep = evaluate_report(
        url="https://teststore.com",
        auto_results={"trk_utm_persistence": {"status": "fail", "score_ratio": 0.0}},
        manual_checks={"trk_utm_persistence": True},
    )
    by_id = {item["id"]: item for cat in rep["categories"] for item in cat["items"]}
    utm_item = by_id["trk_utm_persistence"]
    assert utm_item["status"] == "pass"
    assert utm_item["manual_override"] is True
    assert utm_item["earned_points"] == 6.0
    assert rep["scores"]["auto_verified_score"] == 0.0
    assert rep["scores"]["manual_reported_score"] == 6.0


def test_scanner_healthy_store_mock():
    healthy_html = """
    <!DOCTYPE html>
    <html>
    <head>
      <link rel="icon" href="/favicon-32x32.png">
      <script src="https://connect.facebook.net/en_US/fbevents.js"></script>
      <script>fbq('init', '123456'); ttq.load('ABCDEF');</script>
      <script src="https://www.googletagmanager.com/gtag/js?id=G-TEST123"></script>
    </head>
    <body>
      <h1>Hands-Free Interactive Laser Toy for Indoor Cats & Dogs</h1>
      <p>Free Shipping on orders over $35! Buy 2x Most Popular Bundle and Save 15%.</p>
      <video autoplay loop muted playsinline src="/demo.mp4"></video>
      <details><summary>FAQ: Is the laser safe for pet eyes?</summary><p>Yes, Class 1 certified.</p></details>
      <footer>
        <a href="/policies/privacy-policy">Privacy Policy</a>
        <a href="/policies/terms-of-service">Terms of Service</a>
        <a href="/policies/refund-policy">Refund Policy</a>
        <a href="/policies/shipping-policy">Shipping Policy</a>
        <a href="/pages/contact-us">Contact Us</a>
        <a href="https://instagram.com/kibblewisepet">Instagram</a>
      </footer>
    </body>
    </html>
    """
    contact_html = """
    <html><body>
      <h1>Contact Us</h1>
      <p>Email us at support@kibblewisepet.com or call +1 (302) 555-0199.</p>
      <p>Address: 1209 Orange Street, Wilmington, DE</p>
      <form action="/contact"><input name="email"><textarea name="message"></textarea></form>
    </body></html>
    """

    def handler(request: httpx.Request) -> httpx.Response:
        path = request.url.path
        if path == "/pages/contact-us":
            return httpx.Response(200, text=contact_html)
        if path.startswith("/policies/") or path == "/favicon-32x32.png":
            return httpx.Response(200, text="OK")
        return httpx.Response(200, text=healthy_html)

    transport = httpx.MockTransport(handler)
    dns_ok = {
        "status": "pass",
        "score_ratio": 1.0,
        "evidence": {"en": "SPF & DMARC OK", "zh": "SPF 与 DMARC 正常"},
        "details": [],
    }

    report = asyncio.run(
        scan_store(
            "https://kibblewisepet.com/products/laser",
            manual_checks={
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
                "aov_cross_sell": True,
                "aov_free_ship_bar": True,
                "ret_abandoned_cart": True,
                "ret_welcome_flow": True,
                "ret_order_confirmation": True,
            },
            transport=transport,
            dns_override=dns_ok,
        )
    )

    assert report["scores"]["auto_verified_score"] == 40.0
    assert report["scores"]["manual_reported_score"] == 60.0
    assert report["scores"]["total_score"] == 100.0
    assert report["scores"]["verdict"] == "READY"
    assert len(report["improvements"]) == 0


def test_scanner_broken_store_detects_issues():
    broken_html = """
    <html>
    <body>
      <h1>Product</h1>
      <p>Lorem ipsum dolor sit amet. Talk about your brand.</p>
      <img src="/huge-demo.gif">
      <footer>
        <a href="https://facebook.com/shopify">Facebook</a>
        <a href="/policies/privacy-policy">Privacy Policy</a>
      </footer>
    </body>
    </html>
    """

    def handler(request: httpx.Request) -> httpx.Response:
        # Simulate redirect that strips query parameters (fbclid, ttclid, gclid, utm_source)
        if request.url.query:
            return httpx.Response(302, headers={"Location": "https://badstore.com/products/toy"})
        if request.url.path == "/huge-demo.gif":
            return httpx.Response(200, headers={"content-length": str(14 * 1024 * 1024)})
        if request.url.path == "/favicon.ico":
            return httpx.Response(404)
        if request.url.path == "/policies/privacy-policy":
            return httpx.Response(200, text="Privacy")
        return httpx.Response(200, text=broken_html)

    transport = httpx.MockTransport(handler)
    dns_fail = {
        "status": "fail",
        "score_ratio": 0.0,
        "evidence": {"en": "Missing SPF/DMARC", "zh": "缺失 SPF/DMARC"},
        "details": [],
    }

    report = asyncio.run(
        scan_store(
            "https://badstore.com/products/toy",
            manual_checks={},
            transport=transport,
            dns_override=dns_fail,
        )
    )

    assert report["scores"]["verdict"] == "BLOCKED"
    assert report["scores"]["auto_verified_score"] < 10.0
    assert report["scores"]["manual_reported_score"] == 0.0

    by_id = {item["id"]: item for cat in report["categories"] for item in cat["items"]}
    assert by_id["trk_utm_persistence"]["status"] == "fail"
    assert by_id["mob_heavy_gif"]["status"] == "fail"
    assert by_id["trst_no_placeholders"]["status"] == "fail"
    assert by_id["trk_pixels_present"]["status"] == "fail"
    assert by_id["trst_favicon"]["status"] == "fail"
