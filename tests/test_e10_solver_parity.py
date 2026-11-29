"""Folio E.10: solver arithmetic, exhaustive slider-grid parity, negative controls,
and structural safety boundary across source, built HTML, and SKILL.md."""
from __future__ import annotations

import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.folios.engineering import e10  # noqa: E402

RHO_DEFAULT = 2200.0
G_DEFAULT = 9.81
TAU_00_DEFAULT = 420.0
A_THIX_MIN, A_THIX_MAX = 0.20, 2.00
V_BUILD_MIN, V_BUILD_MAX = 0.60, 3.80
BOUNDARY_EN = "explanation, not a design method"
BOUNDARY_ES = "no es un método de diseño"


def _require_positive_float(val: object, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {val!r}")
    fval = float(val)
    if not math.isfinite(fval) or fval <= 0.0:
        raise ValueError(f"{name} must be strictly positive and finite, got {val!r}")
    return fval


def evaluate_e10(
    a_thix_pa_s: float = 0.85,
    v_build_m_hr: float = 1.6,
    *,
    rho_kg_m3: float = RHO_DEFAULT,
    g_m_s2: float = G_DEFAULT,
    tau_00_pa: float = TAU_00_DEFAULT,
    enforce_slider_bounds: bool = False,
) -> dict[str, float | bool | str]:
    a_thix = _require_positive_float(a_thix_pa_s, "a_thix_pa_s")
    v_build = _require_positive_float(v_build_m_hr, "v_build_m_hr")
    rho = _require_positive_float(rho_kg_m3, "rho_kg_m3")
    g_acc = _require_positive_float(g_m_s2, "g_m_s2")
    tau_00 = _require_positive_float(tau_00_pa, "tau_00_pa")

    if enforce_slider_bounds:
        if not (A_THIX_MIN - 1e-9 <= a_thix <= A_THIX_MAX + 1e-9):
            raise ValueError(f"a_thix_pa_s out of slider bounds [{A_THIX_MIN}, {A_THIX_MAX}]: {a_thix}")
        if not (V_BUILD_MIN - 1e-9 <= v_build <= V_BUILD_MAX + 1e-9):
            raise ValueError(f"v_build_m_hr out of slider bounds [{V_BUILD_MIN}, {V_BUILD_MAX}]: {v_build}")

    v_m_s = v_build / 3600.0
    rate = (rho * g_acc * v_m_s) / math.sqrt(3.0)
    yields = a_thix < rate
    t_yield = tau_00 / (rate - a_thix) if yields else math.inf
    h_plast = v_m_s * t_yield if yields else math.inf

    r0 = (
        f"H ≈ {h_plast:.2f} m (ρ = 2,200 kg/m³ assumed)"
        if yields
        else "No plastic limit in this linear model"
    )
    r1 = f"A_thix {a_thix:.2f} {'<' if yields else '≥'} ρgv/√3 ≈ {rate:.1f} Pa/s"
    r3 = (
        "NOT BUILDABLE AT THESE SETTINGS (model)"
        if yields
        else "NO PLASTIC COLLAPSE (model; buckling not checked)"
    )
    return {
        "v_m_s": v_m_s,
        "rate_pa_s": rate,
        "yields": yields,
        "t_yield_s": t_yield,
        "h_plast_m": h_plast,
        "r0": r0,
        "r1": r1,
        "r3": r3,
    }


class E10SolverParityTests(unittest.TestCase):
    def test_default_readouts_and_prose_numbers(self) -> None:
        res = evaluate_e10(0.85, 1.6)
        self.assertTrue(res["yields"])
        self.assertAlmostEqual(float(res["rate_pa_s"]), 5.5379438, places=6)
        self.assertAlmostEqual(float(res["t_yield_s"]), 89.591518, places=5)
        self.assertAlmostEqual(float(res["h_plast_m"]), 0.0398185, places=6)

        readouts = e10.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], res["r0"])
        self.assertEqual(readouts[1]["value"], res["r1"])
        self.assertIn("fixed text; buckling not computed", readouts[2]["value"])
        self.assertEqual(readouts[3]["value"], res["r3"])

        v_steady_max = (0.85 * math.sqrt(3.0) / (RHO_DEFAULT * G_DEFAULT)) * 3600.0
        self.assertAlmostEqual(v_steady_max, 0.2455785, places=6)

        lf = e10.LONGFORM_DATA
        es = e10.ES_TRANSLATION
        for token in ("2,200 kg/m³", "9.81 m/s²", "420 Pa", "5.54 Pa/s", "89.6 s", "0.0398 m", "0.91 m"):
            self.assertIn(token, lf["act2_intuition"])
        for token in ("2,200 kg/m³", "9.81 m/s²", "420 Pa", "5.54 Pa/s", "89.6 s", "0.04 m", "0.91 m"):
            self.assertIn(token, es["deep_es"])

    def test_slider_grid_always_yields_and_walkthrough_matches(self) -> None:
        # Exhaustively verify every discrete slider step across [0.20..2.00] x [0.6..3.8]
        a_steps = [round(0.20 + 0.05 * i, 2) for i in range(37)]
        v_steps = [round(0.6 + 0.1 * j, 1) for j in range(33)]
        max_h = 0.0
        for a_val in a_steps:
            for v_val in v_steps:
                out = evaluate_e10(a_val, v_val, enforce_slider_bounds=True)
                self.assertTrue(out["yields"], f"Expected yields=True at ({a_val}, {v_val})")
                max_h = max(max_h, float(out["h_plast_m"]))

        corner = evaluate_e10(2.00, 0.60, enforce_slider_bounds=True)
        self.assertAlmostEqual(float(corner["rate_pa_s"]), 2.0767289, places=6)
        self.assertAlmostEqual(float(corner["h_plast_m"]), 0.9123027, places=6)
        self.assertAlmostEqual(max_h, float(corner["h_plast_m"]), places=9)

        # Experiment 1: A_thix 0.25 -> 1.80 at v_build = 1.6 m/hr
        exp1_lo = evaluate_e10(0.25, 1.6)
        exp1_hi = evaluate_e10(1.80, 1.6)
        self.assertAlmostEqual(float(exp1_lo["h_plast_m"]), 0.03530, places=4)
        self.assertAlmostEqual(float(exp1_hi["h_plast_m"]), 0.04994, places=4)

        # Experiment 2: v_build 0.8 -> 3.6 at A_thix = 0.85 Pa/s
        exp2_lo = evaluate_e10(0.85, 0.8)
        exp2_hi = evaluate_e10(0.85, 3.6)
        self.assertAlmostEqual(float(exp2_lo["rate_pa_s"]), 2.76897, places=4)
        self.assertAlmostEqual(float(exp2_hi["rate_pa_s"]), 12.46037, places=4)
        self.assertAlmostEqual(float(exp2_lo["h_plast_m"]), 0.04864, places=4)
        self.assertAlmostEqual(float(exp2_hi["h_plast_m"]), 0.03617, places=4)

        walk = " ".join(e10.LONGFORM_DATA["walkthrough"])
        for token in ("0.04 m (0.035 m)", "0.05 m (0.050 m)", "2.8 Pa/s", "12.5 Pa/s", "0.91 m", "fixed text"):
            self.assertIn(token, walk)

        # Above-slider steady case (e.g. inline accelerator A_thix = 6.0 Pa/s at 1.6 m/hr)
        steady = evaluate_e10(6.0, 1.6)
        self.assertFalse(steady["yields"])
        self.assertTrue(math.isinf(float(steady["h_plast_m"])))
        self.assertEqual(steady["r0"], "No plastic limit in this linear model")

    def test_negative_controls_raise_specific_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, "a_thix_pa_s must be a finite real number"):
            evaluate_e10(True, 1.6)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "v_build_m_hr must be strictly positive and finite"):
            evaluate_e10(0.85, 0.0)
        with self.assertRaisesRegex(ValueError, "rho_kg_m3 must be strictly positive and finite"):
            evaluate_e10(0.85, 1.6, rho_kg_m3=-100.0)
        with self.assertRaisesRegex(ValueError, "g_m_s2 must be strictly positive and finite"):
            evaluate_e10(0.85, 1.6, g_m_s2=math.nan)
        with self.assertRaisesRegex(ValueError, "tau_00_pa must be strictly positive and finite"):
            evaluate_e10(0.85, 1.6, tau_00_pa=math.inf)
        with self.assertRaisesRegex(ValueError, "a_thix_pa_s out of slider bounds"):
            evaluate_e10(2.50, 1.6, enforce_slider_bounds=True)
        with self.assertRaisesRegex(ValueError, "v_build_m_hr out of slider bounds"):
            evaluate_e10(0.85, 0.40, enforce_slider_bounds=True)

    def test_browser_solver_constants_and_node_parity(self) -> None:
        js = (ROOT / "src" / "modules" / "solvers.mjs").read_text(encoding="utf-8")
        start = js.index('if (slug === "e10") {')
        end = js.index('if (slug === "e11") {', start)
        block = js[start:end]
        self.assertIn("(2200.0 * 9.81 * v) / Math.sqrt(3.0)", block)
        self.assertIn("v * (420.0 / (rate - aThix))", block)
        self.assertIn('syncSvgStageTelemetry("e10", kappaOut.textContent)', block)
        self.assertNotIn("outR2", block)

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        import json

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        cases = [(0.85, 1.6), (0.25, 1.6), (1.80, 1.6), (0.85, 0.8), (0.85, 3.6), (2.00, 0.6), (6.0, 1.6)]
        fixed_r2 = e10.FOLIO["readouts"][2]["value"]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.textContent = String(val);
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const liveBadge = new El('tp-e10-live-badge');
const nodes = {{
  'tp-eng-phi': new El('tp-eng-phi', '0.85'),
  'tp-eng-radius': new El('tp-eng-radius', '1.6'),
  'tp-eng-phi-val': new El('tp-eng-phi-val'),
  'tp-eng-radius-val': new El('tp-eng-radius-val'),
  'tp-inline-phi': new El('tp-inline-phi'),
  'tp-readout-kappa': new El('tp-readout-kappa', {json.dumps(e10.FOLIO["readouts"][0]["value"])}),
  'tp-readout-deff': new El('tp-readout-deff', {json.dumps(e10.FOLIO["readouts"][1]["value"])}),
  'tp-readout-eng-r2': new El('tp-readout-eng-r2', {json.dumps(fixed_r2)}),
  'tp-readout-perc-box': new El('tp-readout-perc-box'),
  'tp-readout-perc': new El('tp-readout-perc', {json.dumps(e10.FOLIO["readouts"][3]["value"])}),
}};
globalThis.window = {{ location: {{ pathname: '/engineering/e10/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e10' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'e10' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  phiLabel: nodes['tp-eng-phi-val'].textContent,
  radLabel: nodes['tp-eng-radius-val'].textContent,
  inlinePhi: nodes['tp-inline-phi'].textContent,
  r0: nodes['tp-readout-kappa'].textContent,
  r1: nodes['tp-readout-deff'].textContent,
  r2: nodes['tp-readout-eng-r2'].textContent,
  r3: nodes['tp-readout-perc'].textContent,
  alert: nodes['tp-readout-perc-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
}});
const out = {{ init: snap(), rows: [] }};
for (const [aVal, vVal] of {json.dumps(cases)}) {{
  nodes['tp-eng-phi'].value = String(aVal);
  nodes['tp-eng-radius'].value = String(vVal);
  nodes['tp-eng-phi'].listeners['input']();
  out.rows.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
            check=True,
        )
        payload = json.loads(proc.stdout)
        init = payload["init"]
        self.assertEqual(init["alert"], "true")
        self.assertEqual(init["r0"], e10.FOLIO["readouts"][0]["value"])
        self.assertEqual(init["r1"], e10.FOLIO["readouts"][1]["value"])
        self.assertEqual(init["r2"], fixed_r2)
        self.assertEqual(init["r3"], e10.FOLIO["readouts"][3]["value"])
        self.assertEqual(init["badge"], f"[LIVE E10] {e10.FOLIO['readouts'][0]['value']}")

        for idx, (a_val, v_val) in enumerate(cases):
            py = evaluate_e10(a_val, v_val)
            got = payload["rows"][idx]
            self.assertEqual(got["phiLabel"], f"{a_val:.2f} Pa/s")
            self.assertEqual(got["radLabel"], f"{v_val:.1f} m/hr")
            self.assertEqual(got["inlinePhi"], f"A_thix = {a_val:.2f} Pa/s")
            self.assertEqual(got["r0"], py["r0"])
            self.assertEqual(got["r1"], py["r1"])
            self.assertEqual(got["r2"], fixed_r2)
            self.assertEqual(got["r3"], py["r3"])
            self.assertEqual(got["alert"], "true" if py["yields"] else "false")
            self.assertEqual(got["badge"], f"[LIVE E10] {py['r0']}")


class E10BoundaryAndHygieneTests(unittest.TestCase):
    def test_source_boundary_and_scite_tally(self) -> None:
        import json

        self.assertEqual(e10.FOLIO["primary_kernel"], "tools/folios/engineering/e10.py")
        self.assertEqual(e10.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(e10.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertIn(BOUNDARY_EN, e10.LONGFORM_DATA["act1_body"])
        self.assertIn("none of its numbers may be used on a real structure", e10.LONGFORM_DATA["act1_body"])
        self.assertIn(BOUNDARY_ES, e10.ES_TRANSLATION["plain_es"])
        self.assertIn("not a design method", e10.FOLIO["skill"]["rules"][0])
        self.assertEqual(e10.FOLIO["scite"]["fetched_on"], "2026-11-29")
        self.assertEqual(e10.FOLIO["scite"]["citing_publications"], 1330)
        self.assertNotEqual(
            e10.FOLIO["scite"]["citing_publications"],
            e10.FOLIO["scite"]["supporting"] + e10.FOLIO["scite"]["mentioning"] + e10.FOLIO["scite"]["contrasting"],
        )

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        c2018 = cache["scite:10.1016/j.cemconres.2018.04.005"]
        self.assertEqual(c2018["fetched"], e10.FOLIO["scite"]["fetched_on"])
        self.assertEqual(c2018["citing_publications"], e10.FOLIO["scite"]["citing_publications"])
        self.assertEqual(c2018["supporting"], e10.FOLIO["scite"]["supporting"])
        self.assertEqual(c2018["mentioning"], e10.FOLIO["scite"]["mentioning"])
        self.assertEqual(c2018["contrasting"], e10.FOLIO["scite"]["contrasting"])
        c2012 = cache["scite:10.1016/j.cemconres.2011.09.004"]
        self.assertEqual((c2012["citing_publications"], c2012["supporting"], c2012["mentioning"], c2012["contrasting"]), (1064, 12, 413, 3))

    def test_built_pages_skill_and_shorter_word_budget(self) -> None:
        en_path = ROOT / "src" / "engineering" / "e10" / "index.html"
        es_path = ROOT / "src" / "es-mx" / "engineering" / "e10" / "index.html"
        skill_path = ROOT / "skills" / "engineering" / "e10" / "SKILL.md"
        en = en_path.read_text(encoding="utf-8")
        es = es_path.read_text(encoding="utf-8")
        skill = skill_path.read_text(encoding="utf-8")

        self.assertNotIn("continuum_verify.py", en)
        self.assertNotIn("continuum_verify.py", es)
        self.assertIn("Not independently verified", en)
        self.assertIn("Sin verificación independiente", es)

        en_mount = en[en.index("<main") :]
        es_mount = es[es.index("<main") :]
        self.assertIn(BOUNDARY_EN, en_mount)
        self.assertIn(BOUNDARY_ES, es_mount)
        self.assertIn("not a design method", skill)
        for text in (en_mount, es_mount, skill):
            self.assertNotRegex(text, r"(?i)design study|design sketch|\bscreening\b")

        # Verify improve-mode shorter prose while satisfying monograph depth >= 4200 visible <p> words
        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        self.assertGreaterEqual(en_words, 4200)
        self.assertLess(en_words, 5903)
        self.assertGreaterEqual(es_words, 4200)
        self.assertLess(es_words, 5884)


if __name__ == "__main__":
    unittest.main()
