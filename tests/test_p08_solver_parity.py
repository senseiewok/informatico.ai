"""Folio P.08: thin-film numbers and GGX microfacet BRDF identities follow from
the stated laws in skills/physics/p08/verify_p08_bragg_brdf.py, the browser
solver matches Python across the full 3,420-point slider grid in both EN and
es-MX (including theta_i = 0 deg, NaN fallbacks, tilted visible-band transitions,
and live tp-lang-change), and the built pages satisfy 5-Pace clarity, American
English, and Mexico City tu-form parity."""
from __future__ import annotations

from html.parser import HTMLParser
import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.headlines import HEADLINES  # noqa: E402
from tools.folios.physics import p08  # noqa: E402

VERIFIER = ROOT / "skills" / "physics" / "p08" / "verify_p08_bragg_brdf.py"
SKILL_MD = ROOT / "skills" / "physics" / "p08" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_JS = ROOT / "src" / "modules" / "playgrounds-physics.mjs"
EN_HTML = ROOT / "src" / "physics" / "p08" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p08" / "index.html"

N_FILM = 2.45
ORDER = 2.0


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p08_bragg_brdf", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def thin_film_peak_nm(d_nm: float, theta_deg: float = 0.0) -> float:
    sin_t = math.sin(math.radians(theta_deg))
    return (2.0 * d_nm * math.sqrt(N_FILM * N_FILM - sin_t * sin_t)) / ORDER


class _ParagraphWordCounter(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_p = False
        self._buf: list[str] = []
        self.p_texts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "p":
            self._in_p = True
            self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "p" and self._in_p:
            self._in_p = False
            txt = " ".join("".join(self._buf).split())
            if txt:
                self.p_texts.append(txt)

    def handle_data(self, data: str) -> None:
        if self._in_p:
            self._buf.append(data)


class P08NumbersAndSolver(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_stated_wavelengths_and_shifts_follow_from_law(self):
        lam0 = thin_film_peak_nm(240.0, 0.0)
        shift_28 = thin_film_peak_nm(240.0, 28.0) - lam0
        shift_65 = thin_film_peak_nm(240.0, 65.0) - lam0
        self.assertAlmostEqual(lam0, 588.0, delta=0.05)
        self.assertAlmostEqual(shift_28, -10.9, delta=0.05)
        self.assertAlmostEqual(shift_65, -41.7, delta=0.1)
        self.assertAlmostEqual(thin_film_peak_nm(160.0, 0.0), 392.0, delta=0.05)
        self.assertAlmostEqual(thin_film_peak_nm(310.0, 0.0), 759.5, delta=0.05)
        self.assertAlmostEqual(thin_film_peak_nm(255.0, 0.0) - lam0, 36.75, delta=0.05)

        values = {r["label"]: r["value"] for r in p08.FOLIO["readouts"]}
        self.assertEqual(values["Constructive Peak Wavelength"], "λ_peak = 588 nm at 0° (m = 2)")
        self.assertEqual(values["Angular Color-Flop Blue Shift"], "Δλ = −10.9 nm (at θ_i = 28°)")
        self.assertIn("fixed illustrative value", values["Fresnel–Cook Specular Gain"])
        self.assertEqual(p08.FOLIO["primary_kernel"], "skills/physics/p08/verify_p08_bragg_brdf.py")
        self.assertTrue((ROOT / p08.FOLIO["primary_kernel"]).is_file())

    def test_verifier_optics_ggx_reciprocity_and_planted_defect(self):
        # Snell clearcoat invariance & dielectric half-wave phase contrast
        for deg in range(0, 76, 5):
            self.assertAlmostEqual(
                self.v.bragg_opd_nm(240.0, float(deg)),
                self.v.snell_refracted_opd_nm(240.0, float(deg)),
                delta=1e-11,
            )
        self.assertAlmostEqual(self.v.half_wave_peak_wavelength_nm(240.0, 0.0), 784.0, delta=1e-12)
        soap = self.v.soap_film_playground_optics(290.0, 18.0, 1.38)
        self.assertAlmostEqual(soap["opd_nm"], 780.07488, delta=1e-4)
        self.assertGreater(soap["green_530_intensity"], soap["blue_450_intensity"])
        self.assertGreater(soap["blue_450_intensity"], soap["red_650_intensity"])

        # Fresnel F_0 & GGX hemisphere normalization + BRDF reciprocity
        f0 = self.v.fresnel_normal_reflectance(1.0, 2.45)
        self.assertAlmostEqual(f0, (1.45 / 3.45) ** 2, delta=1e-15)
        self.assertAlmostEqual(round(f0, 2), 0.18, delta=1e-12)
        self.assertAlmostEqual(self.v.ggx_projected_hemisphere_integral(0.04), 1.0, delta=1e-10)
        self.assertAlmostEqual(self.v.ggx_projected_hemisphere_integral(0.88), 1.0, delta=1e-10)
        self.assertAlmostEqual(
            self.v.cook_torrance_isotropic_brdf(22.0, 48.0, 51.0, alpha_r=0.04, f0=f0),
            self.v.cook_torrance_isotropic_brdf(48.0, 22.0, 51.0, alpha_r=0.04, f0=f0),
            delta=1e-13,
        )

        # Docstring numbers match runtime soap-film playground values
        doc = self.v.__doc__ or ""
        self.assertIn("780.0749", doc)
        self.assertIn("0.9922", doc)

        # Negative controls with explicit expected messages
        with self.assertRaisesRegex(ValueError, "theta_deg must be finite and within"):
            self.v.evaluate_p08_model(-1.0, 240.0)
        with self.assertRaisesRegex(ValueError, "d_nm must be finite and within"):
            self.v.evaluate_p08_model(28.0, 100.0)
        with self.assertRaisesRegex(ValueError, "theta_deg must be finite and within"):
            self.v.evaluate_p08_model(float("nan"), 240.0)
        with self.assertRaisesRegex(ValueError, "d_nm must be finite and in"):
            self.v.snell_refracted_opd_nm(-240.0, 28.0)
        with self.assertRaisesRegex(ValueError, "theta_air_deg must be finite and in"):
            self.v.snell_refracted_opd_nm(240.0, float("nan"))
        with self.assertRaisesRegex(ValueError, "cos_theta_h must be in"):
            self.v.ggx_ndf(1.2, 0.04)
        with self.assertRaisesRegex(ValueError, "alpha_r must be finite and in"):
            self.v.ggx_ndf(0.5, 0.0)
        with self.assertRaisesRegex(ValueError, "phi_diff_deg must be finite"):
            self.v.cook_torrance_isotropic_brdf(24.0, 41.0, float("nan"), alpha_r=0.04)
        with self.assertRaisesRegex(ValueError, "f0 must be finite and in"):
            self.v.cook_torrance_isotropic_brdf(24.0, 41.0, 37.0, alpha_r=0.04, f0=-0.5)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        by_name = {c["name"]: c["ok"] for c in planted["checks"]}
        for must_fail in (
            "default_reference_and_snell_invariance",
            "blue_shift_monotonicity_and_tilted_band_edges",
            "fresnel_ggx_normalization_and_reciprocity",
        ):
            self.assertFalse(by_name[must_fail], must_fail)

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0)
        self.assertEqual(json.loads(opt_fail.stdout)["status"], "FAIL")

    def test_browser_solver_zero_angle_and_svg_sync(self):
        js = SOLVERS_JS.read_text(encoding="utf-8")
        phys_block = js[js.index("// 6. Physics Solvers"):]
        phys_block = phys_block[: phys_block.index("// 7. Engineering")]
        self.assertNotIn("parseFloat(physAtpInput.value) ||", phys_block)
        self.assertNotIn("parseFloat(physVmInput.value) ||", phys_block)
        self.assertIn("Number.isFinite(raw0)", phys_block)
        self.assertIn("Number.isFinite(raw1)", phys_block)

        p08_block = phys_block[phys_block.index('if (slug === "p08")'):]
        p08_block = p08_block[: p08_block.index('if (slug === "p09")')]
        self.assertIn('Math.abs(dLam) < 0.05 ? "0.0"', p08_block)
        self.assertIn("tp-p08-lambda-text", p08_block)
        self.assertIn("tp-p08-ray-in", p08_block)
        self.assertIn("tp-p08-ray-ref1", p08_block)
        self.assertIn("tp-p08-ray-ref2", p08_block)
        self.assertNotIn(".innerHTML", p08_block)
        self.assertNotIn(".style.", p08_block)
        self.assertIn('initPhysSlug === "p08"', phys_block)
        self.assertIn('curPhysSlug === "p08"', phys_block)

        pg_js = PLAYGROUNDS_JS.read_text(encoding="utf-8")
        pg_p08 = pg_js[pg_js.index("function p08(pg)"):pg_js.index("function p09(pg)")]
        self.assertIn("2d√(n² − sin²θ_i)", pg_p08)
        self.assertNotIn("2nd cos(θ)", pg_p08)

    def test_node_js_solver_matches_python_across_full_grid_and_bilingual_toggle(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status", "out-status-box",
            "tp-p08-layer-text", "tp-p08-lambda-text", "tp-p08-ray-in", "tp-p08-ray-ref1", "tp-p08-ray-ref2",
        ]
        # Sample full 76 x 45 = 3,420 slider grid in both EN and es-MX + non-default tp-lang-change
        special_cases = [
            [28, 240], [0, 240], [65, 240], [68, 160], [65, 325],
            [28, 210], [28, 250], [28, 290], [0, 140], [75, 360], ["NaN", "NaN"],
        ]
        harness = f"""
class El {{
  constructor(id) {{ this.id = id; this.value = ''; this.textContent = ''; this.dataset = {{}}; this.attrs = {{}}; this.listeners = {{}}; }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
let lastObsCb = null;
globalThis.MutationObserver = class {{
  constructor(cb) {{ lastObsCb = cb; }}
  observe() {{}}
  disconnect() {{}}
}};
async function runLang(lang, checkFullGrid) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['p-slider-atp'].value = '28';
  nodes['p-slider-vm'].value = '240';
  const liveBadge = new El('badge');
  const winListeners = {{}};
  globalThis.window = {{
    location: {{ pathname: '/physics/p08/' }},
    addEventListener(ev, fn) {{ winListeners[ev] = fn; }},
    removeEventListener(ev, fn) {{ if (winListeners[ev] === fn) delete winListeners[ev]; }},
    dispatchEvent(ev) {{ const fn = winListeners[ev?.type || ev]; if (fn) fn(ev); }},
  }};
  const docEl = new El('html');
  docEl.nodeType = 1;
  docEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p08' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p08' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});
  initPlateSolvers(globalThis.document);
  const initSnap = {{
    readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
    alert: nodes['out-status-box'].getAttribute('data-alert'),
    ariaVal: nodes['tp-inline-atp'].getAttribute('aria-valuenow'),
    ariaText: nodes['tp-inline-atp'].getAttribute('aria-valuetext'),
    layerText: nodes['tp-p08-layer-text'].textContent,
    svgText: nodes['tp-p08-lambda-text'].textContent,
    badge: liveBadge.textContent,
    hasWinLangListener: typeof winListeners['tp-lang-change'] === 'function',
  }};
  const rows = [];
  for (const [th, d] of {json.dumps(special_cases)}) {{
    nodes['p-slider-atp'].value = String(th);
    nodes['p-slider-vm'].value = String(d);
    nodes['p-slider-atp'].listeners.input();
    rows.push({{
      sliders: [nodes['out-atp'].textContent, nodes['out-vm'].textContent],
      readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
      alert: nodes['out-status-box'].getAttribute('data-alert'),
      layerText: nodes['tp-p08-layer-text'].textContent,
      svgText: nodes['tp-p08-lambda-text'].textContent,
      rays: [nodes['tp-p08-ray-in'].getAttribute('x1'), nodes['tp-p08-ray-ref1'].getAttribute('x2'), nodes['tp-p08-ray-ref2'].getAttribute('x2')],
    }});
  }}
  const gridRows = [];
  if (checkFullGrid) {{
    for (let th = 0; th <= 75; th += 1) {{
      for (let d = 140; d <= 360; d += 5) {{
        nodes['p-slider-atp'].value = String(th);
        nodes['p-slider-vm'].value = String(d);
        nodes['p-slider-atp'].listeners.input();
        gridRows.push([th, d, nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-status'].textContent]);
      }}
    }}
  }}
  // Test non-default slider state (68, 160) across static data-en/data-es overwrite + tp-lang-change event
  nodes['p-slider-atp'].value = '68';
  nodes['p-slider-vm'].value = '160';
  nodes['p-slider-atp'].listeners.input();
  docEl.setAttribute('lang', lang === 'en' ? 'es-MX' : 'en');
  for (const k of ['out-eff', 'out-ratio', 'out-r2', 'out-status', 'tp-p08-layer-text', 'tp-p08-lambda-text']) {{
    nodes[k].textContent = 'STALE_STATIC_DEFAULT';
  }}
  globalThis.window.dispatchEvent({{ type: 'tp-lang-change' }});
  const toggledViaEvent = {{
    readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
    layerText: nodes['tp-p08-layer-text'].textContent,
    svgText: nodes['tp-p08-lambda-text'].textContent,
  }};
  for (const k of ['out-eff', 'out-ratio', 'out-r2', 'out-status']) nodes[k].textContent = 'STALE_OBS';
  if (lastObsCb) lastObsCb();
  const toggledViaObserver = [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent];
  return {{ initSnap, rows, toggledViaEvent, toggledViaObserver, gridRows }};
}}
const out = {{ en: await runLang('en', true), es: await runLang('es-MX', true) }};
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        payload = json.loads(proc.stdout)
        d0 = self.v.evaluate_p08_model(28.0, 240.0)
        d_nondef = self.v.evaluate_p08_model(68.0, 160.0)
        self.assertTrue(payload["en"]["initSnap"]["hasWinLangListener"])
        self.assertTrue(payload["es"]["initSnap"]["hasWinLangListener"])
        self.assertEqual(tuple(payload["en"]["initSnap"]["readouts"]), d0["readouts"])
        self.assertEqual(tuple(payload["es"]["initSnap"]["readouts"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggledViaEvent"]["readouts"]), d_nondef["readouts_es"])
        self.assertEqual(payload["en"]["toggledViaEvent"]["layerText"], d_nondef["svg_layer_es"])
        self.assertEqual(payload["en"]["toggledViaEvent"]["svgText"], d_nondef["svg_text_es"])
        self.assertEqual(tuple(payload["es"]["toggledViaEvent"]["readouts"]), d_nondef["readouts"])
        self.assertEqual(payload["es"]["toggledViaEvent"]["layerText"], d_nondef["svg_layer_en"])
        self.assertEqual(tuple(payload["en"]["toggledViaObserver"]), d_nondef["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggledViaObserver"]), d_nondef["readouts"])
        self.assertEqual(payload["en"]["initSnap"]["alert"], "false")
        self.assertEqual(payload["en"]["initSnap"]["ariaVal"], "28")
        self.assertIn("Incident viewing angle", payload["en"]["initSnap"]["ariaText"])
        self.assertIn("Ángulo de visión incidente", payload["es"]["initSnap"]["ariaText"])
        self.assertIn("[LIVE P08]", payload["en"]["initSnap"]["badge"])
        self.assertIn("577.1 nm", payload["en"]["initSnap"]["badge"])

        expected_pts = [
            (28.0, 240.0), (0.0, 240.0), (65.0, 240.0), (68.0, 160.0), (65.0, 325.0),
            (28.0, 210.0), (28.0, 250.0), (28.0, 290.0), (0.0, 140.0), (75.0, 360.0), (28.0, 240.0),
        ]
        for (th, d), row_en, row_es in zip(expected_pts, payload["en"]["rows"], payload["es"]["rows"]):
            py_res = self.v.evaluate_p08_model(th, d)
            self.assertEqual(tuple(row_en["sliders"]), py_res["slider_labels"])
            self.assertEqual(tuple(row_en["readouts"]), py_res["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_res["readouts_es"])
            self.assertEqual(row_en["alert"], "true" if py_res["alert"] else "false")
            self.assertEqual(row_en["layerText"], py_res["svg_layer_en"])
            self.assertEqual(row_es["layerText"], py_res["svg_layer_es"])
            self.assertEqual(row_en["svgText"], py_res["svg_text_en"])
            self.assertEqual(row_es["svgText"], py_res["svg_text_es"])
            self.assertEqual(tuple(row_en["rays"]), (py_res["ray_in_x1"], py_res["ray_ref1_x2"], py_res["ray_ref2_x2"]))

        self.assertEqual(len(payload["en"]["gridRows"]), 76 * 45)
        self.assertEqual(len(payload["es"]["gridRows"]), 76 * 45)
        for (th, d, r0, r1, r3), (_, _, r0_es, r1_es, r3_es) in zip(payload["en"]["gridRows"], payload["es"]["gridRows"]):
            py_res = self.v.evaluate_p08_model(float(th), float(d))
            self.assertEqual((r0, r1, r3), (py_res["readouts"][0], py_res["readouts"][1], py_res["readouts"][3]))
            self.assertEqual((r0_es, r1_es, r3_es), (py_res["readouts_es"][0], py_res["readouts_es"][1], py_res["readouts_es"][3]))


class P08VoiceAndParity(unittest.TestCase):
    def test_no_cosmetic_redate(self):
        self.assertEqual(p08.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(p08.FOLIO["date_published"], "2026-11-02")
        self.assertEqual(p08.FOLIO["date_redated"], "2026-11-14")

    def test_deck_has_no_math_symbols_and_opening_is_in_range(self):
        self.assertNotIn("λ", p08.FOLIO["subtitle"])
        self.assertNotIn("λ", p08.ES_TRANSLATION["subtitle_es"])
        words = re.findall(r"[A-Za-z]+(?:[-'][A-Za-z]+)*", p08.LONGFORM_DATA["act1_dropcap"])
        self.assertGreaterEqual(len(words), 130)
        self.assertLessEqual(len(words), 165)

    def test_analogy_boundary_and_american_spelling(self):
        self.assertIn("The analogy stops at", p08.LONGFORM_DATA["act2_analogy"])
        self.assertIn("La analogía termina en", p08.ES_TRANSLATION["act2_analogy_es"])
        self.assertNotIn("colour", p08.FOLIO["revisions"][0]["summary"])
        # Preserve Young's 1802 historical title verbatim.
        self.assertIn("On the theory of light and colours", " ".join(p08.LONGFORM_DATA["sources"]))

    def test_built_pages_es_mx_tu_form_and_shorter_word_budget(self):
        self.assertIn(HEADLINES["p08"]["support_en"], p08.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["p08"]["support_es"], p08.ES_TRANSLATION["plain_es"])
        self.assertIn("verify_p08_bragg_brdf.py", SKILL_MD.read_text(encoding="utf-8"))

        en = EN_HTML.read_text(encoding="utf-8")
        es = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("the color descriptions match the computed wavelengths", en)
        self.assertNotIn("the colour descriptions", en)
        self.assertIn("The analogy stops at", en)
        self.assertIn("La analogía termina en", es)
        self.assertNotIn("Camine alrededor", es)
        self.assertNotIn("Cuando observa la superficie", es)
        self.assertNotIn("guardabarros", es)
        self.assertNotIn("mágicamente", es)
        self.assertIn("Camina alrededor", es)
        self.assertIn("salpicadera", es)
        self.assertIn("Cuando observas la superficie", p08.ES_TRANSLATION["act2_plain_primer_es"])
        self.assertNotIn("Cuando observa la superficie", p08.ES_TRANSLATION["act2_plain_primer_es"])
        self.assertIn("PICO EN BANDA VISIBLE (MODELO)", es)
        self.assertIn('data-aria-en="Bragg thin-film', en)
        self.assertIn('data-aria-es="Interferencia de Bragg', en)
        self.assertNotIn("0 deg", es)
        self.assertNotIn("F_0 approx", es)
        self.assertNotIn("Gemini 4 Argon", (ROOT / "tools" / "folios" / "physics" / "p08.py").read_text(encoding="utf-8"))

        en_rx = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p[^>]*>(.*?)</p>", en, re.S))
        es_rx = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in re.findall(r"<p[^>]*>(.*?)</p>", es, re.S))
        self.assertGreaterEqual(en_rx, 2700)
        self.assertLess(en_rx, 3888)
        self.assertGreaterEqual(es_rx, 2700)
        self.assertLess(es_rx, 4390)

        en_c = _ParagraphWordCounter()
        en_c.feed(en)
        es_c = _ParagraphWordCounter()
        es_c.feed(es)
        self.assertGreaterEqual(len(en_c.p_texts), 52)
        self.assertGreaterEqual(len(es_c.p_texts), 52)


if __name__ == "__main__":
    unittest.main()
