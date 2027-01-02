#!/usr/bin/env python3
"""Parity, 3D equilibrium matrix, negative-control, and bilingual JS solver tests for Folio A.04."""
from __future__ import annotations

import html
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
sys.path.insert(0, str(ROOT / "tools"))

from folios.architecture import a04 as a04_folio  # noqa: E402

VERIFIER_PATH = ROOT / "skills" / "architecture" / "a04" / "verify_a04_gerberette_exoskeleton.py"
STANDALONE_TXT = ROOT / "src" / "checkers" / "verify_a04_gerberette_exoskeleton.py.txt"
PAGES = (
    (ROOT / "src" / "architecture" / "a04" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a04" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "architecture" / "a04" / "SKILL.md"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_a04_gerberette_exoskeleton", VERIFIER_PATH)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


V = _load_verifier()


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


class A04SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_cli_verifier_passes_and_planted_defect_fails(self) -> None:
        self.assertTrue(VERIFIER_PATH.is_file(), f"Missing A.04 verifier: {VERIFIER_PATH}")
        self.assertTrue(STANDALONE_TXT.is_file(), f"Missing bundled checker copy: {STANDALONE_TXT}")

        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER_PATH)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        payload = json.loads(ok.stdout)
        self.assertEqual(payload["status"], "PASS")
        self.assertEqual(payload["failures"], [])
        self.assertEqual(payload["default_summary"]["t_tie_kn"], 1280.0)
        self.assertEqual(payload["default_summary"]["c_col_kn"], 6080.0)
        self.assertEqual(payload["default_summary"]["braced_bay_rank_a"], 18)
        self.assertEqual(payload["default_summary"]["braced_bay_mechanisms_m"], 0)
        self.assertEqual(payload["default_summary"]["misplaced_18bar_rank_a"], 15)
        self.assertEqual(payload["default_summary"]["misplaced_18bar_mechanisms_m"], 3)

        bad = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER_PATH), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertNotEqual(bad.returncode, 0, "Verifier passed under --planted-defect")
        bad_payload = json.loads(bad.stdout)
        self.assertEqual(bad_payload["status"], "FAIL")
        self.assertGreaterEqual(len(bad_payload["failures"]), 2)

    def test_lever_statics_3d_bay_matrix_and_built_html_boundaries(self) -> None:
        self.assertEqual(
            a04_folio.FOLIO["primary_kernel"],
            "skills/architecture/a04/verify_a04_gerberette_exoskeleton.py",
        )
        self.assertEqual(
            a04_folio.FOLIO["kernel_verdict"],
            "Checked against stdlib gerberette & 3D bay script",
        )
        self.assertEqual(
            a04_folio.FOLIO["kernel_verdict_es"],
            "Comprobado con el script stdlib de gerberette y crujía 3D",
        )
        self.assertEqual(a04_folio.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(a04_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(a04_folio.FOLIO["current_edition"], "REV 1.3")

        base = V.evaluate_gerberette_lever(1.6, 6.0, 4800.0)
        self.assertEqual(base["ratio_exact"], "4/15")
        self.assertEqual(base["t_tie_kn"], 1280.0)
        self.assertEqual(base["c_col_kn"], 6080.0)
        self.assertEqual(base["sf_surrogate"], 3.12)
        self.assertEqual(base["moment_pivot_residual_exact"], "0/1")
        self.assertAlmostEqual(base["vertical_residual_kn"], 0.0, places=12)

        grid_min = V.evaluate_gerberette_lever(0.8, 8.5, 4800.0)
        grid_max = V.evaluate_gerberette_lever(2.6, 3.5, 4800.0)
        just_safe = V.evaluate_gerberette_lever(1.90, 3.5, 4800.0)
        just_alert = V.evaluate_gerberette_lever(1.95, 3.5, 4800.0)
        self.assertEqual(grid_min["t_tie_kn"], 451.8)
        self.assertEqual(grid_min["sf_surrogate"], 8.84)
        self.assertEqual(grid_max["t_tie_kn"], 3565.7)
        self.assertEqual(grid_max["sf_surrogate"], 1.12)
        self.assertGreaterEqual(just_safe["sf_surrogate_unrounded"], 1.50)
        self.assertLess(just_alert["sf_surrogate_unrounded"], 1.50)
        self.assertEqual(just_alert["t_tie_kn"], 2674.3)
        self.assertEqual(just_alert["sf_surrogate"], 1.49)

        # Direct 3D equilibrium matrix rank checks vs scalar Maxwell count
        cube_unbraced = V.evaluate_3d_pin_frame_matrix(V.BAY_NODES_6X6X12, V.BAY_EDGES_12)
        self.assertEqual(cube_unbraced["rank_a"], 12)
        self.assertEqual(cube_unbraced["self_stress_s"], 0)
        self.assertEqual(cube_unbraced["mechanisms_m"], 6)

        braced_6face = V.evaluate_3d_pin_frame_matrix(
            V.BAY_NODES_6X6X12,
            V.BAY_EDGES_12 + tuple(pair[0] for pair in V.BAY_FACE_DIAGONAL_PAIRS),
        )
        self.assertEqual(braced_6face["b_minus_3j_plus_6"], 0)
        self.assertEqual(braced_6face["rank_a"], 18)
        self.assertEqual(braced_6face["self_stress_s"], 0)
        self.assertEqual(braced_6face["mechanisms_m"], 0)

        misplaced_3face = V.evaluate_3d_pin_frame_matrix(
            V.BAY_NODES_6X6X12,
            V.BAY_EDGES_12
            + (
                V.BAY_FACE_DIAGONAL_PAIRS[0][0],
                V.BAY_FACE_DIAGONAL_PAIRS[0][1],
                V.BAY_FACE_DIAGONAL_PAIRS[1][0],
                V.BAY_FACE_DIAGONAL_PAIRS[1][1],
                V.BAY_FACE_DIAGONAL_PAIRS[2][0],
                V.BAY_FACE_DIAGONAL_PAIRS[2][1],
            ),
        )
        self.assertEqual(misplaced_3face["b_minus_3j_plus_6"], 0)
        self.assertEqual(misplaced_3face["rank_a"], 15)
        self.assertEqual(misplaced_3face["self_stress_s"], 3)
        self.assertEqual(misplaced_3face["mechanisms_m"], 3)

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a structural design method", skill_txt.lower())
        self.assertIn("2,662.4 kn", skill_txt.lower())
        self.assertIn("fixed reference text", skill_txt.lower())
        self.assertIn("## Check it yourself", skill_txt)
        self.assertIn("verify_a04_gerberette_exoskeleton.py --planted-defect", skill_txt)

        cache_path = ROOT / "data" / "folio-citations.cache.json"
        cache_obj = json.loads(cache_path.read_text(encoding="utf-8"))
        scite_key = f"scite:{a04_folio.FOLIO['scite']['doi'].lower()}"
        self.assertIn(scite_key, cache_obj)
        scite_cached = cache_obj[scite_key]
        self.assertEqual(scite_cached["fetched"], a04_folio.FOLIO["scite"]["fetched_on"])
        self.assertEqual(scite_cached["citing_publications"], a04_folio.FOLIO["scite"]["citing_publications"])
        self.assertEqual(scite_cached["supporting"], a04_folio.FOLIO["scite"]["supporting"])
        self.assertEqual(scite_cached["mentioning"], a04_folio.FOLIO["scite"]["mentioning"])
        self.assertEqual(scite_cached["contrasting"], a04_folio.FOLIO["scite"]["contrasting"])
        self.assertEqual(scite_cached["retracted"], a04_folio.FOLIO["scite"]["retracted"])

        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            ref_slider = V.evaluate_a04_browser_slider(1.6, 6.0, lang)
            expected_readouts = (ref_slider["r0"], ref_slider["r1"], ref_slider["r2"], ref_slider["r3"])
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                escaped_tok = html.escape(str(tok), quote=False)
                self.assertIn(f">{escaped_tok}<", scope, page.name)
            self.assertIn('id="tp-a04-svg-title"', txt)
            self.assertIn('id="tp-a04-truss-1" data-custom-curve="1"', txt)
            self.assertIn('id="tp-a04-truss-2" data-custom-curve="1"', txt)
            self.assertIn(str(ref_slider["truss1_d"]), txt)
            self.assertIn(str(ref_slider["truss2_d"]), txt)
            escaped_svg_lbl = html.escape(str(ref_slider["svg_label"]), quote=False)
            self.assertIn(f">{escaped_svg_lbl}<", txt)
            if lang == "es":
                self.assertIn("Deslizador 1: Brazo Interior de la Gerberette", txt)
                self.assertIn("Deslizador 2: Contra-vano del Tirante Exterior", txt)
                self.assertNotIn("<strong>Visual Boundary:</strong> Artistic impression only", txt)
            self.assertNotIn("Stages 1 -&gt; 4 above", txt)
            self.assertNotIn("Stages 1 -> 4 above", txt)
            self.assertNotIn("tectonic_verify.py", txt)
            self.assertNotIn("widely seen", txt.lower())
            self.assertNotIn("kitchen tables", txt.lower())
            self.assertNotIn("cook drew plug-in city and walking city", txt.lower())
            self.assertNotIn("outside the column line", txt.lower())
            self.assertNotIn("fuera de la línea de columnas", txt.lower())
            self.assertIsNone(re.search(r"\boften\b", txt, re.I), f"Unsourced 'often' in {page}")
            if lang == "en":
                self.assertIn("not a structural design method", txt.lower())
                self.assertIn("herron drew walking city", txt.lower())
                self.assertIn("inside the column line", txt.lower())
                self.assertIn("gave bar-count rules for stiff frames", txt.lower())
                self.assertIn("2,662.4 kn", txt.lower())
                self.assertIn("451.8", txt.lower())
                self.assertIn("3,565.7 kn", txt.lower())
            else:
                self.assertIn("no un método de diseño estructural", txt.lower())
                self.assertIn("dentro de la línea de columnas", txt.lower())
                self.assertIn("2,662.4 kn", txt.lower())
                self.assertIn("451.8", txt.lower())
                self.assertIn("3,565.7 kn", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"arm_a_m must be a finite real number"):
            V.evaluate_gerberette_lever(arm_a_m=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"arm_a_m must be strictly positive"):
            V.evaluate_gerberette_lever(arm_a_m=0.0)
        with self.assertRaisesRegex(ValueError, r"backspan_c_m must be strictly positive"):
            V.evaluate_gerberette_lever(backspan_c_m=-2.0)
        with self.assertRaisesRegex(ValueError, r"floor_reaction_vp_kn must be finite"):
            V.evaluate_gerberette_lever(floor_reaction_vp_kn=math.inf)
        with self.assertRaisesRegex(ValueError, r"joints_j must be >= 3"):
            V.evaluate_maxwell_calladine_3d(bars_b=3, joints_j=2)
        with self.assertRaisesRegex(ValueError, r"self_stress_s=0 incompatible with b - 3j \+ 6 = 1"):
            V.evaluate_maxwell_calladine_3d(bars_b=7, joints_j=4, self_stress_s=0)
        with self.assertRaisesRegex(ValueError, r"arm_a_m must be non-negative"):
            V.evaluate_a04_browser_slider(arm_a_m=-0.5, backspan_c_m=6.0)
        with self.assertRaisesRegex(ValueError, r"duplicate bar between joints 0 and 1"):
            V.evaluate_3d_pin_frame_matrix(((0, 0, 0), (1, 0, 0), (0, 1, 0)), ((0, 1), (1, 0)))
        with self.assertRaisesRegex(ValueError, r"zero-length bar"):
            V.evaluate_3d_pin_frame_matrix(((0, 0, 0), (0, 0, 0), (0, 1, 0)), ((0, 1),))
        with self.assertRaisesRegex(ValueError, r"load_dist must lie in \[0, 1\]"):
            V.evaluate_a04_playground(load_dist=1.2, load_kn=1400.0)

    def test_browser_solvers_mjs_and_playground_match_python_across_en_and_es(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        pg_uri = (ROOT / "src" / "modules" / "playgrounds-architecture.mjs").resolve().as_uri()
        cases = [
            (0.8, 8.5),
            (0.95, 6.4),
            (1.6, 6.0),
            (1.6004, 6.0),
            (1.65, 6.4),
            (1.90, 3.5),
            (1.95, 3.5),
            (2.2, 4.5),
            (2.6, 3.5),
            (0.0, 6.0),
        ]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '0.05';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  set innerHTML(_v) {{ throw new Error('CSP violation: innerHTML'); }}
  set outerHTML(_v) {{ throw new Error('CSP violation: outerHTML'); }}
  get style() {{ throw new Error('CSP violation: inline style'); }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
  hasAttribute(k) {{ return Object.prototype.hasOwnProperty.call(this.attrs, k); }}
}}
let currentLang = 'en';
const winListeners = {{}};
const liveBadge = new El('tp-live-badge');
const nodes = {{
  'tp-arch-rise': new El('tp-arch-rise', '1.6'),
  'tp-arch-load': new El('tp-arch-load', '6.0'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
  'tp-a04-truss-1': new El('tp-a04-truss-1'),
  'tp-a04-truss-2': new El('tp-a04-truss-2'),
  'tp-a04-svg-label': new El('tp-a04-svg-label'),
}};
globalThis.window = {{
  location: {{ pathname: '/architecture/a04/' }},
  addEventListener(ev, fn) {{ winListeners[ev] = fn; }},
  removeEventListener(ev, fn) {{ if (winListeners[ev] === fn) delete winListeners[ev]; }},
}};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? currentLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a04' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a04' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  aLabel: nodes['tp-arch-rise-val'].textContent,
  cLabel: nodes['tp-arch-load-val'].textContent,
  inlineA: nodes['tp-inline-rise'].textContent,
  ariaNow: nodes['tp-inline-rise'].getAttribute('aria-valuenow'),
  ariaText: nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  truss1: nodes['tp-a04-truss-1'].getAttribute('d'),
  truss2: nodes['tp-a04-truss-2'].getAttribute('d'),
  svgLabel: nodes['tp-a04-svg-label'].textContent,
  badge: liveBadge.textContent,
}});
const initEn = snap();
currentLang = 'es-MX';
winListeners['tp-lang-change']();
const initEs = snap();
const cases = {json.dumps(cases)};
const out = {{ initEn, initEs, en: {{}}, es: {{}} }};
for (const langKey of ['en', 'es']) {{
  currentLang = langKey === 'es' ? 'es-MX' : 'en';
  for (const [a, c] of cases) {{
    nodes['tp-arch-rise'].value = String(a);
    nodes['tp-arch-load'].value = String(c);
    nodes['tp-arch-rise'].listeners['input']();
    out[langKey][`${{a}}_${{c}}`] = snap();
  }}
}}

// Layer 1 Playground a04(pg) parity & tabindex check
const {{ PLAYGROUNDS }} = await import({json.dumps(pg_uri)});
const pgCanvas = new El('pg-canvas');
const rangeControls = [];
let insightPair = null;
const mockPg = {{
  W: 760,
  H: 400,
  canvas: pgCanvas,
  pal: {{ slate: '#556', ruleStrong: '#334', deep: '#eef', dark: false, minium: '#c43', prussian: '#135', card: '#fff', ink: '#111', sienna: '#a52', verdigris: '#276' }},
  c2d: {{ save() {{}}, restore() {{}}, fillRect() {{}}, beginPath() {{}}, moveTo() {{}}, lineTo() {{}}, closePath() {{}}, fill() {{}}, stroke() {{}} }},
  addRange(cfg) {{
    const ctrl = {{ cfg, value: cfg.value, setValue(v) {{ this.value = v; }} }};
    rangeControls.push(ctrl);
    return ctrl;
  }},
  setInsight(en, es) {{ insightPair = {{ en, es }}; }},
  onPointer() {{}},
  onKey() {{}},
  setDraw(fn) {{ this.drawFn = fn; }},
  clear() {{}},
  L: (en) => en,
  text() {{}},
  line() {{}},
  roundRect() {{}},
  arrow() {{}},
  circle() {{}},
}};
PLAYGROUNDS.a04(mockPg);
mockPg.drawFn();
const pgDefault = {{ tabindex: pgCanvas.getAttribute('tabindex'), insight: insightPair }};
rangeControls[0].cfg.onInput(0.20);
rangeControls[1].cfg.onInput(2000);
const pgMoved = {{ insight: insightPair }};
out.pg = {{ pgDefault, pgMoved }};
console.log(JSON.stringify(out));
"""
        res = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=25,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        js_map = json.loads(res.stdout)

        folio_ro_en = [r["value"] for r in a04_folio.FOLIO["readouts"]]
        folio_ro_es = [r["value_es"] for r in a04_folio.FOLIO["readouts"]]
        self.assertEqual(
            [js_map["initEn"]["r0"], js_map["initEn"]["r1"], js_map["initEn"]["r2"], js_map["initEn"]["r3"]],
            folio_ro_en,
        )
        self.assertEqual(
            [js_map["initEs"]["r0"], js_map["initEs"]["r1"], js_map["initEs"]["r2"], js_map["initEs"]["r3"]],
            folio_ro_es,
        )

        for lang_key, lang_tag in (("en", "en"), ("es", "es-MX")):
            for a_val, c_val in cases:
                py_ev = V.evaluate_a04_browser_slider(a_val, c_val, lang_tag)
                key_a = int(a_val) if float(a_val).is_integer() else a_val
                key_c = int(c_val) if float(c_val).is_integer() else c_val
                got = js_map[lang_key][f"{key_a}_{key_c}"]
                self.assertEqual(got["aLabel"], py_ev["a_label"])
                self.assertEqual(got["cLabel"], py_ev["c_label"])
                self.assertEqual(got["inlineA"], py_ev["inline_a"])
                self.assertEqual(got["ariaNow"], py_ev["aria_valuenow"])
                self.assertEqual(got["ariaText"], py_ev["aria_valuetext"])
                self.assertEqual(got["r0"], py_ev["r0"])
                self.assertEqual(got["r1"], py_ev["r1"])
                self.assertEqual(got["r2"], py_ev["r2"])
                self.assertEqual(got["r3"], py_ev["r3"])
                self.assertEqual(got["alert"], py_ev["alert"])
                self.assertEqual(got["truss1"], py_ev["truss1_d"])
                self.assertEqual(got["truss2"], py_ev["truss2_d"])
                self.assertEqual(got["svgLabel"], py_ev["svg_label"])
                self.assertEqual(got["badge"], f"[LIVE A04] {py_ev['telemetry']}")

        self.assertEqual(js_map["pg"]["pgDefault"]["tabindex"], "0")
        pg_py_def = V.evaluate_a04_playground(0.45, 1400.0)
        self.assertIn(f"Pin load {int(pg_py_def['vp_round'])} kN", js_map["pg"]["pgDefault"]["insight"]["en"])
        self.assertIn(f"pulls down {int(pg_py_def['tieT_round'])} kN", js_map["pg"]["pgDefault"]["insight"]["en"])
        self.assertIn(f"pushes up {int(pg_py_def['colC_round'])} kN", js_map["pg"]["pgDefault"]["insight"]["en"])

        pg_py_mov = V.evaluate_a04_playground(0.20, 2000.0)
        self.assertIn(f"Pin load {int(pg_py_mov['vp_round'])} kN", js_map["pg"]["pgMoved"]["insight"]["en"])
        self.assertIn(f"pulls down {int(pg_py_mov['tieT_round'])} kN", js_map["pg"]["pgMoved"]["insight"]["en"])
        self.assertIn(f"comprime {int(pg_py_mov['colC_round'])} kN", js_map["pg"]["pgMoved"]["insight"]["es"])


if __name__ == "__main__":
    unittest.main()
