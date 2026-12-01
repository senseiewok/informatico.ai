#!/usr/bin/env python3
"""Parity, negative-control, safety-boundary, and browser JS solver tests for Engineering Folio E.01."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.folios.engineering import e01  # noqa: E402

PHI_C = 0.5927
CONDUCTIVITY_EXP = 1.30
BOUNDARY_EN = "explanation, not a design method"
BOUNDARY_EN_2 = "none of its numbers may be used on a real structure"
BOUNDARY_ES = "no es un método de diseño"
BOUNDARY_ES_2 = "ninguno de sus números puede usarse en una estructura real"

FORBIDDEN_WORKFLOW_RX = re.compile(
    r"(?i)\bdesign\s+(?:sketch|study|tool)\b"
    r"|\bscreen(?:s|ed|ing)?\s+(?:it|them|candidates?|pores?|mortars?|designs?|structures?)\b"
    r"|\bscreening\s+(?:tool|method|check|step|test|study|loop)\b"
)


def _require_finite_float(val: object, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {val!r}")
    out = float(val)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {val!r}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def evaluate_e01(phi: object = 0.72, a_f_nm: object = 12.0) -> dict[str, object]:
    """Reference Darcy-Brinkman (c_K = 1, mu_eff = mu, d_f = 2*a_f) and 2D lattice percolation model."""
    phi_val = _require_finite_float(phi, "phi")
    af_val = _require_finite_float(a_f_nm, "a_f_nm")
    if not (0.0 < phi_val < 1.0):
        raise ValueError(f"phi must lie strictly inside (0, 1), got {phi_val}")
    if af_val <= 0.0:
        raise ValueError(f"a_f_nm must be strictly positive (> 0), got {af_val}")

    solid = 1.0 - phi_val
    kappa_nm2 = (af_val * af_val * (phi_val ** 3)) / (4.0 * solid * solid)
    sqrt_kappa_nm = math.sqrt(kappa_nm2)
    percolating = phi_val > PHI_C
    d_eff_ratio = ((phi_val - PHI_C) / (1.0 - PHI_C)) ** CONDUCTIVITY_EXP if percolating else 0.0

    cx = round(60.0 + ((phi_val - 0.45) / 0.47) * 530.0)
    cy = round(185.0 - d_eff_ratio * 198.0) if percolating else 185
    kappa_str = f"{_js_to_fixed(sqrt_kappa_nm, 2)} nm"
    return {
        "sqrt_kappa_nm": sqrt_kappa_nm,
        "d_eff_ratio": d_eff_ratio,
        "percolating": percolating,
        "phi_label": f"φ = {_js_to_fixed(phi_val, 3)}",
        "rad_label": f"a_f = {_js_to_fixed(af_val, 1)} nm",
        "kappa_readout": kappa_str,
        "deff_readout": f"{_js_to_fixed(d_eff_ratio, 3)} D_0",
        "regime_readout": "SUPERCRITICAL (φ > 0.5927, model)" if percolating else "SUBCRITICAL (φ ≤ 0.5927, model)",
        "hodge_readout": "ORTHOGONAL BY DEFINITION · not computed here",
        "svg_caption": f"Porosity Void Fraction φ · Brinkman Screening √κ = {kappa_str}",
        "live_badge": f"[LIVE E01] Brinkman Screening (√κ): {kappa_str}",
        "cx": cx,
        "cy": cy,
    }


class E01NumbersAndParityTests(unittest.TestCase):
    def test_default_readouts_and_exact_ratio(self) -> None:
        res = evaluate_e01(0.72, 12.0)
        exact_factor = (27.0 * math.sqrt(2.0)) / 35.0
        self.assertAlmostEqual(res["sqrt_kappa_nm"] / 12.0, exact_factor, places=12)
        self.assertAlmostEqual(res["sqrt_kappa_nm"], 13.0915771431, places=6)
        self.assertAlmostEqual(res["d_eff_ratio"], 0.2204900738, places=6)

        values = {r["label"]: r["value"] for r in e01.FOLIO["readouts"]}
        self.assertEqual(values["Brinkman Screening (√κ)"], res["kappa_readout"])
        self.assertEqual(values["Effective Conductivity"], res["deff_readout"])
        self.assertEqual(values["Percolation Phase Regime"], res["regime_readout"])
        self.assertEqual(values["Helmholtz-Hodge Split"], res["hodge_readout"])

    def test_walkthrough_thresholds_and_independence(self) -> None:
        above = evaluate_e01(0.595, 12.0)
        below = evaluate_e01(0.590, 12.0)
        self.assertTrue(above["percolating"])
        self.assertEqual(above["deff_readout"], "0.001 D_0")
        self.assertFalse(below["percolating"])
        self.assertEqual(below["deff_readout"], "0.000 D_0")
        self.assertEqual(below["regime_readout"], "SUBCRITICAL (φ ≤ 0.5927, model)")

        r8 = evaluate_e01(0.72, 8.0)
        r18 = evaluate_e01(0.72, 18.0)
        self.assertAlmostEqual(r8["sqrt_kappa_nm"], 8.727718, places=5)
        self.assertAlmostEqual(r18["sqrt_kappa_nm"], 19.637366, places=5)
        self.assertEqual(r8["kappa_readout"], "8.73 nm")
        self.assertEqual(r18["kappa_readout"], "19.64 nm")
        self.assertEqual(r8["deff_readout"], "0.220 D_0")
        self.assertEqual(r18["deff_readout"], "0.220 D_0")

        walk = " ".join(e01.LONGFORM_DATA["walkthrough"])
        for token in ("0.595", "0.001 D_0", "0.590", "0.000 D_0", "8.73 nm", "19.64 nm", "#tp-svg-stage-1"):
            self.assertIn(token, walk)

    def test_negative_inputs_raise_expected_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"phi must lie strictly inside \(0, 1\)"):
            evaluate_e01(0.0, 12.0)
        with self.assertRaisesRegex(ValueError, r"phi must lie strictly inside \(0, 1\)"):
            evaluate_e01(1.0, 12.0)
        with self.assertRaisesRegex(ValueError, r"a_f_nm must be strictly positive"):
            evaluate_e01(0.72, 0.0)
        with self.assertRaisesRegex(ValueError, r"a_f_nm must be strictly positive"):
            evaluate_e01(0.72, -5.0)
        with self.assertRaisesRegex(ValueError, r"must be a finite real number"):
            evaluate_e01(True, 12.0)
        with self.assertRaisesRegex(ValueError, r"must be finite"):
            evaluate_e01(float("nan"), 12.0)

    def test_browser_js_solver_parity(self) -> None:
        node = shutil.which("node")
        if node is None:
            self.skipTest("Node.js not available for solvers.mjs parity check")
        solvers_url = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        harness = f"""
class El {{
  constructor(id, val = '', text = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '0.005';
    this.textContent = String(text);
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
    this.classList = {{ add() {{}}, remove() {{}}, toggle() {{}} }};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const nodes = {{
  'tp-eng-phi': new El('tp-eng-phi', '0.72'),
  'tp-eng-radius': new El('tp-eng-radius', '12.0'),
  'tp-eng-phi-val': new El('tp-eng-phi-val', '', ''),
  'tp-eng-radius-val': new El('tp-eng-radius-val', '', ''),
  'tp-inline-phi': new El('tp-inline-phi', '', ''),
  'tp-readout-kappa': new El('tp-readout-kappa', '', ''),
  'tp-readout-deff': new El('tp-readout-deff', '', ''),
  'tp-readout-eng-r2': new El('tp-readout-eng-r2', '', ''),
  'tp-readout-perc': new El('tp-readout-perc', '', 'ORTHOGONAL BY DEFINITION · not computed here'),
  'tp-e01-svg-caption': new El('tp-e01-svg-caption', '', ''),
  'tp-svg-eng-point': new El('tp-svg-eng-point'),
  'tp-live-badge': new El('tp-live-badge', '', ''),
}};
globalThis.window = {{ location: {{ pathname: '/engineering/e01/' }}, addEventListener() {{}}, matchMedia: () => ({{ matches: true }}) }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e01' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel.includes('data-svg-live-telemetry')) return nodes['tp-live-badge'];
    if (sel.includes('data-folio-slug')) return {{ getAttribute: () => 'e01' }};
    return null;
  }},
  querySelectorAll: () => [],
}};
const snap = (p, a) => ({{
  p,
  a,
  phi_label: nodes['tp-eng-phi-val'].textContent,
  rad_label: nodes['tp-eng-radius-val'].textContent,
  kappa_readout: nodes['tp-readout-kappa'].textContent,
  deff_readout: nodes['tp-readout-deff'].textContent,
  regime_readout: nodes['tp-readout-eng-r2'].textContent,
  hodge_readout: nodes['tp-readout-perc'].textContent,
  svg_caption: nodes['tp-e01-svg-caption'].textContent,
  live_badge: nodes['tp-live-badge'].textContent,
  cx: Number(nodes['tp-svg-eng-point'].getAttribute('cx')),
  cy: Number(nodes['tp-svg-eng-point'].getAttribute('cy')),
}});
const {{ initPlateSolvers }} = await import({json.dumps(solvers_url)});
initPlateSolvers();
const cases = [[0.72, 12.0], [0.595, 12.0], [0.590, 12.0], [0.72, 8.0], [0.72, 18.0], [0.45, 4.0], [0.92, 25.0]];
const out = [snap(0.72, 12.0)];
for (let i = 0; i < cases.length; i++) {{
  const [p, a] = cases[i];
  nodes['tp-eng-phi'].value = String(p);
  nodes['tp-eng-radius'].value = String(a);
  if (i % 2 === 0) nodes['tp-eng-phi'].listeners['input']();
  else nodes['tp-eng-radius'].listeners['input']();
  out.push(snap(p, a));
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        rows = json.loads(proc.stdout.strip())
        for row in rows:
            exp = evaluate_e01(row["p"], row["a"])
            for key in (
                "phi_label",
                "rad_label",
                "kappa_readout",
                "deff_readout",
                "regime_readout",
                "hodge_readout",
                "svg_caption",
                "live_badge",
                "cx",
                "cy",
            ):
                self.assertEqual(row[key], exp[key], f"JS mismatch on ({row['p']}, {row['a']})[{key}]")
        self.assertGreater(evaluate_e01(0.595, 12.0)["cx"], 221)
        self.assertLess(evaluate_e01(0.590, 12.0)["cx"], 221)


class E01BoundaryAndBuiltPageTests(unittest.TestCase):
    def test_source_boundaries_and_wording(self) -> None:
        self.assertIn(BOUNDARY_EN, e01.LONGFORM_DATA["act1_body"])
        self.assertIn(BOUNDARY_EN_2, e01.LONGFORM_DATA["act1_body"])
        self.assertIn(BOUNDARY_ES, e01.ES_TRANSLATION["plain_es"])
        self.assertIn(BOUNDARY_ES_2, e01.ES_TRANSLATION["plain_es"])
        self.assertIn(BOUNDARY_EN, e01.FOLIO["skill"]["rules"][0].lower())
        self.assertEqual(e01.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        src_txt = Path(e01.__file__).read_text(encoding="utf-8")
        self.assertNotRegex(src_txt, r"(?i)\b(?:typically|often|usually|modelling)\b")
        self.assertIn("e367", src_txt)
        self.assertNotIn("e3791", src_txt)

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        scite_rec = cache["scite:10.1007/bf02120313"]
        self.assertEqual(scite_rec["citing_publications"], 3184)
        self.assertEqual(scite_rec["total_smart_citations"], 1497)
        self.assertFalse(scite_rec["retracted"])
        self.assertNotEqual(
            scite_rec["citing_publications"],
            scite_rec["supporting"] + scite_rec["mentioning"] + scite_rec["contrasting"],
        )

    def test_built_pages_skill_and_improve_word_budget(self) -> None:
        en_path = ROOT / "src" / "engineering" / "e01" / "index.html"
        es_path = ROOT / "src" / "es-mx" / "engineering" / "e01" / "index.html"
        skill_path = ROOT / "skills" / "engineering" / "e01" / "SKILL.md"
        en = en_path.read_text(encoding="utf-8")
        es = es_path.read_text(encoding="utf-8")
        skill = skill_path.read_text(encoding="utf-8")

        self.assertIn(BOUNDARY_EN, en)
        self.assertIn(BOUNDARY_EN_2, en)
        self.assertIn(BOUNDARY_ES, es)
        self.assertIn(BOUNDARY_ES_2, es)
        self.assertIn("Sin verificación independiente", es)
        self.assertIn("not a design method", skill.lower())
        self.assertIn("Carman-Kozeny", skill)

        self.assertIn('data-eq-target="tp-svg-stage-1"', en)
        self.assertIn('id="tp-svg-stage-1" data-custom-curve="1"', en)
        self.assertIn('id="tp-svg-stage-1" data-custom-curve="1"', es)
        self.assertIn('x1="221" y1="25" x2="221" y2="185"', en)
        self.assertIn('id="tp-svg-eng-point" cx="364" cy="141"', en)
        self.assertIn('id="tp-eng-radius-val">a_f = 12.0 nm<', en)

        # Exclude the site-wide crumb drawer listing other folios' titles (e.g. B.03, B.04).
        en_article = en[en.index('<div id="tp-folio-mount"') :]
        es_article = es[es.index('<div id="tp-folio-mount"') :]
        for text in (en_article, es_article, skill):
            self.assertNotRegex(text, FORBIDDEN_WORKFLOW_RX)

        # Improve-mode envelope: shorter than pre-pass baselines (4785 EN, 4760 ES true <p>; 5650 EN, 5623 ES legacy), above 4200 floor
        en_true_paras = re.findall(r"<p\b[^>]*>(.*?)</p>", en, re.S)
        es_true_paras = re.findall(r"<p\b[^>]*>(.*?)</p>", es, re.S)
        en_true_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_true_paras)
        es_true_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_true_paras)
        self.assertGreaterEqual(en_true_words, 4200)
        self.assertLess(en_true_words, 4785, f"EN true <p> words {en_true_words} must be < 4785")
        self.assertGreaterEqual(es_true_words, 4200)
        self.assertLess(es_true_words, 4760, f"ES true <p> words {es_true_words} must be < 4760")
        self.assertGreaterEqual(len(en_true_paras), 52)
        self.assertGreaterEqual(len(es_true_paras), 52)


if __name__ == "__main__":
    unittest.main()
