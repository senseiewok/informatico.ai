#!/usr/bin/env python3
"""Verification suite for Informatico.ai Cross-Scale Essays (16) and Toolchain Guides (2) Law 24 playgrounds."""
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

from folios.essays import ESSAYS  # noqa: E402
from folios.playgrounds_essays_meta import ESSAYS_PLAYGROUNDS_META  # noqa: E402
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


class EssaysAndGuidesStaticTests(unittest.TestCase):
    def test_all_16_essays_and_2_guides_have_metadata_and_js(self) -> None:
        slugs = [e["slug"] for e in ESSAYS]
        self.assertGreaterEqual(len(slugs), 18)
        self.assertEqual(set(ESSAYS_PLAYGROUNDS_META.keys()), set(slugs))
        e_js = (MODULES / "playgrounds-essays.mjs").read_text(encoding="utf-8")
        for s in slugs:
            self.assertIn(f'"{s}"', e_js, f"Missing essay {s} in playgrounds-essays.mjs")

        t_js = (MODULES / "playgrounds-toolchain.mjs").read_text(encoding="utf-8")
        for g in ("proof-observatory", "ai-loop"):
            self.assertIn(g, TOOLCHAIN_PLAYGROUNDS_META)
            self.assertIn(f'"{g}"', t_js)

    def test_strict_csp_and_guardrails(self) -> None:
        forbidden_dom = re.compile(r"\.innerHTML\b|\.outerHTML\b|insertAdjacentHTML|\.style\.|\beval\s*\(|new\s+Function\b")
        leak_words = "|".join(["senseiewok" + r"\.ai", "our " + "lab", "nuestro " + "laboratorio"])
        forbidden_claims = re.compile(
            rf"\b(?:VERIFIED|CERTIFIED|GUARANTEED|PROVEN|QED|STERILE|ERADICAT|CURE|CURED|CURING|{leak_words})\b",
            re.IGNORECASE,
        )
        for p in (
            MODULES / "playgrounds-essays.mjs",
            MODULES / "playgrounds-toolchain.mjs",
            ROOT / "tools" / "folios" / "playgrounds_essays_meta.py",
            ROOT / "tools" / "folios" / "playgrounds_toolchain_meta.py",
        ):
            txt = p.read_text(encoding="utf-8")
            self.assertIsNone(forbidden_dom.search(txt), f"CSP token in {p.name}")
            self.assertIsNone(forbidden_claims.search(txt), f"Forbidden claim/leak in {p.name}")

    def test_all_32_essay_and_4_guide_pages_mount_playground(self) -> None:
        for e in ESSAYS:
            s = e["slug"]
            for path in (SRC / "essays" / s / "index.html", SRC / "es-mx" / "essays" / s / "index.html"):
                html = path.read_text(encoding="utf-8")
                self.assertIn(f'data-playground-slug="{s}"', html, path)
                self.assertIn('data-playground-pillar="essays"', html, path)
                self.assertIn(f'data-deep-lab-slug="{s}"', html, path)
                self.assertIsNone(re.search(r'(?<!-)\bstyle="', html), f"Inline style in {path}")
        for g in ("proof-observatory", "ai-loop"):
            for path in (SRC / "toolchain" / g / "index.html", SRC / "es-mx" / "toolchain" / g / "index.html"):
                html = path.read_text(encoding="utf-8")
                self.assertIn(f'data-playground-slug="{g}"', html, path)
                self.assertIn('data-playground-pillar="toolchain"', html, path)
                self.assertIsNone(re.search(r'(?<!-)\bstyle="', html), f"Inline style in {path}")


class EssaysAndGuidesBrowserTests(unittest.TestCase):
    def test_essays_and_guides_render_under_strict_csp(self) -> None:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            self.skipTest("Playwright not installed")

        handler = functools.partial(_StrictCspHandler, directory=str(SRC))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        port = server.server_address[1]
        threading.Thread(target=server.serve_forever, daemon=True).start()

        routes = [f"/essays/{e['slug']}/" for e in ESSAYS] + [
            "/es-mx/essays/barriers-pores-clocks/",
            "/toolchain/proof-observatory/",
            "/toolchain/ai-loop/",
            "/es-mx/toolchain/ai-loop/",
        ]
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                try:
                    page = browser.new_page(viewport={"width": 1440, "height": 900})
                    errors: list[str] = []
                    csp: list[str] = []
                    page.on("pageerror", lambda err: errors.append(str(err)))
                    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
                    page.add_init_script(
                        "window.__csp = [];"
                        "document.addEventListener('securitypolicyviolation', e => window.__csp.push(`${e.violatedDirective}:${e.blockedURI}`));"
                    )
                    for r in routes:
                        page.goto(f"http://127.0.0.1:{port}{r}", wait_until="networkidle")
                        page.wait_for_selector("section.tp-playground[data-playground-bound='true']")
                        page.wait_for_function("() => (document.querySelector('.tp-pg-insight')?.textContent || '').trim().length > 0")
                        self.assertFalse(page.evaluate("document.documentElement.scrollWidth > window.innerWidth + 1"), f"Overflow on {r}")
                        csp.extend(page.evaluate("window.__csp || []"))

                    self.assertEqual(csp, [], f"CSP violations: {csp}")
                    self.assertEqual(errors, [], f"Errors: {errors}")
                finally:
                    browser.close()
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
