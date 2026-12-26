#!/usr/bin/env python3
"""Articles on a phone, and the short Story reading mode.

What was reproduced at 390x844 with real touch events before the fix (2026-12-25):

- every toy canvas had `touch-action: none`, so a finger that landed on one could not scroll the page;
- numbers painted in a drawing are about 5 pixels tall there, and many were nowhere in the page text;
- in Story mode on E.05 the "4 Stages" and "Knockout" buttons did nothing, because their sections are folded
  away, and the reading time stayed that of the whole article;
- there was no link from the section bar to the toy.

The first class reads the built files. The second drives a browser and is skipped without Playwright or Chromium
(set CHROME_PATH to use another Chromium-based browser, such as Edge).
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover
    sync_playwright = None

from tests.test_a11y_axe import _load_csp_header, find_chrome
from tests.test_film_facade_browser import serve_with_headers

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
BAR = re.compile(r'<nav class="(?:tp-act|tp-essay|tg)-jump-bar".*?</nav>', re.S)
TOY_STATE = """() => {
  const s = document.querySelector('.tp-playground');
  return JSON.stringify([s.querySelector('.tp-pg-insight').textContent,
    [...s.querySelectorAll('input')].map((i) => i.value),
    [...s.querySelectorAll('.tp-pg-btn')].map((b) => b.getAttribute('aria-pressed'))]);
}"""


class PhoneReadingStaticTests(unittest.TestCase):
    def test_no_canvas_swallows_a_vertical_swipe(self) -> None:
        css = (SRC / "informatico.css").read_text(encoding="utf-8")
        for rule in (".tp-pg-canvas", ".tp-glb-canvas", ".tp-webgl-canvas:not([hidden])"):
            self.assertRegex(css, re.escape(rule) + r" \{[^}]*touch-action: pan-y pinch-zoom;", rule)
        for name in ("cult-classics.css", "sagrada-familia.css"):
            self.assertNotRegex((SRC / name).read_text(encoding="utf-8"), r"touch-action:\s*none", name)

    def test_every_article_with_a_toy_links_to_it_first(self) -> None:
        pages = [p for p in SRC.rglob("index.html") if "tp-pg-canvas" in p.read_text(encoding="utf-8")]
        self.assertGreater(len(pages), 200)
        for path in pages:
            html = path.read_text(encoding="utf-8")
            rel = path.relative_to(SRC).as_posix()
            bar = BAR.search(html)
            self.assertIsNotNone(bar, rel)
            first = re.search(r'<a [^>]*href="#([^"]+)"[^>]*>([^<]+)</a>', bar.group(0))
            self.assertEqual(first.group(2), "Jugar" if rel.startswith("es-mx/") else "Play", rel)
            self.assertTrue(first.group(1).startswith("tp-pg-title-"), rel)
            self.assertEqual(html.count(f'id="{first.group(1)}"'), 1, rel)


@unittest.skipUnless(sync_playwright and find_chrome(), "Playwright or Chromium is not installed")
class PhoneReadingBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.httpd, cls.base = serve_with_headers(SRC, {"Content-Security-Policy": _load_csp_header()})
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(executable_path=find_chrome())

    @classmethod
    def tearDownClass(cls) -> None:
        cls.browser.close()
        cls.pw.stop()
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def setUp(self) -> None:
        self.ctx = self.browser.new_context(
            viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True, device_scale_factor=2,
            reduced_motion="reduce")
        self.page = self.ctx.new_page()
        self.errors: list[str] = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.cdp = self.ctx.new_cdp_session(self.page)

    def tearDown(self) -> None:
        self.ctx.close()
        self.assertEqual(self.errors, [])

    def open_toy(self, route: str) -> dict:
        self.page.goto(self.base + route)
        self.page.wait_for_selector(".tp-pg-insight:not(:empty)", state="attached")
        return self.toy_box()

    def toy_box(self) -> dict:
        self.page.evaluate("document.querySelector('.tp-pg-canvas').scrollIntoView({block: 'center', behavior: 'instant'})")
        self.page.wait_for_timeout(200)
        return self.page.locator(".tp-pg-canvas").bounding_box()

    def finger(self, x0: float, y0: float, x1: float, y1: float) -> None:
        def send(kind: str, *points: tuple[float, float]) -> None:
            self.cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": x, "y": y} for x, y in points]})
        send("touchStart", (x0, y0))
        for i in range(1, 13):
            send("touchMove", (x0 + (x1 - x0) * i / 12, y0 + (y1 - y0) * i / 12))
            self.page.wait_for_timeout(16)
        send("touchEnd")
        self.page.wait_for_timeout(300)

    def test_a_swipe_up_scrolls_the_page_and_leaves_the_toy_alone(self) -> None:
        for route in ("engineering/e18/", "architecture/a05/", "physics/p07/", "essays/satellite-that-never-set/"):
            with self.subTest(route):
                box = self.open_toy(route)
                for how in self.page.eval_on_selector_all("canvas", "(all) => all.map((c) => getComputedStyle(c).touchAction)"):
                    self.assertIn("pan-y", how)
                before, y = self.page.evaluate(TOY_STATE), self.page.evaluate("scrollY")
                x, mid = box["x"] + box["width"] * 0.45, box["y"] + box["height"] / 2
                self.finger(x, mid + 40, x + 4, mid - 140)
                self.assertGreater(self.page.evaluate("scrollY") - y, 80)
                self.assertEqual(self.page.evaluate(TOY_STATE), before)

    def test_a_sideways_drag_plays_the_toy(self) -> None:
        for route in ("physics/p07/", "essays/satellite-that-never-set/", "architecture/a01/"):
            with self.subTest(route):
                box = self.open_toy(route)
                before, y = self.page.evaluate(TOY_STATE), self.page.evaluate("scrollY")
                left, row = box["x"], box["y"] + box["height"] * 0.5
                self.finger(left + box["width"] * 0.25, row, left + box["width"] * 0.5, row + 12)
                self.assertNotEqual(self.page.evaluate(TOY_STATE), before)
                self.assertEqual(self.page.evaluate("scrollY"), y)

    def test_toys_moved_up_and_down_have_another_way(self) -> None:
        box = self.open_toy("architecture/a15/")  # tent masts: a slider for the mast you tapped
        slider = self.page.get_by_role("slider", name="Mast height")
        before = self.page.locator(".tp-pg-readout").inner_text()
        slider.evaluate("(e) => { e.value = 10; e.dispatchEvent(new Event('input', { bubbles: true })); }")
        self.page.wait_for_timeout(100)
        self.assertNotEqual(self.page.locator(".tp-pg-readout").inner_text(), before)
        box = self.open_toy("math/m09/")  # piles and pits: tap one, then tap its new place
        before = self.page.evaluate(TOY_STATE)
        for x, y in ((145, 120), (250, 330)):
            self.page.touchscreen.tap(box["x"] + x / 760 * box["width"], box["y"] + y / 400 * box["height"])
            self.page.wait_for_timeout(100)
        self.assertNotEqual(self.page.evaluate(TOY_STATE), before)

    def test_painted_numbers_are_page_text_on_a_phone_in_both_languages(self) -> None:
        for route, label, value in (
            ("architecture/a18/", "Floor Shade", r"\d+\.\d%"), ("es-mx/architecture/a18/", "Sombra en Piso", r"\d+\.\d%"),
            ("engineering/e02/", "Wall shear τw", r"\d+\.\d Pa"), ("es-mx/timegravity/t02/", "Error de distancia por día", r"\d+\.\d km"),
        ):
            with self.subTest(route):
                self.open_toy(route)
                text = self.page.locator(".tp-pg-readout").inner_text()
                self.assertRegex(text, re.escape(label) + r"\s+" + value)

    def test_story_buttons_reach_folded_sections(self) -> None:
        self.ctx.add_init_script("if (location.protocol === 'http:') localStorage.setItem('informatico.readerDepth.v1', 'story')")
        for route in ("engineering/e05/", "es-mx/engineering/e05/", "essays/mesoscopic-floor/"):
            self.page.goto(self.base + route)
            hrefs = self.page.eval_on_selector_all("[class*=jump-bar] a", "(all) => all.map((a) => a.getAttribute('href'))")
            for href in hrefs:
                with self.subTest(route + href):
                    self.page.goto("about:blank")
                    self.page.goto(self.base + route)
                    self.page.wait_for_selector(".tp-depth-btn")
                    link = self.page.locator(f'[class*=jump-bar] a[href="{href}"]')
                    link.scroll_into_view_if_needed()
                    link.tap()
                    self.page.wait_for_timeout(700)
                    top = self.page.evaluate("(h) => { const e = document.querySelector(h); return e.getClientRects().length ? e.getBoundingClientRect().top : -1; }", href)
                    self.assertTrue(50 <= top < 640, top)
            self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth - innerWidth"), 0)
        self.assertEqual(self.page.evaluate("localStorage.getItem('informatico.readerDepth.v1')"), "story")

    def test_story_time_and_hint_describe_the_page(self) -> None:
        minutes = "() => Number(document.querySelector('.tp-kicker').textContent.match(/(\\d+) min/)[1])"
        hint = self.page.locator(".tp-depth-hint")
        for route, full in (
            ("engineering/e05/", "Everything: the story, the toy, the proof and the data lab."),
            ("es-mx/engineering/e05/", "Todo: la historia, el juguete, la prueba y el laboratorio de datos."),
            ("essays/mesoscopic-floor/", "Everything: the story, the toy and the data lab."),
        ):
            with self.subTest(route):
                self.page.goto(self.base + route)
                self.page.wait_for_selector(".tp-depth-btn")
                self.assertEqual(hint.inner_text(), full)
                published = self.page.evaluate(minutes)
                self.page.locator(".tp-depth-btn").first.tap()
                if "essays" in route:  # nothing is folded there, so both modes are the same article
                    self.assertEqual(self.page.evaluate(minutes), published)
                    self.assertNotIn("folded below", hint.inner_text())
                else:
                    self.assertLess(self.page.evaluate(minutes), published)
                self.page.locator(".tp-depth-btn").last.tap()
                self.assertEqual(self.page.evaluate(minutes), published)

    def test_section_bar_is_one_line(self) -> None:
        for route in ("engineering/e18/", "timegravity/t02/", "es-mx/essays/mesoscopic-floor/", "toolchain/ai-loop/"):
            with self.subTest(route):
                self.page.goto(self.base + route)
                rows = self.page.evaluate("() => new Set([...document.querySelectorAll('[class*=jump-bar] a')].map((a) => Math.round(a.getBoundingClientRect().top))).size")
                self.assertEqual(rows, 1)


if __name__ == "__main__":
    unittest.main()
