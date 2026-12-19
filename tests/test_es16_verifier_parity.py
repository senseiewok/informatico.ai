"""Deterministic parity, RK4 ODE convergence, negative-control, and frontend observatory tests for ES.16 (`damping-paradox-resonance-sieve`)."""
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
sys.path.insert(0, str(ROOT / "skills" / "essays" / "damping-paradox-resonance-sieve"))

from folios.essays.e16_damping_paradox_resonance_sieve import (  # noqa: E402
    _filter_elan_shim_output,
    evaluate_critical_coupling,
    evaluate_den_hartog_absorber,
    evaluate_transmissibility,
    solve_1dof_transmissibility_rk4,
    solve_2dof_absorber_rk4,
    solve_2dof_complex_linear,
)
from verify_essay_damping_resonance import run_verification  # noqa: E402


class ES16VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect_and_python_O(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.16")
        self.assertEqual(report["lean_theorems"], 12)
        with self.assertRaisesRegex(AssertionError, r"kv_r3_crit false-passed isolation ceiling"):
            run_verification(planted_defect=True)

        ver_py = ROOT / "skills" / "essays" / "damping-paradox-resonance-sieve" / "verify_essay_damping_resonance.py"
        opt_bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(ver_py), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(opt_bad.returncode, 1, opt_bad.stdout + opt_bad.stderr)
        self.assertIn("kv_r3_crit false-passed isolation ceiling", opt_bad.stdout)

    def test_gate1_kelvin_voigt_crossover_rk4_and_value_error_guards(self) -> None:
        r3_l = evaluate_transmissibility(3, Fraction(1, 10))
        r3_c = evaluate_transmissibility(3, 1)
        self.assertEqual(r3_l["t_sq_exact"], "34/1609")
        self.assertEqual(r3_c["t_sq_exact"], "37/100")
        self.assertEqual(r3_c["dt_sq_dzeta_sq_sign"], 1)
        self.assertTrue(r3_l["isolation_pass"])
        self.assertFalse(r3_c["isolation_pass"])

        # Direct unit check on planted_defect branch
        r3_def = evaluate_transmissibility(3, 1, planted_defect=True)
        self.assertTrue(r3_def["isolation_pass"])
        self.assertEqual(r3_def["t_sq_naive_exact"], "1/100")

        # RK4 quadrature convergence check (refined steps_per_cycle matches analytical within 2e-4)
        rk_l = solve_1dof_transmissibility_rk4(3.0, 0.1)
        rk_c = solve_1dof_transmissibility_rk4(3.0, 1.0)
        self.assertAlmostEqual(rk_l["t_amp_rk4"], float(r3_l["t_amp"]), delta=2e-4)
        self.assertAlmostEqual(rk_c["t_amp_rk4"], float(r3_c["t_amp"]), delta=2e-4)

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_transmissibility(0, 1)
        with self.assertRaisesRegex(ValueError, r"Undamped resonance"):
            evaluate_transmissibility(1, 0)
        with self.assertRaisesRegex(ValueError, r"finite and strictly positive"):
            solve_1dof_transmissibility_rk4(float("nan"), 0.5)
        with self.assertRaisesRegex(ValueError, r"finite and strictly positive"):
            solve_1dof_transmissibility_rk4(3.0, 0.0)

    def test_gate2_critical_coupling_swap_symmetry_and_defect_branch(self) -> None:
        m = evaluate_critical_coupling(1, 1)
        u = evaluate_critical_coupling(9, 1)
        o = evaluate_critical_coupling(1, 9)
        self.assertEqual(m["absorption_exact"], "1/1")
        self.assertEqual(m["gamma_on_res_exact"], "0/1")
        self.assertEqual(u["absorption_exact"], "9/25")
        self.assertEqual(o["absorption_exact"], "9/25")
        self.assertEqual(u["gamma_on_res_exact"], "-4/5")
        self.assertEqual(o["gamma_on_res_exact"], "4/5")
        self.assertFalse(u["absorption_pass"])

        # Direct unit check on Gate 2 planted_defect branch
        u_def = evaluate_critical_coupling(9, 1, planted_defect=True)
        self.assertTrue(u_def["absorption_pass"])
        self.assertAlmostEqual(float(u_def["reported_a"]), 0.9, places=9)

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_critical_coupling(0, 1)
        with self.assertRaisesRegex(ValueError, r"a_floor must lie in"):
            evaluate_critical_coupling(1, 1, a_floor=2)

    def test_gate3_den_hartog_fixed_points_complex_and_4state_rk4(self) -> None:
        dh = evaluate_den_hartog_absorber(Fraction(1, 10), Fraction(10, 11), Fraction(1, 5))
        self.assertEqual(dh["fp_h1_sq_exact"], "21/1")
        self.assertEqual(dh["zeta_opt_sq_exact"], "3/88")
        self.assertAlmostEqual(float(dh["lam_minus"]) * float(dh["lam_plus"]), 1.0 / (1.1 * 1.1), places=12)

        # Direct unit check on Gate 3 planted_defect branch
        dh_def = evaluate_den_hartog_absorber(Fraction(1, 10), Fraction(10, 11), Fraction(1, 5), planted_defect=True)
        self.assertEqual(dh_def["reported_h1_sq"], 1.0)

        r_p = math.sqrt(float(dh["r_p_sq"]))
        r_q = math.sqrt(float(dh["r_q_sq"]))
        for z2 in (0.02, 0.184637, 0.20, 2.0):
            self.assertAlmostEqual(solve_2dof_complex_linear(0.1, r_p, z2)["h1_sq_complex"], 21.0, delta=1e-9)
            self.assertAlmostEqual(solve_2dof_complex_linear(0.1, r_q, z2)["h1_sq_complex"], 21.0, delta=1e-9)

        rk = solve_2dof_absorber_rk4(0.1, r_p, 0.20)
        self.assertAlmostEqual(rk["h1_amp_rk4"], math.sqrt(21.0), delta=5e-3)

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_den_hartog_absorber(0, 1, 0)
        with self.assertRaisesRegex(ValueError, r"finite and non-negative"):
            solve_2dof_complex_linear(0.1, float("nan"), 0.2)
        with self.assertRaisesRegex(ValueError, r"finite and strictly positive"):
            solve_2dof_absorber_rk4(0.1, 0.9, 0.0)

    def test_elan_shim_filter_preserves_lean_warnings(self) -> None:
        elan_only = "warning: failed to query latest release, using existing version 'leanprover/lean4:v4.37.1'\n"
        self.assertEqual(_filter_elan_shim_output(elan_only), "")
        mixed = elan_only + "DampingResonanceSieve.lean:10:0: warning: declaration uses 'sorry'\n"
        self.assertIn("warning: declaration uses 'sorry'", _filter_elan_shim_output(mixed))

    def test_ssr_html_and_node_esm_dom_parity(self) -> None:
        en_html = (ROOT / "src" / "essays" / "damping-paradox-resonance-sieve" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "essays" / "damping-paradox-resonance-sieve" / "index.html").read_text(encoding="utf-8")

        for txt in (en_html, es_html):
            self.assertIn('data-cs-instrument="damping_resonance_sieve"', txt)
            self.assertIn("T = 0.6083 · T² = 0.3700 (r = 3.00)", txt)
            self.assertIn("A = 0.360 · Γ = -0.80 (9:1)", txt)
            self.assertIn("3.00 (r² = 9.00)", txt)

        self.assertIn("T² = 0.3700 &gt; 0.25 (FAIL · 4.18× vs ζ=0.1)", en_html)
        self.assertIn("A = 0.360 &lt; 0.75 (FAIL · Γ = -0.80)", en_html)
        self.assertIn("peak 4.65 · H₁(r_P,r_Q) = 4.58 (BALANCED)", en_html)
        self.assertIn("peak H₁ = 4.65 · FP = 4.58 (ζ₂ = 0.20)", en_html)

        self.assertIn("T² = 0.3700 &gt; 0.25 (FALLA · 4.18× vs ζ=0.1)", es_html)
        self.assertIn("A = 0.360 &lt; 0.75 (FALLA · Γ = -0.80)", es_html)
        self.assertIn("pico 4.65 · H₁(r_P,r_Q) = 4.58 (BALANCEADO)", es_html)
        self.assertIn("pico H₁ = 4.65 · PF = 4.58 (ζ₂ = 0.20)", es_html)

        mjs_src = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").read_text(encoding="utf-8")
        self.assertIn("function initDampingResonanceSieve", mjs_src)
        self.assertNotIn(".innerHTML", mjs_src)

        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node runtime unavailable")

        mjs_url = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").resolve().as_uri()
        harness = f"""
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

const root = new FakeEl('section', {{ 'data-cs-instrument': 'damping_resonance_sieve' }});
const freqR = new FakeEl('input', {{ 'data-cs-input': 'freq_r', value: '3.00' }});
const zeta1 = new FakeEl('input', {{ 'data-cs-input': 'zeta1', value: '1.00' }});
const zeta2 = new FakeEl('input', {{ 'data-cs-input': 'zeta2', value: '0.20' }});
const ccBtn = new FakeEl('button', {{ 'data-cs-ccmode': 'undercoupled', 'aria-pressed': 'false' }});
const koBtn = new FakeEl('button', {{ 'data-cs-knockout': '', 'aria-pressed': 'false' }});
const svg = new FakeEl('svg', {{ class: 'tp-essay-svg', 'data-aria-en': 'EN aria', 'data-aria-es': 'ES aria' }});
const reads = ['freq_r', 'zeta1', 'zeta2', 'kv_svg', 'cc_svg', 'dh_svg', 'kv_gate', 'cc_gate', 'dh_gate'].map(
  (k) => new FakeEl('strong', {{ 'data-cs-read': k }})
);
const status = new FakeEl('p', {{ 'data-cs-status': '' }});
const geom = [
  new FakeEl('polyline', {{ 'data-dr-kv-curve': '' }}),
  new FakeEl('line', {{ 'data-dr-kv-gap': '' }}),
  new FakeEl('circle', {{ 'data-dr-naive-dot': '' }}),
  new FakeEl('circle', {{ 'data-dr-kv-dot': '' }}),
  new FakeEl('circle', {{ 'data-dr-cc-dot': '' }}),
  new FakeEl('polyline', {{ 'data-dr-dh-curve': '' }}),
];
root.children.push(freqR, zeta1, zeta2, ccBtn, koBtn, svg, status, ...reads, ...geom);
const scope = {{ querySelectorAll: (sel) => (sel === '[data-cs-instrument="damping_resonance_sieve"]' ? [root] : []) }};

const mod = await import({json.dumps(mjs_url)});
mod.initCrossScaleEssays(scope);

const snap = () => Object.fromEntries(reads.map((r) => [r.getAttribute('data-cs-read'), r.textContent]));
const defEn = snap();
// Lower zeta1 to 0.10 -> isolation PASS, cycle ccBtn -> critical 1:1 PASS
zeta1.value = '0.10';
zeta1.dispatch('input');
ccBtn.dispatch('click');
const balancedEn = snap();
// Cycle ccBtn again -> overcoupled 1:9 (+0.80), and check locked zeta2 = 2.00 hits 41.97
ccBtn.dispatch('click');
zeta2.value = '2.00';
zeta2.dispatch('input');
const overEn = snap();
// Restore r=3, zeta1=1, zeta2=0.20, undercoupled 9:1 and toggle knockout
zeta1.value = '1.00';
zeta1.dispatch('input');
zeta2.value = '0.20';
zeta2.dispatch('input');
ccBtn.dispatch('click');
koBtn.dispatch('click');
const koEn = snap();
globalThis.document.documentElement.lang = 'es-MX';
globalThis.window.dispatchEvent('tp-lang-change');
const koEs = snap();
console.log(JSON.stringify({{ defEn, balancedEn, overEn, koEn, koEs }}));
"""
        res = subprocess.run([node_bin, "--input-type=module", "-e", harness], capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["defEn"]["kv_svg"], "T = 0.6083 · T² = 0.3700 (r = 3.00)")
        self.assertEqual(data["defEn"]["cc_svg"], "A = 0.360 · Γ = -0.80 (9:1)")
        self.assertEqual(data["defEn"]["dh_svg"], "peak H₁ = 4.65 · FP = 4.58 (ζ₂ = 0.20)")
        self.assertIn("FAIL", data["defEn"]["kv_gate"])
        self.assertIn("PASS", data["balancedEn"]["kv_gate"])
        self.assertIn("A = 1.000", data["balancedEn"]["cc_gate"])
        self.assertIn("+0.80", data["overEn"]["cc_svg"])
        self.assertIn("41.97", data["overEn"]["dh_svg"])
        self.assertIn("FALSE-PASS", data["koEn"]["kv_gate"])
        self.assertIn("FALSE-PASS", data["koEn"]["cc_gate"])
        self.assertIn("FALSO PASE", data["koEs"]["kv_gate"])
        self.assertIn("FALSO PASE", data["koEs"]["cc_gate"])
        self.assertIn("DEFECTO:", data["koEs"]["kv_svg"])
        self.assertIn("DEFECTO:", data["koEs"]["cc_svg"])


if __name__ == "__main__":
    unittest.main()
