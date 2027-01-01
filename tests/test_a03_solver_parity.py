#!/usr/bin/env python3
"""Parity, strict input-validation, verifier CLI, playground, and browser JS tests for Architecture Folio A.03."""
from __future__ import annotations

import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.architecture import a03 as a03_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a03" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a03" / "index.html", "es"),
)
VERIFIER_PATH = ROOT / "skills" / "architecture" / "a03" / "verify_a03_stack_buoyancy.py"
SKILL_MD = ROOT / "skills" / "architecture" / "a03" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ARCH_PATH = ROOT / "src" / "modules" / "playgrounds-architecture.mjs"

_spec = importlib.util.spec_from_file_location("verify_a03_stack_buoyancy", VERIFIER_PATH)
assert _spec is not None and _spec.loader is not None
vmod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vmod)


def _find_node_cmd() -> tuple[list[str], dict[str, str]] | None:
    node_bin = shutil.which("node")
    if node_bin:
        return [node_bin], dict(os.environ)
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        vscode_exe = Path(local_app) / "Programs" / "Microsoft VS Code" / "Code.exe"
        if vscode_exe.is_file():
            env = dict(os.environ)
            env["ELECTRON_RUN_AS_NODE"] = "1"
            return [str(vscode_exe)], env
    return None


class A03SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_verifier_cli_passes_and_planted_defect_fails(self) -> None:
        self.assertTrue(VERIFIER_PATH.is_file(), f"Missing verifier script: {VERIFIER_PATH}")
        res_ok = subprocess.run(
            [sys.executable, str(VERIFIER_PATH)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)
        payload_ok = json.loads(res_ok.stdout)
        self.assertEqual(payload_ok["status"], "PASS")
        self.assertEqual(payload_ok["folio_id"], "A.03")
        self.assertEqual(payload_ok["failures"], [])

        res_bad = subprocess.run(
            [sys.executable, "-O", str(VERIFIER_PATH), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertNotEqual(res_bad.returncode, 0, "Planted defect must fail under python -O")
        payload_bad = json.loads(res_bad.stdout)
        self.assertEqual(payload_bad["status"], "FAIL")
        self.assertTrue(payload_bad["failures"])

    def test_physical_stack_draft_column_integration_and_built_html_boundaries(self) -> None:
        phys = vmod.evaluate_stack_draft_physical()
        self.assertEqual(phys["dp_pa"], 3.92)
        self.assertAlmostEqual(phys["dp_unrounded_pa"], 3.9162297, places=6)
        self.assertEqual(phys["velocity_m_s"], 0.84)
        self.assertAlmostEqual(phys["m_dot_kg_s_m"], phys["m_dot_radical_kg_s_m"], places=12)
        self.assertAlmostEqual(phys["m_dot_kg_s_m"], 0.04725, places=4)
        self.assertEqual(int(phys["flow_rounded_int_m3_h_m"]), 142)

        col = vmod.integrate_hydrostatic_column()
        self.assertAlmostEqual(col["dp_boussinesq_pa"], phys["dp_unrounded_pa"], places=12)
        self.assertAlmostEqual(col["dp_ideal_gas_pa"], 3.7766314, places=6)
        self.assertLess(col["dp_ideal_gas_pa"], col["dp_boussinesq_pa"])

        phys_h6 = vmod.evaluate_stack_draft_physical(stack_height_m=6.0)
        phys_h12 = vmod.evaluate_stack_draft_physical(stack_height_m=12.0)
        phys_4x = vmod.evaluate_stack_draft_physical(stack_height_m=18.0, delta_t_k=22.4)
        self.assertAlmostEqual(phys_h12["dp_unrounded_pa"] / phys_h6["dp_unrounded_pa"], 2.0, places=6)
        self.assertAlmostEqual(phys_4x["velocity_unrounded_m_s"] / phys["velocity_unrounded_m_s"], 2.0, places=6)

        worked_54 = vmod.evaluate_thermosiphon_worked_example(room_volume_m3=54.0)
        worked_204 = vmod.evaluate_thermosiphon_worked_example(room_volume_m3=204.0)
        self.assertEqual(worked_54["v_ideal_m_s"], 1.55)
        self.assertEqual(worked_54["q_m3_s"], 0.363)
        self.assertEqual(worked_54["ach_hr"], 24.21)
        self.assertAlmostEqual(worked_204["ach_hr"], 6.41, places=2)

        low_dt = vmod.evaluate_a03_browser_slider(3.5, 0.2)
        self.assertAlmostEqual(low_dt["dp_pa"], 1.2 * 9.81 * 3.5 * (0.2 / 303.0), places=10)
        self.assertLess(low_dt["vel_m_s"], 0.08)

        zero_dt = vmod.evaluate_a03_browser_slider(9.0, 0.0)
        self.assertEqual(zero_dt["r0"], "0.00 Pa")
        self.assertEqual(zero_dt["r1"], "0.00 m/s (0 m³/h·m)")
        self.assertEqual(zero_dt["r3"], "0.00 ACH · 285 EML (illustrative)")

        zero_h = vmod.evaluate_a03_browser_slider(0.0, 11.2)
        self.assertEqual(zero_h["r0"], "0.00 Pa")
        self.assertEqual(zero_h["r1"], "0.00 m/s (0 m³/h·m)")

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("A * sqrt(2 * rho_0 * delta_p_stack / zeta_tot)", skill_txt)
        self.assertIn("11.2 * (I_sol / 650)", skill_txt)
        self.assertIn("verify_a03_stack_buoyancy.py", skill_txt)
        self.assertNotIn("tectonic_verify.py", skill_txt)

        ref_slider = vmod.evaluate_a03_browser_slider(9.0, 11.2, lang="en")
        expected_readouts = (ref_slider["r0"], ref_slider["r1"], ref_slider["r2"], ref_slider["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            self.assertNotIn("tectonic_verify.py", txt, page.name)
            self.assertNotIn("Use Sunlight Alone", txt, page.name)
            self.assertNotIn("Usa Solo el Sol", txt, page.name)
            self.assertNotIn("Demonstrate passive radiative cooling", txt, page.name)
            self.assertIn("11.2 K · (I_sol / 650 W/m²)", txt, page.name)
            paras = re.findall(r"<p[^>]*>(.*?)</p>", txt, re.S)
            depth_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in paras)
            self.assertGreaterEqual(len(paras), 55, f"{page.name} fell below 55 <p> paragraphs ({len(paras)})")
            self.assertGreaterEqual(depth_words, 2700, f"{page.name} fell below 2,700 monograph <p> words ({depth_words})")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(str(tok), scope, page.name)
            if lang == "en":
                self.assertLess(depth_words, 3444, f"improve mode must shorten EN monograph <p> words (< 3444, got {depth_words})")
                self.assertIn(">4 (1:5 Acoustic Baffle Sill Node A-12)</button>", txt)
                self.assertIn("not a facade design method", txt.lower())
                self.assertIn("293.15 k", txt.lower())
                self.assertIn("54 m", txt.lower())
            else:
                self.assertLess(depth_words, 3624, f"improve mode must shorten ES-MX monograph <p> words (< 3624, got {depth_words})")
                self.assertIn(">4 (Nodo de zócalo de deflector acústico 1:5 A-12)</button>", txt)
                self.assertIn("no un método de diseño de fachadas", txt.lower())
                self.assertIn("293.15 k", txt.lower())
                self.assertIn("Reportan enfriamiento radiativo pasivo", txt)
                self.assertNotIn("Report passive radiative cooling", txt)
                self.assertNotIn("Demuestran el enfriamiento", txt)
                self.assertNotIn("demostraron que las células", txt)
            self.assertNotIn("Stages 1 -&gt; 4 above", txt)
            self.assertNotIn("Stages 1 -> 4 above", txt)
            self.assertIsNone(re.search(r"\b(?:metre|modelled)\b", txt, re.I), f"UK spelling in {page}")

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"stack_height_m must be a finite real number"):
            vmod.evaluate_stack_draft_physical(stack_height_m=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"stack_height_m must be non-negative"):
            vmod.evaluate_stack_draft_physical(stack_height_m=-1.0)
        with self.assertRaisesRegex(ValueError, r"delta_t_k must be non-negative"):
            vmod.evaluate_stack_draft_physical(delta_t_k=-1.5)
        with self.assertRaisesRegex(ValueError, r"t_ext_k must be finite"):
            vmod.evaluate_stack_draft_physical(t_ext_k=math.nan)
        with self.assertRaisesRegex(ValueError, r"zeta_tot must be strictly positive"):
            vmod.evaluate_stack_draft_physical(zeta_tot=0.0)
        with self.assertRaisesRegex(ValueError, r"slices must be an integer >= 10"):
            vmod.integrate_hydrostatic_column(slices=4)
        with self.assertRaisesRegex(ValueError, r"cd must lie in \(0, 1\]"):
            vmod.evaluate_thermosiphon_worked_example(cd=1.2)
        with self.assertRaisesRegex(ValueError, r"room_volume_m3 must be strictly positive"):
            vmod.evaluate_thermosiphon_worked_example(room_volume_m3=-10.0)
        with self.assertRaisesRegex(ValueError, r"sun_w_m2 must be a finite real number"):
            vmod.evaluate_a03_playground(sun_w_m2=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"sun_w_m2 must be finite"):
            vmod.evaluate_a03_playground(sun_w_m2=math.nan)
        with self.assertRaisesRegex(ValueError, r"sun_w_m2 must be non-negative"):
            vmod.evaluate_a03_playground(sun_w_m2=-5.0)
        with self.assertRaisesRegex(ValueError, r"bottom_open must be a bool"):
            vmod.evaluate_a03_playground(650.0, 1, True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"top_open must be a bool"):
            vmod.evaluate_a03_playground(650.0, True, "yes")  # type: ignore[arg-type]

    def test_browser_solvers_and_playground_match_python_verifier(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for JS parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        pg_uri = PLAYGROUNDS_ARCH_PATH.resolve().as_uri()
        cases = [(0.0, 11.2), (3.5, 0.2), (9.0, 0.0), (3.5, 2.0), (4.5, 8.0), (9.0, 11.2), (13.5, 16.0), (18.0, 20.0)]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '0.1';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
async function runSolverLang(lang) {{
  const nodes = {{
    'tp-arch-rise': new El('tp-arch-rise', '9.0'),
    'tp-arch-load': new El('tp-arch-load', '11.2'),
    'tp-arch-rise-val': new El('tp-arch-rise-val'),
    'tp-arch-load-val': new El('tp-arch-load-val'),
    'tp-inline-rise': new El('tp-inline-rise'),
    'tp-readout-thrust': new El('tp-readout-thrust'),
    'tp-readout-kern': new El('tp-readout-kern'),
    'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
    'tp-readout-arch-box': new El('tp-readout-arch-box'),
    'tp-readout-arch-status': new El('tp-readout-arch-status'),
  }};
  globalThis.window = {{ location: {{ pathname: '/architecture/a03/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a03' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'a03' }} : null),
    querySelectorAll: () => [],
  }};
  const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
  initPlateSolvers(globalThis.document);
  const out = {{}};
  for (const [h, dt] of {json.dumps(cases)}) {{
    nodes['tp-arch-rise'].value = String(h);
    nodes['tp-arch-load'].value = String(dt);
    nodes['tp-arch-rise'].listeners['input']();
    out[`${{h}}_${{dt}}`] = {{
      hLabel: nodes['tp-arch-rise-val'].textContent,
      dtLabel: nodes['tp-arch-load-val'].textContent,
      inlineH: nodes['tp-inline-rise'].textContent,
      ariaH: nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
      r0: nodes['tp-readout-thrust'].textContent,
      r1: nodes['tp-readout-kern'].textContent,
      r2: nodes['tp-readout-arch-r2'].textContent,
      r3: nodes['tp-readout-arch-status'].textContent,
    }};
  }}
  return out;
}}
const solverOut = await runSolverLang('en');
const solverOutEs = await runSolverLang('es-MX');

const pgMod = await import({json.dumps(pg_uri)});
const rangeControls = [];
const buttons = [];
let lastInsight = '';
let lastInsightEs = '';
let keyFn = null;
let pointerCfg = null;
let drawFn = null;
let pgEs = false;
const setValues = [];
const pgTexts = [];
const pgPills = [];
const mockGrad = {{ addColorStop() {{}} }};
const fakePg = {{
  W: 760,
  H: 380,
  pal: {{ card: '#fff', ink: '#111', slate: '#555', ruleStrong: '#222', prussian: '#135', verdigris: '#276', sienna: '#941', minium: '#b32' }},
  c2d: {{
    save() {{}}, restore() {{}}, createLinearGradient() {{ return mockGrad; }}, fillRect() {{}},
    beginPath() {{}}, moveTo() {{}}, lineTo() {{}}, stroke() {{}},
    set fillStyle(_v) {{}}, set strokeStyle(_v) {{}}, set lineWidth(_v) {{}},
  }},
  reducedMotion: () => true,
  L: (en, es) => (pgEs ? es : en),
  clear() {{}},
  roundRect() {{}},
  line() {{}},
  circle() {{}},
  arrow() {{}},
  text(s) {{ pgTexts.push(String(s)); }},
  pill(s) {{ pgPills.push(String(s)); }},
  addRange(cfg) {{ rangeControls.push(cfg); return {{ setValue(v) {{ setValues.push(v); }} }}; }},
  addButton(cfg) {{ buttons.push(cfg); return {{ setPressed() {{}}, setLabels() {{}} }}; }},
  onKey(fn) {{ keyFn = fn; }},
  onPointer(cfg) {{ pointerCfg = cfg; }},
  onFrame() {{}},
  startLoop(fn) {{ drawFn = fn; }},
  setInsight(en, es) {{ lastInsight = en; lastInsightEs = es; }},
}};
pgMod.PLAYGROUNDS.a03(fakePg);
pgTexts.length = 0;
pgPills.length = 0;
pgEs = false;
drawFn(0, 0);
const defaultTextsEn = [...pgTexts];
const defaultPillEn = pgPills[0];
pgTexts.length = 0;
pgPills.length = 0;
pgEs = true;
drawFn(0, 0);
const defaultTextsEs = [...pgTexts];
const pgOut = {{
  min: rangeControls[0].min,
  max: rangeControls[0].max,
  step: rangeControls[0].step,
  value: rangeControls[0].value,
  defaultInsight: lastInsight,
  defaultInsightEs: lastInsightEs,
  defaultTextsEn,
  defaultTextsEs,
  defaultPillEn,
}};
rangeControls[0].onInput(50);
pgOut.lowSunInsight = lastInsight;
pgOut.lowSunInsightEs = lastInsightEs;
keyFn({{ key: 'ArrowRight' }});
pgOut.afterArrowInsight = lastInsight;
// Pointer-click snap checks across sun zone (x > 540, y < 160) -> multiples of 50 in [50, 1000]
setValues.length = 0;
pointerCfg.down({{ x: 686.6, y: 80 }}); // raw ~ 783 -> snaps to 800
const snapMid = setValues[setValues.length - 1];
pointerCfg.down({{ x: 755, y: 80 }}); // beyond 730 -> clamps to 1000
const snapHigh = setValues[setValues.length - 1];
pointerCfg.down({{ x: 541, y: 80 }}); // near 540 -> snaps to 50
const snapLow = setValues[setValues.length - 1];
pgOut.snappedClicks = [snapLow, snapMid, snapHigh];
rangeControls[0].onInput(650);
keyFn({{ key: 't' }});
pgTexts.length = 0;
pgPills.length = 0;
pgEs = false;
drawFn(0, 0);
pgOut.closedTextsEn = [...pgTexts];
pgOut.closedInsight = lastInsight;
pgOut.closedInsightEs = lastInsightEs;
pgOut.closedPillEn = pgPills[0];
keyFn({{ key: 't' }}); // re-open top
keyFn({{ key: 'b' }}); // shut bottom
pgTexts.length = 0;
pgPills.length = 0;
pgEs = false;
drawFn(0, 0);
pgOut.bottomClosedTextsEn = [...pgTexts];
pgOut.bottomClosedInsight = lastInsight;
pgOut.bottomClosedPillEn = pgPills[0];

console.log(JSON.stringify({{ solverOut, solverOutEs, pgOut }}));
"""
        res = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=20,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        data = json.loads(res.stdout)
        js_map = data["solverOut"]
        js_map_es = data["solverOutEs"]

        folio_ro = [r["value"] for r in a03_folio.FOLIO["readouts"]]
        ref_es = vmod.evaluate_a03_browser_slider(9.0, 11.2, lang="es-MX")
        folio_ro_es = [ref_es["r0"], ref_es["r1"], ref_es["r2"], ref_es["r3"]]
        def_js = js_map["9_11.2"]
        def_js_es = js_map_es["9_11.2"]
        self.assertEqual([def_js["r0"], def_js["r1"], def_js["r2"], def_js["r3"]], folio_ro)
        self.assertEqual([def_js_es["r0"], def_js_es["r1"], def_js_es["r2"], def_js_es["r3"]], folio_ro_es)

        for h, dt in cases:
            py_ev = vmod.evaluate_a03_browser_slider(h, dt, lang="en")
            py_ev_es = vmod.evaluate_a03_browser_slider(h, dt, lang="es-MX")
            key = f"{int(h) if float(h).is_integer() else h}_{int(dt) if float(dt).is_integer() else dt}"
            got = js_map[key]
            got_es = js_map_es[key]
            self.assertEqual(got["hLabel"], py_ev["h_label"])
            self.assertEqual(got["dtLabel"], py_ev["dt_label"])
            self.assertEqual(got["inlineH"], py_ev["inline_h"])
            self.assertEqual(got["ariaH"], py_ev["aria_h"])
            self.assertEqual(got["r0"], py_ev["r0"])
            self.assertEqual(got["r1"], py_ev["r1"])
            self.assertEqual(got["r2"], py_ev["r2"])
            self.assertEqual(got["r3"], py_ev["r3"])
            self.assertEqual(got_es["ariaH"], py_ev_es["aria_h"])
            self.assertEqual(got_es["r0"], py_ev_es["r0"])
            self.assertEqual(got_es["r1"], py_ev_es["r1"])
            self.assertEqual(got_es["r2"], py_ev_es["r2"])
            self.assertEqual(got_es["r3"], py_ev_es["r3"])

        pg_def = vmod.evaluate_a03_playground(650.0, True, True)
        pg_low = vmod.evaluate_a03_playground(50.0, True, True)
        pg_100 = vmod.evaluate_a03_playground(100.0, True, True)
        pg_shut = vmod.evaluate_a03_playground(650.0, True, False)
        pg_shut_bot = vmod.evaluate_a03_playground(650.0, False, True)
        self.assertEqual(pg_def["dT"], 11.2)
        self.assertAlmostEqual(pg_def["dp"], 1.2 * 9.81 * 9.0 * (11.2 / 303.0), places=12)
        self.assertAlmostEqual(pg_def["ach"], 24.21, places=12)
        self.assertEqual(data["pgOut"]["min"], 50)
        self.assertEqual(data["pgOut"]["max"], 1000)
        self.assertEqual(data["pgOut"]["step"], 50)
        self.assertEqual(data["pgOut"]["value"], 650)
        self.assertEqual((data["pgOut"]["value"] - data["pgOut"]["min"]) % data["pgOut"]["step"], 0)
        self.assertEqual(data["pgOut"]["snappedClicks"], [50, 800, 1000])
        self.assertIn("STACK DRAFT (MODEL)", data["pgOut"]["defaultTextsEn"])
        self.assertIn("TIRO SOLAR (MODELO)", data["pgOut"]["defaultTextsEs"])
        self.assertIn("ΔT: +11.2 K", data["pgOut"]["defaultTextsEn"])
        self.assertIn("ΔP: 3.92 Pa", data["pgOut"]["defaultTextsEn"])
        self.assertIn("v: 0.84 m/s", data["pgOut"]["defaultTextsEn"])
        self.assertIn("24.2 ACH", data["pgOut"]["defaultTextsEn"])
        self.assertIn("24.2 ren/h", data["pgOut"]["defaultTextsEs"])
        self.assertEqual(data["pgOut"]["defaultPillEn"], "SOLAR CHIMNEY ACTIVE")
        self.assertIn(f"+{pg_def['dT']:.1f} K", data["pgOut"]["defaultInsight"])
        self.assertIn(f"{pg_def['ach']:.1f} ACH", data["pgOut"]["defaultInsight"])
        self.assertIn(f"+{pg_def['dT']:.1f} K", data["pgOut"]["defaultInsightEs"])
        self.assertIn(f"{pg_def['ach']:.1f} ren/h", data["pgOut"]["defaultInsightEs"])
        self.assertIn(f"+{pg_low['dT']:.1f} K", data["pgOut"]["lowSunInsight"])
        self.assertIn(f"{pg_low['ach']:.1f} ACH", data["pgOut"]["lowSunInsight"])
        self.assertIn(f"{pg_low['ach']:.1f} ren/h", data["pgOut"]["lowSunInsightEs"])
        self.assertIn(f"+{pg_100['dT']:.1f} K", data["pgOut"]["afterArrowInsight"])
        self.assertIn(f"+{pg_shut['dT']:.1f} K", data["pgOut"]["closedInsight"])
        self.assertIn("zero upward draft", data["pgOut"]["closedInsight"])
        self.assertIn("sin tiro natural", data["pgOut"]["closedInsightEs"])
        self.assertEqual(data["pgOut"]["closedPillEn"], "FLOW BLOCKED")
        for zero_tok in ("ΔT: +18.5 K", "ΔP: 0.00 Pa", "v: 0.00 m/s", "0.0 ACH"):
            self.assertIn(zero_tok, data["pgOut"]["closedTextsEn"])
            self.assertIn(zero_tok, data["pgOut"]["bottomClosedTextsEn"])
        self.assertIn(f"+{pg_shut_bot['dT']:.1f} K", data["pgOut"]["bottomClosedInsight"])
        self.assertIn("zero upward draft", data["pgOut"]["bottomClosedInsight"])
        self.assertEqual(data["pgOut"]["bottomClosedPillEn"], "FLOW BLOCKED")


if __name__ == "__main__":
    unittest.main()
