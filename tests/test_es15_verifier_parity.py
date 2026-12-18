"""Deterministic parity, PDE convergence, negative-control, and frontend observatory tests for ES.15 (`diffusive-lag-penetration-sieve`)."""
from __future__ import annotations

from fractions import Fraction
import json
import math
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "skills" / "essays" / "diffusive-lag-penetration-sieve"))

from folios.essays.e15_diffusive_lag_sieve import (  # noqa: E402
    _filter_elan_shim_output,
    evaluate_parabolic_slab,
    evaluate_thiele_sieve,
    evaluate_two_layer_laminate,
    fourier_cumulative_flux,
    solve_laminate_crank_nicolson,
    solve_thiele_thomas_fd,
)
from verify_essay_diffusive_lag import run_verification  # noqa: E402


class ES15VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect_and_python_O(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.15")
        self.assertEqual(report["lean_theorems"], 11)
        with self.assertRaisesRegex(
            AssertionError,
            r"slab_half false-passed lag floor",
        ):
            run_verification(planted_defect=True)

        ver_py = ROOT / "skills" / "essays" / "diffusive-lag-penetration-sieve" / "verify_essay_diffusive_lag.py"
        opt_bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(ver_py), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(opt_bad.returncode, 1, opt_bad.stdout + opt_bad.stderr)
        self.assertIn("slab_half false-passed lag floor", opt_bad.stdout)

    def test_parabolic_slab_scaling_fourier_and_value_error_guards(self) -> None:
        ref = evaluate_parabolic_slab(2)
        half = evaluate_parabolic_slab(1)
        qtr = evaluate_parabolic_slab(Fraction(1, 2))
        dbl = evaluate_parabolic_slab(4)

        self.assertEqual(ref["t_lag_exact"], "2/3")
        self.assertEqual(half["t_lag_exact"], "1/6")
        self.assertEqual(half["t_linear_exact"], "1/3")
        self.assertEqual(half["ratio_lin_to_lag_exact"], "2/1")
        self.assertFalse(half["lag_pass"])

        self.assertEqual(qtr["t_lag_exact"], "1/24")
        self.assertEqual(qtr["ratio_lin_to_lag_exact"], "4/1")
        self.assertEqual(dbl["t_lag_exact"], "8/3")
        self.assertEqual(dbl["lag_fraction_of_ref_exact"], "4/1")

        self.assertEqual(fourier_cumulative_flux(0.0), 0.0)
        self.assertAlmostEqual(fourier_cumulative_flux(1.0 / 6.0), 0.03904478, places=6)
        self.assertAlmostEqual(fourier_cumulative_flux(0.5), 1.0 / 3.0, delta=0.002)

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_parabolic_slab(0)
        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_parabolic_slab(2, diffusivity=-1)
        with self.assertRaisesRegex(ValueError, r"finite and non-negative"):
            fourier_cumulative_flux(-0.1)
        with self.assertRaisesRegex(ValueError, r"finite and non-negative"):
            fourier_cumulative_flux(float("nan"))
        with self.assertRaisesRegex(ValueError, r"finite and non-negative"):
            fourier_cumulative_flux(float("inf"))

    def test_two_layer_laminate_reversal_invariance_sweep_and_nine_to_one(self) -> None:
        cases = (
            (1, 9, 9, 1),
            (2, 5, 7, 3),
            (1, 1, 1, 1),
            (3, 12, 4, 2),
            (Fraction(1, 3), Fraction(5, 2), Fraction(7, 4), Fraction(2, 5)),
            (10, 1, 2, 20),
            (5, 8, 5, 2),
            (1, 4, 8, 1),
        )
        for r1, c1, r2, c2 in cases:
            fwd = evaluate_two_layer_laminate(r1, c1, r2, c2)
            rev = evaluate_two_layer_laminate(r2, c2, r1, c1)
            self.assertEqual(fwd["r_tot_exact"], rev["r_tot_exact"])
            self.assertEqual(fwd["t_lag_exact"], rev["t_lag_exact"])
            self.assertGreater(float(fwd["t_lag"]), float(fwd["t_naive_sum"]))
            self.assertEqual(fwd["m_eq_exact"], rev["m_eq_reversed_exact"])

        sb = evaluate_two_layer_laminate(1, 9, 9, 1)
        bs = evaluate_two_layer_laminate(9, 1, 1, 9)
        self.assertEqual(sb["t_lag_exact"], "6/1")
        self.assertEqual(sb["coupling_excess_exact"], "3/1")
        self.assertEqual(sb["m_eq_exact"], "9/1")
        self.assertEqual(bs["m_eq_exact"], "1/1")
        self.assertEqual(sb["m_ratio_exact"], "9/1")

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_two_layer_laminate(0, 9, 9, 1)
        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_two_layer_laminate(1, 0, 9, 1)
        # Direct unit check on laminate planted_defect=True branch (not shadowed by slab check)
        sb_def = evaluate_two_layer_laminate(1, 9, 9, 1, planted_defect=True)
        self.assertEqual(sb_def["reported_lag"], 3.0)
        self.assertEqual(sb_def["reported_m_ratio"], 1.0)
        with self.assertRaisesRegex(ValueError, r"finite and strictly positive"):
            solve_laminate_crank_nicolson(float("nan"), 9.0, 9.0, 1.0)
        with self.assertRaisesRegex(ValueError, r"Invalid finite-volume"):
            solve_laminate_crank_nicolson(1.0, 9.0, 9.0, 1.0, dt=float("inf"))

    def test_crank_nicolson_activity_pde_convergence_and_reversal(self) -> None:
        coarse_sb = solve_laminate_crank_nicolson(1.0, 9.0, 9.0, 1.0, n_per_layer=16, t_end_mult=14.0, dt=0.1)
        fine_sb = solve_laminate_crank_nicolson(1.0, 9.0, 9.0, 1.0, n_per_layer=32, t_end_mult=14.0, dt=0.05)
        fine_bs = solve_laminate_crank_nicolson(9.0, 1.0, 1.0, 9.0, n_per_layer=32, t_end_mult=14.0, dt=0.05)

        err_coarse = abs(coarse_sb["t_lag_pde"] - 6.0)
        err_fine = abs(fine_sb["t_lag_pde"] - 6.0)
        self.assertLess(err_fine, err_coarse, f"Expected refinement improvement: fine={err_fine} vs coarse={err_coarse}")
        self.assertLess(err_fine, 0.005)
        self.assertAlmostEqual(fine_sb["t_lag_pde"], fine_bs["t_lag_pde"], delta=1e-4)
        self.assertAlmostEqual(fine_sb["m_eq_pde"], 9.0, delta=1e-3)
        self.assertAlmostEqual(fine_bs["m_eq_pde"], 1.0, delta=1e-3)

    def test_thiele_sieve_phi_zero_boundary_and_ghost_point_thomas_fd(self) -> None:
        th0 = evaluate_thiele_sieve(0.0)
        self.assertEqual(th0["f_wall"], 1.0)
        self.assertEqual(th0["eta"], 1.0)
        self.assertEqual(th0["f_wall_taylor_upper"], 1.0)

        th_tiny = evaluate_thiele_sieve(1e-8)
        self.assertAlmostEqual(float(th_tiny["eta"]), 1.0, places=12)

        for phi in (1.0, 2.0, 4.0):
            ana = evaluate_thiele_sieve(phi)
            fd = solve_thiele_thomas_fd(phi, n_intervals=400)
            self.assertLess(float(ana["f_wall"]), float(ana["f_wall_taylor_upper"]))
            self.assertAlmostEqual(fd["f_wall_fd"], float(ana["f_wall"]), delta=1e-5)
            self.assertAlmostEqual(fd["eta_fd"], float(ana["eta"]), delta=5e-5)

        # Large phi overflow guard & direct Thiele planted_defect=True branch check
        th_big = evaluate_thiele_sieve(1000.0)
        self.assertEqual(th_big["f_wall"], 0.0)
        self.assertFalse(th_big["reaches_back_wall"])
        th_def = evaluate_thiele_sieve(4.0, planted_defect=True)
        self.assertTrue(th_def["reaches_back_wall"])
        self.assertEqual(th_def["reported_f_wall"], 1.0)

        with self.assertRaisesRegex(ValueError, r"finite and non-negative"):
            evaluate_thiele_sieve(-0.5)
        with self.assertRaisesRegex(ValueError, r"finite and lie in"):
            evaluate_thiele_sieve(1.0, survival_floor=float("nan"))
        with self.assertRaisesRegex(ValueError, r"finite and non-negative"):
            solve_thiele_thomas_fd(-1.0)

    def test_elan_shim_filter_preserves_lean_warnings(self) -> None:
        elan_only = "warning: failed to query latest release, using existing version 'leanprover/lean4:v4.37.1'\n"
        self.assertEqual(_filter_elan_shim_output(elan_only), "")
        mixed = elan_only + "DiffusiveLagSieve.lean:10:0: warning: declaration uses 'sorry'\n"
        self.assertIn("warning: declaration uses 'sorry'", _filter_elan_shim_output(mixed))

    def test_ssr_html_and_node_esm_dom_parity(self) -> None:
        en_html = (ROOT / "src" / "essays" / "diffusive-lag-penetration-sieve" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "essays" / "diffusive-lag-penetration-sieve" / "index.html").read_text(encoding="utf-8")

        for txt in (en_html, es_html):
            self.assertIn('data-cs-instrument="diffusive_lag_sieve"', txt)
            self.assertIn("t_L = 0.167 vs. lin 0.333 (2.00×)", txt)
            self.assertIn("M_eq = 9.00 · t_L = 6.00 (R = 10)", txt)
            self.assertIn("f_wall = 0.2658 (≤ 0.2727)", txt)
            self.assertIn("0.50 (L = 1.00)", txt)
            self.assertIn("2.00 (Da = 4.00)", txt)

        self.assertIn("0.167 &lt; 0.25 (FAIL · 2.00× lin)", en_html)
        self.assertIn("t_L = 6.00 (2× sum) · M_eq = 9.00", en_html)
        self.assertIn("0.2658 (η = 0.482 · PASS)", en_html)
        self.assertIn('data-dl-slab-dot cx="89.0" cy="238.0" r="5.6" fill="var(--tp-minium)"', en_html)

        self.assertIn("0.167 &lt; 0.25 (FALLA · 2.00× lin)", es_html)
        self.assertIn("t_L = 6.00 (2× suma) · M_eq = 9.00", es_html)
        self.assertIn("0.2658 (η = 0.482 · PASA)", es_html)
        self.assertIn(">t_lin = 1/3 (2.00× alto)<", es_html)
        self.assertIn(">t_lin = 1/6 (4.00× alto)<", es_html)
        self.assertIn(">t_lin = 4/3 (0.50× bajo)<", es_html)
        self.assertIn(">t_sum = 3 (0.50× bajo)<", es_html)
        self.assertNotIn(">t_lin = 1/3 (2.00× high)<", es_html)
        self.assertNotIn(">t_sum = 3 (0.50× low)<", es_html)

        mjs_src = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").read_text(encoding="utf-8")
        self.assertIn("function initDiffusiveLagSieve", mjs_src)
        self.assertNotIn(".innerHTML", mjs_src)

        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node runtime unavailable")

        mjs_url = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").resolve().as_uri()
        harness = f"""
import {{ pathToFileURL }} from 'node:url';
class FakeEl {{
  constructor(tag, attrs = {{}}) {{
    this.tag = tag;
    this.attrs = {{ ...attrs }};
    this.textContent = '';
    this.value = attrs.value || '';
    this.listeners = {{}};
    this.children = [];
  }}
  getAttribute(k) {{ return k in this.attrs ? String(this.attrs[k]) : null; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  hasAttribute(k) {{ return k in this.attrs; }}
  addEventListener(ev, fn) {{ (this.listeners[ev] ||= []).push(fn); }}
  dispatch(ev) {{ (this.listeners[ev] || []).forEach((fn) => fn()); }}
  querySelector(sel) {{ return this.querySelectorAll(sel)[0] || null; }}
  querySelectorAll(sel) {{
    const out = [];
    const match = (el) => {{
      if (sel.startsWith('.')) return (el.attrs.class || '').split(/\\s+/).includes(sel.slice(1));
      const m = sel.match(/^\\[([^=\\]]+)(?:="([^"]*)")?\\]$/);
      if (m) return m[2] === undefined ? el.hasAttribute(m[1]) : el.getAttribute(m[1]) === m[2];
      return false;
    }};
    const walk = (el) => {{
      for (const ch of el.children) {{
        if (match(ch)) out.push(ch);
        walk(ch);
      }}
    }};
    walk(this);
    return out;
  }}
}}
const winListeners = {{}};
globalThis.window = {{
  addEventListener: (ev, fn) => {{ (winListeners[ev] ||= []).push(fn); }},
  dispatchEvent: (ev) => {{ (winListeners[ev] || []).forEach((fn) => fn()); }},
}};
globalThis.document = {{
  documentElement: {{ lang: 'en', getAttribute: (k) => (k === 'lang' ? globalThis.document.documentElement.lang : null) }},
  querySelectorAll: () => [],
}};

const root = new FakeEl('section', {{ 'data-cs-instrument': 'diffusive_lag_sieve' }});
const lratio = new FakeEl('input', {{ 'data-cs-input': 'lratio', value: '0.50' }});
const phi = new FakeEl('input', {{ 'data-cs-input': 'phi', value: '2.0' }});
const orderBtn = new FakeEl('button', {{ 'data-cs-order': 'sponge_first', 'aria-pressed': 'false' }});
const koBtn = new FakeEl('button', {{ 'data-cs-knockout': '', 'aria-pressed': 'false' }});
const svg = new FakeEl('svg', {{ class: 'tp-essay-svg', 'data-aria-en': 'EN aria', 'data-aria-es': 'ES aria' }});
const reads = ['lratio', 'phi', 'slab_svg', 'lam_svg', 'thiele_svg', 'slab_lag', 'laminate', 'thiele'].map(
  (k) => new FakeEl('strong', {{ 'data-cs-read': k }})
);
const status = new FakeEl('p', {{ 'data-cs-status': '' }});
const geom = [
  new FakeEl('line', {{ 'data-dl-gap': '' }}),
  new FakeEl('circle', {{ 'data-dl-lin-dot': '' }}),
  new FakeEl('circle', {{ 'data-dl-slab-dot': '' }}),
  new FakeEl('polygon', {{ 'data-dl-fill': '' }}),
  new FakeEl('polyline', {{ 'data-dl-profile': '' }}),
  new FakeEl('circle', {{ 'data-dl-int-dot': '' }}),
  new FakeEl('circle', {{ 'data-dl-thiele-dot': '' }}),
];
root.children.push(lratio, phi, orderBtn, koBtn, svg, status, ...reads, ...geom);
const scope = {{ querySelectorAll: (sel) => (sel === '[data-cs-instrument="diffusive_lag_sieve"]' ? [root] : []) }};

const mod = await import({json.dumps(mjs_url)});
mod.initCrossScaleEssays(scope);

const snap = () => Object.fromEntries(reads.map((r) => [r.getAttribute('data-cs-read'), r.textContent]));
const defEn = snap();
const defSlabDotFill = geom[2].getAttribute('fill');
orderBtn.dispatch('click');
const flipEn = snap();
phi.value = '4.0';
phi.dispatch('input');
const phi4En = snap();
koBtn.dispatch('click');
const koEn = snap();
globalThis.document.documentElement.lang = 'es-MX';
globalThis.window.dispatchEvent('tp-lang-change');
const koEs = snap();
console.log(JSON.stringify({{ defEn, defSlabDotFill, flipEn, phi4En, koEn, koEs }}));
"""
        res = subprocess.run([node_bin, "--input-type=module", "-e", harness], capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["defSlabDotFill"], "var(--tp-minium)")
        self.assertEqual(data["defEn"]["lratio"], "0.50 (L = 1.00)")
        self.assertEqual(data["defEn"]["phi"], "2.00 (Da = 4.00)")
        self.assertEqual(data["defEn"]["slab_svg"], "t_L = 0.167 vs. lin 0.333 (2.00×)")
        self.assertEqual(data["defEn"]["lam_svg"], "M_eq = 9.00 · t_L = 6.00 (R = 10)")
        self.assertEqual(data["defEn"]["thiele_svg"], "f_wall = 0.2658 (≤ 0.2727)")
        self.assertEqual(data["defEn"]["slab_lag"], "0.167 < 0.25 (FAIL · 2.00× lin)")
        self.assertEqual(data["defEn"]["laminate"], "t_L = 6.00 (2× sum) · M_eq = 9.00")
        self.assertEqual(data["defEn"]["thiele"], "0.2658 (η = 0.482 · PASS)")
        # Flipping layer order preserves t_L = 6.00 while dropping M_eq from 9.00 to 1.00
        self.assertEqual(data["flipEn"]["laminate"], "t_L = 6.00 (2× sum) · M_eq = 1.00")
        self.assertEqual(data["flipEn"]["lam_svg"], "M_eq = 1.00 · t_L = 6.00 (R = 10)")
        # phi = 4.0 triggers SCREENED
        self.assertIn("SCREENED", data["phi4En"]["thiele"])
        # Knockout triggers FALSE-PASS in both EN and es-MX, including localized SVG strings
        self.assertIn("FALSE-PASS", data["koEn"]["slab_lag"])
        self.assertIn("FALSE-PASS", data["koEn"]["thiele"])
        self.assertIn("DEFECT:", data["koEn"]["slab_svg"])
        self.assertIn("FALSO PASE", data["koEs"]["slab_lag"])
        self.assertIn("FALSO PASE", data["koEs"]["thiele"])
        self.assertIn("DEFECTO:", data["koEs"]["slab_svg"])
        self.assertIn("oculta", data["koEs"]["slab_svg"])
        self.assertIn("omite +3.00", data["koEs"]["lam_svg"])
        self.assertIn("omite φ", data["koEs"]["thiele_svg"])


if __name__ == "__main__":
    unittest.main()
