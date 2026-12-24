"""Deterministic parity, 3-solver agreement, negative-control, and frontend observatory tests for ES.19 (`buckling-imperfection-snap-through-sieve`)."""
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
sys.path.insert(0, str(ROOT / "skills" / "essays" / "buckling-imperfection-snap-through-sieve"))

from folios.essays.e19_buckling_imperfection_snap_through_sieve import (  # noqa: E402
    _filter_elan_shim_output,
    evaluate_euler_rankine_column,
    evaluate_finite_angle_truss_peak,
    evaluate_koiter_asymmetric_param,
    evaluate_koiter_symmetric_param,
    evaluate_shallow_arch_point,
    evaluate_shallow_arch_snap_summary,
    finite_angle_truss_load,
    solve_koiter_fold_2d_newton,
    solve_koiter_fold_closed_form,
    solve_shallow_arch_quadrature_and_newton,
)
from verify_essay_buckling_snap import run_verification  # noqa: E402


class ES19VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect_and_python_O(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.19")
        self.assertEqual(int(report["lean_theorems"]), 14)
        with self.assertRaisesRegex(AssertionError, r"gate1_pinned_crossover false-passed"):
            run_verification(planted_defect=True, defect_gate="gate1")
        with self.assertRaisesRegex(AssertionError, r"gate2_koiter_sym_1_4 false-passed"):
            run_verification(planted_defect=True, defect_gate="gate2")
        with self.assertRaisesRegex(AssertionError, r"gate3_snap_q040 false-passed"):
            run_verification(planted_defect=True, defect_gate="gate3")

        ver_py = ROOT / "skills" / "essays" / "buckling-imperfection-snap-through-sieve" / "verify_essay_buckling_snap.py"
        for gate_name, expected_msg in (
            ("gate1", "gate1_pinned_crossover false-passed"),
            ("gate2", "gate2_koiter_sym_1_4 false-passed"),
            ("gate3", "gate3_snap_q040 false-passed"),
        ):
            opt_bad = subprocess.run(
                [sys.executable, "-O", "-X", "utf8", str(ver_py), "--planted-defect", "--defect-gate", gate_name],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            self.assertEqual(opt_bad.returncode, 1, opt_bad.stdout + opt_bad.stderr)
            self.assertIn(expected_msg, opt_bad.stdout)

    def test_gate1_euler_slenderness_boundary_span_and_error_guards(self) -> None:
        clamped = evaluate_euler_rankine_column(Fraction(1, 2), 1)
        pinned = evaluate_euler_rankine_column(1, 1)
        doubled = evaluate_euler_rankine_column(1, 2)
        cant = evaluate_euler_rankine_column(2, 1)
        cant2 = evaluate_euler_rankine_column(2, 2)

        self.assertEqual(clamped["p_euler_exact"], "4/1")
        self.assertEqual(clamped["p_rg_exact"], "4/5")
        self.assertTrue(clamped["floor_pass"])
        self.assertEqual(pinned["p_euler_exact"], "1/1")
        self.assertEqual(pinned["p_rg_exact"], "1/2")
        self.assertFalse(pinned["floor_pass"])
        self.assertEqual(doubled["p_euler_exact"], "1/4")
        self.assertEqual(cant["p_euler_exact"], "1/4")
        self.assertEqual(cant["p_rg_exact"], "1/5")
        self.assertEqual(cant2["p_euler_exact"], "1/16")
        self.assertEqual(cant2["p_rg_exact"], "1/17")
        self.assertAlmostEqual(float(clamped["p_euler"]) / float(cant["p_euler"]), 16.0, places=12)

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_euler_rankine_column(0, 1)
        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_euler_rankine_column(1, -2)
        with self.assertRaisesRegex(ValueError, r"load_floor must be strictly positive"):
            evaluate_euler_rankine_column(1, 1, load_floor=0)
        with self.assertRaisesRegex(TypeError, r"not bool"):
            evaluate_euler_rankine_column(True, 1)  # type: ignore[arg-type]
        with self.assertRaisesRegex(TypeError, r"not bool"):
            evaluate_euler_rankine_column(1, False)  # type: ignore[arg-type]

    def test_gate2_koiter_knockdowns_2d_newton_and_sign_guards(self) -> None:
        s16 = evaluate_koiter_symmetric_param(Fraction(1, 6), 1)
        s14 = evaluate_koiter_symmetric_param(Fraction(1, 4), 1)
        s14_def = evaluate_koiter_symmetric_param(Fraction(1, 4), 1, planted_defect=True)
        a110 = evaluate_koiter_asymmetric_param(Fraction(1, 10), 1)
        a14 = evaluate_koiter_asymmetric_param(Fraction(1, 4), 1)

        self.assertEqual(s16["lam_c_exact"], "11/12")
        self.assertEqual(s16["xi_exact"], "1/99")
        self.assertEqual(s14["lam_c_exact"], "13/16")
        self.assertEqual(s14["xi_exact"], "1/26")
        self.assertFalse(s14["floor_pass"])
        self.assertTrue(s14_def["floor_pass"])
        self.assertEqual(a110["lam_c_exact"], "4/5")
        self.assertEqual(a110["xi_exact"], "1/80")
        self.assertEqual(a110["loss_over_linear_exact"], "16/1")
        self.assertEqual(a14["lam_c_exact"], "1/2")
        self.assertEqual(a14["xi_exact"], "1/8")

        # Boundary xi = 0 and high xi (a * xi^2 > 1 spurious-root trap) bracketed cleanly in (0, 1)
        z_sym = solve_koiter_fold_2d_newton("symmetric", 0.0, 1.0)
        self.assertEqual(z_sym["lam_c"], 1.0)
        z_asym = solve_koiter_fold_2d_newton("asymmetric", 0.0, 1.0)
        self.assertEqual(z_asym["lam_c"], 1.0)
        hi_n = solve_koiter_fold_2d_newton("symmetric", 2.0, 1.0)
        hi_cf = solve_koiter_fold_closed_form("symmetric", 2.0, 1.0)
        self.assertTrue(0.0 < hi_n["lam_c"] < 1.0)
        self.assertAlmostEqual(hi_n["lam_c"], hi_cf, places=12)

        # Negative controls with explicit regex
        with self.assertRaisesRegex(ValueError, r"no fold for stiffening xi < 0"):
            solve_koiter_fold_2d_newton("asymmetric", -0.05, 1.0)
        with self.assertRaisesRegex(ValueError, r"no fold for xi < 0"):
            solve_koiter_fold_closed_form("asymmetric", -0.05, 1.0)
        with self.assertRaisesRegex(ValueError, r"strictly less than 1"):
            evaluate_koiter_symmetric_param(Fraction(2, 3), 1)
        with self.assertRaisesRegex(ValueError, r"strictly less than 1"):
            evaluate_koiter_asymmetric_param(Fraction(1, 2), 1)
        with self.assertRaisesRegex(ValueError, r"finite real number"):
            solve_koiter_fold_2d_newton("symmetric", float("nan"), 1.0)
        with self.assertRaisesRegex(ValueError, r"finite real number"):
            solve_koiter_fold_closed_form("symmetric", float("inf"), 1.0)
        with self.assertRaisesRegex(TypeError, r"not bool"):
            solve_koiter_fold_2d_newton("symmetric", True, 1.0)  # type: ignore[arg-type]

    def test_gate3_shallow_arch_quadrature_and_finite_angle_convergence(self) -> None:
        p3 = evaluate_shallow_arch_point(Fraction(1, 3))
        p2 = evaluate_shallow_arch_point(Fraction(1, 2))
        self.assertEqual(p3["q_exact"], "10/27")
        self.assertTrue(p3["stable"])
        self.assertEqual(p2["q_exact"], "3/8")
        self.assertFalse(p2["stable"])

        snap = evaluate_shallow_arch_snap_summary(Fraction(2, 5))
        snap_def = evaluate_shallow_arch_snap_summary(Fraction(2, 5), planted_defect=True)
        self.assertEqual(snap["delta_pi_exact"], "3/4")
        self.assertFalse(snap["reported_stable"])
        self.assertTrue(snap_def["reported_stable"])

        num = solve_shallow_arch_quadrature_and_newton()
        self.assertAlmostEqual(num["delta_pi_direct"], 0.75, places=12)
        self.assertAlmostEqual(num["delta_pi_midpoint"], 0.75, places=6)

        # Cancellation-free finite-angle convergence & error guards
        tiny = evaluate_finite_angle_truss_peak(1e-5)
        self.assertAlmostEqual(tiny["q_max_exact"], 2.0 / (3.0 * math.sqrt(3.0)), places=10)
        self.assertAlmostEqual(finite_angle_truss_load(0.5, 1e-5), 0.375, places=10)
        with self.assertRaisesRegex(ValueError, r"theta0 must be strictly positive"):
            finite_angle_truss_load(0.5, 0.0)
        with self.assertRaisesRegex(ValueError, r"theta0 must be strictly positive"):
            evaluate_finite_angle_truss_peak(-0.1)
        with self.assertRaisesRegex(ValueError, r"finite real number"):
            finite_angle_truss_load(0.5, float("nan"))
        with self.assertRaisesRegex(ValueError, r"finite real number"):
            evaluate_finite_angle_truss_peak(float("inf"))
        with self.assertRaisesRegex(TypeError, r"not bool"):
            evaluate_finite_angle_truss_peak(True)  # type: ignore[arg-type]

    def test_elan_shim_filter_preserves_compiler_diagnostics(self) -> None:
        advisory = "warning: failed to query latest release, using existing version 'leanprover/lean4:v4.37.1'"
        self.assertEqual(_filter_elan_shim_output(advisory), "")
        real_warn = "BucklingSnapSieve.lean:42:0: warning: unused variable `x`"
        self.assertEqual(_filter_elan_shim_output(f"{advisory}\n{real_warn}\n"), real_warn)

    def test_built_html_and_frontend_observatory_parity(self) -> None:
        en_html = (ROOT / "src" / "essays" / "buckling-imperfection-snap-through-sieve" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "essays" / "buckling-imperfection-snap-through-sieve" / "index.html").read_text(encoding="utf-8")
        for html_txt, label in ((en_html, "EN"), (es_html, "ES-MX")):
            self.assertIn('data-cs-instrument="buckling_snap_sieve"', html_txt, label)
            self.assertIn('data-playground-slug="buckling-imperfection-snap-through-sieve"', html_txt, label)
            self.assertIn('data-learning-tools', html_txt, label)
            self.assertIn("<math ", html_txt, label)
        self.assertIn("not a structural design method", en_html)
        self.assertIn("no un método de diseño estructural", es_html)

        node_bin = shutil.which("node")
        if not node_bin:
            self.skipTest("node binary unavailable")

        script = r"""
import { initCrossScaleEssays } from './src/modules/cross-scale-essays.mjs';
import { PLAYGROUNDS } from './src/modules/playgrounds-essays.mjs';

function mkEl(tag, attrs = {}) {
  const map = new Map(Object.entries(attrs));
  const listeners = new Map();
  return {
    tagName: tag.toUpperCase(),
    value: attrs.value ?? '',
    textContent: '',
    getAttribute: (k) => (map.has(k) ? map.get(k) : null),
    setAttribute: (k, v) => map.set(k, String(v)),
    hasAttribute: (k) => map.has(k),
    addEventListener: (ev, fn) => {
      if (!listeners.has(ev)) listeners.set(ev, []);
      listeners.get(ev).push(fn);
    },
    emit: (ev) => (listeners.get(ev) || []).forEach((fn) => fn()),
  };
}

const reads = {};
for (const k of ['col_rl', 'koiter_xi', 'arch_theta', 'col_svg', 'koiter_svg', 'arch_svg', 'col_gate', 'koiter_gate', 'arch_gate']) {
  reads[k] = mkEl('strong', { 'data-cs-read': k });
}
const rlInput = mkEl('input', { 'data-cs-input': 'col_rl', value: '1.00' });
const xiInput = mkEl('input', { 'data-cs-input': 'koiter_xi', value: '0.0400' });
const thInput = mkEl('input', { 'data-cs-input': 'arch_theta', value: '0.00' });
const kBtn = mkEl('button', { 'data-cs-kmode': '1' });
const kmBtn = mkEl('button', { 'data-cs-koitermode': 'sym' });
const koBtn = mkEl('button', { 'data-cs-knockout': '' });
const statusEl = mkEl('p', { 'data-cs-status': '' });
const rgCurve = mkEl('polyline', { 'data-bs-rg-curve': '' });
const rgDot = mkEl('circle', { 'data-bs-rg-dot': '' });
const kDot = mkEl('circle', { 'data-bs-koiter-dot': '' });
const archCurve = mkEl('polyline', { 'data-bs-arch-curve': '' });
const archDot = mkEl('circle', { 'data-bs-arch-dot': '' });
const jumpLine = mkEl('line', { 'data-bs-jump-line': '' });

const selMap = {
  '[data-cs-input="col_rl"]': rlInput,
  '[data-cs-input="koiter_xi"]': xiInput,
  '[data-cs-input="arch_theta"]': thInput,
  '[data-cs-kmode]': kBtn,
  '[data-cs-koitermode]': kmBtn,
  '[data-cs-knockout]': koBtn,
  '[data-cs-status]': statusEl,
  '[data-bs-rg-curve]': rgCurve,
  '[data-bs-rg-dot]': rgDot,
  '[data-bs-koiter-dot]': kDot,
  '[data-bs-arch-curve]': archCurve,
  '[data-bs-arch-dot]': archDot,
  '[data-bs-jump-line]': jumpLine,
};

const root = mkEl('section', { 'data-cs-instrument': 'buckling_snap_sieve' });
root.querySelector = (s) => selMap[s] || null;
root.querySelectorAll = (s) => (s === '[data-cs-read]' ? Object.values(reads) : []);

globalThis.document = {
  documentElement: { lang: 'en' },
  querySelectorAll: (s) => (s === '[data-cs-instrument="buckling_snap_sieve"]' ? [root] : []),
};
const winListeners = [];
globalThis.window = {
  addEventListener: (ev, fn) => winListeners.push([ev, fn]),
};

initCrossScaleEssays(globalThis.document);
if (reads.col_gate.textContent !== 'P_RG = 0.500 < 0.60 (FAIL · P_E = 1.000)') {
  throw new Error('Expected exact initial col_gate SSR match: ' + reads.col_gate.textContent);
}
if (reads.koiter_gate.textContent !== 'λ_c = 0.8082 < 0.90 (FAIL · linear 0.9600)') {
  throw new Error('Expected exact initial koiter_gate SSR match: ' + reads.koiter_gate.textContent);
}
if (reads.arch_gate.textContent !== 'q_max = 0.3849 < 0.40 (SNAPS · u_land = 2.155)') {
  throw new Error('Expected exact initial arch_gate SSR match: ' + reads.arch_gate.textContent);
}
if (reads.arch_svg.textContent !== 'q_max = 0.3849 · u_* = 0.423 (θ₀ = 0.00)') {
  throw new Error('Expected exact initial arch_svg SSR match: ' + reads.arch_svg.textContent);
}
if (archDot.getAttribute('fill') !== 'var(--tp-minium)') {
  throw new Error('Expected initial archDot fill var(--tp-minium): ' + archDot.getAttribute('fill'));
}
// Whitespace/NaN clamp check
rlInput.value = '   ';
rlInput.emit('input');
if (!reads.col_rl.textContent.includes('1.00')) throw new Error('Whitespace clamp failed: ' + reads.col_rl.textContent);
// Cycle K -> K=2 cantilever (r_L=1 -> P_RG=0.200)
kBtn.emit('click');
if (!reads.col_gate.textContent.includes('0.200')) throw new Error('Cantilever K=2 failed: ' + reads.col_gate.textContent);
// Toggle asymmetric Koiter at xi=0.0125 -> lam_c = 0.8000
xiInput.value = '0.0125';
kmBtn.emit('click');
if (!reads.koiter_gate.textContent.includes('0.8000')) throw new Error('Asym 1/80 failed: ' + reads.koiter_gate.textContent);
// Toggle knockout + es-MX switch
koBtn.emit('click');
globalThis.document.documentElement.lang = 'es-MX';
winListeners.forEach(([ev, fn]) => { if (ev === 'tp-lang-change') fn(); });
if (!statusEl.textContent.includes('Defecto lineal activo')) throw new Error('es-MX knockout failed: ' + statusEl.textContent);

// Verify Law 24 playground handler registers and runs draw without undefined palette access
if (typeof PLAYGROUNDS['buckling-imperfection-snap-through-sieve'] !== 'function') {
  throw new Error('Missing Law 24 playground handler');
}
let drawFn = null;
let insightEn = '';
const mockPal = {
  card: '#fff', bg: '#eee', deep: '#ddd', ink: '#111', slate: '#555',
  rule: '#ccc', ruleStrong: '#999', prussian: '#135', minium: '#c33', verdigris: '#175', sienna: '#b62',
};
const palProxy = new Proxy(mockPal, {
  get(target, prop) {
    if (!(prop in target)) throw new Error('Undefined palette key accessed: ' + String(prop));
    return target[prop];
  },
});
const mockPg = {
  pal: palProxy,
  L: (en) => en,
  clear: () => {},
  roundRect: () => {},
  line: (x1, y1, x2, y2, color, lw = 2, dash = null) => {
    if (typeof color !== 'string') throw new Error('line() requires positional string color, got ' + typeof color);
    if (typeof lw !== 'number') throw new Error('line() requires numeric lw');
    if (dash !== null && !Array.isArray(dash)) throw new Error('line() dash must be null or array');
  },
  circle: (x, y, r, fill) => {
    if (typeof fill !== 'string') throw new Error('circle() requires string fill');
  },
  text: () => {},
  pill: () => {},
  c2d: { save() {}, restore() {}, beginPath() {}, moveTo() {}, lineTo() {}, stroke() {}, strokeStyle: '', lineWidth: 1 },
  addRange: ({ min, max, step, value }) => {
    const steps = (value - min) / step;
    if (Math.abs(steps - Math.round(steps)) > 1e-9) {
      throw new Error(`Range value ${value} is off-grid for min=${min}, step=${step}`);
    }
    return { setValue() {} };
  },
  addToggleGroup: ({ onChange }) => { mockPg._toggle = onChange; },
  setInsight: (en) => { insightEn = en; },
  onKey: (fn) => { mockPg._key = fn; },
  setDraw: (fn) => { drawFn = fn; },
};
PLAYGROUNDS['buckling-imperfection-snap-through-sieve'](mockPg);
drawFn();
mockPg._toggle('asym');
drawFn();
mockPg._toggle('arch');
drawFn();
if (!insightEn) throw new Error('Playground insight empty');
console.log('NODE_ES19_PARITY_OK');
"""
        res = subprocess.run([node_bin, "--input-type=module", "-e", script], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn("NODE_ES19_PARITY_OK", res.stdout)


if __name__ == "__main__":
    unittest.main()
