"""Deterministic parity, 3-way complex solver agreement, negative-control, and frontend observatory tests for ES.17 (`impedance-quarter-wave-bragg-sieve`)."""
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
sys.path.insert(0, str(ROOT / "skills" / "essays" / "impedance-quarter-wave-bragg-sieve"))

from folios.essays.e17_impedance_quarter_wave_bragg_sieve import (  # noqa: E402
    _filter_elan_shim_output,
    chebyshev_u,
    evaluate_bragg_stack_center,
    evaluate_quarter_wave_slab,
    evaluate_single_interface,
    evaluate_stokes_incoherent_stack,
    solve_1d_bvp_continuity,
    solve_chebyshev_bragg_stack,
    solve_transfer_matrix_stack,
)
from verify_essay_impedance_bragg import run_verification  # noqa: E402


class ES17VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect_and_python_O(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.17")
        self.assertGreaterEqual(int(report["lean_theorems"]), 13)
        with self.assertRaisesRegex(AssertionError, r"qw_arith_mean false-passed"):
            run_verification(planted_defect=True)

        ver_py = ROOT / "skills" / "essays" / "impedance-quarter-wave-bragg-sieve" / "verify_essay_impedance_bragg.py"
        opt_bad = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(ver_py), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(opt_bad.returncode, 1, opt_bad.stdout + opt_bad.stderr)
        self.assertIn("qw_arith_mean false-passed", opt_bad.stdout)

    def test_gate1_single_interface_reciprocity_scale_and_error_guards(self) -> None:
        g9 = evaluate_single_interface(1, 9)
        g9_rev = evaluate_single_interface(9, 1)
        g9_scaled = evaluate_single_interface(5, 45)
        g100 = evaluate_single_interface(1, 100)
        self.assertEqual(g9["reflectance_exact"], "16/25")
        self.assertEqual(g9["transmittance_exact"], "9/25")
        self.assertEqual(g9["gamma_exact"], "4/5")
        self.assertEqual(g9_rev["gamma_exact"], "-4/5")
        self.assertEqual(g9_rev["reflectance_exact"], "16/25")
        self.assertEqual(g9_scaled["transmittance_exact"], "9/25")
        self.assertEqual(g100["reflectance_exact"], "9801/10201")
        self.assertEqual(g100["transmittance_exact"], "400/10201")

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_single_interface(0, 9)
        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_single_interface(1, -2)

    def test_gate2_quarter_wave_matching_arithmetic_trap_and_half_wave_invisibility(self) -> None:
        geom = evaluate_quarter_wave_slab(1, 3, 9, cos2=0)
        arith = evaluate_quarter_wave_slab(1, 5, 9, cos2=0)
        arith_def = evaluate_quarter_wave_slab(1, 5, 9, cos2=0, planted_defect=True)
        stiff = evaluate_quarter_wave_slab(1, 10, 9, cos2=0)
        soft = evaluate_quarter_wave_slab(1, Fraction(1, 2), 9, cos2=0)
        half = evaluate_quarter_wave_slab(1, 3, 9, cos2=1)

        self.assertEqual(geom["reflectance_exact"], "0/1")
        self.assertEqual(geom["transmittance_exact"], "1/1")
        self.assertTrue(geom["trans_pass"])
        self.assertEqual(arith["reflectance_exact"], "64/289")
        self.assertEqual(arith["transmittance_exact"], "225/289")
        self.assertFalse(arith["trans_pass"])
        self.assertTrue(arith_def["trans_pass"])
        self.assertEqual(stiff["reflectance_exact"], "8281/11881")
        self.assertTrue(stiff["worse_than_bare"])
        self.assertEqual(soft["reflectance_exact"], "1225/1369")
        self.assertTrue(soft["worse_than_bare"])
        self.assertEqual(half["transmittance_exact"], "9/25")

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_quarter_wave_slab(1, 0, 9)
        with self.assertRaisesRegex(ValueError, r"cos2 must lie in"):
            evaluate_quarter_wave_slab(1, 3, 9, cos2=2)

    def test_gate3_bragg_chebyshev_bvp_three_way_parity_and_stokes_defect(self) -> None:
        self.assertEqual(chebyshev_u(-1, 0.7), 0.0)
        self.assertEqual(chebyshev_u(0, 0.7), 1.0)
        b4 = evaluate_bragg_stack_center(1, 2, 4, z0=1)
        b4_def = evaluate_bragg_stack_center(1, 2, 4, z0=1, planted_defect=True)
        self.assertEqual(b4["t_coherent_exact"], "1024/66049")
        self.assertEqual(b4["r_coherent_exact"], "65025/66049")
        self.assertEqual(b4["t_stokes_exact"], "1/2")
        self.assertEqual(b4["stokes_over_coherent_exact"], "66049/2048")
        self.assertTrue(b4["stopband_pass"])
        self.assertFalse(b4_def["stopband_pass"])

        # General Z0 != ZA, ZB Redheffer 2N+1 interface sum & za == zb active_interfaces regression
        st_z3 = evaluate_stokes_incoherent_stack(1, 2, 4, z0=3)
        self.assertEqual(st_z3["active_interfaces"], 9)
        self.assertEqual(st_z3["t_stokes_exact"], "4/9")
        st_eq0 = evaluate_stokes_incoherent_stack(2, 2, 4, z0=2)
        self.assertEqual(st_eq0["active_interfaces"], 0)
        self.assertEqual(st_eq0["t_stokes_exact"], "1/1")
        st_eq2 = evaluate_stokes_incoherent_stack(2, 2, 4, z0=1)
        self.assertEqual(st_eq2["active_interfaces"], 2)

        # Asymmetric ambient & off-center complex phase parity across all 3 solvers
        for za, zb, nb, delta, zl, zr in (
            (1.0, 2.0, 4, math.pi / 2.0, 1.0, 1.0),
            (1.0, 2.0, 4, math.pi / 2.0, 4.0, 4.0),
            (1.0, 2.0, 4, 0.41 * math.pi, 1.3, 3.7),
            (1.0, 3.0, 3, 0.25 * math.pi, 0.8, 2.5),
        ):
            tm = solve_transfer_matrix_stack(za, zb, nb, delta, zl, zr)
            ch = solve_chebyshev_bragg_stack(za, zb, nb, delta, zl, zr)
            bvp = solve_1d_bvp_continuity([za, zb] * nb, [delta] * (2 * nb), zl, zr)
            self.assertLess(abs(tm["gamma"] - ch["gamma"]), 1e-12)
            self.assertLess(abs(tm["gamma"] - bvp["gamma"]), 1e-12)
            self.assertLess(abs(tm["t_amp"] - bvp["t_amp"]), 1e-12)
            self.assertAlmostEqual(float(bvp["energy_sum"]), 1.0, places=12)

        with self.assertRaisesRegex(ValueError, r"positive integer"):
            evaluate_bragg_stack_center(1, 2, 0)
        with self.assertRaisesRegex(ValueError, r"positive integer"):
            evaluate_bragg_stack_center(1, 2, True)
        with self.assertRaisesRegex(ValueError, r"positive integer"):
            evaluate_stokes_incoherent_stack(1, 2, True)
        with self.assertRaisesRegex(ValueError, r"finite and strictly positive"):
            solve_transfer_matrix_stack(1.0, float("nan"), 2, 1.0, 1.0, 1.0)
        with self.assertRaisesRegex(ValueError, r"non-empty lists"):
            solve_1d_bvp_continuity([], [], 1.0, 1.0)

    def test_elan_shim_filter_preserves_lean_warnings(self) -> None:
        elan_only = "warning: failed to query latest release, using existing version 'leanprover/lean4:v4.37.1'\n"
        self.assertEqual(_filter_elan_shim_output(elan_only), "")
        mixed = elan_only + "ImpedanceBraggSieve.lean:10:0: warning: declaration uses 'sorry'\n"
        self.assertIn("warning: declaration uses 'sorry'", _filter_elan_shim_output(mixed))

    def test_ssr_html_and_node_esm_dom_parity(self) -> None:
        en_html = (ROOT / "src" / "essays" / "impedance-quarter-wave-bragg-sieve" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "essays" / "impedance-quarter-wave-bragg-sieve" / "index.html").read_text(encoding="utf-8")

        for txt in (en_html, es_html):
            self.assertIn('data-cs-instrument="impedance_bragg_sieve"', txt)
            self.assertIn("T = 0.7785 · R = 0.2215 (Z_m = 5.0)", txt)
            self.assertIn("T_4 = 0.0155 · Stokes = 0.500 (32.25×)", txt)
            self.assertIn("0.50 π (λ/4)", txt)

        self.assertIn("T = 0.7785 &lt; 0.90 (FAIL · R = 22.15%)", en_html)
        self.assertIn("τ = -1.250 &lt; -1 (IN STOP BAND)", en_html)
        self.assertIn("T_4 = 0.0155 ≤ 0.05 (PASS · 32.25× vs Stokes)", en_html)

        self.assertIn("T = 0.7785 &lt; 0.90 (FALLA · R = 22.15%)", es_html)
        self.assertIn("τ = -1.250 &lt; -1 (EN BANDA PROHIBIDA)", es_html)
        self.assertIn("T_4 = 0.0155 ≤ 0.05 (PASA · 32.25× frente a Stokes)", es_html)

        mjs_src = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").read_text(encoding="utf-8")
        self.assertIn("function initImpedanceBraggSieve", mjs_src)
        self.assertNotIn(".innerHTML", mjs_src)
        self.assertNotIn(".style.", mjs_src)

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

const root = new FakeEl('section', {{ 'data-cs-instrument': 'impedance_bragg_sieve' }});
const zmIn = new FakeEl('input', {{ 'data-cs-input': 'slab_zm', value: '5.0' }});
const phIn = new FakeEl('input', {{ 'data-cs-input': 'phase_frac', value: '0.50' }});
const nIn = new FakeEl('input', {{ 'data-cs-input': 'bragg_n', value: '4' }});
const zbBtn = new FakeEl('button', {{ 'data-cs-zbmode': '2', 'aria-pressed': 'false' }});
const koBtn = new FakeEl('button', {{ 'data-cs-knockout': '', 'aria-pressed': 'false' }});
const reads = ['slab_zm', 'phase_frac', 'bragg_n', 'qw_svg', 'tau_svg', 'bragg_svg', 'qw_gate', 'tau_gate', 'bragg_gate'].map(
  (k) => new FakeEl('strong', {{ 'data-cs-read': k }})
);
const status = new FakeEl('p', {{ 'data-cs-status': '' }});
const geom = [
  new FakeEl('polyline', {{ 'data-ib-qw-curve': '' }}),
  new FakeEl('circle', {{ 'data-ib-qw-dot': '' }}),
  new FakeEl('rect', {{ 'data-ib-sb-band': '' }}),
  new FakeEl('polyline', {{ 'data-ib-tau-curve': '' }}),
  new FakeEl('circle', {{ 'data-ib-tau-dot': '' }}),
  new FakeEl('line', {{ 'data-ib-stokes-line': '' }}),
  new FakeEl('polyline', {{ 'data-ib-bragg-curve': '' }}),
  new FakeEl('circle', {{ 'data-ib-bragg-dot': '' }}),
];
root.children.push(zmIn, phIn, nIn, zbBtn, koBtn, status, ...reads, ...geom);
const scope = {{ querySelectorAll: (sel) => (sel === '[data-cs-instrument="impedance_bragg_sieve"]' ? [root] : []) }};

const mod = await import({json.dumps(mjs_url)});
mod.initCrossScaleEssays(scope);

const snap = () => Object.fromEntries(reads.map((r) => [r.getAttribute('data-cs-read'), r.textContent]));
const defEn = snap();
// Move to geometric mean Zm = 3.0 -> PASS
zmIn.value = '3.0';
zmIn.dispatch('input');
const matchEn = snap();
// Move to half-wave delta = pi -> layer invisible (T = 0.3600), Bragg transparent (T_4 = 1.0000)
phIn.value = '1.00';
phIn.dispatch('input');
const hwEn = snap();
// Test NaN and whitespace clamping resilience
zmIn.value = '   ';
phIn.value = '0.50';
zmIn.dispatch('input');
phIn.dispatch('input');
const clampedEn = snap();
// Toggle knockout on Zm=3.0 (passing): qwDot stays green and status must NOT blame Zm=5
zmIn.value = '3.0';
zmIn.dispatch('input');
koBtn.dispatch('click');
const koMatchStatus = status.textContent;
const koMatchDotFill = geom[1].getAttribute('fill');
// Switch back to Zm=5.0 with knockout active
zmIn.value = '5.0';
zmIn.dispatch('input');
const koEn = snap();
globalThis.document.documentElement.lang = 'es-MX';
globalThis.window.dispatchEvent('tp-lang-change');
const koEs = snap();
console.log(JSON.stringify({{ defEn, matchEn, hwEn, clampedEn, koMatchStatus, koMatchDotFill, koEn, koEs }}));
"""
        res = subprocess.run([node_bin, "--input-type=module", "-e", harness], capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["defEn"]["qw_svg"], "T = 0.7785 · R = 0.2215 (Z_m = 5.0)")
        self.assertEqual(data["defEn"]["bragg_svg"], "T_4 = 0.0155 · Stokes = 0.500 (32.25×)")
        self.assertIn("FAIL", data["defEn"]["qw_gate"])
        self.assertIn("PASS", data["defEn"]["bragg_gate"])
        self.assertIn("T = 1.0000", data["matchEn"]["qw_gate"])
        self.assertIn("PASS", data["matchEn"]["qw_gate"])
        self.assertIn("T = 0.3600", data["hwEn"]["qw_svg"])
        self.assertIn("T_4 = 1.0000", data["hwEn"]["bragg_svg"])
        self.assertEqual(data["clampedEn"]["qw_svg"], "T = 0.7785 · R = 0.2215 (Z_m = 5.0)")
        self.assertEqual(data["koMatchDotFill"], "var(--tp-verdigris)")
        self.assertNotIn("arithmetic-mean Z_m = 5", data["koMatchStatus"])
        self.assertIn("FALSE-PASS", data["koEn"]["qw_gate"])
        self.assertIn("FALSO PASE", data["koEs"]["qw_gate"])
        self.assertIn("DEFECTO:", data["koEs"]["bragg_svg"])


if __name__ == "__main__":
    unittest.main()
