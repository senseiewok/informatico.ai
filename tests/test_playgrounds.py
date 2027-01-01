#!/usr/bin/env python3
"""Verification suite for Informatico.ai Law 24 phenomenon-first interactive playgrounds."""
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

from folios import FOLIOS_BY_PILLAR  # noqa: E402
from folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402

PILLARS = ("engineering", "architecture", "physics", "math")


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


class PlaygroundStaticContractTests(unittest.TestCase):
    def test_all_65_folios_have_metadata_and_js_entries(self) -> None:
        all_slugs = [f["slug"] for p in PILLARS for f in FOLIOS_BY_PILLAR[p]]
        self.assertEqual(len(all_slugs), 69)
        self.assertEqual(set(PLAYGROUNDS_META.keys()), set(all_slugs))
        valid_archetypes = {"challenge", "toy", "sensory", "comparator", "sandbox", "stepper"}
        for slug, meta in PLAYGROUNDS_META.items():
            self.assertIn(meta["archetype"], valid_archetypes, f"Invalid archetype for {slug}")

        for p in PILLARS:
            js_path = MODULES / f"playgrounds-{p}.mjs"
            self.assertTrue(js_path.is_file(), f"Missing {js_path}")
            js_txt = js_path.read_text(encoding="utf-8")
            for f in FOLIOS_BY_PILLAR[p]:
                slug = f["slug"]
                self.assertRegex(js_txt, rf"\b{re.escape(slug)}\b", f"{js_path.name} missing {slug}")

    def test_strict_csp_and_guardrails_on_playground_modules(self) -> None:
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
        targets = [MODULES / name for name in (
            "playground-host.mjs",
            "playgrounds-math.mjs",
            "playgrounds-architecture.mjs",
            "playgrounds-engineering.mjs",
            "playgrounds-physics.mjs",
            "playgrounds-space.mjs",
            "space-observatory.mjs",
            "space-sim-data.mjs",
        )] + [ROOT / "tools" / "folios" / "playgrounds_meta.py"]
        for p in targets:
            txt = p.read_text(encoding="utf-8")
            m_dom = forbidden_dom.search(txt)
            self.assertIsNone(m_dom, f"CSP violation {m_dom.group(0) if m_dom else ''} in {p.name}")
            m_clm = forbidden_claims.search(txt)
            self.assertIsNone(m_clm, f"Forbidden claim/leak token {m_clm.group(0) if m_clm else ''} in {p.name}")

    def test_physics_playgrounds_only_call_methods_the_host_exports(self) -> None:
        # P.13 called pg.addToggle (the host exports addToggleGroup), so mounting threw before the Roll Out
        # button existed; a later slider event then raised "Cannot access 'playBtn' before initialization"
        # and the lab-readout check failed. Keep every pg.<method> inside the host's returned API, and the
        # option names addRange and addButton read.
        text = (MODULES / "playgrounds-physics.mjs").read_text(encoding="utf-8")
        host = (MODULES / "playground-host.mjs").read_text(encoding="utf-8")
        api_block = host[host.index("    isEs: isEsActive,") :]
        api = set(re.findall(r"^\s+(\w+)[,:]", api_block[: api_block.index("\n  };")], re.M))
        used = set(re.findall(r"\bpg\.(\w+)\b", text))
        used -= {"W", "H", "c2d", "canvas", "c", "pal"}
        self.assertFalse(used - api, f"pg methods the host does not export: {sorted(used - api)}")
        self.assertNotIn("pg.addToggle({", text)
        self.assertNotRegex(text, r"\n\s+format: \(v\)")
        self.assertNotRegex(text, r"addButton\(\{\s*en: ")
        self.assertIn("let playBtn = null;", text)

    def test_all_130_en_and_es_pages_mount_playground_and_deep_lab(self) -> None:
        for p in PILLARS:
            for f in FOLIOS_BY_PILLAR[p]:
                slug = f["slug"]
                for page_path in (SRC / p / slug / "index.html", SRC / "es-mx" / p / slug / "index.html"):
                    self.assertTrue(page_path.is_file(), f"Missing {page_path}")
                    html = page_path.read_text(encoding="utf-8")
                    self.assertIn(f'data-playground-slug="{slug}"', html, page_path)
                    self.assertIn(f'data-deep-lab-slug="{slug}"', html, page_path)
                    self.assertIn('class="tp-pg-canvas"', html, page_path)
                    self.assertNotIn('style="', html, page_path)
                    pg_idx = html.index(f'data-playground-slug="{slug}"')
                    dl_idx = html.index(f'data-deep-lab-slug="{slug}"')
                    self.assertLess(pg_idx, dl_idx, f"{page_path} must render playground before Deep Lab")


class PlaygroundBrowserSmokeTests(unittest.TestCase):
    def test_flagship_playgrounds_render_interact_and_preserve_deep_lab(self) -> None:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Playwright not installed")

        routes = [
            "/math/m17/",
            "/es-mx/math/m17/",
            "/math/m15/",
            "/architecture/a07/",
            "/engineering/e06/",
            "/engineering/e03/",
            "/physics/p07/",
            "/physics/p05/",
        ]
        handler = functools.partial(_StrictCspHandler, directory=str(SRC))
        with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as httpd:
            port = httpd.server_address[1]
            t = threading.Thread(target=httpd.serve_forever, daemon=True)
            t.start()
            try:
                with sync_playwright() as pw:
                    browser = pw.chromium.launch()
                    for vp in ({"width": 1440, "height": 900}, {"width": 375, "height": 812}):
                        page = browser.new_page(viewport=vp)
                        errors: list[str] = []
                        console_errs: list[str] = []
                        page.on("pageerror", lambda e: errors.append(str(e)))
                        page.on("console", lambda m: console_errs.append(m.text) if m.type == "error" else None)
                        for route in routes:
                            if vp["width"] < 500 and route not in ("/math/m17/", "/architecture/a07/", "/physics/p07/"):
                                continue
                            resp = page.goto(f"http://127.0.0.1:{port}{route}", wait_until="load")
                            self.assertIsNotNone(resp)
                            self.assertTrue(resp.ok, route)
                            page.wait_for_timeout(350)
                            info = page.evaluate(
                                """() => {
                                  const sec = document.querySelector('.tp-playground');
                                  const cvs = sec?.querySelector('.tp-pg-canvas');
                                  const ins = sec?.querySelector('.tp-pg-insight');
                                  const btns = [...(sec?.querySelectorAll('.tp-pg-btn') || [])];
                                  const drawer = document.querySelector('details.tp-deep-lab-drawer');
                                  const ov = document.documentElement.scrollWidth > document.documentElement.clientWidth;
                                  return {
                                    hasSec: Boolean(sec),
                                    w: cvs ? cvs.width : 0,
                                    h: cvs ? cvs.height : 0,
                                    insight: ins ? ins.textContent.trim() : '',
                                    btnCount: btns.length,
                                    drawerClosed: drawer ? !drawer.open : false,
                                    overflow: ov,
                                  };
                                }"""
                            )
                            self.assertTrue(info["hasSec"], route)
                            self.assertGreater(info["w"], 100, route)
                            self.assertGreater(info["h"], 100, route)
                            self.assertTrue(len(info["insight"]) > 10, route)
                            self.assertTrue(info["drawerClosed"], route)
                            self.assertFalse(info["overflow"], f"Overflow on {route} @ {vp}")

                            if vp["width"] > 1000:
                                # Click a playground button (if present) and also open Deep Lab
                                btn = page.locator(".tp-pg-btn").first
                                if btn.count() > 0:
                                    btn.click()
                                    page.wait_for_timeout(120)
                                page.locator("summary.tp-deep-lab-summary").click()
                                page.wait_for_timeout(180)
                                is_open = page.evaluate("() => document.querySelector('details.tp-deep-lab-drawer')?.open === true")
                                self.assertTrue(is_open, route)
                            self.assertEqual(errors, [], f"Page errors on {route}: {errors}")
                            self.assertEqual(console_errs, [], f"Console errors on {route}: {console_errs}")

                        # Council regressions check (desktop): Deep Lab Dark Mode WebGL2, M.10 Betti-1, M.16 9-cap, M.17 keyboard
                        if vp["width"] > 1000:
                            # Test CSP securitypolicyviolation listener + 1-click Deep Lab bridge
                            page.add_init_script(
                                """window.__cspViolations = [];
                                document.addEventListener('securitypolicyviolation', (e) => {
                                  window.__cspViolations.push(e.violatedDirective + ':' + e.effectiveDirective);
                                });"""
                            )
                            page.goto(f"http://127.0.0.1:{port}/math/m17/", wait_until="load")
                            page.wait_for_timeout(250)
                            bridge_btn = page.locator(".tp-pg-bridge-btn")
                            self.assertEqual(bridge_btn.count(), 1, "Missing sibling .tp-pg-bridge-btn on /math/m17/")
                            # Confirm bridge button is NOT inside live region .tp-pg-insight
                            inside_live = page.evaluate(
                                "() => Boolean(document.querySelector('.tp-pg-insight .tp-pg-bridge-btn'))"
                            )
                            self.assertFalse(inside_live, "Bridge button must not sit inside aria-live .tp-pg-insight")
                            bridge_btn.click()
                            page.wait_for_timeout(200)
                            bridge_state = page.evaluate(
                                """() => ({
                                  open: document.querySelector('details.tp-deep-lab-drawer')?.open === true,
                                  focusedSummary: document.activeElement?.matches('summary.tp-deep-lab-summary') === true,
                                  csp: window.__cspViolations || [],
                                })"""
                            )
                            self.assertTrue(bridge_state["open"], "Bridge click must open Deep Lab drawer")
                            self.assertTrue(bridge_state["focusedSummary"], "Bridge click must focus Deep Lab summary")
                            self.assertEqual(bridge_state["csp"], [], f"CSP violations on bridge click: {bridge_state['csp']}")

                            page.goto(f"http://127.0.0.1:{port}/math/m07/", wait_until="load")
                            page.wait_for_timeout(220)
                            page.get_by_role("button", name="Reset Optimal Strategy").click()
                            page.wait_for_timeout(120)
                            self.assertIn("-1.20s", page.locator(".tp-pg-insight").inner_text())

                            page.goto(f"http://127.0.0.1:{port}/physics/p11/", wait_until="load")
                            page.wait_for_timeout(220)
                            # Clear initial error on q4, then inject weight-3 X logical error {0, 3, 6} -> Wait: check column X_L=[0,3], Z_B=[6,7] -> row {0,1,2} crosses left-right! Let's check exact row/col via Z checks.
                            # In p11: Z-TL=[0,1,3,4], Z-BR=[4,5,7,8], Z-T=[1,2], Z-B=[6,7]. So qX=[0,3,6] hits Z-TL twice (0), Z-BR 0 (0), Z-T 0 (0), Z-B once (1)!
                            # qX=[0,4,8] hits Z-TL twice (0), Z-BR twice (0), Z-T 0 (0), Z-B 0 (0) => true zero-syndrome logical error!
                            page.get_by_role("button", name="X Flip").click()
                            # Clear initial error on q4 first, THEN focus canvas before pressing arrow/Enter keys
                            page.get_by_role("button", name="Heal Error").click()
                            page.wait_for_timeout(80)
                            page.locator("canvas.tp-pg-canvas").focus()
                            # Cursor starts at 4 -> Enter sets qX[4]=true; Left+Up -> 0; Down+Right+Down+Right -> 8
                            page.keyboard.press("Enter")  # q4
                            page.keyboard.press("ArrowLeft")
                            page.keyboard.press("ArrowUp")
                            page.keyboard.press("Enter")  # q0
                            page.keyboard.press("ArrowRight")
                            page.keyboard.press("ArrowRight")
                            page.keyboard.press("ArrowDown")
                            page.keyboard.press("ArrowDown")
                            page.keyboard.press("Enter")  # q8
                            page.wait_for_timeout(100)
                            self.assertIn("Silent logical error", page.locator(".tp-pg-insight").inner_text())
                            page.get_by_role("button", name="Heal Error").click()
                            page.wait_for_timeout(100)
                            self.assertIn("Silent logical error", page.locator(".tp-pg-insight").inner_text())

                            page.goto(f"http://127.0.0.1:{port}/math/m17/", wait_until="load")
                            page.wait_for_timeout(250)
                            page.evaluate("() => { document.documentElement.setAttribute('data-theme', 'blueprint'); document.documentElement.setAttribute('data-plate-theme', 'dark'); }")
                            page.locator("summary.tp-deep-lab-summary").click()
                            page.wait_for_timeout(300)
                            wgl_info = page.evaluate(
                                """() => {
                                  const w = document.querySelector('canvas.tp-webgl-canvas');
                                  if (!w) return { ok: false };
                                  const rect = w.getBoundingClientRect();
                                  return { ok: true, cw: w.clientWidth, ch: w.clientHeight, w: w.width, h: w.height, rw: rect.width };
                                }"""
                            )
                            self.assertTrue(wgl_info["ok"], "Missing WebGL2 canvas on /math/m17/")
                            self.assertGreater(wgl_info["cw"], 200)
                            self.assertGreater(wgl_info["ch"], 150)

                            page.locator("canvas.tp-pg-canvas").focus()
                            page.keyboard.press("Enter")
                            page.wait_for_timeout(120)
                            m17_txt = page.locator(".tp-pg-insight").inner_text()
                            self.assertIn("clash", m17_txt.lower())

                            page.goto(f"http://127.0.0.1:{port}/math/m10/", wait_until="load")
                            page.wait_for_timeout(250)
                            page.locator(".tp-pg-range").fill("120")
                            page.locator(".tp-pg-range").dispatch_event("input")
                            page.wait_for_timeout(120)
                            m10_txt = page.locator(".tp-pg-insight").inner_text()
                            self.assertIn("0 open loop(s)", m10_txt)

                            page.goto(f"http://127.0.0.1:{port}/math/m16/", wait_until="load")
                            page.wait_for_timeout(250)
                            m16_txt = page.locator(".tp-pg-insight").inner_text()
                            self.assertIn("9 tiles chosen", m16_txt)
                        page.close()
                    browser.close()
            finally:
                httpd.shutdown()
                httpd.server_close()


if __name__ == "__main__":
    unittest.main()
