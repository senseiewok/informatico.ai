"""Deterministic parity, 3-solver agreement, negative-control, and Node ESM frontend tests for ES.23 (`fracture-size-effect-fatigue-sieve`)."""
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
sys.path.insert(0, str(ROOT / "skills" / "essays" / "fracture-size-effect-fatigue-sieve"))

from folios.essays.e23_fracture_size_effect_fatigue_sieve import (  # noqa: E402
    _filter_elan_shim_output,
    evaluate_bazant_size_effect,
    evaluate_griffith_balance,
    evaluate_inglis_notch,
    evaluate_litster_2d_pore,
    evaluate_paris_m4_rational,
    feddersen_geometry_factor,
    integrate_paris_logspace,
    solve_paris_closed_form_infinite,
)
from verify_essay_fracture_fatigue import run_verification  # noqa: E402


class ES23VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_clean_and_fails_closed_under_planted_defect_and_python_O(self) -> None:
        report = run_verification(planted_defect=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["essay"], "ES.23")
        self.assertEqual(int(report["lean_theorems"]), 15)
        with self.assertRaisesRegex(AssertionError, r"gate1_notch_4to1 false-passed"):
            run_verification(planted_defect=True, defect_gate="gate1")
        with self.assertRaisesRegex(AssertionError, r"gate2_bazant_crossover false-passed"):
            run_verification(planted_defect=True, defect_gate="gate2")
        with self.assertRaisesRegex(AssertionError, r"gate3_paris_s125 false-passed"):
            run_verification(planted_defect=True, defect_gate="gate3")

        ver_py = ROOT / "skills" / "essays" / "fracture-size-effect-fatigue-sieve" / "verify_essay_fracture_fatigue.py"
        for gate_name, expected_msg in (
            ("gate1", "gate1_notch_4to1 false-passed"),
            ("gate2", "gate2_bazant_crossover false-passed"),
            ("gate3", "gate3_paris_s125 false-passed"),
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

    def test_gate1_inglis_kirsch_and_error_guards(self) -> None:
        c = evaluate_inglis_notch(1, Fraction(1, 5))
        n4 = evaluate_inglis_notch(4, Fraction(1, 5))
        n4_def = evaluate_inglis_notch(4, Fraction(1, 5), planted_defect=True)
        self.assertEqual(c["kt_exact"], "3/1")
        self.assertEqual(c["peak_stress_ratio_exact"], "3/5")
        self.assertTrue(c["elastic_ceiling_pass"])
        self.assertEqual(n4["kt_exact"], "9/1")
        self.assertEqual(n4["peak_stress_ratio_exact"], "9/5")
        self.assertFalse(n4["elastic_ceiling_pass"])
        self.assertTrue(n4_def["elastic_ceiling_pass"])

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_inglis_notch(0)
        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_inglis_notch(-2)
        with self.assertRaisesRegex(TypeError, r"not bool"):
            evaluate_inglis_notch(True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"finite"):
            evaluate_inglis_notch(float("nan"))  # type: ignore[arg-type]

    def test_gate2_griffith_bazant_and_litster_guards(self) -> None:
        g4 = evaluate_griffith_balance(Fraction(1, 2), 4)
        self.assertEqual(g4["g_ratio_exact"], "1/1")
        self.assertAlmostEqual(float(g4["critical_stress_ratio"]), 0.5, places=12)

        b14 = evaluate_bazant_size_effect(Fraction(1, 4))
        b1 = evaluate_bazant_size_effect(1)
        b1_def = evaluate_bazant_size_effect(1, planted_defect=True)
        b15 = evaluate_bazant_size_effect(15)
        self.assertEqual(b14["sigma_sq_exact"], "4/5")
        self.assertTrue(b14["floor_pass"])
        self.assertEqual(b1["sigma_sq_exact"], "1/2")
        self.assertAlmostEqual(float(b1["sigma_amp"]), math.sqrt(0.5), places=12)
        self.assertFalse(b1["floor_pass"])
        self.assertTrue(b1_def["floor_pass"])
        self.assertEqual(b15["sigma_sq_exact"], "1/16")
        self.assertAlmostEqual(float(b15["sigma_amp"]), 0.25, places=12)

        lit = evaluate_litster_2d_pore(3, 6)
        self.assertEqual(lit["r_c_exact"], "1/2")

        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            evaluate_bazant_size_effect(0)
        with self.assertRaisesRegex(ValueError, r"lie in \(0, 1\]"):
            evaluate_bazant_size_effect(1, strength_floor=Fraction(3, 2))
        with self.assertRaisesRegex(TypeError, r"not bool"):
            evaluate_bazant_size_effect(False)  # type: ignore[arg-type]

    def test_gate3_paris_m4_log_quadrature_feddersen_and_guards(self) -> None:
        p125 = evaluate_paris_m4_rational(Fraction(5, 4), Fraction(1, 10), 1)
        p125_def = evaluate_paris_m4_rational(Fraction(5, 4), Fraction(1, 10), 1, planted_defect=True)
        self.assertEqual(p125["relative_life_exact"], "256/625")
        self.assertFalse(p125["life_floor_pass"])
        self.assertTrue(p125_def["life_floor_pass"])

        # Exact closed-form vs log-space Simpson across m in {2, 3, 4}
        for m_val in (2.0, 3.0, 4.0):
            cf = solve_paris_closed_form_infinite(0.1, 1.0, m_val, 1.25)
            q = integrate_paris_logspace(0.1, 1.0, m_val, 1.25, u_max_ratio=0.0, steps=4000)
            self.assertAlmostEqual(q["nf_simpson"], cf, places=11)

        # Finite-width Feddersen u = 2a/W strictly bounded to [0, 0.70]
        f70 = integrate_paris_logspace(0.1, 1.0, 4.0, 1.0, u_max_ratio=0.70, steps=4000)
        self.assertAlmostEqual(f70["y_at_ac"], 1.48415, places=4)
        self.assertAlmostEqual(f70["nf_simpson"], 8.05935, places=4)
        self.assertLess(f70["nf_simpson"], 9.0)
        self.assertLess(f70["quadrature_diff"], 1e-6)

        with self.assertRaisesRegex(ValueError, r"strictly greater"):
            evaluate_paris_m4_rational(1, 1, 1)
        with self.assertRaisesRegex(ValueError, r"0 < a_initial < a_critical"):
            integrate_paris_logspace(1.0, 0.5, 4.0)
        with self.assertRaisesRegex(ValueError, r"0, 0\.70"):
            feddersen_geometry_factor(0.75)
        with self.assertRaisesRegex(ValueError, r"0, 0\.70"):
            integrate_paris_logspace(0.1, 1.0, 4.0, 1.0, u_max_ratio=0.80)
        with self.assertRaisesRegex(ValueError, r"finite real number"):
            feddersen_geometry_factor(float("nan"))
        with self.assertRaisesRegex(TypeError, r"not bool"):
            feddersen_geometry_factor(True)  # type: ignore[arg-type]

    def test_elan_shim_filter_preserves_compiler_warnings(self) -> None:
        self.assertEqual(
            _filter_elan_shim_output("warning: failed to query latest release, using existing version '4.37.1'\n"),
            "",
        )
        self.assertIn("unused variable", _filter_elan_shim_output("Fracture.lean:10: warning: unused variable"))

    def test_node_esm_observatory_and_playground_parity_and_strict_csp(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not available")
        obs_path = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        pg_path = (ROOT / "src" / "modules" / "playgrounds-essays.mjs").as_uri()
        script = f"""
import {{ initCrossScaleEssays }} from {json.dumps(obs_path)};
import {{ PLAYGROUNDS }} from {json.dumps(pg_path)};

const noStyleProxy = new Proxy({{}}, {{
  set(_, prop) {{ throw new Error(`CSP violation: inline .style.${{String(prop)}}`); }},
}});
class El {{
  constructor(attrs = {{}}) {{
    this.attrs = {{ ...attrs }};
    this.textContent = '';
    this.value = attrs.value ?? '';
    this.listeners = {{}};
    this.style = noStyleProxy;
  }}
  getAttribute(k) {{ return Object.prototype.hasOwnProperty.call(this.attrs, k) ? this.attrs[k] : null; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  hasAttribute(k) {{ return Object.prototype.hasOwnProperty.call(this.attrs, k); }}
  addEventListener(ev, fn) {{ (this.listeners[ev] ||= []).push(fn); }}
  trigger(ev) {{ (this.listeners[ev] || []).forEach((fn) => fn({{ target: this }})); }}
}}

const rIn = new El({{ value: '4.0' }});
const bIn = new El({{ value: '1.00' }});
const sIn = new El({{ value: '1.25' }});
const uIn = new El({{ value: '0.00' }});
const koBtn = new El();
const statusEl = new El();
const ktCurve = new El();
const ktDot = new El();
const bzDot = new El();
const parisCurve = new El();
const parisDot = new El();
const readKeys = ['notch_r','size_beta','paris_s','fed_u','kt_svg','bz_svg','paris_svg','kt_gate','bz_gate','paris_gate'];
const readEls = Object.fromEntries(readKeys.map((k) => [k, new El({{ 'data-cs-read': k }})]));

const root = new El({{ 'data-cs-instrument': 'fracture_fatigue_sieve' }});
root.querySelector = (sel) => ({{
  '[data-cs-input="notch_r"]': rIn,
  '[data-cs-input="size_beta"]': bIn,
  '[data-cs-input="paris_s"]': sIn,
  '[data-cs-input="fed_u"]': uIn,
  '[data-cs-knockout]': koBtn,
  '[data-cs-status]': statusEl,
  '[data-ff-kt-curve]': ktCurve,
  '[data-ff-kt-dot]': ktDot,
  '[data-ff-bz-dot]': bzDot,
  '[data-ff-paris-curve]': parisCurve,
  '[data-ff-paris-dot]': parisDot,
}}[sel] || null);
root.querySelectorAll = (sel) => (sel === '[data-cs-read]' ? Object.values(readEls) : []);

globalThis.window = {{ addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ lang: 'en' }},
  querySelectorAll(sel) {{ return sel === '[data-cs-instrument="fracture_fatigue_sieve"]' ? [root] : []; }},
}};

initCrossScaleEssays(globalThis.document);
const initSnap = {{
  ktGate: readEls.kt_gate.textContent,
  bzGate: readEls.bz_gate.textContent,
  parisGate: readEls.paris_gate.textContent,
  ktSvg: readEls.kt_svg.textContent,
  bzSvg: readEls.bz_svg.textContent,
  parisSvg: readEls.paris_svg.textContent,
}};

// Move Feddersen to u_max = 0.70, s = 1.00 and check quadrature parity (~8.05935 / 9 = 89.55%)
sIn.value = '1.00';
uIn.value = '0.70';
uIn.trigger('input');
const fed70 = readEls.paris_gate.textContent;

// Toggle knockout and verify false-PASS traps appear
sIn.value = '1.25';
uIn.value = '0.00';
koBtn.trigger('click');
const defectSnap = {{
  ktGate: readEls.kt_gate.textContent,
  bzGate: readEls.bz_gate.textContent,
  parisGate: readEls.paris_gate.textContent,
  state: statusEl.getAttribute('data-state'),
}};

// NaN / whitespace fallback guard
koBtn.trigger('click');
rIn.value = '   ';
bIn.value = 'NaN';
rIn.trigger('input');
const fallbackSnap = {{ ktGate: readEls.kt_gate.textContent, bzGate: readEls.bz_gate.textContent }};

// Playground contract check (real playground-host.mjs signatures & call order: formatValue BEFORE onInput)
const pgFn = PLAYGROUNDS['fracture-size-effect-fatigue-sieve'];
let drawFn = null;
let keyFn = null;
let toggleCb = null;
let rangeCfg = null;
let insightEn = '';
const calls = {{ line: 0, circle: 0, roundRect: 0, text: 0, pill: 0, stroke: 0 }};
const mockPg = {{
  pal: {{ card:'#fff', deep:'#eee', mortar:'#ddd', ink:'#111', graphite:'#222', slate:'#555', rule:'#ccc', ruleStrong:'#999', minium:'#c00', prussian:'#036', verdigris:'#065', sienna:'#963' }},
  c2d: {{ save(){{}}, restore(){{}}, setLineDash(){{}}, beginPath(){{}}, moveTo(){{}}, lineTo(){{}}, stroke(){{ calls.stroke += 1; }}, strokeStyle:'', lineWidth:1 }},
  clear() {{}},
  line(x1, y1, x2, y2, col) {{ if (typeof x1 !== 'number' || typeof col !== 'string') throw new Error('bad pg.line sig'); calls.line += 1; }},
  circle(x, y, r, fill) {{ if (typeof x !== 'number' || typeof fill !== 'string') throw new Error('bad pg.circle sig'); calls.circle += 1; }},
  roundRect() {{ calls.roundRect += 1; }},
  text() {{ calls.text += 1; }},
  pill() {{ calls.pill += 1; }},
  L(en) {{ return en; }},
  addRange(cfg) {{
    const steps = (cfg.value - cfg.min) / cfg.step;
    if (Math.abs(steps - Math.round(steps)) > 1e-9) throw new Error(`unaligned range: ${{cfg.value}}`);
    rangeCfg = cfg;
    return {{ setValue(v) {{ cfg.value = v; }} }};
  }},
  addToggleGroup(cfg) {{ toggleCb = cfg.onChange; }},
  setInsight(en) {{ insightEn = en; }},
  onKey(fn) {{ keyFn = fn; }},
  setDraw(fn) {{ drawFn = fn; }},
}};
pgFn(mockPg);
const initSizeLabel = rangeCfg.formatValue(rangeCfg.value);
const initSizeInsight = insightEn;
// Verify zero 1-tick lag: call formatValue(0) BEFORE onInput(0) just like playground-host.mjs
const lagFreeSizeLabel = rangeCfg.formatValue(0);
rangeCfg.onInput(0);
drawFn();
toggleCb('notch');
const notchLabel = rangeCfg.formatValue(rangeCfg.value);
const notchInsight = insightEn;
drawFn();
toggleCb('fatigue');
const fatigue125Label = rangeCfg.formatValue(rangeCfg.value);
const fatigue125Insight = insightEn;
const fatigue100Label = rangeCfg.formatValue(4);
rangeCfg.onInput(4);
drawFn();
keyFn({{ key: 'ArrowRight' }}); drawFn();

console.log(JSON.stringify({{
  initSnap, fed70, defectSnap, fallbackSnap, calls,
  initSizeLabel, initSizeInsight, lagFreeSizeLabel,
  notchLabel, notchInsight, fatigue125Label, fatigue125Insight, fatigue100Label,
}}));
"""
        res = subprocess.run([node, "--input-type=module", "-e", script], capture_output=True, text=True, encoding="utf-8", timeout=30)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        self.assertIn("1.80 > 1.00 (FAIL", data["initSnap"]["ktGate"])
        self.assertIn("0.7071 < 0.80 (FAIL", data["initSnap"]["bzGate"])
        self.assertIn("40.96% < 50% (FAIL", data["initSnap"]["parisGate"])
        self.assertIn("−29.3% vs min", data["initSnap"]["bzSvg"])
        self.assertIn("89.55% ≥ 50% (PASS · N_f = 8.06)", data["fed70"])
        self.assertIn("PASS", data["defectSnap"]["ktGate"])
        self.assertIn("PASS", data["defectSnap"]["bzGate"])
        self.assertIn("PASS", data["defectSnap"]["parisGate"])
        self.assertEqual(data["defectSnap"]["state"], "defect")
        self.assertIn("1.80 > 1.00", data["fallbackSnap"]["ktGate"])
        self.assertIn("0.7071 < 0.80", data["fallbackSnap"]["bzGate"])
        self.assertEqual(data["initSizeLabel"], "β = 1.00")
        self.assertIn("70.7%", data["initSizeInsight"])
        self.assertEqual(data["lagFreeSizeLabel"], "β = 0.25")
        self.assertEqual(data["notchLabel"], "r = 4.00")
        self.assertIn("1.80", data["notchInsight"])
        self.assertEqual(data["fatigue125Label"], "s = 1.25×")
        self.assertIn("40.96%", data["fatigue125Insight"])
        self.assertEqual(data["fatigue100Label"], "s = 1.00×")
        self.assertGreater(data["calls"]["line"], 10)
        self.assertGreater(data["calls"]["circle"], 3)
        self.assertGreater(data["calls"]["stroke"], 2)


if __name__ == "__main__":
    unittest.main()
