"""The live Space picture: on the cover, in the menu, and the physics its scenes claim."""
from __future__ import annotations

import functools
import http.server
import json
import math
import re
import shutil
import subprocess
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OBS = (SRC / "modules" / "space-observatory.mjs").read_text(encoding="utf-8")
LANGS = ("", "es-mx/")

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # the static checks still run
    sync_playwright = None


def page(rel: str) -> str:
    return (SRC / rel / "index.html").read_text(encoding="utf-8")


class StaticTests(unittest.TestCase):
    def test_menu_has_space_on_every_page_and_marks_it_on_its_own(self) -> None:
        for lang in LANGS:
            label = "Espacio" if lang else "Space"
            for rel in ("", "space", "math/m01", "about", "essays"):
                nav = re.search(r'<nav class="tp-nav".*?</nav>', page(lang + rel), re.S).group(0)
                link = re.search(r'<a [^>]*data-tp-nav="space"[^>]*>([^<]*)</a>', nav)
                self.assertEqual(link.group(1), label, lang + rel)
                self.assertEqual('aria-current="page"' in link.group(0), rel == "space", lang + rel)

    def test_cover_section_is_a_still_first_and_links_the_four_places(self) -> None:
        for lang in LANGS:
            sec = re.search(r'<section class="tp-cover-space".*?</section>', page(lang), re.S).group(0)
            self.assertIn("data-space-lazy", sec)
            self.assertRegex(sec, r'<div class="tp-space-gl-wrap"[^>]* hidden>')
            self.assertRegex(sec, r'<img src="[^"]*plates/s01\.png\?v=\w{8}" width="1200" height="630" loading="lazy"')
            self.assertEqual(
                re.findall(r'<a class="[^"]+" href="\./([^"]+)"', sec),
                ["space/", "space/radiation-collapse-spiral-ladder/", "space/lunar-base-oxygen-vaults-mobility/", "space/#space-sim-lab"],
            )
            self.assertIn('id="space-sim-lab"', page(lang + "space"))
            self.assertEqual(sec.count("tp-cta-primary"), 1)

    def test_the_live_module_is_never_a_static_import(self) -> None:
        main = (SRC / "modules" / "main.mjs").read_text(encoding="utf-8")
        self.assertNotRegex(main, r'(?m)^\s*import\b(?!\().*space-observatory', "every page loads main.mjs")
        self.assertIn('import("./space-observatory.mjs")', main)
        for lang in LANGS:
            self.assertNotIn("space-observatory", page(lang))

    def test_particles_need_no_buffer_and_frames_allocate_nothing(self) -> None:
        self.assertIn("export const PARTICLES_DESKTOP = 32768;", OBS)
        self.assertIn("export const PARTICLES_COMPACT = 8192;", OBS)
        self.assertIn("gl_InstanceID", OBS)
        fill = OBS[OBS.index("  function fillGeometryBuffers"):OBS.index("  function haloPhase(")]
        draw = OBS[OBS.index("  function drawFrame()"):OBS.index("  function stopLoop()")]
        for name, block in (("fill", fill), ("draw", draw)):
            self.assertNotRegex(block, r"\bnew \w+|\.subarray\(|\.slice\(|\.map\(|= \[|return \{|of \[", name)

    def test_no_smoothstep_has_its_limits_reversed(self) -> None:
        """GLSL leaves smoothstep(a, b, x) undefined when a >= b."""
        named = {"RL": 0.42, "RMAX": 2.75, "RL + 0.12": 0.54, "RMAX - 0.8": 1.95}
        calls = re.findall(r"(?<!\w)smoothstep\(([^,]+), ([^,]+),", OBS)
        self.assertEqual(len(calls), OBS.count("smoothstep("))
        for a, b in calls:
            lo, hi = (named[t] if t in named else float(t) for t in (a, b))  # an unknown name fails here on purpose
            self.assertLess(lo, hi, f"smoothstep({a}, {b}, ...)")

    def test_no_added_particles_on_the_measured_catalog(self) -> None:
        self.assertRegex(OBS, r"if \(state\.mode !== 2\) \{\s*gl\.useProgram\(partProg\);")
        self.assertIn("if (mode < 1.5 || mode > 2.5) col += starField(", OBS)
        self.assertIn("const cap = MAX_INSTANCES;", OBS)  # phones keep all 360, the farthest included

    def test_every_scene_button_has_a_caption_and_a_camera(self) -> None:
        caps = OBS[OBS.index("const HERO_CAPTIONS = ["):OBS.index("];", OBS.index("const HERO_CAPTIONS = ["))]
        self.assertEqual((caps.count("    en: "), caps.count("    es: ")), (7, 7))
        cams = OBS[OBS.index("const SCENE_VIEW = ["):OBS.index("];", OBS.index("const SCENE_VIEW = ["))]
        self.assertEqual(cams.count("zoom:"), 7)
        for lang in LANGS:
            self.assertEqual(re.findall(r'data-space-scene="(\d)"', page(lang + "space")), list("0461235"))  # look inside, look out, travel


class PhysicsTests(unittest.TestCase):
    def test_near_light_sky_uses_the_article_formulas(self) -> None:
        b = 0.994
        self.assertAlmostEqual(math.degrees(math.acos(b)), 6.28, places=2)  # a star at the side
        self.assertAlmostEqual(math.sqrt((1 + b) / (1 - b)), 18.230, places=3)
        for text in ("6.3° from ahead at top speed", "no rainbow forms", "a 6.3° del frente", "no se forma un arcoíris"):
            self.assertIn(text, OBS)
        self.assertNotIn("18.257", OBS)
        # The shader's own lines: where a star is seen, its shift, the shrunken image, and a camera stop for the ship only.
        for line in ("delta = (1.0 + beta * cs) / sqrt(1.0 - beta * beta);", "seen = (cs + beta) / (1.0 + beta * cs);", "sky = 1.0 / (delta * delta);",
                     "{ delta = 1.0 + beta * cs; seen = cs; sky = 1.0; }", "float stop = u_pack2.y > 0.5 ? 2.6 :"):
            self.assertIn(line, OBS)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_scene_clocks(self) -> None:
        """At time zero (all a reader with reduced motion sees) the sky is at top speed and an unruled knot is small."""
        uri = (SRC / "modules" / "space-observatory.mjs").resolve().as_uri()
        js = (f'import {{ skyBetaAt as b, knotSizeAt as k }} from "{uri}"; const t = [...Array(300).keys()].map((i) => i / 10);'
              "console.log(JSON.stringify([b(0), Math.min(...t.map(b)), Math.max(...t.map(b)), k(0, false, true), k(0, true, true), Math.min(...t.map((x) => k(x, false, false)))]));")
        out = subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, encoding="utf-8", check=True).stdout
        start, low, high, still, ruled, small = json.loads(out)
        self.assertAlmostEqual(start, 0.994, places=9)
        self.assertAlmostEqual(high, 0.994, places=9)
        self.assertLess(low, 0.01)
        self.assertLess(still, 0.5)
        self.assertAlmostEqual(ruled, 1.0, places=9)
        self.assertLess(small, 0.15)

    def test_knot_needs_its_ruler(self) -> None:
        """Derrick 1964: E(L) = L E2 + E4/L has its lowest point at sqrt(E4/E2); without E4 it has none."""
        for lang in LANGS:
            plate = re.search(r'<svg[^>]*data-space-plate="6"[\s\S]*?</svg>', page(lang + "space"))[0]
            on, off = (re.search(rf'<g data-ruler-state="{state}"[\s\S]*?</g>', plate)[0] for state in ("on", "off"))
            curve = lambda g: [tuple(map(float, xy.split(","))) for xy in re.search(r'd="M([^"]+)" class="tp-space-svg-curve"|class="tp-space-svg-curve" d="M([^"]+)"', g)[1].split(" L")]
            dot = re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)"', on)
            low = max(curve(on), key=lambda xy: xy[1])  # y grows downward, so the largest y is the lowest energy
            self.assertAlmostEqual(low[0], float(dot[1]), delta=4)
            self.assertAlmostEqual(low[1], float(dot[2]), delta=1)
            bare = curve(off)
            self.assertEqual(max(bare, key=lambda xy: xy[1]), bare[0])  # without the ruler the lowest point is size zero
        for lang in LANGS:
            html = page(lang + "space")
            self.assertEqual(html.count("data-space-ruler"), 1)
            self.assertEqual(len(re.findall(r'data-ruler-state="(?:on|off)"', html)), 2)
        self.assertIn("Nobody has shown that a proton is a knot", OBS)
        self.assertIn("Nadie ha demostrado que un protón sea un nudo", OBS)

    def test_ring_spacing(self) -> None:
        self.assertAlmostEqual(math.exp(4 * math.pi / math.sqrt(47)), 6.2526, places=4)
        self.assertIn("/ 1.7139137;", OBS)
        self.assertAlmostEqual(math.sqrt(47) / 4, 1.7139137, places=6)
        # w(k) in the shader is the general form: at k = 1/3 it is sqrt(47)/4.
        self.assertIn("7.0 + 42.0 * kVal - kVal * kVal", OBS)
        k = 1 / 3
        self.assertAlmostEqual(math.sqrt(7 + 42 * k - k * k) / (2 * (1 + k)), math.sqrt(47) / 4 * 1.0, places=9)

    def test_kick_speeds_follow_the_model(self) -> None:
        """Decay times t from 3.3 to 13.8 Gyr at 0.54/t, kick 55 (t/13.8)^(1/7) km/s: the shader's closed form."""
        self.assertIn("pow(0.2391 * pow(1.0 - 0.538 * g.y, -1.852), 0.142857)", OBS)
        for u in (0.0, 0.25, 0.5, 0.75, 1.0):
            t = 3.3 * (1 - u * (1 - (13.8 / 3.3) ** -0.54)) ** (-1 / 0.54)
            shader = (0.2391 * (1 - 0.538 * u) ** -1.852) ** 0.142857
            self.assertAlmostEqual(55 * (t / 13.8) ** (1 / 7), 55 * shader, delta=0.05)
        self.assertAlmostEqual(55 * (3.3 / 13.8) ** (1 / 7), 45, delta=0.5)
        self.assertIn("a kick of 45 to 55 km/s", OBS)
        self.assertIn("un empujón de 45 a 55 km/s", OBS)

    def test_static_core_has_no_photon_ring(self) -> None:
        # A light ring sits where r dnu/dr = 1. In the static core that slope is 2k/(1+k) for every k up to 1.
        self.assertAlmostEqual(2 * (1 / 3) / (1 + 1 / 3), 0.5)
        self.assertNotIn("photonCol", OBS)
        for lang in LANGS:
            self.assertNotRegex(page(f"{lang}space/radiation-collapse-spiral-ladder"), r"photon sphere ring|el anillo de fotones, el cono")

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_hop_is_the_one_the_captions_state(self) -> None:
        uri = (SRC / "modules" / "space-observatory.mjs").resolve().as_uri()
        out = subprocess.run(["node", "--input-type=module", "-e", f'import {{ HOP }} from "{uri}"; console.log(JSON.stringify(HOP));'],
                             capture_output=True, text=True, encoding="utf-8", check=True).stdout
        hop = json.loads(out)
        self.assertAlmostEqual(hop["rangeM"], 36 * math.sin(math.radians(70)) / 1.625, places=9)
        self.assertEqual([round(hop[k], 1) for k in ("rangeM", "heightM", "flightS", "earthRangeM")], [20.8, 3.6, 4.2, 3.4])
        self.assertIn("20.8 m on the Moon", OBS)
        self.assertIn("20.8 m en la Luna", OBS)

    def test_folded_sheet_jacobian_matches_a_numerical_derivative(self) -> None:
        """The shader colors a fold where an eigenvalue of dx/dq is negative, so the closed-form matrix must be the map's real derivative."""
        src = OBS[OBS.index("void foldedSheet"):OBS.index("void recoilHalo")]
        num = lambda s: [float(x) for x in s.split(",")]  # noqa: E731
        w = [num(m) for m in re.findall(r"w\[\d\] = vec4\(([^)]+)\)", src)]
        kk = [float(m) for m in re.findall(r"kk\[\d\] = ([\d.]+);", src)]
        ps = [float(m) for m in re.findall(r"ps\[\d\] = ([\d.]+);", src)]
        self.assertEqual((len(w), len(kk), len(ps)), (6, 6, 6))
        for n in w:
            self.assertAlmostEqual(math.hypot(*n[:3]), 1.0, places=3)
        # The Python below is only a check of the shader while these shader lines read exactly so.
        for line in ("float a = kk[j] * dot(n, q) + ps[j];", "p -= D * w[j].w * n * sin(a) / kk[j];",
                     "J -= D * w[j].w * cos(a) * outerProduct(n, n);", "min(determinant(J), min(minors, tr))",
                     "float tr = J[0][0] + J[1][1] + J[2][2];",
                     "float minors = J[0][0] * J[1][1] - J[0][1] * J[1][0] + J[0][0] * J[2][2] - J[0][2] * J[2][0]"
                     " + J[1][1] * J[2][2] - J[1][2] * J[2][1];"):
            self.assertIn(line, src)

        def x(q, D):
            p = list(q)
            for (a, b, c, amp), k, ph in zip(w, kk, ps):
                s = D * amp * math.sin(k * (a * q[0] + b * q[1] + c * q[2]) + ph) / k
                p = [p[0] - s * a, p[1] - s * b, p[2] - s * c]
            return p

        def det(m):
            return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                    + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

        folds = 0
        for i in range(200):
            q = [(((i + 1) * g) % 1.0 - 0.5) * 3.1 for g in (0.8191725, 0.6710436, 0.5497005)]
            J = [[float(r == c) for c in range(3)] for r in range(3)]
            for (a, b, c, amp), k, ph in zip(w, kk, ps):
                n, co = (a, b, c), 1.8 * amp * math.cos(k * (a * q[0] + b * q[1] + c * q[2]) + ph)
                for r in range(3):
                    for s in range(3):
                        J[r][s] -= co * n[r] * n[s]
            h = 1e-5
            N = [[0.0] * 3 for _ in range(3)]
            for s in range(3):
                hi, lo = list(q), list(q)
                hi[s] += h
                lo[s] -= h
                a, b = x(hi, 1.8), x(lo, 1.8)
                for r in range(3):
                    N[r][s] = (a[r] - b[r]) / (2 * h)
            self.assertAlmostEqual(det(J), det(N), places=5)
            folds += det(J) < 0
        self.assertGreater(folds, 10, "the sheet never folds, so the scene would show nothing")

    def test_current_sheet_points_satisfy_its_equation(self) -> None:
        ca, sa = 0.7660, 0.6428
        self.assertAlmostEqual(math.hypot(ca, sa), 1.0, places=4)
        self.assertIn("vec2 d = normalize(vec2(CA, -SA * cos(psi)));", OBS)
        for i in range(40):
            psi = i * 0.41
            n = math.hypot(ca, sa * math.cos(psi))
            sin_t, cos_t = ca / n, -sa * math.cos(psi) / n
            self.assertAlmostEqual(ca * cos_t + sa * sin_t * math.cos(psi), 0.0, places=12)


class _Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript"}

    def log_message(self, *a) -> None:
        pass


NAV_JS = """() => {
  const box = (s) => document.querySelector(s).getBoundingClientRect();
  const links = [...document.querySelectorAll('.tp-nav-link')].map((e) => e.getBoundingClientRect());
  return [box('.tp-brand').right, links[0].left, links.at(-1).right, box('.tp-masthead-tools').left,
          box('.tp-masthead-tools').right, document.documentElement.scrollWidth, innerWidth];
}"""


@unittest.skipIf(sync_playwright is None, "needs Playwright")
class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_Quiet, directory=str(SRC)))
        cls.srv.daemon_threads = True
        cls.srv.handle_error = lambda *a: None  # a closed tab drops its downloads
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.srv.server_port}/"
        cls.pw = sync_playwright().start()
        try:
            cls.browser = cls.pw.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        except Exception as exc:
            cls.pw.stop()
            cls.srv.shutdown()
            raise unittest.SkipTest(f"no Chromium: {type(exc).__name__}") from exc

    @classmethod
    def tearDownClass(cls) -> None:
        cls.browser.close()
        cls.pw.stop()
        cls.srv.shutdown()

    def _open(self, rel: str, w: int = 1000, h: int = 700, **kw):
        ctx = self.browser.new_context(viewport={"width": w, "height": h}, **kw)
        self.addCleanup(ctx.close)
        pg = ctx.new_page()
        pg.goto(self.base + rel, wait_until="load")
        return pg

    def test_nine_links_fit_between_the_name_and_the_tools(self) -> None:
        for lang in LANGS:
            brand, first, last, tools, end, sw, iw = self._open(lang, 1280, 800).evaluate(NAV_JS)
            self.assertGreaterEqual(first - brand, 12, lang)
            self.assertGreaterEqual(tools - last, 12, lang)
            self.assertLessEqual(end, 1240.5, lang)
            self.assertEqual(sw, iw, lang)

    def test_cover_loads_the_live_picture_only_when_it_is_near(self) -> None:
        pg = self._open("", 1440, 900)  # the section's heading already shows on this screen
        got: list[str] = []
        pg.on("request", lambda r: got.append(r.url))
        pg.wait_for_timeout(500)
        self.assertFalse(any("modules/space-" in u for u in got), got)
        self.assertEqual(pg.evaluate("performance.getEntriesByType('resource').filter((e) => e.name.includes('modules/space-')).length"), 0)
        pg.locator(".tp-cover-space-stage").scroll_into_view_if_needed()
        pg.wait_for_selector('.tp-cover-space[data-space-view="3d"] .tp-space-gl-wrap[data-particles]')
        pg.click('.tp-cover-space [data-space-scene="3"]')
        self.assertEqual(pg.get_attribute('.tp-cover-space [data-space-scene="3"]', "aria-pressed"), "true")
        pg.click(".tp-cover-space [data-space-pause]")
        self.assertEqual(pg.inner_text(".tp-cover-space [data-space-pause]"), "Play")

    def test_reduced_motion_keeps_the_still_until_play(self) -> None:
        pg = self._open("es-mx/", reduced_motion="reduce")
        pg.locator(".tp-cover-space").scroll_into_view_if_needed()
        pg.wait_for_timeout(600)
        self.assertEqual(pg.get_attribute(".tp-cover-space", "data-space-view"), "2d")
        self.assertEqual(pg.inner_text(".tp-cover-space [data-space-pause]"), "Reproducir")
        pg.click(".tp-cover-space [data-space-pause]")
        pg.wait_for_selector('.tp-cover-space[data-space-view="3d"]')
        self.assertEqual(pg.inner_text(".tp-cover-space [data-space-pause]"), "Pausar")

    def test_moon_base_essay_can_switch_the_hop_off(self) -> None:
        pg = self._open("space/lunar-base-oxygen-vaults-mobility/?t=2")
        pg.locator(".tp-playground").first.scroll_into_view_if_needed()
        pg.locator(".tp-playground button", has_text="3D Lunar Base").click()
        pg.wait_for_selector(".tp-space-gl-wrap[data-particles]", timeout=25000)
        hop = pg.get_by_role("button", name="Rover hop")
        self.assertEqual(hop.get_attribute("aria-pressed"), "true")
        hop.click()
        self.assertEqual(hop.get_attribute("aria-pressed"), "false")

    def test_every_scene_draws_and_survives_a_lost_context(self) -> None:
        pg = self._open("space/?t=2", 700, 700)
        pg.wait_for_selector(".tp-space-gl-wrap[data-particles='8192']")
        read = """() => { const c = document.querySelector('.tp-space-gl-canvas'), gl = c.getContext('webgl2');
          const p = new Uint8Array(4 * c.width * c.height); gl.readPixels(0, 0, c.width, c.height, gl.RGBA, gl.UNSIGNED_BYTE, p);
          let lit = 0; for (let i = 0; i < p.length; i += 4) lit += p[i] + p[i + 1] + p[i + 2] > 120; return [lit, gl.getError()]; }"""
        seen = []
        for mode in range(7):
            # Click and read in one task: the drawing buffer is cleared once the frame is shown.
            lit, err = pg.evaluate(f"""() => {{ document.querySelector('[data-space-scene="{mode}"]').click(); return ({read})(); }}""")
            self.assertEqual(err, 0, mode)
            self.assertGreater(lit, 400, mode)
            seen.append(lit)
        self.assertEqual(len(set(seen)), 7, seen)
        back = pg.evaluate("""() => new Promise((ok) => { const c = document.querySelector('.tp-space-gl-canvas');
          const x = c.getContext('webgl2').getExtension('WEBGL_lose_context');
          c.addEventListener('webglcontextrestored', () => setTimeout(() => ok(!c.getContext('webgl2').isContextLost()), 50));
          c.addEventListener('webglcontextlost', () => setTimeout(() => x.restoreContext(), 20)); x.loseContext(); })""")
        self.assertTrue(back)
        lit, err = pg.evaluate(f"""() => {{ document.querySelector('[data-space-scene="0"]').click(); return ({read})(); }}""")
        self.assertEqual(err, 0)
        self.assertGreater(lit, 400)


if __name__ == "__main__":
    unittest.main()
