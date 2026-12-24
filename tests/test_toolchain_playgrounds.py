#!/usr/bin/env python3
"""Verification suite for Informatico.ai Toolbox Folios (X.01-X.08) Law 24 playgrounds."""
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

from folios.toolchain_data import TOOLCHAIN_FOLIOS  # noqa: E402
from folios.playgrounds_toolchain_meta import TOOLCHAIN_PLAYGROUNDS_META  # noqa: E402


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


class ToolchainPlaygroundStaticContractTests(unittest.TestCase):
    def test_all_8_toolchain_folios_have_metadata_and_js_entries(self) -> None:
        all_slugs = [f["slug"] for f in TOOLCHAIN_FOLIOS]
        self.assertEqual(len(all_slugs), 8)
        self.assertEqual(set(TOOLCHAIN_PLAYGROUNDS_META.keys()), set(all_slugs) | {"proof-observatory", "ai-loop"})  # +2 companion guides
        valid_archetypes = {"challenge", "toy", "sensory", "comparator", "sandbox", "stepper"}
        for slug, meta in TOOLCHAIN_PLAYGROUNDS_META.items():
            self.assertIn(meta["archetype"], valid_archetypes, f"Invalid archetype for {slug}")
            for k in ("kicker_en", "kicker_es", "title_en", "title_es", "prompt_en", "prompt_es", "aria_en", "aria_es"):
                self.assertTrue(meta.get(k), f"Missing {k} for {slug}")

        js_txt = (MODULES / "playgrounds-toolchain.mjs").read_text(encoding="utf-8")
        for slug in all_slugs:
            self.assertRegex(js_txt, rf"\b{re.escape(slug)}\b", f"playgrounds-toolchain.mjs missing {slug}")

    def test_toolchain_playground_only_calls_host_exported_methods(self) -> None:
        text = (MODULES / "playgrounds-toolchain.mjs").read_text(encoding="utf-8")
        host = (MODULES / "playground-host.mjs").read_text(encoding="utf-8")
        api_block = host[host.index("    isEs: isEsActive,") :]
        api = set(re.findall(r"^\s+(\w+)[,:]", api_block[: api_block.index("\n  };")], re.M))
        used = set(re.findall(r"\bpg\.(\w+)\b", text))
        used -= {"W", "H", "c2d", "canvas", "c", "pal"}
        self.assertFalse(used - api, f"pg methods the host does not export: {sorted(used - api)}")

    def test_strict_csp_and_guardrails_on_toolchain_modules(self) -> None:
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
            MODULES / "playgrounds-toolchain.mjs",
            ROOT / "tools" / "folios" / "playgrounds_toolchain_meta.py",
        ]
        for p in targets:
            txt = p.read_text(encoding="utf-8")
            m_dom = forbidden_dom.search(txt)
            self.assertIsNone(m_dom, f"CSP violation {m_dom.group(0) if m_dom else ''} in {p.name}")
            m_clm = forbidden_claims.search(txt)
            self.assertIsNone(m_clm, f"Forbidden claim/leak token {m_clm.group(0) if m_clm else ''} in {p.name}")

    def test_all_16_en_and_es_toolchain_pages_mount_playground_and_deep_lab(self) -> None:
        for f in TOOLCHAIN_FOLIOS:
            slug = f["slug"]
            for page_path in (SRC / "toolchain" / slug / "index.html", SRC / "es-mx" / "toolchain" / slug / "index.html"):
                self.assertTrue(page_path.is_file(), f"Missing {page_path}")
                html = page_path.read_text(encoding="utf-8")
                self.assertIn(f'data-playground-slug="{slug}"', html, page_path)
                self.assertIn('data-playground-pillar="toolchain"', html, page_path)
                self.assertIn(f'data-deep-lab-slug="{slug}"', html, page_path)
                self.assertIn('class="tp-pg-canvas"', html, page_path)
                self.assertIn('data-glb-viewer', html, page_path)
                self.assertIn('data-toolchain-workbench', html, page_path)
                self.assertNotIn('style="', html, page_path)
                pg_idx = html.index(f'data-playground-slug="{slug}"')
                glb_idx = html.index(f'data-glb-viewer="{slug}"')
                dl_idx = html.index(f'data-deep-lab-slug="{slug}"')
                wb_idx = html.index(f'data-toolchain-workbench="{slug}"')
                self.assertLess(pg_idx, glb_idx, f"{page_path} must render playground before 3D GLB viewer")
                self.assertLess(glb_idx, dl_idx, f"{page_path} must keep 3D GLB viewer outside closed Deep Lab drawer")
                self.assertLess(dl_idx, wb_idx, f"{page_path} must wrap toolchain workbench inside Deep Lab")


class ToolchainPlaygroundBrowserSmokeTests(unittest.TestCase):
    def test_toolchain_playgrounds_render_interact_under_strict_csp(self) -> None:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Playwright is not installed in this Python environment.")

        handler = functools.partial(_StrictCspHandler, directory=str(SRC))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        routes = [f"/toolchain/x0{i}/" for i in range(1, 9)] + ["/es-mx/toolchain/x01/"]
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

                        # 3D GLB viewer stays visible outside collapsed Deep Lab drawer
                        self.assertTrue(page.locator("[data-glb-viewer]").is_visible(), f"GLB viewer hidden on {route}")
                        drawer = page.locator("details.tp-deep-lab-drawer")
                        self.assertFalse(drawer.evaluate("el => el.open"), f"Deep Lab should start closed on {route}")
                        drawer.locator("summary").click()
                        self.assertTrue(drawer.evaluate("el => el.open"), f"Deep Lab failed to open on {route}")
                        self.assertTrue(page.locator("[data-toolchain-workbench]").is_visible(), f"Workbench hidden on {route}")

                        if route == "/toolchain/x01/":
                            page.get_by_role("button", name="Drop 1 Face").click()
                            self.assertIn("Open boundary detected", page.locator(".tp-pg-insight").inner_text())
                            page.get_by_role("button", name="Extra Edge").click()
                            self.assertIn("Non-manifold defect", page.locator(".tp-pg-insight").inner_text())
                            page.get_by_role("button", name="Closed Box").click()
                            self.assertIn("Watertight 2-manifold", page.locator(".tp-pg-insight").inner_text())

                        if route == "/toolchain/x07/":
                            page.get_by_role("button", name="Genus 1 (Torus)").click()
                            self.assertIn("= 0", page.locator(".tp-pg-insight").inner_text())

                        csp_violations.extend(page.evaluate("window.__cspViolations || []"))

                    mobile = browser.new_page(viewport={"width": 375, "height": 812})
                    mobile.on("pageerror", lambda err: errors.append(f"mobile:{err}"))
                    for route in ("/toolchain/x01/", "/toolchain/x04/", "/toolchain/x08/"):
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
