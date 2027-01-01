#!/usr/bin/env python3
"""Parity, Fourier/Rannacher-FV consolidation, negative-control, bilingual JS solver,
and Layer 1 playground tests for Folio E.05."""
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

from folios.engineering import e05 as e05_folio  # noqa: E402
from folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402
from folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402

VERIFIER_PATH = ROOT / "skills" / "engineering" / "e05" / "verify_e05_terzaghi_consolidation.py"
STANDALONE_TXT = ROOT / "src" / "checkers" / "verify_e05_terzaghi_consolidation.py.txt"
PAGES = (
    (ROOT / "src" / "engineering" / "e05" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "engineering" / "e05" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "engineering" / "e05" / "SKILL.md"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e05_terzaghi_consolidation", VERIFIER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load verifier at {VERIFIER_PATH}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def evaluate_e05_browser_slider(
    ver_mod: object,
    delta_q_kpa: float = 120.0,
    cv_m2_yr: float = 3.2,
) -> dict[str, str]:
    """Mirror src/modules/solvers.mjs updateE05, including JS parseFloat(...) || fallback semantics."""
    if isinstance(delta_q_kpa, bool) or not isinstance(delta_q_kpa, (int, float)) or not math.isfinite(float(delta_q_kpa)):
        raise ValueError(f"delta_q_kpa must be a finite real number, got {delta_q_kpa!r}")
    if isinstance(cv_m2_yr, bool) or not isinstance(cv_m2_yr, (int, float)) or not math.isfinite(float(cv_m2_yr)):
        raise ValueError(f"cv_m2_yr must be a finite real number, got {cv_m2_yr!r}")
    dq_raw = float(delta_q_kpa)
    cv_raw = float(cv_m2_yr)
    if dq_raw < 0.0:
        raise ValueError(f"delta_q_kpa must be non-negative (>= 0), got {dq_raw}")
    if cv_raw < 0.0:
        raise ValueError(f"cv_m2_yr must be non-negative (>= 0), got {cv_raw}")

    dq = dq_raw if dq_raw != 0.0 else 120.0
    cv = cv_raw if cv_raw != 0.0 else 3.2
    st = ver_mod.evaluate_e05_state(dq, cv)
    return {
        "dq_label": st["dq_label"],
        "cv_label_en": st["cv_label_en"],
        "cv_label_es": st["cv_label_es"],
        "inline_dq": st["inline_dq"],
        "r0_en": st["readouts_en"][0],
        "r1_en": st["readouts_en"][1],
        "r2_en": st["readouts_en"][2],
        "r3_en": st["readouts_en"][3],
        "r0_es": st["readouts_es"][0],
        "r1_es": st["readouts_es"][1],
        "r2_es": st["readouts_es"][2],
        "r3_es": st["readouts_es"][3],
        "alert": "true" if st["alert"] else "false",
        "iso_d": st["iso_d"],
        "svg_label": st["svg_label"],
        "telemetry_en": f"[LIVE E05] {st['telemetry_en']}",
        "telemetry_es": f"[LIVE E05] {st['telemetry_es']}",
    }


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


class E05SolverAndSafetyBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_consolidation_fourier_fv_parity_thresholds_and_built_html_boundaries(self) -> None:
        self.assertEqual(
            e05_folio.FOLIO["primary_kernel"],
            "skills/engineering/e05/verify_e05_terzaghi_consolidation.py",
        )
        self.assertIn("Terzaghi Fourier/Rannacher-FV", e05_folio.FOLIO["kernel_verdict"])
        self.assertIn("Terzaghi Fourier/Rannacher-FV", e05_folio.FOLIO["kernel_verdict_es"])
        self.assertEqual(e05_folio.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(e05_folio.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(e05_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertTrue(VERIFIER_PATH.is_file())
        self.assertTrue(STANDALONE_TXT.is_file())

        # CLI normal pass & planted-defect fail-closed verification
        ok_run = subprocess.run(
            [sys.executable, str(VERIFIER_PATH)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(ok_run.returncode, 0, ok_run.stdout + ok_run.stderr)
        self.assertEqual(json.loads(ok_run.stdout)["status"], "PASS")

        bad_run = subprocess.run(
            [sys.executable, str(VERIFIER_PATH), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertNotEqual(bad_run.returncode, 0)
        self.assertEqual(json.loads(bad_run.stdout)["status"], "FAIL")

        # Piecewise Terzaghi approximation and Rannacher-CN FV track 200-term Fourier series across slider range
        for cv_probe in (0.5, 0.8, 1.5, 2.8, 2.9, 3.2, 5.5, 8.0):
            ev_probe = self.v.evaluate_e05_state(120.0, cv_probe)
            u_fv = self.v.terzaghi_rannacher_fv_u_avg(float(ev_probe["tv"]), n_cells=160, n_steps=160)
            self.assertAlmostEqual(
                float(ev_probe["u_avg_clamped"]),
                float(ev_probe["u_avg_fourier"]),
                delta=0.004,
                msg=f"Piecewise vs Fourier mismatch at c_v={cv_probe}",
            )
            self.assertAlmostEqual(
                u_fv,
                float(ev_probe["u_avg_fourier"]),
                delta=0.0005,
                msg=f"Rannacher-FV vs Fourier mismatch at c_v={cv_probe}",
            )

        base = self.v.evaluate_e05_state(120.0, 3.2)
        self.assertAlmostEqual(float(base["tv"]), 0.320, places=6)
        self.assertEqual(base["u_avg_pct"], 63.2)
        self.assertEqual(base["sc_mm"], 42.2)
        self.assertEqual(base["delta_u_kpa"], 44.2)
        self.assertEqual(base["ru"], 0.22)
        self.assertEqual(base["sigma_v_prime_kpa"], 156.0)
        self.assertEqual(base["q_ult_kn"], 3865)
        self.assertEqual(base["fs"], 2.49)
        self.assertFalse(bool(base["alert"]))

        exp1_lo = self.v.evaluate_e05_state(60.0, 3.2)
        exp1_hi = self.v.evaluate_e05_state(220.0, 3.2)
        self.assertEqual((exp1_lo["sc_mm"], exp1_lo["ru"], exp1_lo["q_ult_kn"], exp1_lo["fs"]), (21.1, 0.11, 4113, 2.79))
        self.assertEqual((exp1_hi["sc_mm"], exp1_hi["ru"], exp1_hi["q_ult_kn"], exp1_hi["fs"]), (77.3, 0.40, 3453, 2.06))

        exp2_nom = self.v.evaluate_e05_state(120.0, 0.8)
        exp2_alert = self.v.evaluate_e05_state(220.0, 0.8)
        self.assertAlmostEqual(float(exp2_nom["tv"]), 0.080, places=6)
        self.assertEqual((exp2_nom["u_avg_pct"], exp2_nom["ru"], exp2_nom["fs"], exp2_nom["alert"]), (31.9, 0.41, 2.22, False))
        self.assertEqual((exp2_alert["u_avg_pct"], exp2_alert["ru"], exp2_alert["q_ult_kn"], exp2_alert["fs"], exp2_alert["alert"]), (31.9, 0.75, 2682, 1.60, True))

        # American English in plate alts/captions and zero English 'yr' unit leaks in ES_TRANSLATION
        self.assertNotIn("grey", PLATE_ALTS["e05"].lower())
        self.assertNotIn("grey", PLATE_CAPTION_OVERRIDES["e05"].lower())
        self.assertFalse(e05_folio.LONGFORM_DATA["act1_plain_bridge"].startswith("Imagine"))
        es_blob = json.dumps(e05_folio.ES_TRANSLATION, ensure_ascii=False)
        self.assertIsNone(re.search(r"\b3\.6\s*yr\b|m²/yr", es_blob), f"English yr unit leaked into ES_TRANSLATION: {es_blob}")

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a foundation or structural design method", skill_txt.lower())
        self.assertIn("no number here may be used on a real structure", skill_txt.lower())
        self.assertNotIn("no script in this repository recomputes them yet", skill_txt.lower())
        self.assertNotIn("screening", skill_txt.lower())

        self.assertIn("no un método de diseño", e05_folio.ES_TRANSLATION["subtitle_es"].lower())
        self.assertIn("no un método de diseño", e05_folio.ES_TRANSLATION["plain_es"].lower())
        self.assertIn("2,682 kn", e05_folio.ES_TRANSLATION["deep_es"].lower())
        self.assertIn("pueden registrar", e05_folio.ES_TRANSLATION["deep_es"].lower())

        ref_slider = evaluate_e05_browser_slider(self.v, 120.0, 3.2)
        expected_readouts = (ref_slider["r0_en"], ref_slider["r1_en"], ref_slider["r2_en"], ref_slider["r3_en"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            paras = re.findall(r"<p\b[^>]*>(.*?)</p>", txt, re.S)
            words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in paras)
            self.assertGreaterEqual(words, 2600, f"{page} below 2600-word depth floor ({words})")
            self.assertLess(words, 2625 if lang == "en" else 2744, f"{page} was not shortened ({words})")

            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = html.unescape(strip.group(0) if strip else txt)
            for tok in expected_readouts:
                self.assertIn(tok, scope, page.name)

            self.assertIn('id="tp-e05-svg-isochrone" data-custom-curve="1" d="M 360 30 Q 453 112 360 195"', txt)
            self.assertIn('<path data-custom-curve="1" d="M 360 30 Q 445 112 360 195"', txt)
            self.assertIn(ref_slider["svg_label"], txt)
            self.assertNotIn("continuum_verify.py", txt)
            self.assertNotIn("grey grout", txt.lower())
            self.assertNotIn("robert college", txt.lower())
            self.assertNotIn("usually taken", txt.lower())
            self.assertNotIn("commonly instrumented", txt.lower())
            self.assertNotIn("suele fecharse", txt.lower())
            self.assertNotIn("suelen registrar", txt.lower())
            self.assertNotIn("poroelastic gels", txt.lower())
            self.assertNotIn("design sketch", txt.lower())
            self.assertNotIn("requires larger downward displacement to mobilize ultimate skin friction", txt.lower())
            self.assertIsNone(re.search(r"\bscreening\b", txt, re.I), f"Forbidden 'screening' in {page}")
            es_dossier = re.search(r'<details class="tp-es-dossier".*?</details>', txt, re.S)
            self.assertIsNotNone(es_dossier, f"Missing Spanish dossier in {page}")
            es_scope = html.unescape(es_dossier.group(0)).lower() if es_dossier else ""
            self.assertIn("no un método de diseño", es_scope)
            self.assertIn("2,682 kn", es_scope)
            self.assertIn("pueden registrar", es_scope)
            if lang == "en":
                self.assertIn("not a geotechnical or structural design method", txt.lower())
                self.assertIn("2,682 kn", txt.lower())
                self.assertIn("distinct from statement tallies", txt.lower())
                self.assertIn("differential settlement and angular distortion can crack walls and frames", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"delta_q_kpa must be a finite real number"):
            self.v.evaluate_e05_state(delta_q_kpa=False)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"delta_q_kpa must be strictly positive"):
            self.v.evaluate_e05_state(delta_q_kpa=0.0)
        with self.assertRaisesRegex(ValueError, r"cv_m2_yr must be strictly positive"):
            self.v.evaluate_e05_state(cv_m2_yr=-1.0)
        with self.assertRaisesRegex(ValueError, r"h_dr_m must be a finite real number"):
            self.v.evaluate_e05_state(h_dr_m=math.nan)
        with self.assertRaisesRegex(ValueError, r"terms must be an integer >= 10"):
            self.v.terzaghi_fourier_u_avg(0.32, terms=3)
        with self.assertRaisesRegex(ValueError, r"n_cells must be an integer >= 20"):
            self.v.terzaghi_rannacher_fv_u_avg(0.32, n_cells=8)
        with self.assertRaisesRegex(ValueError, r"drainage must be 'double' or 'single'"):
            self.v.terzaghi_dimensional_layer_fv_u_avg(12.0, 3.2, 3.6, drainage="invalid")
        with self.assertRaisesRegex(ValueError, r"t_yr must be one of"):
            self.v.evaluate_e05_playground_preset(3, 99.0)
        with self.assertRaisesRegex(ValueError, r"delta_q_kpa must be non-negative"):
            evaluate_e05_browser_slider(self.v, delta_q_kpa=-5.0, cv_m2_yr=3.2)

        # Verify physical 12 m double-Dirichlet (3.6 yr) vs impermeable-base Neumann (14.4 yr)
        u_dbl = self.v.terzaghi_dimensional_layer_fv_u_avg(12.0, 3.2, 3.6, drainage="double")
        u_sng_4x = self.v.terzaghi_dimensional_layer_fv_u_avg(12.0, 3.2, 14.4, drainage="single")
        u_sng_1x = self.v.terzaghi_dimensional_layer_fv_u_avg(12.0, 3.2, 3.6, drainage="single")
        self.assertAlmostEqual(u_dbl, u_sng_4x, delta=2.0e-4)
        self.assertGreater(u_dbl - u_sng_1x, 0.30)

    def test_browser_solvers_mjs_and_playground_match_python_in_en_and_es_mx(self) -> None:
        for bad_phrase in ("bedrock", "roca", "drive deep piles", "clava pilotes"):
            for val in PLAYGROUNDS_META["e05"].values():
                self.assertNotIn(bad_phrase, str(val).lower())

        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        pg_uri = (ROOT / "src" / "modules" / "playgrounds-engineering.mjs").resolve().as_uri()
        cases = [
            (40.0, 8.0),
            (60.0, 3.2),
            (120.0, 3.2),
            (120.0, 0.8),
            (220.0, 3.2),
            (220.0, 0.8),
            (260.0, 0.5),
            (0.0, 0.0),
        ]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '1';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const nodes = {{
  'tp-e05-surcharge': new El('tp-e05-surcharge', '120'),
  'tp-e05-cv': new El('tp-e05-cv', '3.2'),
  'tp-e05-surcharge-val': new El('tp-e05-surcharge-val'),
  'tp-e05-cv-val': new El('tp-e05-cv-val'),
  'tp-inline-surcharge': new El('tp-inline-surcharge'),
  'tp-e05-readout-u': new El('tp-e05-readout-u'),
  'tp-e05-readout-qult': new El('tp-e05-readout-qult'),
  'tp-e05-readout-ru': new El('tp-e05-readout-ru'),
  'tp-e05-readout-status-box': new El('tp-e05-readout-status-box'),
  'tp-e05-readout-status': new El('tp-e05-readout-status'),
  'tp-e05-svg-isochrone': new El('tp-e05-svg-isochrone'),
  'tp-e05-svg-label': new El('tp-e05-svg-label'),
  'tp-live-badge': new El('tp-live-badge'),
}};
let currentLang = 'en';
const winListeners = {{}};
globalThis.window = {{
  location: {{ pathname: '/engineering/e05/' }},
  addEventListener(ev, fn) {{ winListeners[ev] = fn; }},
  removeEventListener(ev, fn) {{ if (winListeners[ev] === fn) delete winListeners[ev]; }},
}};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? currentLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e05' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'e05' }};
    if (sel === '.tp-plate-live-badge[data-svg-live-telemetry]') return nodes['tp-live-badge'];
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snapshot = () => ({{
  dqLabel: nodes['tp-e05-surcharge-val'].textContent,
  cvLabel: nodes['tp-e05-cv-val'].textContent,
  inlineDq: nodes['tp-inline-surcharge'].textContent,
  r0: nodes['tp-e05-readout-u'].textContent,
  r1: nodes['tp-e05-readout-qult'].textContent,
  r2: nodes['tp-e05-readout-ru'].textContent,
  r3: nodes['tp-e05-readout-status'].textContent,
  alert: nodes['tp-e05-readout-status-box'].getAttribute('data-alert'),
  isoD: nodes['tp-e05-svg-isochrone'].getAttribute('d'),
  svgLabel: nodes['tp-e05-svg-label'].textContent,
  telemetry: nodes['tp-live-badge'].textContent,
}});
const initEn = snapshot();
currentLang = 'es-MX';
winListeners['tp-lang-change']();
const initEs = snapshot();

const cases = {json.dumps(cases)};
const outEn = {{}};
const outEs = {{}};
for (let idx = 0; idx < cases.length; idx++) {{
  const [dq, cv] = cases[idx];
  nodes['tp-e05-surcharge'].value = String(dq);
  nodes['tp-e05-cv'].value = String(cv);
  currentLang = 'en';
  if (idx % 2 === 0) nodes['tp-e05-surcharge'].listeners['input']();
  else nodes['tp-e05-cv'].listeners['input']();
  outEn[`${{dq}}_${{cv}}`] = snapshot();
  currentLang = 'es-MX';
  winListeners['tp-lang-change']();
  outEs[`${{dq}}_${{cv}}`] = snapshot();
}}

// Layer 1 Playground e05(pg) harness
const pgMod = await import({json.dumps(pg_uri)});
const buttons = [];
let toggleCfg = null;
const insights = [];
const panelTexts = [];
let loopFn = null;
let motionReduced = true;
const mockPg = {{
  pal: {{ bg: '#fff', card: '#fff', deep: '#eee', ink: '#111', slate: '#555', prussian: '#047', verdigris: '#286', minium: '#b32', sienna: '#941', graphite: '#333', ruleStrong: '#888' }},
  c2d: {{ fillStyle: '', save() {{}}, restore() {{}}, beginPath() {{}}, moveTo() {{}}, quadraticCurveTo() {{}}, closePath() {{}}, fill() {{}}, fillRect() {{}}, globalAlpha: 1 }},
  reducedMotion: () => motionReduced,
  L: (en, es) => en,
  clear() {{}},
  line() {{}},
  roundRect() {{}},
  arrow() {{}},
  pill(label) {{ panelTexts.push({{ kind: 'pill', label }}); }},
  text(str, x, y, opts = {{}}) {{ panelTexts.push({{ kind: 'text', str, x, maxWidth: opts.maxWidth ?? null }}); }},
  addToggleGroup(cfg) {{ toggleCfg = cfg; }},
  addButton(cfg) {{ buttons.push(cfg); }},
  setInsight(en, es) {{ insights.push({{ en, es }}); }},
  startLoop(fn) {{ loopFn = fn; }},
}};
pgMod.PLAYGROUNDS.e05(mockPg);
loopFn(0, 0);
const advanceBtn = buttons.find((b) => b.labelEn === 'Advance Time');
const loadBtn = buttons.find((b) => b.labelEn === 'Load Building');
advanceBtn.onClick(); // 0.45 -> 3.6 yr at 3 stories (120 kPa)
toggleCfg.onChange('piles');
panelTexts.length = 0;
loopFn(0, 0);
const piles36 = insights[insights.length - 1];
const panelSnapshot = [...panelTexts];
loadBtn.onClick(); // 3 -> 5 stories (200 kPa, resets timeYr = 0.45 in piles mode)
const load5 = insights[insights.length - 1];
loadBtn.onClick(); // 5 -> 2 stories (80 kPa, resets timeYr = 0.45 in piles mode)
const load2 = insights[insights.length - 1];

// Non-reduced-motion mid-transition pill check (3.6 -> 10.8 yr passing through ~8.1 yr / ~86% drained)
toggleCfg.onChange('shallow');
advanceBtn.onClick(); // 0.45 -> 3.6 yr (reducedMotion still true)
motionReduced = false;
advanceBtn.onClick(); // 3.6 -> 10.8 yr animated
panelTexts.length = 0;
loopFn(0.283, 1.0); // advances timeYr by ~0.283 * (7.2 * 2.2) = +4.48 yr -> ~8.08 yr (U_avg ~ 86.2%)
const midPill = panelTexts.find((x) => x.kind === 'pill')?.label || '';

console.log(JSON.stringify({{ initEn, initEs, outEn, outEs, insights, piles36, panelSnapshot, load5, load2, midPill }}));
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
        js_map = json.loads(res.stdout)

        folio_ro = [r["value"] for r in e05_folio.FOLIO["readouts"]]
        self.assertEqual(
            [js_map["initEn"]["r0"], js_map["initEn"]["r1"], js_map["initEn"]["r2"], js_map["initEn"]["r3"]],
            folio_ro,
        )
        self.assertIn("modelo", js_map["initEs"]["r0"])
        self.assertIn("FS DEL MODELO ≥ 2.0", js_map["initEs"]["r3"])

        for dq_val, cv_val in cases:
            py_ev = evaluate_e05_browser_slider(self.v, dq_val, cv_val)
            key_dq = int(dq_val) if float(dq_val).is_integer() else dq_val
            key_cv = int(cv_val) if float(cv_val).is_integer() else cv_val
            k = f"{key_dq}_{key_cv}"
            en_got = js_map["outEn"][k]
            es_got = js_map["outEs"][k]
            self.assertEqual(en_got["dqLabel"], py_ev["dq_label"])
            self.assertEqual(en_got["cvLabel"], py_ev["cv_label_en"])
            self.assertEqual(es_got["cvLabel"], py_ev["cv_label_es"])
            self.assertEqual((en_got["r0"], en_got["r1"], en_got["r2"], en_got["r3"]), (py_ev["r0_en"], py_ev["r1_en"], py_ev["r2_en"], py_ev["r3_en"]))
            self.assertEqual((es_got["r0"], es_got["r1"], es_got["r2"], es_got["r3"]), (py_ev["r0_es"], py_ev["r1_es"], py_ev["r2_es"], py_ev["r3_es"]))
            self.assertEqual(en_got["alert"], py_ev["alert"])
            self.assertEqual(en_got["isoD"], py_ev["iso_d"])
            self.assertEqual(en_got["svgLabel"], py_ev["svg_label"])
            self.assertEqual(en_got["telemetry"], py_ev["telemetry_en"])
            self.assertEqual(es_got["telemetry"], py_ev["telemetry_es"])

        # Playground parity at 3 stories (120 kPa), t = 3.6 yr in CFA mode
        self.assertIn("3,865 kN", js_map["piles36"]["en"])
        self.assertIn("2.49", js_map["piles36"]["en"])
        self.assertIn("44.2 kPa", js_map["piles36"]["en"])
        self.assertIn("not a site design", js_map["piles36"]["en"])
        self.assertIn("no es diseño de sitio", js_map["piles36"]["es"])
        self.assertIn("200 kPa", js_map["load5"]["en"])
        self.assertIn("t = 0.45 yr", js_map["load5"]["en"])
        self.assertIn("t = 0.45 años", js_map["load5"]["es"])
        self.assertIn("80 kPa", js_map["load2"]["en"])
        self.assertIn("t = 0.45 yr", js_map["load2"]["en"])
        self.assertEqual(js_map["midPill"], "86% DRAINED")
        for item in js_map["panelSnapshot"]:
            text_val = (item.get("str") or item.get("label") or "").lower()
            self.assertNotIn("bedrock", text_val)
            self.assertNotIn("founded on rock", text_val)
            if item["kind"] == "text" and item.get("x", 0) >= 548:
                self.assertIsNotNone(item["maxWidth"])
                self.assertLessEqual(item["maxWidth"], 162)


if __name__ == "__main__":
    unittest.main()
