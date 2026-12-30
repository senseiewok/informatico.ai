#!/usr/bin/env python3
"""Solver parity, Berry quadrature, FHS lattice Chern, planted-defect, and bilingual tests for Folio P.10."""
from __future__ import annotations

from html.parser import HTMLParser
import importlib.util
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.headlines import HEADLINES  # noqa: E402
from folios.physics import p10  # noqa: E402

VERIFIER = ROOT / "skills" / "physics" / "p10" / "verify_p10_haldane_chern.py"
SKILL_MD = ROOT / "skills" / "physics" / "p10" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "physics" / "p10" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p10" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p10_haldane_chern", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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


class P10SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate(self) -> None:
        self.assertEqual(p10.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(p10.FOLIO["date_published"], "2026-11-03")
        self.assertEqual(p10.FOLIO["date_redated"], "2026-11-03")

    def test_berry_quadrature_fhs_lattice_and_readouts(self) -> None:
        d_def = self.v.evaluate_p10_model(0.55, 0.30)
        d_triv = self.v.evaluate_p10_model(0.15, 0.30)
        d_close = self.v.evaluate_p10_model(0.25, 0.30)
        d_triv_hi = self.v.evaluate_p10_model(0.15, 0.80)
        d_topo_hi = self.v.evaluate_p10_model(0.55, 0.80)

        self.assertEqual(d_def["chern"], 1)
        self.assertAlmostEqual(d_def["m_k"], 0.80, delta=1e-12)
        self.assertAlmostEqual(d_def["m_kp"], -0.30, delta=1e-12)
        self.assertAlmostEqual(d_def["gap_pct"], 14.19, delta=1e-9)
        self.assertAlmostEqual(d_def["trans_pct"], 99.78, delta=1e-9)
        self.assertFalse(d_def["alert"])

        # Continuum radial quadrature agrees with FHS lattice Chern across all three phases + m_P = 0
        self.assertAlmostEqual(self.v.numeric_valley_berry_flux(0.55, 0.25), 1.0, delta=1e-6)
        self.assertAlmostEqual(self.v.fhs_lattice_chern(0.55, 0.25, grid_n=30), 1.0, delta=1e-10)
        self.assertAlmostEqual(self.v.numeric_valley_berry_flux(0.55, 0.0), 1.0, delta=1e-6)
        self.assertAlmostEqual(self.v.fhs_lattice_chern(0.55, 0.0, grid_n=30), 1.0, delta=1e-10)
        self.assertAlmostEqual(self.v.numeric_valley_berry_flux(0.15, 0.25), 0.0, delta=1e-6)
        self.assertAlmostEqual(self.v.fhs_lattice_chern(0.15, 0.25, grid_n=30), 0.0, delta=1e-10)
        self.assertAlmostEqual(self.v.numeric_valley_berry_flux(-0.55, 0.25), -1.0, delta=1e-6)
        self.assertAlmostEqual(self.v.fhs_lattice_chern(-0.55, 0.25, grid_n=30), -1.0, delta=1e-10)
        # Direct local Berry curvature density at K and K' must both be positive for (0.55, 0.25)
        self.assertGreater(self.v._local_berry_density_sign(1.0 / 3.0, 1.0 / 3.0, 0.55, 0.25), 0.0)
        self.assertGreater(self.v._local_berry_density_sign(2.0 / 3.0, 2.0 / 3.0, 0.55, 0.25), 0.0)

        # Gap-closing boundary at m_T = m_P = 0.25
        self.assertTrue(d_close["gap_closing"])
        self.assertIsNone(d_close["chern"])
        self.assertAlmostEqual(d_close["gap_pct"], 0.0, delta=1e-12)
        self.assertTrue(d_close["alert"])

        # Trivial & high-disorder benchmarks
        self.assertEqual(d_triv["chern"], 0)
        self.assertAlmostEqual(d_triv["gap_pct"], 4.73, delta=1e-9)
        self.assertAlmostEqual(d_triv["trans_pct"], 66.5, delta=1e-9)
        self.assertAlmostEqual(d_triv_hi["trans_pct"], 24.0, delta=1e-9)
        self.assertAlmostEqual(d_topo_hi["trans_pct"], 99.58, delta=1e-9)

        printed = tuple(r["value"] for r in p10.FOLIO["readouts"])
        self.assertEqual(printed, d_def["readouts"])

    def test_negative_controls_and_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, "m_t must be finite and within"):
            self.v.evaluate_p10_model(0.0, 0.30)
        with self.assertRaisesRegex(ValueError, "m_t must be finite and within"):
            self.v.evaluate_p10_model(float("nan"), 0.30)
        with self.assertRaisesRegex(ValueError, "sigma_def must be finite and within"):
            self.v.evaluate_p10_model(0.55, -0.1)
        with self.assertRaisesRegex(ValueError, "Bulk bandgap closes"):
            self.v.analytical_valley_chern(0.25, 0.25)
        with self.assertRaisesRegex(ValueError, "Bulk bandgap closes"):
            self.v.numeric_valley_berry_flux(0.25, 0.25)
        with self.assertRaisesRegex(ValueError, "Bulk bandgap closes"):
            self.v.fhs_lattice_chern(0.25, 0.25)
        with self.assertRaisesRegex(ValueError, "m_p must be finite"):
            self.v.valley_dirac_masses(0.55, float("nan"))

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        by_name = {c["name"]: c["ok"] for c in planted["checks"]}
        for must_fail in (
            "topological_chern_quad_and_fhs",
            "default_slider_readouts",
            "trivial_phase_quad_fhs_and_disorder",
            "time_reversal_sign_flip",
            "high_disorder_contrast",
            "invalid_input_and_zero_mp_guards",
        ):
            self.assertFalse(by_name[must_fail], must_fail)
        self.assertTrue(by_name["gap_closing_boundary"])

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

    def test_node_js_solver_matches_python_verifier_across_points(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        p10_block = js[js.index('if (slug === "p10")'):]
        p10_block = p10_block[: p10_block.index('if (slug === "p11")')]
        self.assertNotIn(".innerHTML", p10_block)
        self.assertNotIn(".style.", p10_block)
        self.assertIn('initPhysSlug === "p10"', js)
        self.assertIn('curPhysSlug === "p10"', js)

        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status", "out-status-box",
            "tp-p10-op-dot", "tp-p10-chiral-line", "tp-p10-svg-trans-text", "tp-p10-gap-text",
        ]
        cases = [
            [0.55, 0.30], [0.15, 0.30], [0.25, 0.30], [0.15, 0.80],
            [0.55, 0.80], [0.05, 0.0], [0.90, 0.50], ["NaN", "NaN"],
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
}};
async function runLang(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['p-slider-atp'].value = '0.55';
  nodes['p-slider-vm'].value = '0.30';
  const liveBadge = new El('badge');
  globalThis.window = {{ location: {{ pathname: '/physics/p10/' }}, addEventListener() {{}} }};
  const docEl = new El('html');
  docEl.nodeType = 1;
  docEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p10' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p10' }};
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
    cx: nodes['tp-p10-op-dot'].getAttribute('cx'),
    cy: nodes['tp-p10-op-dot'].getAttribute('cy'),
    chiralOpacity: nodes['tp-p10-chiral-line'].getAttribute('stroke-opacity'),
    badge: liveBadge.textContent,
  }};
  const rows = [];
  for (const [mt, sd] of {json.dumps(cases)}) {{
    nodes['p-slider-atp'].value = String(mt);
    nodes['p-slider-vm'].value = String(sd);
    nodes['p-slider-atp'].listeners.input();
    rows.push({{
      readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
      alert: nodes['out-status-box'].getAttribute('data-alert'),
      cx: nodes['tp-p10-op-dot'].getAttribute('cx'),
      cy: nodes['tp-p10-op-dot'].getAttribute('cy'),
      chiralOpacity: nodes['tp-p10-chiral-line'].getAttribute('stroke-opacity'),
      svgTrans: nodes['tp-p10-svg-trans-text'].textContent,
      svgGap: nodes['tp-p10-gap-text'].textContent,
    }});
  }}
  nodes['p-slider-atp'].value = '0.55';
  nodes['p-slider-vm'].value = '0.30';
  docEl.setAttribute('lang', lang === 'en' ? 'es-MX' : 'en');
  if (lastObsCb) lastObsCb();
  const toggled = [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent];
  return {{ initSnap, rows, toggled }};
}}
const out = {{ en: await runLang('en'), es: await runLang('es-MX') }};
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
        d0 = self.v.evaluate_p10_model(0.55, 0.30)
        self.assertEqual(tuple(payload["en"]["initSnap"]["readouts"]), d0["readouts"])
        self.assertEqual(tuple(payload["es"]["initSnap"]["readouts"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggled"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]), d0["readouts"])
        self.assertEqual(payload["en"]["initSnap"]["alert"], "false")
        self.assertEqual(payload["en"]["initSnap"]["chiralOpacity"], "1.0")
        self.assertIn("[LIVE P10]", payload["en"]["initSnap"]["badge"])

        expected_pts = [
            (0.55, 0.30), (0.15, 0.30), (0.25, 0.30), (0.15, 0.80),
            (0.55, 0.80), (0.05, 0.0), (0.90, 0.50), (0.55, 0.30),
        ]
        for (mt, sd), row_en, row_es in zip(expected_pts, payload["en"]["rows"], payload["es"]["rows"]):
            py_res = self.v.evaluate_p10_model(mt, sd)
            self.assertEqual(tuple(row_en["readouts"]), py_res["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_res["readouts_es"])
            self.assertEqual(row_en["alert"], "true" if py_res["alert"] else "false")
            self.assertEqual(float(row_en["cx"]), py_res["svg_op_x"])
            self.assertEqual(float(row_en["cy"]), py_res["svg_op_y"])
            self.assertEqual(row_en["chiralOpacity"], "1.0" if py_res["chern"] == 1 else "0.2")
            if py_res["chern"] == 1:
                self.assertIn("Model Topological Bandgap", row_en["svgGap"])
                self.assertIn("Brecha topológica modelo", row_es["svgGap"])
            elif py_res["gap_closing"]:
                self.assertIn("C = undef", row_en["svgGap"])
                self.assertIn("C = indef.", row_es["svgGap"])
                self.assertIn("C = indef.", row_es["svgTrans"])
                self.assertNotIn("Topological", row_en["svgGap"])
            else:
                self.assertIn("Model Trivial Bandgap", row_en["svgGap"])
                self.assertIn("Brecha trivial modelo", row_es["svgGap"])
                self.assertNotIn("Topological", row_en["svgGap"])

    def test_bilingual_boundaries_headlines_and_shorter_word_count(self) -> None:
        self.assertIn(HEADLINES["p10"]["support_en"], p10.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["p10"]["support_es"], p10.ES_TRANSLATION["plain_es"])
        self.assertIn("verify_p10_haldane_chern.py", SKILL_MD.read_text(encoding="utf-8"))

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertNotIn("65 nm CFTR mRNA", en_txt)
        self.assertNotIn("single viral capsids", en_txt)
        self.assertNotIn("demuestran experimentalmente", es_txt)
        p10_src = (ROOT / "tools" / "folios" / "physics" / "p10.py").read_text(encoding="utf-8")
        self.assertNotIn("Gemini 4 Argon", p10_src)

        en_counter = _ParagraphWordCounter()
        en_counter.feed(en_txt)
        es_counter = _ParagraphWordCounter()
        es_counter.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_counter.p_texts)
        es_words = sum(len(p.split()) for p in es_counter.p_texts)
        # Strictly shorter than pre-improve baselines (2,940 EN / 3,434 ES) while >= 2,700 (Law 21 CI)
        self.assertGreaterEqual(en_words, 2700, f"EN words {en_words} fell below 2700")
        self.assertLess(en_words, 2940, f"EN words {en_words} not shorter than baseline 2940")
        self.assertGreaterEqual(es_words, 2700, f"ES words {es_words} fell below 2700")
        self.assertLess(es_words, 3434, f"ES words {es_words} not shorter than baseline 3434")
        declared_wc = int(p10.FOLIO["word_count"].split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs actual {en_words}")
        self.assertGreaterEqual(len(en_counter.p_texts), 52)
        self.assertGreaterEqual(len(es_counter.p_texts), 52)


if __name__ == "__main__":
    unittest.main()
