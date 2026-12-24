#!/usr/bin/env python3
"""Parity, parallel 4-corner equilibrium closure, independent Method B return-mapping loop integral,
planted-defect (-O safe), negative-control, and Node ES-module solver tests for Architecture Folio A.19."""
from __future__ import annotations

import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.folios.architecture import a19  # noqa: E402

VERIFIER_A = ROOT / "skills" / "architecture" / "a19" / "verify_a19_bamboo_timber_joints.py"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ARCH_JS = ROOT / "src" / "modules" / "playgrounds-architecture.mjs"
PAGES = (
    ROOT / "src" / "architecture" / "a19" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a19" / "index.html",
)
SKILL_MD = ROOT / "skills" / "architecture" / "a19" / "SKILL.md"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _fmt_js_fixed(val: float, dec: int) -> str:
    if val < 0.0:
        return "-" + _fmt_js_fixed(-val, dec)
    scale = 10 ** dec
    scaled = math.floor(val * scale + 0.5 + 1e-12)
    if dec == 0:
        return str(scaled)
    return f"{scaled // scale}.{str(scaled % scale).zfill(dec)}"


def _format_a19_readouts(st: dict) -> tuple[str, str, str, str]:
    r0 = (
        f"F_w = {_fmt_js_fixed(st['f_eave_kn'], 2)} kN · "
        f"M_corner = {_fmt_js_fixed(st['m_corner_knm'], 2)} kN·m "
        f"(q_g = {_fmt_js_fixed(st['q_pa'], 0)} Pa, model)"
    )
    if st["split"]:
        r1 = "SPLIT AT 1.60 kN·m → Residual 0.40 kN·m (Brittle Culm Fracture, model)"
    else:
        mode = "Fuse Yielded" if st["yielded"] else "Elastic"
        r1 = f"M_j = {_fmt_js_fixed(st['mj_knm'], 2)} kN·m ≤ 1.60 kN·m ({mode} · Unsplit, model)"
    th2 = _fmt_js_fixed(st["theta_mrad"], 2)
    th_str = _fmt_js_fixed(st["theta_mrad"], 3) if (not st["within_drift"] and th2 == "50.00") else th2
    cmp_sym = "≤" if st["within_drift"] else ">"
    r2 = f"{th_str} mrad {cmp_sym} 50.00 mrad (Sway {_fmt_js_fixed(st['sway_mm'], 1)} mm, model)"
    if st["within_window"]:
        r3 = (
            f"{_fmt_js_fixed(st['ed_bay_j'], 1)} J/cycle · "
            f"ξ_eq = {_fmt_js_fixed(st['xi_eq_pct'], 1)}% · Within Split & Sway Bounds"
        )
    elif st["split"]:
        r3 = "0.0 J/cycle · ξ_eq = 2.0% · BRITTLE CULM SPLIT (M_j Hit 1.60 kN·m)"
    else:
        r3 = (
            f"{_fmt_js_fixed(st['ed_bay_j'], 1)} J/cycle · "
            f"ξ_eq = {_fmt_js_fixed(st['xi_eq_pct'], 1)}% · EXCESSIVE SHELTER SWAY (> 50.00 mrad)"
        )
    return r0, r1, r2, r3


class A19BambooTimberJointsParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.va = _load_module("verify_a19_bamboo_timber_joints", VERIFIER_A)

    def test_default_readouts_equilibrium_closure_and_method_b_return_mapping_parity(self) -> None:
        ref = self.va.evaluate(42.0, 1.15)
        self.assertLess(ref["eq_residual_knm"], 1e-12)
        self.assertTrue(ref["within_window"])
        self.assertFalse(ref["split"])
        self.assertTrue(ref["yielded"])

        r0, r1, r2, r3 = _format_a19_readouts(ref)
        readouts = a19.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], r0)
        self.assertEqual(readouts[1]["value"], r1)
        self.assertEqual(readouts[2]["value"], r2)
        self.assertEqual(readouts[3]["value"], r3)

        # Verify static SVG stage initial coordinates match default solver state
        svg = a19.LONGFORM_DATA["svg"]
        sway_px = min(48.0, ref["theta_mrad"] * 0.65)
        self.assertIn(f'id="tp-a19-post-l" x1="88.0" y1="170" x2="{_fmt_js_fixed(88.0 + sway_px, 1)}"', svg)
        self.assertIn(f'id="tp-a19-post-r" x1="256.0" y1="170" x2="{_fmt_js_fixed(256.0 + sway_px, 1)}"', svg)
        self.assertIn(">1.31 kN·m</text>", svg)
        self.assertIn(">31.64 mrad</text>", svg)
        self.assertIn(">24.8%</text>", svg)

        # Method A vs Method B return-mapping hysteresis loop integral across grid
        for vg in (22.0, 30.0, 36.0, 42.0, 48.0):
            for my in (0.60, 0.90, 1.15, 1.45):
                st = self.va.evaluate(vg, my)
                self.assertLess(st["eq_residual_knm"], 1e-12)
                if not st["split"]:
                    mb = self.va.return_mapping_loop_energy_j(st["theta_rad"], my)
                    self.assertAlmostEqual(mb["peak_m_tot_knm"], st["m_tot_knm"], delta=1e-6)
                    self.assertAlmostEqual(mb["ed_bay_j"], st["ed_bay_j"], delta=0.05)

        win = self.va.fuse_window_at_gust(42.0)
        self.assertTrue(win["nonempty"])
        self.assertTrue(win["upper_open"])
        self.assertAlmostEqual(win["my_min_knm"], 0.5211, delta=0.0001)
        self.assertAlmostEqual(win["my_max_sup_knm"], 1.5490, delta=0.0001)
        self.assertTrue(self.va.evaluate(42.0, win["my_min_knm"])["within_window"])
        self.assertTrue(self.va.evaluate(42.0, win["my_max_knm"])["within_window"])
        self.assertFalse(self.va.evaluate(42.0, win["my_max_sup_knm"])["within_window"])
        self.assertFalse(self.va.evaluate(42.0, win["my_min_knm"] - 1e-4)["within_window"])

        win_30 = self.va.fuse_window_at_gust(30.0)
        self.assertTrue(win_30["nonempty"])
        self.assertFalse(win_30["upper_open"])
        self.assertEqual(win_30["my_min_knm"], 0.20)
        self.assertEqual(win_30["my_max_knm"], 4.00)
        self.assertTrue(self.va.evaluate(30.0, 0.20)["within_window"])
        self.assertTrue(self.va.evaluate(30.0, 2.20)["within_window"])

        v_src = VERIFIER_A.read_text(encoding="utf-8")
        self.assertNotIn("24.4%", v_src)
        self.assertIn("24.85%", v_src)

    def test_negative_inputs_raise_value_error(self) -> None:
        with self.assertRaisesRegex(ValueError, r"gust_mps must be a finite real number"):
            self.va.evaluate(True, 1.15)
        with self.assertRaisesRegex(ValueError, r"yield_knm must be a finite real number"):
            self.va.evaluate(42.0, float("nan"))
        with self.assertRaisesRegex(ValueError, r"gust_mps must lie within \[5\.0, 85\.0\]"):
            self.va.evaluate(2.0, 1.15)
        with self.assertRaisesRegex(ValueError, r"gust_mps must lie within \[5\.0, 85\.0\]"):
            self.va.evaluate(95.0, 1.15)
        with self.assertRaisesRegex(ValueError, r"yield_knm must lie within \[0\.20, 4\.00\]"):
            self.va.evaluate(42.0, 0.05)
        with self.assertRaisesRegex(ValueError, r"yield_knm must lie within \[0\.20, 4\.00\]"):
            self.va.evaluate(42.0, 5.00)
        with self.assertRaisesRegex(ValueError, r"theta_amp must be non-negative"):
            self.va.return_mapping_loop_energy_j(-0.01, 1.15)
        with self.assertRaisesRegex(ValueError, r"defect must be one of"):
            self.va.evaluate(42.0, 1.15, defect="bad-defect")
        with self.assertRaisesRegex(ValueError, r"defect must be one of"):
            self.va.run_checks("bad-defect")

    def test_cli_verifier_and_all_planted_defects_under_python_O(self) -> None:
        ok = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER_A)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=35,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

        for flag in (
            ["--planted-defect"],
            ["--planted-defect", "bypass-split"],
            ["--planted-defect=omit-hardening-factor"],
            ["--planted-defect=unstabilized-loop"],
            ["--planted-defect=omit-frame-strain-energy"],
            ["--planted-defect=unknown"],
            ["--unknown-flag"],
        ):
            bad = subprocess.run(
                [sys.executable, "-O", "-X", "utf8", str(VERIFIER_A), *flag],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=35,
            )
            self.assertNotEqual(bad.returncode, 0, flag)

    def test_walkthrough_experiments_and_prose_numbers_in_en_and_es_mx(self) -> None:
        wt_en = a19.LONGFORM_DATA["walkthrough"]
        wt_es = a19.ES_TRANSLATION["walkthrough_es"]

        st_ref = self.va.evaluate(42.0, 1.15)
        st_rig = self.va.evaluate(42.0, 2.20)
        st_055 = self.va.evaluate(42.0, 0.55)
        st_050 = self.va.evaluate(42.0, 0.50)
        st_25 = self.va.evaluate(25.0, 1.15)
        st_36 = self.va.evaluate(36.0, 1.15)
        st_41 = self.va.evaluate(41.0, 1.15)
        st_52 = self.va.evaluate(52.0, 1.15)

        self.assertFalse(st_36["split"])
        self.assertFalse(st_41["split"])
        self.assertFalse(st_52["split"])
        self.assertAlmostEqual(st_ref["theta_mrad"], 31.64, delta=0.01)
        self.assertAlmostEqual(st_rig["theta_mrad"], 68.00, delta=0.01)
        self.assertAlmostEqual(st_rig["v_split_rigid_mps"], 40.30, delta=0.02)
        self.assertAlmostEqual(st_055["theta_mrad"], 49.16, delta=0.01)
        self.assertAlmostEqual(st_050["theta_mrad"], 50.62, delta=0.01)
        self.assertAlmostEqual(st_25["theta_mrad"], 5.13, delta=0.01)
        self.assertAlmostEqual(st_36["xi_eq_pct"], 16.8, delta=0.06)
        self.assertAlmostEqual(st_41["xi_eq_pct"], 24.86, delta=0.02)
        self.assertAlmostEqual(st_52["theta_mrad"], 66.39, delta=0.01)
        self.assertAlmostEqual(st_52["mj_knm"], 1.56, delta=0.01)
        self.assertAlmostEqual(st_52["xi_eq_pct"], 20.29, delta=0.02)

        for wt in (wt_en, wt_es):
            for tok in ("31.64 mrad", "82.3 mm", "381.5 J", "24.8%", "68.00 mrad", "176.8 mm"):
                self.assertIn(tok, wt[0])
            for tok in ("49.16 mrad", "50.62 mrad", "131.6 mm", "[0.5211, 1.5490)"):
                self.assertIn(tok, wt[1])
            for tok in ("5.13 mrad", "16.8%", "24.9%", "66.39 mrad", "1.56 kN·m", "20.3%"):
                self.assertIn(tok, wt[2])

        self.assertNotIn("test bench", a19.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertNotIn("banco de ensayo", a19.ES_TRANSLATION["act1_dropcap_es"].lower())
        self.assertIn("why_it_matters", a19.LONGFORM_DATA)
        self.assertLess(len(a19.LONGFORM_DATA["why_it_matters"].split()), 45)

    def test_node_es_module_full_grid_and_edge_solver_parity(self) -> None:
        pg_txt = PLAYGROUNDS_ARCH_JS.read_text(encoding="utf-8")
        self.assertIn("function a19(pg)", pg_txt)
        for bad in (".innerHTML", ".outerHTML", "insertAdjacentHTML", ".style."):
            self.assertNotIn(bad, pg_txt)

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        solvers_uri = SOLVERS_JS.resolve().as_uri()
        vg_steps = [15.0, 20.0, 25.0, 30.0, 34.0, 38.0, 40.0, 41.0, 42.0, 45.0, 48.0, 52.0, 54.0, 55.0]
        my_steps = [0.50, 0.55, 0.75, 0.95, 1.15, 1.35, 1.50, 1.55, 1.60, 1.85, 2.20, 2.40]
        grid_cases = [(v, m) for v in vg_steps for m in my_steps]
        edge_cases = [
            ("NaN", "NaN", 42.0, 1.15),
            ("Infinity", "Infinity", 55.0, 2.40),
            ("-Infinity", "-Infinity", 15.0, 0.50),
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
const liveBadge = new El('tp-a19-live-badge');
const nodes = {{
  'tp-arch-rise': new El('tp-arch-rise', '42'),
  'tp-arch-load': new El('tp-arch-load', '1.15'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
  'tp-a19-post-l': new El('tp-a19-post-l'),
  'tp-a19-post-r': new El('tp-a19-post-r'),
  'tp-a19-eave': new El('tp-a19-eave'),
  'tp-a19-node-tl': new El('tp-a19-node-tl'),
  'tp-a19-node-tr': new El('tp-a19-node-tr'),
  'tp-a19-frame-lbl': new El('tp-a19-frame-lbl'),
  'tp-a19-mj-bar': new El('tp-a19-mj-bar'),
  'tp-a19-drift-bar': new El('tp-a19-drift-bar'),
  'tp-a19-xi-bar': new El('tp-a19-xi-bar'),
  'tp-a19-mj-lbl': new El('tp-a19-mj-lbl'),
  'tp-a19-drift-lbl': new El('tp-a19-drift-lbl'),
  'tp-a19-xi-lbl': new El('tp-a19-xi-lbl'),
  'tp-a19-status-lbl': new El('tp-a19-status-lbl'),
}};
let docLang = 'en';
globalThis.window = {{ location: {{ pathname: '/architecture/a19/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? docLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a19' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a19' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  vLabel: nodes['tp-arch-rise-val'].textContent,
  mLabel: nodes['tp-arch-load-val'].textContent,
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
  postLx2: nodes['tp-a19-post-l'].getAttribute('x2'),
  postRx2: nodes['tp-a19-post-r'].getAttribute('x2'),
  nodeTlcx: nodes['tp-a19-node-tl'].getAttribute('cx'),
  nodeTrcx: nodes['tp-a19-node-tr'].getAttribute('cx'),
}});
const out = {{ init: snap(), rows: [], edges: [], esInline: '' }};
for (const [vVal, mVal] of {json.dumps(grid_cases)}) {{
  nodes['tp-arch-rise'].value = String(vVal);
  nodes['tp-arch-load'].value = String(mVal);
  nodes['tp-arch-rise'].listeners['input']();
  out.rows.push(snap());
}}
for (const [rawV, rawM] of {json.dumps([(e[0], e[1]) for e in edge_cases])}) {{
  nodes['tp-arch-rise'].value = rawV;
  nodes['tp-arch-load'].value = rawM;
  nodes['tp-arch-rise'].listeners['input']();
  out.edges.push(snap());
}}
docLang = 'es-MX';
nodes['tp-arch-rise'].value = '42';
nodes['tp-arch-load'].value = '1.15';
nodes['tp-arch-rise'].listeners['input']();
out.esInline = nodes['tp-inline-rise'].getAttribute('aria-valuetext');
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=35,
            check=True,
        )
        payload = json.loads(proc.stdout)
        init = payload["init"]
        self.assertEqual(init["r0"], a19.FOLIO["readouts"][0]["value"])
        self.assertEqual(init["r1"], a19.FOLIO["readouts"][1]["value"])
        self.assertEqual(init["r2"], a19.FOLIO["readouts"][2]["value"])
        self.assertEqual(init["r3"], a19.FOLIO["readouts"][3]["value"])
        self.assertEqual(init["alert"], "false")
        self.assertEqual(init["badge"], f"[LIVE A19] {a19.FOLIO['readouts'][0]['value']}")
        self.assertEqual(payload["esInline"], "Ráfaga Máxima de Viento = 42 m/s")

        self.assertEqual(len(payload["rows"]), len(grid_cases))
        for idx, (v_val, m_val) in enumerate(grid_cases):
            py = self.va.evaluate(v_val, m_val)
            r0, r1, r2, r3 = _format_a19_readouts(py)
            got = payload["rows"][idx]
            self.assertEqual(got["vLabel"], f"{_fmt_js_fixed(v_val, 0)} m/s")
            self.assertEqual(got["mLabel"], f"{_fmt_js_fixed(m_val, 2)} kN·m")
            self.assertEqual(got["r0"], r0, f"r0 mismatch at vg={v_val}, my={m_val}")
            self.assertEqual(got["r1"], r1, f"r1 mismatch at vg={v_val}, my={m_val}")
            self.assertEqual(got["r2"], r2, f"r2 mismatch at vg={v_val}, my={m_val}")
            self.assertEqual(got["r3"], r3, f"r3 mismatch at vg={v_val}, my={m_val}")
            self.assertEqual(got["alert"], "false" if py["within_window"] else "true")
            self.assertEqual(got["nodeTlcx"], got["postLx2"])
            self.assertEqual(got["nodeTrcx"], got["postRx2"])

        for idx, (_raw_v, _raw_m, exp_v, exp_m) in enumerate(edge_cases):
            py = self.va.evaluate(exp_v, exp_m)
            r0, r1, r2, r3 = _format_a19_readouts(py)
            got = payload["edges"][idx]
            self.assertEqual((got["r0"], got["r1"], got["r2"], got["r3"]), (r0, r1, r2, r3))

    def test_built_pages_skill_frontmatter_non_design_boundary_and_scite_cache(self) -> None:
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        s2019 = cache["scite:10.32604/jrm.2019.07647"]
        self.assertEqual(s2019["citing_publications"], a19.FOLIO["scite"]["citing_publications"])
        self.assertEqual(s2019["mentioning"], 61)
        self.assertEqual(s2019["contrasting"], 0)
        self.assertNotEqual(
            a19.FOLIO["scite"]["citing_publications"],
            a19.FOLIO["scite"]["supporting"] + a19.FOLIO["scite"]["mentioning"] + a19.FOLIO["scite"]["contrasting"],
        )

        en_txt = PAGES[0].read_text(encoding="utf-8")
        es_txt = PAGES[1].read_text(encoding="utf-8")
        sk_txt = SKILL_MD.read_text(encoding="utf-8")

        self.assertIn("not a structural, shelter, or wind-engineering design method", en_txt)
        self.assertIn("none of its assumed numbers may be used on a real building, shelter, or structure", en_txt)
        self.assertIn("no es un método de diseño estructural, de refugios ni de ingeniería de viento", es_txt)
        self.assertIn("ninguno de sus números supuestos puede usarse en una estructura, vivienda o refugio real", es_txt)
        self.assertIn("not a structural or wind design method", sk_txt)

        allowed_dois = {
            "10.32604/jrm.2019.07647",
            "10.1016/j.engstruct.2021.112496",
            "10.3390/buildings12020240",
            "10.1098/rsif.2021.0913",
            "10.3390/buildings14041126",
            "10.1162/qss_a_00146",
        }
        for page_name, html_txt in (("en", en_txt), ("es-mx", es_txt)):
            doi_hrefs = re.findall(r'href="https://doi\.org/([^"]+)"', html_txt)
            scite_hrefs = re.findall(r'href="https://scite\.ai/reports/([^"]+)"', html_txt)
            self.assertGreaterEqual(len(doi_hrefs), 6, page_name)
            for d in doi_hrefs:
                self.assertIn(d.lower(), allowed_dois, f"Unexpected DOI href in {page_name}: {d!r}")
            for s in scite_hrefs:
                self.assertIn(s.lower(), allowed_dois, f"Unexpected Scite href in {page_name}: {s!r}")

        fm = sk_txt.split("---", 2)[1]
        for line in fm.splitlines():
            if line.startswith("description:"):
                desc_body = line.split("description:", 1)[1].strip()
                self.assertNotIn(": ", desc_body)

    def test_playground_a19_runtime_parity_post_yield_split_and_toggle_sync(self) -> None:
        from tools.folios.seo_copy import PILLAR_SEO

        self.assertIn("Nineteen interactive essays on architecture", PILLAR_SEO["architecture"][1])
        self.assertIn("Diecinueve ensayos interactivos de arquitectura", PILLAR_SEO["architecture"][3])

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        pg_uri = PLAYGROUNDS_ARCH_JS.resolve().as_uri()
        harness = f"""
const {{ PLAYGROUNDS }} = await import({json.dumps(pg_uri)});
let toggleVal = null;
const ranges = [];
let keyHandler = null;
let loopFn = null;
let lastInsightEn = '';
const lineToPts = [];
const c2d = {{
  save() {{}},
  restore() {{}},
  beginPath() {{ lineToPts.length = 0; }},
  moveTo(x, y) {{ lineToPts.push(['M', x, y]); }},
  lineTo(x, y) {{ lineToPts.push(['L', x, y]); }},
  closePath() {{}},
  stroke() {{}},
  fill() {{}},
}};
const mockPg = {{
  W: 760,
  H: 400,
  c2d,
  pal: {{ bg: '#fff', card: '#fff', ink: '#111', slate: '#555', rule: '#ccc', ruleStrong: '#999', prussian: '#147', sienna: '#952', verdigris: '#175', minium: '#b22' }},
  L: (en) => en,
  reducedMotion: () => true,
  clear() {{}},
  line() {{}},
  circle() {{}},
  roundRect() {{}},
  arrow() {{}},
  text() {{}},
  pill() {{}},
  setInsight(en) {{ lastInsightEn = en; }},
  addToggleGroup(cfg) {{
    toggleVal = cfg.value;
    return {{ setValue(v) {{ toggleVal = v; }}, trigger: cfg.onChange }};
  }},
  addRange(cfg) {{
    const ctrl = {{ val: cfg.value, onInput: cfg.onInput, setValue(v) {{ this.val = v; }} }};
    ranges.push(ctrl);
    return ctrl;
  }},
  onPointer() {{}},
  onKey(fn) {{ keyHandler = fn; }},
  startLoop(fn) {{ loopFn = fn; }},
}};
PLAYGROUNDS.a19(mockPg);
const out = {{ initInsight: lastInsightEn, initToggle: toggleVal }};
// Drag yield slider to off-preset 1.40 -> toggle must move to 'custom'
ranges[1].onInput(1.40);
out.customToggle = toggleVal;
out.customInsight = lastInsightEn;
// Drag yield slider to 2.20 -> toggle must sync to 'rigid', pre-yield split (4 vertices: M + 3 L)
ranges[1].onInput(2.20);
loopFn(0.016, 0.0);
out.rigidToggle = toggleVal;
out.preYieldVertices = lineToPts.length;
// Post-yield hardening split: yield = 1.15, gust = 55 m/s -> 5 vertices (M + yield corner + split top + drop + theta)
ranges[1].onInput(1.15);
ranges[0].onInput(55);
loopFn(0.016, 0.0);
out.wovenToggle = toggleVal;
out.postYieldVertices = lineToPts.length;
// ArrowUp from 1.15 -> 1.20 -> toggle moves to 'custom'
keyHandler({{ key: 'ArrowUp', ctrlKey: false, metaKey: false, altKey: false }});
out.afterArrowUpToggle = toggleVal;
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
        res = json.loads(proc.stdout)
        self.assertEqual(res["initToggle"], "woven")
        self.assertIn("31.6 mrad", res["initInsight"])
        self.assertIn("382 J/cycle", res["initInsight"])
        self.assertEqual(res["customToggle"], "custom")
        self.assertEqual(res["rigidToggle"], "rigid")
        self.assertEqual(res["preYieldVertices"], 4)
        self.assertEqual(res["wovenToggle"], "woven")
        self.assertEqual(res["postYieldVertices"], 5)
        self.assertEqual(res["afterArrowUpToggle"], "custom")

    def test_a19_headline_support_grounding_in_both_languages(self) -> None:
        from tests.test_headlines import quoted_in, support_zones
        from tools.folios.headlines import supports

        for lang, prefix in (("en", ""), ("es", "es-mx/")):
            zones = support_zones("a19", prefix)
            for quote in supports("a19", lang):
                self.assertTrue(
                    any(quoted_in(quote, z) for z in zones),
                    f"a19 {lang} support quote missing or negated: {quote!r}",
                )


if __name__ == "__main__":
    unittest.main()
