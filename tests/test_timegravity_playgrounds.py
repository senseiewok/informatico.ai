#!/usr/bin/env python3
"""Verification suite for Informatico.ai Time & Gravity Folios (T.01-T.13) Law 24 playgrounds."""
from __future__ import annotations

import functools
import http.server
import re
import sys
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
MODULES = SRC / "modules"
sys.path.insert(0, str(ROOT / "tools"))

from folios.timegravity import PAGES as TIMEGRAVITY_PAGES  # noqa: E402
from folios.playgrounds_timegravity_meta import TIMEGRAVITY_PLAYGROUNDS_META  # noqa: E402


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args) -> None:
        pass


class _StrictCspHandler(_QuietHandler):
    csp_policy = (
        "default-src 'self'; script-src 'self'; script-src-attr 'none'; "
        "style-src 'self'; style-src-attr 'none'; img-src 'self'; font-src 'self'; "
        "connect-src 'self'; media-src 'self'; frame-src https://www.youtube-nocookie.com; "
        "worker-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; "
        "object-src 'none'; require-trusted-types-for 'script'; trusted-types 'none'"
    )

    def end_headers(self) -> None:
        self.send_header("Content-Security-Policy", self.csp_policy)
        super().end_headers()


class TimeGravityPlaygroundStaticContractTests(unittest.TestCase):
    def test_all_13_timegravity_folios_have_metadata_and_js_entries(self) -> None:
        all_slugs = [p["slug"] for p in TIMEGRAVITY_PAGES if p["slug"]]
        self.assertEqual(len(all_slugs), 13)
        self.assertEqual(set(TIMEGRAVITY_PLAYGROUNDS_META.keys()), set(all_slugs))
        valid_archetypes = {"challenge", "toy", "sensory", "comparator", "sandbox", "stepper"}
        for slug, meta in TIMEGRAVITY_PLAYGROUNDS_META.items():
            self.assertIn(meta["archetype"], valid_archetypes, f"Invalid archetype for {slug}")
            for k in ("kicker_en", "kicker_es", "title_en", "title_es", "prompt_en", "prompt_es", "aria_en", "aria_es"):
                self.assertTrue(meta.get(k), f"Missing {k} for {slug}")

        js_txt = (MODULES / "playgrounds-timegravity.mjs").read_text(encoding="utf-8")
        for slug in all_slugs:
            self.assertRegex(js_txt, rf"\b{re.escape(slug)}\b", f"playgrounds-timegravity.mjs missing {slug}")

    def test_timegravity_playground_only_calls_host_exported_methods(self) -> None:
        text = (MODULES / "playgrounds-timegravity.mjs").read_text(encoding="utf-8")
        host = (MODULES / "playground-host.mjs").read_text(encoding="utf-8")
        api_block = host[host.index("    isEs: isEsActive,") :]
        api = set(re.findall(r"^\s+(\w+)[,:]", api_block[: api_block.index("\n  };")], re.M))
        used = set(re.findall(r"\bpg\.(\w+)\b", text))
        used -= {"W", "H", "c2d", "canvas", "c", "pal"}
        self.assertFalse(used - api, f"pg methods the host does not export: {sorted(used - api)}")

    def test_strict_csp_and_guardrails_on_timegravity_modules(self) -> None:
        forbidden_dom = re.compile(r"\.innerHTML\b|\.outerHTML\b|insertAdjacentHTML|\.style\.|\beval\s*\(|new\s+Function\b")
        leak_words = "|".join([
            "senseiewok" + r"\.ai",
            "our " + "lab",
            "nuestro " + "laboratorio",
        ])
        forbidden_claims = re.compile(
            rf"\b(?:VERIFIED|CERTIFIED|GUARANTEED|PROVEN|QED|STERILE|ERADICAT|CURE|CURED|CURING|{leak_words})\b",
            re.IGNORECASE,
        )
        targets = [
            MODULES / "playgrounds-timegravity.mjs",
            MODULES / "timegravity-slope.mjs",
            ROOT / "tools" / "folios" / "playgrounds_timegravity_meta.py",
        ]
        for p in targets:
            txt = p.read_text(encoding="utf-8")
            m_dom = forbidden_dom.search(txt)
            self.assertIsNone(m_dom, f"CSP violation {m_dom.group(0) if m_dom else ''} in {p.name}")
            if p.name != "timegravity-slope.mjs":
                m_clm = forbidden_claims.search(txt)
                self.assertIsNone(m_clm, f"Forbidden claim/leak token {m_clm.group(0) if m_clm else ''} in {p.name}")

    def test_all_26_en_and_es_timegravity_pages_mount_playground_and_deep_lab(self) -> None:
        for p in TIMEGRAVITY_PAGES:
            slug = p["slug"]
            if not slug:
                continue
            for page_path in (SRC / "timegravity" / slug / "index.html", SRC / "es-mx" / "timegravity" / slug / "index.html"):
                self.assertTrue(page_path.is_file(), f"Missing {page_path}")
                html = page_path.read_text(encoding="utf-8")
                self.assertIn(f'data-playground-slug="{slug}"', html, page_path)
                self.assertIn('data-playground-pillar="timegravity"', html, page_path)
                self.assertIn(f'data-deep-lab-slug="{slug}"', html, page_path)
                self.assertIn('class="tp-pg-canvas"', html, page_path)
                self.assertIn('class="tg-instrument"', html, page_path)
                self.assertIsNone(re.search(r'(?<!-)\bstyle="', html), f"Inline style attribute in {page_path}")
                pg_idx = html.index(f'data-playground-slug="{slug}"')
                dl_idx = html.index(f'data-deep-lab-slug="{slug}"')
                inst_idx = html.index('class="tg-instrument"')
                self.assertLess(pg_idx, dl_idx, f"{page_path} must render playground before Deep Lab")
                self.assertLess(dl_idx, inst_idx, f"{page_path} must wrap tg-instrument inside Deep Lab")


class TimeGravityPlaygroundBrowserSmokeTests(unittest.TestCase):
    def test_timegravity_playgrounds_render_interact_under_strict_csp(self) -> None:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Playwright is not installed in this Python environment.")

        handler = functools.partial(_StrictCspHandler, directory=str(SRC))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        routes = [f"/timegravity/t{i:02d}/" for i in range(1, 14)] + ["/es-mx/timegravity/t01/"]
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                try:
                    page = browser.new_page(viewport={"width": 1440, "height": 900})
                    errors: list[str] = []
                    csp_violations: list[str] = []
                    page.on("pageerror", lambda err: errors.append(str(err)))
                    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
                    page.add_init_script(
                        "window.__cspViolations = [];"
                        "document.addEventListener('securitypolicyviolation', (e) => {"
                        "  window.__cspViolations.push(`${e.violatedDirective}:${e.blockedURI}`);"
                        "});"
                    )

                    for route in routes:
                        page.goto(f"http://127.0.0.1:{port}{route}", wait_until="networkidle")
                        page.wait_for_selector("section.tp-playground[data-playground-bound='true']")
                        page.wait_for_function("() => (document.querySelector('.tp-pg-insight')?.textContent || '').trim().length > 0")
                        overflow = page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
                        self.assertFalse(overflow, f"Desktop horizontal overflow on {route}")
                        insight = page.locator(".tp-pg-insight").inner_text().strip()
                        self.assertTrue(insight, f"Empty insight on {route}")

                        drawer = page.locator("details.tp-deep-lab-drawer")
                        self.assertFalse(drawer.evaluate("el => el.open"), f"Deep Lab should start closed on {route}")
                        drawer.locator("summary").click()
                        self.assertTrue(drawer.evaluate("el => el.open"), f"Deep Lab failed to open on {route}")
                        self.assertTrue(page.locator("section.tg-instrument").is_visible(), f"Instrument hidden on {route}")

                        if route == "/timegravity/t07/":
                            page.get_by_role("button", name="t = 3").click()
                            self.assertIn("t = 3", page.locator(".tp-pg-insight").inner_text())

                        csp_violations.extend(page.evaluate("window.__cspViolations || []"))

                    mobile = browser.new_page(viewport={"width": 375, "height": 812})
                    mobile.on("pageerror", lambda err: errors.append(f"mobile:{err}"))
                    for route in ("/timegravity/t01/", "/timegravity/t02/", "/timegravity/t10/"):
                        mobile.goto(f"http://127.0.0.1:{port}{route}", wait_until="networkidle")
                        mobile.wait_for_selector("section.tp-playground[data-playground-bound='true']")
                        mobile.wait_for_function("() => (document.querySelector('.tp-pg-insight')?.textContent || '').trim().length > 0")
                        m_overflow = mobile.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1")
                        self.assertFalse(m_overflow, f"Mobile horizontal overflow on {route}")
                    mobile.close()

                    self.assertEqual(csp_violations, [], f"CSP violations: {csp_violations}")
                    self.assertEqual(errors, [], f"Browser errors: {errors}")
                finally:
                    browser.close()
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
