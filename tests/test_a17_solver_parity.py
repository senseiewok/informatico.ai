#!/usr/bin/env python3
"""Parity, Chebyshev sine-Gordon PDE, 600-interval tridiagonal BVP, planted-defect,
negative-control, and 779-state Node ES-module solver tests for Architecture Folio A.17."""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.folios.architecture import a17  # noqa: E402

VERIFIER = ROOT / "skills" / "architecture" / "a17" / "verify_a17_elastic_gridshell.py"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PAGES = (
    ROOT / "src" / "architecture" / "a17" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a17" / "index.html",
)
SKILL_MD = ROOT / "skills" / "architecture" / "a17" / "SKILL.md"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_a17_elastic_gridshell", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class A17ElasticGridshellParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_default_readouts_compass_pde_and_tridiagonal_bvp_parity(self) -> None:
        comp = self.v.build_compass_sphere_grid()
        pde = self.v.solve_chebyshev_sine_gordon_pde(20.0, float(comp["geodesic_half_arc_m"]), steps=200)
        self.assertTrue(comp["scissor_within_bounds"])
        self.assertLess(float(comp["max_chord_err_m"]), 1e-12)
        self.assertAlmostEqual(float(comp["gamma_corner_deg"]), pde["gamma_corner_pde_deg"], delta=0.005)
        self.assertGreater(float(comp["midedge_kappa_g_3d_m_inv"]), float(comp["corner_kappa_g_3d_m_inv"]))

        ref = self.v.evaluate_gridshell_state(6.0, 40.0)
        r0, r1, r2, r3 = self.v.format_readouts(ref)
        readouts = a17.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], r0)
        self.assertEqual(readouts[1]["value"], r1)
        self.assertEqual(readouts[2]["value"], r2)
        self.assertEqual(readouts[3]["value"], r3)
        self.assertLess(float(ref["bvp_rel_err"]), 1e-5)

    def test_monotonicity_and_forming_overstress_cliff(self) -> None:
        k_steps = [0.5 * i for i in range(41)]
        d_steps = [30.0 + 2.5 * j for j in range(19)]
        for d_val in d_steps:
            prev_ei = None
            for k_val in k_steps:
                out = self.v.evaluate_gridshell_state(k_val, d_val)
                if d_val <= 50.0:
                    self.assertTrue(out["within_forming"], f"d={d_val} should stay within forming limit")
                else:
                    self.assertFalse(out["within_forming"], f"d={d_val} should exceed forming limit")
                if k_val == 0.0:
                    self.assertAlmostEqual(float(out["gamma_eff"]), 0.0, places=12)
                    self.assertAlmostEqual(float(out["ei_eff_kn_m2"]), float(out["ei_0_kn_m2"]), places=12)
                elif prev_ei is not None:
                    self.assertGreater(float(out["ei_eff_kn_m2"]), prev_ei)
                prev_ei = float(out["ei_eff_kn_m2"])

    def test_negative_inputs_raise_expected_messages(self) -> None:
        with self.assertRaisesRegex(ValueError, r"k_ser_kn_mm must be a finite real number"):
            self.v.evaluate_gridshell_state(True, 40.0)
        with self.assertRaisesRegex(ValueError, r"k_ser_kn_mm must be a finite real number"):
            self.v.evaluate_gridshell_state(float("nan"), 40.0)
        with self.assertRaisesRegex(ValueError, r"k_ser_kn_mm must be >= 0"):
            self.v.evaluate_gridshell_state(-0.5, 40.0)
        with self.assertRaisesRegex(ValueError, r"Lath cross-section dimensions must be positive"):
            self.v.evaluate_gridshell_state(6.0, 0.0)
        with self.assertRaisesRegex(ValueError, r"bvp_intervals must be an even integer >= 200"):
            self.v.evaluate_gridshell_state(6.0, 40.0, bvp_intervals=201)
        with self.assertRaisesRegex(ValueError, r"shear_block_spacing_m must satisfy 0 < s_b <= 0\.5"):
            self.v.evaluate_gridshell_state(6.0, 40.0, shear_block_spacing_m=6.0)
        with self.assertRaisesRegex(ValueError, r"Compass quadrant exceeds sphere hemisphere"):
            self.v.build_compass_sphere_grid(radius_m=5.0, lath_spacing_m=1.0, n_half=20)
        with self.assertRaisesRegex(ValueError, r"planted_defect must be one of"):
            self.v.evaluate_gridshell_state(6.0, 40.0, planted_defect="bad-mode")
        with self.assertRaisesRegex(ValueError, r"planted_defect must be one of"):
            self.v.run_checks(True)  # type: ignore[arg-type]

    def test_cli_verifier_and_all_planted_defects(self) -> None:
        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

        defect_cases = (
            (["--planted-defect"], "17.88 MPa"),
            (["--planted-defect=crown-only-forming"], "17.88 MPa"),
            (["--planted-defect", "unlocked-slip"], "5.30"),
            (["--planted-defect=rigid-steiner-lock"], "0.7343"),
            (["--planted-defect=unlocked-slip"], "5.30"),
        )
        for flag, expected_msg in defect_cases:
            bad = subprocess.run(
                [sys.executable, "-X", "utf8", str(VERIFIER), *flag],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            self.assertNotEqual(bad.returncode, 0, flag)
            payload = json.loads(bad.stdout)
            self.assertEqual(payload["status"], "FAIL", flag)
            self.assertTrue(
                any(expected_msg in f for f in payload.get("failures", [])),
                f"{flag}: expected {expected_msg!r} in {payload!r}",
            )

        for flag in (
            ["--planted-defect="],
            ["--planted-defect=unknown-mode"],
            ["--unknown-flag"],
        ):
            bad = subprocess.run(
                [sys.executable, "-X", "utf8", str(VERIFIER), *flag],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            self.assertNotEqual(bad.returncode, 0, flag)
            payload = json.loads(bad.stdout)
            self.assertEqual(payload["status"], "FAIL", flag)
            self.assertIn("error", payload, flag)

    def test_walkthrough_experiments_and_near_threshold_readouts(self) -> None:
        wt = a17.LONGFORM_DATA["walkthrough"]
        exp1_zero = self.v.format_readouts(self.v.evaluate_gridshell_state(0.0, 40.0))
        self.assertIn("SF = 1.59 < 3.00 · UNLOCKED SLIP BUCKLING DEFICIT", exp1_zero[3])
        self.assertIn("SF = 1.59 < 3.00", wt[0])

        exp2_50 = self.v.format_readouts(self.v.evaluate_gridshell_state(6.0, 50.0))
        exp2_525 = self.v.format_readouts(self.v.evaluate_gridshell_state(6.0, 52.5))
        self.assertIn("20.63 MPa ≤ 20.80 MPa (Util 0.992", exp2_50[1])
        self.assertIn("SF = 8.15", exp2_50[3])
        self.assertIn("21.31 MPa > 20.80 MPa (Util 1.025", exp2_525[1])
        self.assertIn("SF = 8.95", exp2_525[3])
        self.assertIn("SF = 8.15", wt[1])
        self.assertIn("SF = 8.95", wt[1])

        exp3_20 = self.v.format_readouts(self.v.evaluate_gridshell_state(20.0, 40.0))
        self.assertIn("72.642 kN·m² (12.38×", exp3_20[2])
        self.assertIn("γ_eff = 0.9485", exp3_20[2])
        self.assertIn("SF = 5.59", exp3_20[3])
        for tok in ("0.9485", "72.642 kN·m²", "12.38×", "SF = 5.59"):
            self.assertIn(tok, wt[2])

        # Continuous near-threshold floats must never print contradictory '20.80 > 20.80' or '3.00 < 3.00'
        near_form = self.v.format_readouts(self.v.evaluate_gridshell_state(6.0, 50.64))
        self.assertNotIn("20.80 MPa > 20.80 MPa", near_form[1])
        near_buck = self.v.format_readouts(self.v.evaluate_gridshell_state(0.1, 47.0))
        self.assertNotIn("SF = 3.00 < 3.00", near_buck[3])

    def test_node_es_module_full_779_state_solver_parity_and_clamps(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        solvers_uri = SOLVERS_JS.resolve().as_uri()
        k_steps = [0.5 * i for i in range(41)]
        d_steps = [30.0 + 2.5 * j for j in range(19)]
        grid_cases = [(k, d) for k in k_steps for d in d_steps]
        edge_cases = [
            ("NaN", "NaN", 6.0, 40.0),
            ("Infinity", "Infinity", 20.0, 75.0),
            ("-Infinity", "-Infinity", 0.0, 30.0),
        ]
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
const liveBadge = new El('tp-a17-live-badge');
const nodes = {{
  'tp-arch-rise': new El('tp-arch-rise', '6.0'),
  'tp-arch-load': new El('tp-arch-load', '40.0'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
  'tp-a17-arch-outer': new El('tp-a17-arch-outer'),
  'tp-a17-arch-inner': new El('tp-a17-arch-inner'),
  'tp-a17-blocks': new El('tp-a17-blocks'),
  'tp-a17-arch-lbl': new El('tp-a17-arch-lbl'),
  'tp-a17-form-bar': new El('tp-a17-form-bar'),
  'tp-a17-stiff-bar': new El('tp-a17-stiff-bar'),
  'tp-a17-sf-bar': new El('tp-a17-sf-bar'),
  'tp-a17-form-lbl': new El('tp-a17-form-lbl'),
  'tp-a17-stiff-lbl': new El('tp-a17-stiff-lbl'),
  'tp-a17-sf-lbl': new El('tp-a17-sf-lbl'),
  'tp-a17-status-lbl': new El('tp-a17-status-lbl'),
}};
globalThis.window = {{ location: {{ pathname: '/architecture/a17/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a17' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a17' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  kLabel: nodes['tp-arch-rise-val'].textContent,
  dLabel: nodes['tp-arch-load-val'].textContent,
  inlineK: nodes['tp-inline-rise'].textContent,
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
}});
const out = {{ init: snap(), rows: [], edges: [] }};
for (const [kVal, dVal] of {json.dumps(grid_cases)}) {{
  nodes['tp-arch-rise'].value = String(kVal);
  nodes['tp-arch-load'].value = String(dVal);
  nodes['tp-arch-rise'].listeners['input']();
  out.rows.push(snap());
}}
for (const [rawK, rawD] of {json.dumps([(e[0], e[1]) for e in edge_cases])}) {{
  nodes['tp-arch-rise'].value = rawK;
  nodes['tp-arch-load'].value = rawD;
  nodes['tp-arch-rise'].listeners['input']();
  out.edges.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=25,
            check=True,
        )
        payload = json.loads(proc.stdout)
        init = payload["init"]
        self.assertEqual(init["r0"], a17.FOLIO["readouts"][0]["value"])
        self.assertEqual(init["r1"], a17.FOLIO["readouts"][1]["value"])
        self.assertEqual(init["r2"], a17.FOLIO["readouts"][2]["value"])
        self.assertEqual(init["r3"], a17.FOLIO["readouts"][3]["value"])
        self.assertEqual(init["alert"], "false")
        self.assertEqual(
            init["badge"],
            f"[LIVE A17] Peak Mid-Edge Forming Stress: {a17.FOLIO['readouts'][1]['value']}",
        )

        self.assertEqual(len(payload["rows"]), 779)
        for idx, (k_val, d_val) in enumerate(grid_cases):
            py = self.v.evaluate_gridshell_state(k_val, d_val)
            r0, r1, r2, r3 = self.v.format_readouts(py)
            got = payload["rows"][idx]
            self.assertEqual(got["kLabel"], f"{self.v.fmt_fixed(k_val, 1)} kN/mm")
            self.assertEqual(got["dLabel"], f"{self.v.fmt_fixed(d_val, 1)} mm")
            self.assertEqual(got["r0"], r0, f"r0 mismatch at K={k_val}, d={d_val}")
            self.assertEqual(got["r1"], r1, f"r1 mismatch at K={k_val}, d={d_val}")
            self.assertEqual(got["r2"], r2, f"r2 mismatch at K={k_val}, d={d_val}")
            self.assertEqual(got["r3"], r3, f"r3 mismatch at K={k_val}, d={d_val}")
            self.assertEqual(got["alert"], "true" if py["alert"] else "false")

        for idx, (_raw_k, _raw_d, exp_k, exp_d) in enumerate(edge_cases):
            py = self.v.evaluate_gridshell_state(exp_k, exp_d)
            r0, r1, r2, r3 = self.v.format_readouts(py)
            got = payload["edges"][idx]
            self.assertEqual((got["r0"], got["r1"], got["r2"], got["r3"]), (r0, r1, r2, r3))

    def test_built_pages_skill_and_scite_cache_hygiene(self) -> None:
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        s2013 = cache["scite:10.1260/0266-3511.28.3-4.187"]
        self.assertEqual(s2013["citing_publications"], a17.FOLIO["scite"]["citing_publications"])
        self.assertNotEqual(
            a17.FOLIO["scite"]["citing_publications"],
            a17.FOLIO["scite"]["supporting"] + a17.FOLIO["scite"]["mentioning"] + a17.FOLIO["scite"]["contrasting"],
        )

        en_txt = PAGES[0].read_text(encoding="utf-8")
        es_txt = PAGES[1].read_text(encoding="utf-8")
        sk_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a design method", en_txt)
        self.assertIn("none of its numbers may be used on a real structure", en_txt)
        self.assertIn("no es un método de diseño", es_txt)
        self.assertIn("ninguno de sus números debe usarse en una estructura real", es_txt)
        self.assertIn("not a structural design method", sk_txt)


if __name__ == "__main__":
    unittest.main()
