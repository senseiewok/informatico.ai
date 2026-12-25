#!/usr/bin/env python3
"""Tests for the "Fool our checker" puzzle: the ray count is honest, each round can be fooled and catches what it
says it catches, the size of the remaining hole matches the page, and the pages are static, bilingual and CSP-safe."""
from __future__ import annotations

import json
import http.server
import re
import shutil
import subprocess
import threading
import unittest
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
MODULE = SRC / "modules" / "fool-our-checker.mjs"
PAGES = ("fool-our-checker/index.html", "es-mx/fool-our-checker/index.html")

NODE = """
const { RAYS, TOLERANCE, FIVE_HEIGHTS, START, truth, countRays, judge, TEXT } = await import(process.argv[1]);
const s = (round, over) => ({ ...START, round, ...over });
let gap = 0;
for (let i = 30; i <= 300; i += 3) gap = Math.max(gap, Math.abs(countRays(i / 100) - truth(i / 100)));
let hole = 0;
for (let p = 100; p <= 300; p += 1) for (let m = 50; m <= 150; m += 1) for (const minus of [false, true]) {
  const r = judge(s(3, { p: p / 100, m: m / 100, minus }));
  if (r.fooled) hole = Math.max(hole, r.worst);
}
const counted = [0.3, 0.8, 1.7, 3].map((h) => [countRays(h) * RAYS, truth(h) * RAYS]);
console.log(JSON.stringify({
  counted,
  RAYS, TOLERANCE, heights: FIVE_HEIGHTS.length, gap, hole,
  start: judge(s(0, {})).results,
  right: [0, 1, 2, 3].map((r) => judge(s(r, { minus: false }))),
  dimFoolsRound1: judge(s(0, { minus: false, m: 0.6 })).fooled,
  dimCaughtRound2: judge(s(1, { minus: false, m: 0.6 })).fooled,
  bendFoolsRound2: judge(s(1, { minus: false, p: 1.5 })).fooled,
  bendCaughtRound3: judge(s(2, { minus: false, p: 1.5, h: 0.5 })).fooled,
  luckyHeightFoolsRound3: judge(s(2, { minus: false, p: 1.5, h: 1 })).fooled,
  luckyHeightCaughtRound4: judge(s(3, { minus: false, p: 1.5, h: 1 })).fooled,
  minusEverFools: [0, 1, 2, 3].some((r) => [0.3, 1, 3].some((h) => [1, 1.5, 2, 3].some((p) => [0.5, 1, 1.5].some((m) => judge(s(r, { h, p, m, minus: true })).fooled)))),
  text: Object.fromEntries(["en", "es"].map((l) => [l, { keys: Object.keys(TEXT[l]), checks: TEXT[l].checks.length, hints: TEXT[l].hints.length, end: TEXT[l].end, rays: TEXT[l].checks[2][1] }])),
}));
"""


class FoolOurCheckerTests(unittest.TestCase):
    @unittest.skipIf(shutil.which("node") is None, "Node.js is not installed")
    def test_checks_behave_as_the_page_says(self) -> None:
        res = subprocess.run(["node", "--input-type=module", "-e", NODE, MODULE.as_uri()], capture_output=True, text=True, encoding="utf-8", timeout=120)
        self.assertEqual(res.returncode, 0, res.stderr)
        d = json.loads(res.stdout)
        self.assertLess(d["gap"], 0.005, "ray count drifts from the known answer")
        for got, known in d["counted"]:
            self.assertAlmostEqual(got, round(got), places=6, msg="a count of rays is a whole number")
            self.assertNotAlmostEqual(got, known, places=3, msg="the count must not be the known answer in disguise")
        self.assertEqual(d["start"], [False], "the opening formula must be caught")
        for r in d["right"]:
            self.assertTrue(all(r["results"]) and r["right"] and not r["fooled"])
        self.assertFalse(d["minusEverFools"], "the hint says the minus sign never works")
        self.assertTrue(d["dimFoolsRound1"] and d["bendFoolsRound2"] and d["luckyHeightFoolsRound3"])
        self.assertFalse(d["dimCaughtRound2"] or d["bendCaughtRound3"] or d["luckyHeightCaughtRound4"])
        # The numbers printed on the page.
        self.assertEqual((d["RAYS"], d["TOLERANCE"], d["heights"]), (40000, 0.015, 5))
        self.assertEqual(f"{d['hole']:.1f}", "1.6")
        for lang in ("en", "es"):
            self.assertIn("1.6", d["text"][lang]["end"])
            self.assertIn("40,000", d["text"][lang]["rays"])
            self.assertEqual((d["text"][lang]["checks"], d["text"][lang]["hints"]), (4, 4))
        self.assertEqual(d["text"]["en"]["keys"], d["text"]["es"]["keys"])

    def test_pages_are_static_bilingual_and_csp_safe(self) -> None:
        js = MODULE.read_text(encoding="utf-8")
        hooks = set(re.findall(r'\$\("([a-z-]+)"\)', js)) | {"h", "p", "m"}
        for banned in (".innerHTML", ".outerHTML", "insertAdjacentHTML", ".style.", "cssText", 'setAttribute("style"', "eval(", "new Function", "fetch(", "localStorage"):
            self.assertNotIn(banned, js)
        body = re.search(r"export function countRays.*?\n}\n", js, re.S).group(0)
        self.assertNotRegex(body, r"truth|claimed", "the ray count may not use a formula")
        for rel in PAGES:
            html = (SRC / rel).read_text(encoding="utf-8")
            self.assertEqual(html.count("<h1"), 1, rel)
            self.assertNotIn(" style=", html, rel)
            self.assertNotRegex(html, r"<script(?![^>]*type=\"application/ld\+json\")(?![^>]*src=)", rel)
            for hook in hooks:
                self.assertEqual(html.count(f'data-foc="{hook}"'), 1, f"{rel}: {hook}")
            self.assertIn("1.5 p", html, rel)
        es = (SRC / PAGES[1]).read_text(encoding="utf-8")
        self.assertIn(">Engaña a nuestro verificador</h1>", es)
        self.assertIn(">No confíes en la IA. No confíes en nosotros. Ponlo a prueba.</h2>", es)

    def test_page_is_reachable_and_about_no_longer_points_to_closed_issues(self) -> None:
        for rel in ("index.html", "es-mx/index.html", "about/index.html", "es-mx/about/index.html"):
            html = (SRC / rel).read_text(encoding="utf-8")
            self.assertIn("fool-our-checker/", html, rel)
            self.assertNotIn("open an issue", html, rel)
            self.assertNotIn("abre un issue", html, rel)


class FoolOurCheckerBrowserTests(unittest.TestCase):
    """Plays all four rounds in a real browser, under the site's own Content-Security-Policy."""

    def test_playing_every_round_in_both_languages(self) -> None:
        try:
            from playwright.sync_api import Error, sync_playwright
        except ImportError:
            self.skipTest("Playwright is not installed")
        csp = re.search(r'always set Content-Security-Policy "([^"]+)"', (ROOT / "deploy" / "htaccess.txt").read_text(encoding="utf-8")).group(1)

        class Handler(http.server.SimpleHTTPRequestHandler):
            extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript"}

            def end_headers(self) -> None:
                self.send_header("Content-Security-Policy", csp)
                super().end_headers()

            def log_message(self, *args) -> None:
                pass

        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(SRC)))
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        with sync_playwright() as p:
            try:
                browser = p.chromium.launch()
            except Error as exc:
                self.skipTest(f"no browser: {str(exc)[:80]}")
            en = dict(caught="Caught", fooled="You fooled it", second="Round 2", right="That one is right", ok="Passed", no="Caught", sign="plus sign", end="1.6 points", failed="Did not pass: Touching gives all", rounds="Rounds", signs="Sign in the formula")
            es = dict(caught="Te descubrió", fooled="Lo engañaste", second="Ronda 2", right="Esa es la correcta", ok="Pasó", no="Descubierta", sign="signo más", end="1.6 puntos", failed="No pasó: Pegado recibe todo", rounds="Rondas", signs="Signo de la fórmula")
            for path, w, other in (("fool-our-checker/", en, es), ("es-mx/fool-our-checker/", es, en)):
                caught, fooled, second = w["caught"], w["fooled"], w["second"]
                page = browser.new_page(viewport={"width": 375, "height": 812})
                errors: list[str] = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.goto(f"http://127.0.0.1:{server.server_port}/{path}")
                page.locator("#foc-app.foc-ready").wait_for()
                title = page.locator('[data-foc="verdict-title"]')
                text = page.locator('[data-foc="verdict-text"]')
                marks = lambda: page.locator('[data-foc="checks"] li > span:last-child').all_inner_texts()
                slide = lambda k, v: page.eval_on_selector(f"#foc-{k}", "(e, v) => { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }", str(v))
                ceiling = lambda: float(page.locator(".foc-ceiling").get_attribute("cy"))
                fill = lambda: float(page.locator('[data-foc="fill"]').get_attribute("width"))
                self.assertEqual(title.inner_text(), caught)
                self.assertEqual(marks(), [w["no"]])
                self.assertIn(w["sign"], text.inner_text())
                page.click('[data-foc="plus"]')
                self.assertEqual((title.inner_text(), marks()), (w["right"], [w["ok"]]))
                # The drawing: every bright ray ends at the ceiling, about the right share are bright, and the bar is to scale.
                # A lower ceiling catches more of them.
                bright = []
                for h, share in ((0.5, 0.8), (2, 0.2)):
                    slide("h", h)
                    low = ceiling()
                    rays = page.eval_on_selector_all(".foc-ray", "all => all.map((e) => [e.classList.contains('foc-ray-hit'), +e.getAttribute('y2')])")
                    self.assertTrue(all(abs(y - low) < 0.01 for hit, y in rays if hit))
                    bright.append(sum(hit for hit, _ in rays) / len(rays))
                    self.assertAlmostEqual(bright[-1], share, delta=0.07)
                    self.assertAlmostEqual(fill(), 100 * share, delta=0.1)
                slide("h", 0.5)
                self.assertGreater(ceiling(), low, "raising the ceiling must move it up")
                slide("h", 0.8)
                page.locator("#foc-m").focus()
                page.keyboard.press("ArrowLeft")
                self.assertEqual(title.inner_text(), fooled)
                go = page.locator('[data-foc="next"]')
                for theme in ("light", "blueprint"):
                    page.evaluate("t => { document.documentElement.dataset.theme = t }", theme)
                    page.mouse.move(0, 0)
                    rest = go.evaluate("e => [getComputedStyle(e).color, getComputedStyle(e).backgroundColor]")
                    go.hover()
                    self.assertEqual(go.evaluate("e => [getComputedStyle(e).color, getComputedStyle(e).backgroundColor]"), rest, theme)
                go.click()
                self.assertEqual(page.evaluate("document.activeElement.textContent"), second)
                self.assertEqual((title.inner_text(), marks()), (caught, [w["ok"], w["no"]]))
                page.wait_for_function("t => document.querySelector('[data-foc=said]').textContent.includes(t)", arg=w["failed"])
                slide("m", 1)
                slide("p", 1.5)
                self.assertEqual((title.inner_text(), marks()), (fooled, [w["ok"]] * 2))
                go.click()
                self.assertEqual((title.inner_text(), marks()), (caught, [w["ok"], w["ok"], w["no"]]))
                slide("h", 1)
                self.assertEqual((title.inner_text(), marks()), (fooled, [w["ok"]] * 3))
                go.click()
                self.assertEqual((title.inner_text(), marks()), (caught, [w["ok"]] * 3 + [w["no"]]))
                slide("p", 1.95)
                self.assertEqual((title.inner_text(), marks()), (fooled, [w["ok"]] * 4))
                self.assertIn(w["end"], text.inner_text())
                self.assertTrue(go.is_hidden())
                # Sliding tells a screen reader nothing until it settles.
                page.wait_for_function("t => document.querySelector('[data-foc=said]').textContent.includes(t)", arg=w["end"])
                page.evaluate("() => { window.said = 0; new MutationObserver(() => { window.said += 1; }).observe(document.querySelector('[data-foc=said]'), { childList: true, characterData: true, subtree: true }); }")
                for step in range(20):
                    slide("p", 1.94 if step % 2 else 1.96)
                self.assertEqual(page.evaluate("window.said"), 0)
                label = lambda s: page.locator(s).get_attribute("aria-label")
                self.assertEqual((label('[data-foc="rounds"]'), label(".foc-signs")), (w["rounds"], w["signs"]))
                page.locator("#tp-lang-toggle").click()
                self.assertEqual(title.inner_text(), other["fooled"])
                self.assertEqual((label('[data-foc="rounds"]'), label(".foc-signs")), (other["rounds"], other["signs"]))
                self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)
                self.assertEqual(errors, [])
                page.close()
            browser.close()


if __name__ == "__main__":
    unittest.main()
