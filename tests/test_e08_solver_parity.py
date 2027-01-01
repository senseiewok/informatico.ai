#!/usr/bin/env python3
"""Solver parity, Peck-Mair Gaussian Simpson O(h^4) quadrature, inflection slope calculus,
playground parity, planted-defect, safety-boundary, and bilingual contraction tests for Folio E.08."""
from __future__ import annotations

import html.parser
import importlib.util
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.engineering import e08 as e08_folio  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402
from folios.plate_alts import PLATE_ALTS  # noqa: E402
from folios.seo_copy import FOLIO_SEO  # noqa: E402

VERIFIER = ROOT / "skills" / "engineering" / "e08" / "verify_e08_peck_mair_tbm.py"
SKILL_MD = ROOT / "skills" / "engineering" / "e08" / "SKILL.md"
SOLVERS_MJS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_ENG_MJS = ROOT / "src" / "modules" / "playgrounds-engineering.mjs"
EN_HTML = ROOT / "src" / "engineering" / "e08" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "engineering" / "e08" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e08_peck_mair_tbm", VERIFIER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load verifier at {VERIFIER}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _ParagraphWordCounter(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._buf: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "p":
            self._depth += 1
            if self._depth == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "p" and self._depth > 0:
            self._depth -= 1
            if self._depth == 0:
                txt = " ".join("".join(self._buf).split())
                if txt:
                    self.paragraphs.append(txt)

    def handle_data(self, data: str) -> None:
        if self._depth > 0:
            self._buf.append(data)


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


class E08SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redating(self) -> None:
        self.assertEqual(e08_folio.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(e08_folio.FOLIO["date_published"], "2026-11-02")
        self.assertEqual(e08_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(
            e08_folio.FOLIO["primary_kernel"],
            "skills/engineering/e08/verify_e08_peck_mair_tbm.py",
        )

    def test_peck_mair_gaussian_conservation_simpson_oh4_and_crossover(self) -> None:
        d0 = self.v.evaluate_e08_state(210.0, 0.75)
        exact_area = 0.25 * math.pi * 9.8 * 9.8
        exact_vs = 0.0075 * exact_area
        exact_smax_mm = 1000.0 * exact_vs / (math.sqrt(2.0 * math.pi) * 12.0)
        exact_beta = math.exp(-0.5) * (exact_smax_mm / 1000.0) / 12.0

        self.assertAlmostEqual(self.v.tunnel_area_m2(9.8), exact_area, places=12)
        self.assertAlmostEqual(d0["inflection_i_m"], 12.0, places=12)
        self.assertAlmostEqual(d0["trough_volume_m3_per_m"], exact_vs, places=12)
        self.assertAlmostEqual(d0["s_max_mm"], exact_smax_mm, places=12)
        self.assertAlmostEqual(d0["beta_max"], exact_beta, places=15)
        self.assertAlmostEqual(d0["inv_beta"], 1.0 / exact_beta, places=9)
        self.assertTrue(d0["inside"])
        self.assertEqual(
            tuple(r["value"] for r in e08_folio.FOLIO["readouts"]),
            d0["readouts"],
        )

        # Full-line conservation & Simpson O(h^4) 16x step-halving on [0, i]
        full_simp = self.v.simpson_integrate_settlement_m3_per_m(0.75, -96.0, 96.0, 400)
        self.assertAlmostEqual(full_simp, exact_vs, places=13)
        half_sigma = 0.5 * exact_vs * math.erf(1.0 / math.sqrt(2.0))
        s20 = self.v.simpson_integrate_settlement_m3_per_m(0.75, 0.0, 12.0, 20)
        s40 = self.v.simpson_integrate_settlement_m3_per_m(0.75, 0.0, 12.0, 40)
        self.assertAlmostEqual(s40, half_sigma, delta=1e-9)
        self.assertAlmostEqual(abs(s20 - half_sigma) / abs(s40 - half_sigma), 16.0, delta=0.2)

        # Crossover V_L_crit ≈ 1.5779% and boundary-rounding guard
        vl_crit = self.v.critical_volume_loss_pct()
        self.assertAlmostEqual(vl_crit, 1.577929, places=5)
        d_155 = self.v.evaluate_e08_state(210.0, 1.55)
        d_157 = self.v.evaluate_e08_state(210.0, 1.57)
        d_158 = self.v.evaluate_e08_state(210.0, 1.58)
        d_160 = self.v.evaluate_e08_state(210.0, 1.60)
        self.assertTrue(d_155["inside"])
        self.assertEqual(d_155["inv_beta_denom"], "510")
        self.assertTrue(d_157["inside"])
        self.assertEqual(d_157["inv_beta_denom"], "503")
        self.assertFalse(d_158["inside"])
        self.assertEqual(d_158["inv_beta_denom"], "499")
        self.assertFalse(d_160["inside"])
        self.assertEqual(d_160["inv_beta_denom"], "490")

    def test_strict_input_validation_and_opt_safe_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, r"p_face_kpa must be a finite real number"):
            self.v.evaluate_e08_state(True, 0.75)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"p_face_kpa must be a finite real number"):
            self.v.evaluate_e08_state(math.nan, 0.75)
        with self.assertRaisesRegex(ValueError, r"vl_pct must be a finite real number"):
            self.v.evaluate_e08_state(210.0, math.inf)
        with self.assertRaisesRegex(ValueError, r"p_face_kpa must lie in \[80\.0, 360\.0\]"):
            self.v.evaluate_e08_state(75.0, 0.75)
        with self.assertRaisesRegex(ValueError, r"p_face_kpa must lie in \[80\.0, 360\.0\]"):
            self.v.evaluate_e08_state(365.0, 0.75)
        with self.assertRaisesRegex(ValueError, r"vl_pct must lie in \[0\.2, 2\.5\]"):
            self.v.evaluate_e08_state(210.0, 0.15)
        with self.assertRaisesRegex(ValueError, r"vl_pct must lie in \[0\.2, 2\.5\]"):
            self.v.evaluate_e08_state(210.0, 2.60)
        with self.assertRaisesRegex(ValueError, r"diameter_m must be strictly positive"):
            self.v.tunnel_area_m2(0.0)
        with self.assertRaisesRegex(ValueError, r"inflection_i_m must be strictly positive"):
            self.v.peck_mair_smax_m(0.75, 9.8, -1.0)
        with self.assertRaisesRegex(ValueError, r"panels must be an even integer >= 4"):
            self.v.simpson_integrate_settlement_m3_per_m(0.75, 0.0, 12.0, 5)
        with self.assertRaisesRegex(ValueError, r"require y_min_m < y_max_m"):
            self.v.simpson_integrate_settlement_m3_per_m(0.75, 12.0, 0.0, 10)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")

        opt_proc = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_proc.returncode, 0)
        self.assertEqual(json.loads(opt_proc.stdout)["status"], "FAIL")

    def test_playground_e08_matches_peck_mair_equations_and_drops_safe_wording(self) -> None:
        pg_src = PLAYGROUNDS_ENG_MJS.read_text(encoding="utf-8")
        e08_pg = pg_src[pg_src.index("function e08(pg)"): pg_src.index("function e09(pg)")]
        self.assertNotIn(".innerHTML", e08_pg)
        self.assertNotIn(".style.", e08_pg)
        self.assertNotIn("SAFE", e08_pg)
        self.assertNotIn("vl * 12.5", e08_pg)
        self.assertNotIn("12000 /", e08_pg)
        self.assertIn("Math.exp(-0.5)", e08_pg)

        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available")
        cmd_prefix, env = found

        harness = f"""
const insights = [];
const pills = [];
let toggleChange = null;
const mockPg = {{
  pal: {{ slate: '#555', sienna: '#941', bg: '#fff', verdigris: '#086', minium: '#b31', ruleStrong: '#888', card: '#faf', ink: '#111', prussian: '#147', deep: '#eee' }},
  c2d: {{ save() {{}}, restore() {{}}, beginPath() {{}}, moveTo() {{}}, lineTo() {{}}, closePath() {{}}, fill() {{}}, stroke() {{}}, fillRect() {{}}, translate() {{}}, rotate() {{}} }},
  L: (en, es) => `${{en}} || ${{es}}`,
  setInsight: (en, es) => insights.push({{ en, es }}),
  addToggleGroup: (cfg) => {{ toggleChange = cfg.onChange; }},
  addRange: () => ({{ setValue() {{}} }}),
  addButton: () => {{}},
  clear() {{}},
  text() {{}},
  line() {{}},
  roundRect() {{}},
  circle() {{}},
  arrow() {{}},
  pill: (txt) => pills.push(txt),
  startLoop: (cb) => {{
    cb(0);
    toggleChange('low');
    cb(0);
  }},
}};
const {{ PLAYGROUNDS }} = await import({json.dumps(PLAYGROUNDS_ENG_MJS.resolve().as_uri())});
PLAYGROUNDS.e08(mockPg);
console.log(JSON.stringify({{ insights, pills }}));
"""
        proc = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Playground harness failed:\n{proc.stderr}")
        out = json.loads(proc.stdout.strip().splitlines()[-1])
        self.assertIn("18.8 mm", out["insights"][0]["en"])
        self.assertIn("1/1,050", out["insights"][0]["en"])
        self.assertNotIn("over the face", out["insights"][0]["en"])
        self.assertIn("50.2 mm", out["insights"][-1]["en"])
        self.assertIn("1/390", out["insights"][-1]["en"])
        self.assertIn("PEAK DIP: 18.8 mm (SLOPE 1/1,050)", out["pills"][0])
        self.assertIn("WITHIN MODEL (β ≤ 1/500)", out["pills"][1])
        self.assertIn("PEAK DIP: 50.2 mm (SLOPE 1/390)", out["pills"][2])
        self.assertIn("OUTSIDE MODEL (β > 1/500)", out["pills"][3])

    def test_node_js_solver_matches_python_verifier_across_grid_clamps_and_bilingual_toggle(self) -> None:
        js_src = SOLVERS_MJS.read_text(encoding="utf-8")
        e08_block = js_src[js_src.index('if (slug === "e08")'): js_src.index('if (slug === "e09")')]
        self.assertNotIn(".innerHTML", e08_block)
        self.assertNotIn(".style.", e08_block)
        self.assertIn('active === "e08"', js_src)
        self.assertIn('"e08"', js_src[js_src.index("const initEngSlug"): js_src.index("const initEngSlug") + 220])

        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available")
        cmd_prefix, env = found

        ids = [
            "tp-eng-phi", "tp-eng-radius", "tp-eng-phi-val", "tp-eng-radius-val",
            "tp-inline-phi", "tp-readout-kappa", "tp-readout-deff", "tp-readout-eng-r2",
            "tp-readout-perc-box", "tp-readout-perc", "tp-e08-trough-path", "tp-e08-center-dot",
            "tp-e08-smax-text", "tp-e08-tbm-text", "tp-e08-svg-title",
        ]
        grid_cases = [
            (round(80.0 + 40.0 * i, 1), round(0.20 + 0.25 * j, 2))
            for i in range(8)
            for j in range(10)
        ] + [
            (210.0, 0.75),
            (210.0, 1.55),
            (210.0, 1.57),
            (210.0, 1.577),
            (210.0, 1.57792),
            (210.0, 1.57794),
            (210.0, 1.578),
            (210.0, 1.58),
            (210.0, 1.60),
            (210.0, 2.00),
            (210.0, 2.50),
        ]

        harness = f"""
class El {{
  constructor(id) {{
    this.id = id;
    this.value = '';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  dispatch(ev) {{
    for (const fn of (this.listeners[ev] || [])) fn();
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const activeObservers = new Set();
globalThis.MutationObserver = class {{
  constructor(cb) {{ this.cb = cb; this.connected = false; }}
  observe() {{ this.connected = true; activeObservers.add(this); }}
  disconnect() {{ this.connected = false; activeObservers.delete(this); }}
}};
const langListeners = new Set();
const winObj = {{
  location: {{ pathname: '/engineering/e08/' }},
  addEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.add(fn); }},
  removeEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.delete(fn); }},
}};
globalThis.window = winObj;
const sharedDocEl = new El('html');
sharedDocEl.nodeType = 1;
const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_MJS.resolve().as_uri())});

async function runSuite(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['tp-eng-phi'].value = '210.0';
  nodes['tp-eng-radius'].value = '0.75';
  const badge = new El('badge');
  badge.attrs['data-svg-live-telemetry'] = 'true';
  sharedDocEl.setAttribute('lang', lang);

  // Mount stale folio first to verify listener/observer cleanup on re-mount
  let currentSlug = 'e01';
  const staleNodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  staleNodes['tp-eng-phi'].value = '0.72';
  staleNodes['tp-eng-radius'].value = '12.0';
  globalThis.document = {{
    documentElement: sharedDocEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? currentSlug : null) }},
    addEventListener() {{}},
    getElementById: (id) => staleNodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => currentSlug }};
      if (sel.includes('data-svg-live-telemetry') || sel.includes('tp-plate-live-badge')) return badge;
      if (sel.startsWith('#')) return staleNodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: (sel) => (sel.includes('input[type="range"]') ? [staleNodes['tp-eng-phi'], staleNodes['tp-eng-radius']] : []),
  }};
  initPlateSolvers(globalThis.document);

  currentSlug = 'e08';
  globalThis.document = {{
    documentElement: sharedDocEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? currentSlug : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => currentSlug }};
      if (sel.includes('data-svg-live-telemetry') || sel.includes('tp-plate-live-badge')) return badge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: (sel) => (sel.includes('input[type="range"]') ? [nodes['tp-eng-phi'], nodes['tp-eng-radius']] : []),
  }};
  initPlateSolvers(globalThis.document);

  const snap = () => ({{
    phi_label: nodes['tp-eng-phi-val'].textContent,
    rad_label: nodes['tp-eng-radius-val'].textContent,
    inline_phi: nodes['tp-inline-phi'].textContent,
    aria_now: nodes['tp-inline-phi'].getAttribute('aria-valuenow'),
    aria_text: nodes['tp-inline-phi'].getAttribute('aria-valuetext'),
    readouts: [
      nodes['tp-readout-kappa'].textContent,
      nodes['tp-readout-deff'].textContent,
      nodes['tp-readout-eng-r2'].textContent,
      nodes['tp-readout-perc'].textContent,
    ],
    alert: nodes['tp-readout-perc-box'].getAttribute('data-alert'),
    trough_d: nodes['tp-e08-trough-path'].getAttribute('d'),
    dot_cy: nodes['tp-e08-center-dot'].getAttribute('cy'),
    svg_smax: nodes['tp-e08-smax-text'].textContent,
    svg_tbm: nodes['tp-e08-tbm-text'].textContent,
    svg_title: nodes['tp-e08-svg-title'].textContent,
    badge: badge.textContent,
  }});
  const boot = snap();
  const evalPair = (v0, v1, useS1 = false) => {{
    nodes['tp-eng-phi'].value = String(v0);
    nodes['tp-eng-radius'].value = String(v1);
    if (useS1) nodes['tp-eng-radius'].dispatch('input');
    else nodes['tp-eng-phi'].dispatch('input');
    return snap();
  }};
  const grid = {json.dumps(grid_cases)}.map(([pf, vl], idx) => evalPair(pf, vl, idx % 2 === 1));
  const clamps = {{
    nan_both: evalPair('NaN', 'bad'),
    below_min: evalPair(10.0, 0.01),
    above_max: evalPair(900.0, 9.5, true),
  }};
  evalPair(210.0, 0.75);
  sharedDocEl.setAttribute('lang', lang === 'en' ? 'es-MX' : 'en');
  for (const obs of [...activeObservers]) obs.cb();
  const toggled = snap();
  sharedDocEl.setAttribute('lang', lang);
  for (const fn of [...langListeners]) fn();
  const eventBack = snap();
  return {{ boot, grid, clamps, toggled, eventBack, listenerCount: langListeners.size, observerCount: activeObservers.size }};
}}
const out = {{ en: await runSuite('en'), es: await runSuite('es-MX') }};
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Node harness failed:\n{proc.stderr}")
        payload = json.loads(proc.stdout.strip().splitlines()[-1])

        ref0 = self.v.evaluate_e08_state(210.0, 0.75)
        self.assertEqual(tuple(payload["en"]["boot"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["es"]["boot"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggled"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]["readouts"]), ref0["readouts"])
        self.assertEqual(payload["en"]["boot"]["trough_d"], ref0["trough_path_d"])
        self.assertEqual(payload["en"]["boot"]["dot_cy"], ref0["center_dot_cy"])
        self.assertEqual(payload["en"]["boot"]["svg_smax"], ref0["svg_smax_en"])
        self.assertEqual(payload["es"]["boot"]["svg_smax"], ref0["svg_smax_es"])
        self.assertEqual(payload["en"]["boot"]["svg_tbm"], ref0["svg_tbm_en"])
        self.assertEqual(payload["es"]["boot"]["svg_tbm"], ref0["svg_tbm_es"])
        self.assertEqual(
            payload["en"]["boot"]["aria_text"],
            "Assumed TBM face support pressure P_face equals 210.0 kilopascals",
        )
        self.assertEqual(
            payload["es"]["boot"]["aria_text"],
            "Presión supuesta de soporte del frente P_face igual a 210.0 kilopascales",
        )
        self.assertIn("Cubeta gaussiana superficial ilustrativa de Peck–Mair", payload["es"]["boot"]["svg_title"])
        self.assertIn("Illustrative Peck–Mair Gaussian surface settlement trough", payload["en"]["boot"]["svg_title"])
        self.assertEqual(payload["en"]["listenerCount"], 1)
        self.assertEqual(payload["en"]["observerCount"], 1)
        self.assertEqual(tuple(payload["en"]["eventBack"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["es"]["eventBack"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(payload["en"]["boot"]["alert"], "false")
        self.assertIn("[LIVE E08] Centerline Settlement (S_max):", payload["en"]["boot"]["badge"])
        self.assertIn("[LIVE E08] Asentamiento máximo (S_max):", payload["es"]["boot"]["badge"])

        ref_min = self.v.evaluate_e08_state(80.0, 0.20)
        ref_max = self.v.evaluate_e08_state(360.0, 2.50)
        self.assertEqual(tuple(payload["en"]["clamps"]["nan_both"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["en"]["clamps"]["below_min"]["readouts"]), ref_min["readouts"])
        self.assertEqual(tuple(payload["en"]["clamps"]["above_max"]["readouts"]), ref_max["readouts"])

        for (pf_val, vl_val), row_en, row_es in zip(grid_cases, payload["en"]["grid"], payload["es"]["grid"]):
            py_ref = self.v.evaluate_e08_state(pf_val, vl_val)
            self.assertEqual(tuple(row_en["readouts"]), py_ref["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_ref["readouts_es"])
            self.assertEqual(row_en["trough_d"], py_ref["trough_path_d"])
            self.assertEqual(row_en["dot_cy"], py_ref["center_dot_cy"])
            self.assertEqual(row_en["svg_tbm"], py_ref["svg_tbm_en"])
            self.assertEqual(row_es["svg_tbm"], py_ref["svg_tbm_es"])
            self.assertEqual(row_en["alert"], "false" if py_ref["inside"] else "true")
            m_denom = re.search(r"1\s*/\s*([0-9,]+(?:\.[0-9]+)?)\s*\(([≤>])\s*1/500", row_en["readouts"][2])
            self.assertIsNotNone(m_denom, row_en["readouts"][2])
            denom_num = float(m_denom.group(1).replace(",", ""))
            if py_ref["inside"]:
                self.assertEqual(m_denom.group(2), "≤")
                self.assertGreaterEqual(denom_num, 500.0, f"({pf_val}, {vl_val}): {row_en['readouts'][2]}")
            else:
                self.assertEqual(m_denom.group(2), ">")
                self.assertLess(denom_num, 500.0, f"({pf_val}, {vl_val}): {row_en['readouts'][2]}")

    def test_built_html_skill_scite_boundaries_and_contraction(self) -> None:
        self.assertIn(HEADLINES["e08"]["support_en"], e08_folio.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["e08"]["support_es"], e08_folio.ES_TRANSLATION["plain_es"])
        self.assertEqual(e08_folio.PLATE_CAPTION["alt"], PLATE_ALTS["e08"])
        self.assertLessEqual(len(e08_folio.PLATE_CAPTION["alt"]), 125)
        self.assertLessEqual(len(e08_folio.PLATE_CAPTION["alt_es"]), 125)

        scite = e08_folio.FOLIO["scite"]
        self.assertEqual(scite["fetched_on"], "2026-12-29")
        self.assertEqual(scite["citing_publications"], 626)
        self.assertEqual(scite["supporting"] + scite["mentioning"] + scite["contrasting"] + scite["unclassified"], scite["total_smart_citations"])
        self.assertNotEqual(scite["citing_publications"], scite["total_smart_citations"])

        self.assertTrue(SKILL_MD.is_file(), f"Missing {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("## Check it yourself", skill_txt)
        self.assertIn("verify_e08_peck_mair_tbm.py", skill_txt)
        self.assertIn("not a geotechnical, tunneling, or structural design method", skill_txt.lower())
        self.assertIn("none of its numbers may be used on a real tunnel or structure", skill_txt.lower())

        e08_src = (ROOT / "tools" / "folios" / "engineering" / "e08.py").read_text(encoding="utf-8")
        for forbidden in (
            "continuum_verify.py",
            "Gemini 4 Argon",
            "design-study",
            "design study",
            "estudio de diseño",
            "design sketch",
            "screening",
            "typically",
            "often",
            "0.565 m",
            "V_L <= 1.58%",
            "V_L ≤ 1.58%",
            "a 18.8 mm",
        ):
            self.assertNotIn(forbidden.lower(), e08_src.lower())

        ver_src = VERIFIER.read_text(encoding="utf-8")
        self.assertNotIn("1051.84", ver_src)
        self.assertNotIn("1.5781", ver_src)
        self.assertIn("exact_hog_curv", ver_src)

        t_en, d_en, t_es, d_es = FOLIO_SEO["e08"]
        self.assertTrue(20 <= len(t_en) <= 70)
        self.assertTrue(20 <= len(t_es) <= 70)
        self.assertTrue(110 <= len(d_en) <= 158)
        self.assertTrue(110 <= len(d_es) <= 158)
        self.assertIn("not a design method", d_en.lower())
        self.assertIn("no método de diseño", d_es.lower())

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIn("not a geotechnical or structural design method", en_txt.lower())
        self.assertIn("no un método de diseño geotécnico ni estructural", es_txt.lower())
        self.assertIn('id="tp-e08-svg-title"', en_txt)
        self.assertIn('id="tp-e08-trough-path"', en_txt)
        self.assertIn('id="tp-e08-center-dot"', en_txt)
        self.assertIn('id="tp-e08-smax-text"', en_txt)
        self.assertIn('id="tp-e08-tbm-text"', en_txt)
        self.assertIn("Asentamiento máximo central (modelo, S_max)", es_txt)

        # Contraction vs pre-run baselines (EN: 2669 HTMLParser / 3585 regex; ES: 3082 HTMLParser / 3998 regex)
        en_c = _ParagraphWordCounter()
        en_c.feed(en_txt)
        es_c = _ParagraphWordCounter()
        es_c.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_c.paragraphs)
        es_words = sum(len(p.split()) for p in es_c.paragraphs)

        self.assertLess(en_words, 2669, f"EN <p> words {en_words} not shorter than 2669 baseline")
        self.assertLess(es_words, 3082, f"ES <p> words {es_words} not shorter than 3082 baseline")

        en_re_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_txt, re.S)
        es_re_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_txt, re.S)
        en_re_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_re_paras)
        es_re_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_re_paras)
        self.assertGreaterEqual(en_re_words, 2700, f"EN regex words {en_re_words} < 2700")
        self.assertLess(en_re_words, 3585, f"EN regex words {en_re_words} not shorter than 3585")
        self.assertGreaterEqual(es_re_words, 2700, f"ES regex words {es_re_words} < 2700")
        self.assertLess(es_re_words, 3998, f"ES regex words {es_re_words} not shorter than 3998")

        declared_wc = int(e08_folio.FOLIO["word_count"].lstrip("~").split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs actual {en_words}")
        self.assertGreaterEqual(len(en_c.paragraphs), 52)
        self.assertGreaterEqual(len(es_c.paragraphs), 52)


if __name__ == "__main__":
    unittest.main()
