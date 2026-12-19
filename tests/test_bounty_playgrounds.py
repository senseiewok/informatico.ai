#!/usr/bin/env python3
"""Verification suite for Informatico.ai Bounty Folios (B.01-B.06) Law 24 playgrounds."""
from __future__ import annotations

import functools
import http.server
import re
import subprocess
import sys
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
MODULES = SRC / "modules"
sys.path.insert(0, str(ROOT / "tools"))

from folios.bounties_data import BOUNTY_FOLIOS  # noqa: E402
from folios.bounty_playgrounds_meta import BOUNTY_PLAYGROUNDS_META  # noqa: E402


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


class BountyPlaygroundStaticContractTests(unittest.TestCase):
    def test_all_6_bounties_have_metadata_and_js_entries(self) -> None:
        all_slugs = [f["slug"] for f in BOUNTY_FOLIOS]
        self.assertEqual(len(all_slugs), 6)
        self.assertEqual(set(BOUNTY_PLAYGROUNDS_META.keys()), set(all_slugs))
        valid_archetypes = {"challenge", "toy", "sensory", "comparator", "sandbox", "stepper"}
        for slug, meta in BOUNTY_PLAYGROUNDS_META.items():
            self.assertIn(meta["archetype"], valid_archetypes, f"Invalid archetype for {slug}")
            for k in ("kicker_en", "kicker_es", "title_en", "title_es", "prompt_en", "prompt_es", "aria_en", "aria_es"):
                self.assertTrue(meta.get(k), f"Missing {k} for {slug}")

        js_txt = (MODULES / "playgrounds-bounties.mjs").read_text(encoding="utf-8")
        for slug in all_slugs:
            self.assertRegex(js_txt, rf"\b{re.escape(slug)}\b", f"playgrounds-bounties.mjs missing {slug}")

    def test_bounty_playground_only_calls_host_exported_methods(self) -> None:
        text = (MODULES / "playgrounds-bounties.mjs").read_text(encoding="utf-8")
        host = (MODULES / "playground-host.mjs").read_text(encoding="utf-8")
        api_block = host[host.index("    isEs: isEsActive,") :]
        api = set(re.findall(r"^\s+(\w+)[,:]", api_block[: api_block.index("\n  };")], re.M))
        used = set(re.findall(r"\bpg\.(\w+)\b", text))
        used -= {"W", "H", "c2d", "canvas", "c", "pal"}
        self.assertFalse(used - api, f"pg methods the host does not export: {sorted(used - api)}")

    def test_strict_csp_and_guardrails_on_bounty_modules(self) -> None:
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
            MODULES / "playgrounds-bounties.mjs",
            ROOT / "tools" / "folios" / "bounty_playgrounds_meta.py",
        ]
        for p in targets:
            txt = p.read_text(encoding="utf-8")
            m_dom = forbidden_dom.search(txt)
            self.assertIsNone(m_dom, f"CSP violation {m_dom.group(0) if m_dom else ''} in {p.name}")
            m_clm = forbidden_claims.search(txt)
            self.assertIsNone(m_clm, f"Forbidden claim/leak token {m_clm.group(0) if m_clm else ''} in {p.name}")

    def test_all_12_en_and_es_bounty_pages_mount_playground_and_deep_lab(self) -> None:
        for f in BOUNTY_FOLIOS:
            slug = f["slug"]
            for page_path in (SRC / "bounties" / slug / "index.html", SRC / "es-mx" / "bounties" / slug / "index.html"):
                self.assertTrue(page_path.is_file(), f"Missing {page_path}")
                html = page_path.read_text(encoding="utf-8")
                self.assertIn(f'data-playground-slug="{slug}"', html, page_path)
                self.assertIn('data-playground-pillar="bounties"', html, page_path)
                self.assertIn(f'data-deep-lab-slug="{slug}"', html, page_path)
                self.assertIn('class="tp-pg-canvas"', html, page_path)
                self.assertIn('tp-bounty-workbench', html, page_path)
                self.assertNotIn('style="', html, page_path)
                pg_idx = html.index(f'data-playground-slug="{slug}"')
                dl_idx = html.index(f'data-deep-lab-slug="{slug}"')
                wb_idx = html.index('class="tp-plate-card tp-bounty-workbench"')
                self.assertLess(pg_idx, dl_idx, f"{page_path} must render playground before Deep Lab")
                self.assertLess(dl_idx, wb_idx, f"{page_path} must wrap bounty workbench inside Deep Lab")


class BountyPlaygroundBrowserSmokeTests(unittest.TestCase):
    def test_bounty_playgrounds_render_interact_under_strict_csp(self) -> None:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Playwright is not installed in this Python environment.")

        handler = functools.partial(_StrictCspHandler, directory=str(SRC))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        routes = [f"/bounties/b0{i}/" for i in range(1, 7)] + ["/es-mx/bounties/b01/"]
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

                        # Deep Lab drawer starts collapsed and opens the bounty workbench cleanly
                        drawer = page.locator("details.tp-deep-lab-drawer")
                        self.assertFalse(drawer.evaluate("el => el.open"), f"Deep Lab should start closed on {route}")
                        drawer.locator("summary").click()
                        self.assertTrue(drawer.evaluate("el => el.open"), f"Deep Lab failed to open on {route}")
                        self.assertTrue(page.locator(".tp-bounty-workbench").is_visible(), f"Workbench hidden on {route}")

                        if route == "/bounties/b01/":
                            self.assertIn("optimal 5-mark Golomb ruler", insight)
                            page.get_by_role("button", name="Clear Marks").click()
                            self.assertIn("0 marks placed", page.locator(".tp-pg-insight").inner_text())
                            page.get_by_role("button", name="Load Optimal 5").click()
                            self.assertIn("optimal 5-mark Golomb ruler", page.locator(".tp-pg-insight").inner_text())

                        if route == "/bounties/b02/":
                            page.get_by_role("button", name="Above Threshold (1.6%)").click()
                            self.assertIn("WORSE", page.locator(".tp-pg-insight").inner_text())
                            page.get_by_role("button", name="Below Threshold (0.3%)").click()
                            self.assertIn("Below the ~1% threshold", page.locator(".tp-pg-insight").inner_text())

                        if route == "/bounties/b06/":
                            page.get_by_role("button", name="Perturb δY = 0.25").click()
                            self.assertIn("Gauge anomaly broken", page.locator(".tp-pg-insight").inner_text())

                        csp_violations.extend(page.evaluate("window.__cspViolations || []"))

                    # Mobile viewport check (375x812)
                    mobile = browser.new_page(viewport={"width": 375, "height": 812})
                    mobile.on("pageerror", lambda err: errors.append(f"mobile:{err}"))
                    for route in ("/bounties/b01/", "/bounties/b02/", "/bounties/b04/"):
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
