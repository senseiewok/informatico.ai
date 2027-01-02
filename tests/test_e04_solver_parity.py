#!/usr/bin/env python3
"""Solver parity, finite-volume counter-current BVP, Biot resistance, planted-defect,
safety-boundary, and bilingual contraction tests for Engineering Folio E.04."""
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

from folios.engineering import e04 as e04_folio  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402

VERIFIER = ROOT / "skills" / "engineering" / "e04" / "verify_e04_enthalpy_ntu.py"
SKILL_MD = ROOT / "skills" / "engineering" / "e04" / "SKILL.md"
SOLVERS_MJS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "engineering" / "e04" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "engineering" / "e04" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e04_enthalpy_ntu", VERIFIER)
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


class E04SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redating(self) -> None:
        self.assertEqual(e04_folio.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(e04_folio.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(e04_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(
            e04_folio.FOLIO["primary_kernel"],
            "skills/engineering/e04/verify_e04_enthalpy_ntu.py",
        )

    def test_thermodynamic_limits_finite_volume_bvp_biot_and_readouts(self) -> None:
        d0 = self.v.evaluate_e04_state(7.5, 3.85)
        self.assertAlmostEqual(d0["eps_s"], 7.5 / 8.5, places=12)
        self.assertAlmostEqual(d0["eps_l"], 3.85 / 4.85, places=12)
        self.assertAlmostEqual(d0["t_frost_c"], -12.5, places=12)
        self.assertEqual(
            tuple(r["value"] for r in e04_folio.FOLIO["readouts"]),
            d0["readouts"],
        )

        # Walkthrough Experiment 1 (NTU_s = 4.2) and Experiment 2 (NTU_m = 2.83)
        w1 = self.v.evaluate_e04_state(4.2, 3.85)
        self.assertAlmostEqual(w1["eps_s"] * 100.0, 80.769231, places=5)
        self.assertAlmostEqual(w1["eps_par_s"] * 100.0, 49.988757, places=5)

        w2 = self.v.evaluate_e04_state(7.5, 2.83)
        self.assertAlmostEqual(w2["eps_l"] * 100.0, 73.890339, places=5)
        self.assertAlmostEqual(w2["t_frost_c"], -3.0 - 9.5 * (2.83 / 3.83) / (3.85 / 4.85), places=12)
        self.assertAlmostEqual(w2["t_frost_c"], -11.842850, places=5)

        # Independent 2-basis midpoint finite-volume BVP check (C_r = 1.0 and curved C_r = 0.50)
        fv1 = self.v.solve_counterflow_bvp_finite_volume(7.5, 1.0, cells=400)
        self.assertAlmostEqual(fv1["effectiveness"], 7.5 / 8.5, places=11)
        self.assertLess(fv1["energy_balance_residual"], 1e-12)
        self.assertLess(fv1["t_c_in_residual"], 1e-12)

        fv_c05_100 = self.v.solve_counterflow_bvp_finite_volume(4.2, 0.50, cells=100)
        fv_c05_200 = self.v.solve_counterflow_bvp_finite_volume(4.2, 0.50, cells=200)
        exact_c05 = self.v.counterflow_effectiveness_general(4.2, 0.50)
        err100 = abs(fv_c05_100["effectiveness"] - exact_c05)
        err200 = abs(fv_c05_200["effectiveness"] - exact_c05)
        self.assertAlmostEqual(err100 / err200, 4.0, delta=0.1)

        fv_par = self.v.solve_parallel_ivp_finite_volume(7.5, 1.0, cells=400)
        self.assertAlmostEqual(fv_par, d0["eps_par_s"], delta=5e-5)

        # Series membrane Biot identity 1/U_m = 2/h_m + delta_m/D_w = (2 + Bi_m)/h_m
        m_res = self.v.membrane_series_conductance(0.026, 25.0e-6, 2.5e-6)
        self.assertAlmostEqual(m_res["bi_m"], 0.26, places=12)
        self.assertLess(m_res["identity_residual"], 1e-12)
        self.assertAlmostEqual(m_res["membrane_resistance_share"], 0.26 / 2.26, places=12)
        m_dot_ref = (1.20 * m_res["u_m"] * 20.0) / 3.85
        self.assertAlmostEqual(
            self.v.latent_ntu_dimensionless(m_res["u_m"], 20.0, m_dot_ref, 1.20),
            3.85,
            places=12,
        )

    def test_strict_input_validation_and_opt_safe_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, r"ntu_s must be a finite real number"):
            self.v.evaluate_e04_state(True, 3.85)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"ntu_s must be a finite real number"):
            self.v.evaluate_e04_state(math.nan, 3.85)
        with self.assertRaisesRegex(ValueError, r"ntu_m must be a finite real number"):
            self.v.evaluate_e04_state(7.5, math.inf)
        with self.assertRaisesRegex(ValueError, r"ntu_s must lie in \[1\.0, 12\.0\]"):
            self.v.evaluate_e04_state(0.8, 3.85)
        with self.assertRaisesRegex(ValueError, r"ntu_s must lie in \[1\.0, 12\.0\]"):
            self.v.evaluate_e04_state(12.5, 3.85)
        with self.assertRaisesRegex(ValueError, r"ntu_m must lie in \[0\.5, 8\.0\]"):
            self.v.evaluate_e04_state(7.5, 0.4)
        with self.assertRaisesRegex(ValueError, r"ntu must be non-negative"):
            self.v.counterflow_effectiveness_balanced(-0.1)
        with self.assertRaisesRegex(ValueError, r"c_r must be non-negative"):
            self.v.counterflow_effectiveness_general(2.0, -0.5)
        with self.assertRaisesRegex(ValueError, r"c_r = C_min / C_max must lie in \(0, 1\]"):
            self.v.solve_counterflow_bvp_finite_volume(4.0, 2.0, cells=40)
        with self.assertRaisesRegex(ValueError, r"c_r = C_min / C_max must lie in \(0, 1\]"):
            self.v.solve_parallel_ivp_finite_volume(4.0, 2.0, cells=40)
        with self.assertRaisesRegex(ValueError, r"cells must be an integer >= 4"):
            self.v.solve_counterflow_bvp_finite_volume(4.0, 1.0, cells=2)
        with self.assertRaisesRegex(ValueError, r"strictly positive"):
            self.v.membrane_series_conductance(0.0, 25e-6, 2.5e-6)
        with self.assertRaisesRegex(ValueError, r"must be positive"):
            self.v.latent_ntu_dimensionless(0.0115, 20.0, 0.0, 1.20)
        with self.assertRaisesRegex(ValueError, r"eps_l_frac must lie in \[0, 1\]"):
            self.v.illustrative_frost_limit_c(1.2)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        failed_names = {c["name"] for c in planted["checks"] if not c["ok"]}
        self.assertIn("default_benchmarks_and_exact_frost_reference", failed_names)
        self.assertIn("walkthrough_counter_vs_parallel_and_latent_points", failed_names)

        opt_proc = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_proc.returncode, 0)
        opt_rep = json.loads(opt_proc.stdout)
        self.assertEqual(opt_rep["status"], "FAIL")
        self.assertIn(
            "default_benchmarks_and_exact_frost_reference",
            {c["name"] for c in opt_rep["checks"] if not c["ok"]},
        )

    def test_node_js_solver_matches_python_verifier_across_grid_clamps_and_bilingual_toggle(self) -> None:
        js_src = SOLVERS_MJS.read_text(encoding="utf-8")
        e04_block = js_src[js_src.index('if (slug === "e04")'):]
        e04_block = e04_block[: e04_block.index('if (slug === "e07")')]
        self.assertNotIn(".innerHTML", e04_block)
        self.assertNotIn(".style.", e04_block)
        self.assertIn('initEngSlug === "e04"', js_src)
        self.assertRegex(js_src, r'\["e01",\s*"e10",\s*"e12",\s*"e16",\s*"e17",\s*"e18"\]\.includes\(initEngSlug\)')

        found = _find_node_cmd()
        if found is None:
            if os.environ.get("INFORMATICO_ALLOW_NO_NODE") == "1":
                self.skipTest("No Node/Electron runtime available (INFORMATICO_ALLOW_NO_NODE=1)")
            self.fail("No Node/Electron runtime available for E.04 JS parity test")
        cmd_prefix, env = found

        ids = [
            "tp-eng-phi", "tp-eng-radius", "tp-eng-phi-val", "tp-eng-radius-val",
            "tp-inline-phi", "tp-readout-kappa", "tp-readout-deff", "tp-readout-eng-r2",
            "tp-readout-perc-box", "tp-readout-perc", "tp-e04-cc-curve", "tp-e04-par-curve",
            "tp-e04-sens-dot", "tp-e04-lat-dot", "tp-e04-sens-text", "tp-e04-lat-text",
            "tp-e04-status-text", "tp-e04-svg-title",
        ]
        grid_cases = [
            (round(1.0 + 0.5 * i, 1), round(0.5 + 0.25 * j, 2))
            for i in range(23)
            for j in range(31)
        ] + [(4.2, 3.85), (7.5, 2.83), (7.5, 3.85)]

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
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
let lastObsCb = null;
globalThis.MutationObserver = class {{
  constructor(cb) {{ lastObsCb = cb; }}
  observe() {{}}
}};
async function runSuite(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['tp-eng-phi'].value = '7.5';
  nodes['tp-eng-radius'].value = '3.85';
  const badge = new El('badge');
  badge.attrs['data-svg-live-telemetry'] = 'true';
  const langListeners = [];
  globalThis.window = {{
    location: {{ pathname: '/engineering/e04/' }},
    addEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.push(fn); }},
  }};
  const docEl = new El('html');
  docEl.nodeType = 1;
  docEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e04' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'e04' }};
      if (sel.includes('data-svg-live-telemetry') || sel.includes('tp-plate-live-badge')) return badge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_MJS.resolve().as_uri())});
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
    cc_d: nodes['tp-e04-cc-curve'].getAttribute('d'),
    par_d: nodes['tp-e04-par-curve'].getAttribute('d'),
    sens_cx: nodes['tp-e04-sens-dot'].getAttribute('cx'),
    sens_cy: nodes['tp-e04-sens-dot'].getAttribute('cy'),
    lat_cx: nodes['tp-e04-lat-dot'].getAttribute('cx'),
    lat_cy: nodes['tp-e04-lat-dot'].getAttribute('cy'),
    svg_sens: nodes['tp-e04-sens-text'].textContent,
    svg_lat: nodes['tp-e04-lat-text'].textContent,
    svg_status: nodes['tp-e04-status-text'].textContent,
    svg_title: nodes['tp-e04-svg-title'].textContent,
    badge: badge.textContent,
  }});
  const boot = snap();
  const evalPair = (v0, v1, useS1 = false) => {{
    nodes['tp-eng-phi'].value = String(v0);
    nodes['tp-eng-radius'].value = String(v1);
    if (useS1) nodes['tp-eng-radius'].listeners.input();
    else nodes['tp-eng-phi'].listeners.input();
    return snap();
  }};
  const grid = {json.dumps(grid_cases)}.map(([s, m], idx) => evalPair(s, m, idx % 2 === 1));
  const clamps = {{
    nan_both: evalPair('NaN', 'bad'),
    below_min: evalPair(-2.0, 0.0),
    above_max: evalPair(50.0, 99.0, true),
  }};
  evalPair(7.5, 3.85);
  docEl.setAttribute('lang', lang === 'en' ? 'es-MX' : 'en');
  if (lastObsCb) lastObsCb();
  const toggled = snap();
  docEl.setAttribute('lang', lang);
  langListeners.forEach((fn) => fn());
  const eventBack = snap();
  return {{ boot, grid, clamps, toggled, eventBack, listenerCount: langListeners.length }};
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

        ref0 = self.v.evaluate_e04_state(7.5, 3.85)
        svg_markup = e04_folio.LONGFORM_DATA["svg"]
        self.assertIn(f'd="{ref0["cc_curve_d"]}"', svg_markup)
        self.assertIn(f'd="{ref0["par_curve_d"]}"', svg_markup)
        self.assertIn(f'cx="{ref0["sens_dot_cx"]}" cy="{ref0["sens_dot_cy"]}"', svg_markup)
        self.assertIn(f'cx="{ref0["lat_dot_cx"]}" cy="{ref0["lat_dot_cy"]}"', svg_markup)
        self.assertIn(ref0["svg_sens_en"], svg_markup)
        self.assertIn(ref0["svg_lat_en"], svg_markup)
        self.assertIn(ref0["svg_status_en"], svg_markup)
        self.assertEqual(tuple(payload["en"]["boot"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["es"]["boot"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggled"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]["readouts"]), ref0["readouts"])
        self.assertEqual(payload["en"]["boot"]["cc_d"], ref0["cc_curve_d"])
        self.assertEqual(payload["en"]["boot"]["par_d"], ref0["par_curve_d"])
        self.assertEqual(payload["en"]["boot"]["sens_cx"], ref0["sens_dot_cx"])
        self.assertEqual(payload["en"]["boot"]["sens_cy"], ref0["sens_dot_cy"])
        self.assertEqual(payload["en"]["boot"]["lat_cx"], ref0["lat_dot_cx"])
        self.assertEqual(payload["en"]["boot"]["lat_cy"], ref0["lat_dot_cy"])
        self.assertEqual(payload["en"]["boot"]["svg_sens"], ref0["svg_sens_en"])
        self.assertEqual(payload["es"]["boot"]["svg_sens"], ref0["svg_sens_es"])
        self.assertEqual(payload["en"]["boot"]["svg_lat"], ref0["svg_lat_en"])
        self.assertEqual(payload["es"]["boot"]["svg_lat"], ref0["svg_lat_es"])
        self.assertEqual(payload["en"]["boot"]["svg_status"], ref0["svg_status_en"])
        self.assertEqual(payload["es"]["boot"]["svg_status"], ref0["svg_status_es"])
        self.assertEqual(
            payload["en"]["boot"]["aria_text"],
            "Sensible transfer units NTU equals 7.5",
        )
        self.assertEqual(
            payload["es"]["boot"]["aria_text"],
            "Unidades de transferencia sensible NTU igual a 7.5",
        )
        self.assertIn("Efectividad a contracorriente balanceada", payload["es"]["boot"]["svg_title"])
        self.assertIn("Balanced counter-current effectiveness", payload["en"]["boot"]["svg_title"])
        self.assertGreaterEqual(payload["en"]["listenerCount"], 1)
        self.assertEqual(tuple(payload["en"]["eventBack"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["es"]["eventBack"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(payload["en"]["boot"]["alert"], "false")
        self.assertIn("[LIVE E04] Sensible Effectiveness (ε_s):", payload["en"]["boot"]["badge"])
        self.assertIn("[LIVE E04] Efectividad sensible (ε_s):", payload["es"]["boot"]["badge"])

        ref_min = self.v.evaluate_e04_state(1.0, 0.5)
        ref_max = self.v.evaluate_e04_state(12.0, 8.0)
        self.assertEqual(tuple(payload["en"]["clamps"]["nan_both"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["en"]["clamps"]["below_min"]["readouts"]), ref_min["readouts"])
        self.assertEqual(tuple(payload["en"]["clamps"]["above_max"]["readouts"]), ref_max["readouts"])

        for (s_val, m_val), row_en, row_es in zip(grid_cases, payload["en"]["grid"], payload["es"]["grid"]):
            py_ref = self.v.evaluate_e04_state(s_val, m_val)
            self.assertEqual(tuple(row_en["readouts"]), py_ref["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_ref["readouts_es"])
            self.assertEqual(row_en["sens_cx"], py_ref["sens_dot_cx"])
            self.assertEqual(row_en["sens_cy"], py_ref["sens_dot_cy"])
            self.assertEqual(row_en["lat_cx"], py_ref["lat_dot_cx"])
            self.assertEqual(row_en["lat_cy"], py_ref["lat_dot_cy"])

    def test_built_html_skill_scite_boundaries_and_contraction(self) -> None:
        self.assertIn(HEADLINES["e04"]["support_en"], e04_folio.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["e04"]["support_es"], e04_folio.ES_TRANSLATION["plain_es"])
        # The quiz that carried these terms left the site on 2026-12-25; the article itself has to use them.
        prose = json.dumps(e04_folio.LONGFORM_DATA, ensure_ascii=False)
        self.assertIn("3.85 / 4.85", prose)
        self.assertIn("uncalibrated linear", prose)
        self.assertNotIn("D_eff", prose)
        self.assertIn("D_w", prose)

        self.assertTrue(SKILL_MD.is_file(), f"Missing {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("## Check it yourself", skill_txt)
        self.assertIn("verify_e04_enthalpy_ntu.py", skill_txt)
        self.assertIn("not an hvac, mechanical, or building design method", skill_txt.lower())
        fm = re.match(r"^---\n(.*?)\n---\n", skill_txt, re.S)
        self.assertIsNotNone(fm)
        for line in (fm.group(1) if fm else "").splitlines():
            _k, sep, rest = line.partition(": ")
            self.assertEqual(sep, ": ")
            if not (rest.startswith('"') and rest.endswith('"')):
                self.assertNotIn(": ", rest)

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        self.assertNotIn("scite:10.1103/PhysRevResearch.2.023068", cache)
        for doi, exp_pubs in (
            ("10.1115/1.3644004", 2274),
            ("10.1051/epjconf/201714302080", 2),
            ("10.1103/PhysRevResearch.2.023068", 873),
        ):
            rec = cache.get(f"scite:{doi.lower()}")
            self.assertIsNotNone(rec, f"Missing canonical lowercase scite:{doi.lower()}")
            self.assertEqual(rec["citing_publications"], exp_pubs)
            self.assertFalse(rec["retracted"])

        e04_src = (ROOT / "tools" / "folios" / "engineering" / "e04.py").read_text(encoding="utf-8")
        for forbidden in (
            "continuum_verify.py",
            "Gemini 4 Argon",
            "design sketch",
            "boceto de diseño",
            "arXiv.2305.01582",
            "microscopic pores",
            "poros microscópicos",
            "dresden",
            "warm metal pipes",
            "tuberías metálicas tibias",
            "NTU_m = U_m A /",
        ):
            self.assertNotIn(forbidden.lower(), e04_src.lower())
        self.assertIn("invented 1915 and 1955 scenes", e04_folio.FOLIO["revisions"][0]["summary"])
        self.assertIn("ρ_da U_m A / m_dot_da", e04_src)
        self.assertLessEqual(len(e04_folio.PLATE_CAPTION["alt"]), 125)
        self.assertLessEqual(len(e04_folio.PLATE_CAPTION["alt_es"]), 125)

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIn("not a mechanical, ventilation, or building design method", en_txt.lower())
        self.assertIn("no un método de diseño mecánico ni de ventilación", es_txt.lower())
        self.assertIn('id="tp-e04-svg-title"', en_txt)
        self.assertIn('id="tp-svg-stage-1"', en_txt)
        self.assertIn('id="tp-e04-cc-curve"', en_txt)
        self.assertIn('id="tp-e04-par-curve"', en_txt)
        self.assertIn("Efectividad sensible (ε_s, modelo)", es_txt)
        # "Why it matters" is printed only for a stated consequence, never for the analogy again (site rule of 2026-12-25).
        self.assertNotIn("Like two trains passing in opposite directions", en_txt + es_txt)

        en_c = _ParagraphWordCounter()
        en_c.feed(en_txt)
        es_c = _ParagraphWordCounter()
        es_c.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_c.paragraphs)
        es_words = sum(len(p.split()) for p in es_c.paragraphs)

        # Strictly shorter than pre-improve baselines (4,608 EN / 5,237 ES) while >= 2,650 (Law 21 CI)
        self.assertGreaterEqual(en_words, 2650, f"EN words {en_words} < 2650")  # lowered 2026-12-26: the quizzes and shared filler these pages were first counted with are gone
        self.assertLess(en_words, 4608, f"EN words {en_words} not shorter than 4608 baseline")
        self.assertGreaterEqual(es_words, 2750, f"ES words {es_words} < 2750")
        self.assertLess(es_words, 5237, f"ES words {es_words} not shorter than 5237 baseline")

        declared_wc = int(e04_folio.FOLIO["word_count"].lstrip("~").split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs actual {en_words}")
        self.assertGreaterEqual(len(en_c.paragraphs), 52)
        self.assertGreaterEqual(len(es_c.paragraphs), 52)


if __name__ == "__main__":
    unittest.main()
