#!/usr/bin/env python3
"""Solver parity, Lucas-Washburn RK4 imbibition, two-wall calcite closure ODE,
planted-defect, safety-boundary, and bilingual contraction tests for Engineering Folio E.09."""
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

from folios.engineering import e09 as e09_folio  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402
from folios.plate_alts import PLATE_ALTS  # noqa: E402
from folios.seo_copy import FOLIO_SEO  # noqa: E402

VERIFIER = ROOT / "skills" / "engineering" / "e09" / "verify_e09_washburn_calcite.py"
SKILL_MD = ROOT / "skills" / "engineering" / "e09" / "SKILL.md"
SOLVERS_MJS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "engineering" / "e09" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "engineering" / "e09" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e09_washburn_calcite", VERIFIER)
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


class E09SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redating(self) -> None:
        self.assertEqual(e09_folio.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(e09_folio.FOLIO["date_published"], "2026-11-03")
        self.assertEqual(e09_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(
            e09_folio.FOLIO["primary_kernel"],
            "skills/engineering/e09/verify_e09_washburn_calcite.py",
        )

    def test_lucas_washburn_rk4_closure_ode_cubic_flow_and_readouts(self) -> None:
        d0 = self.v.evaluate_e09_state(0.30, 1.20)
        self.assertAlmostEqual(d0["w_rem_mm"], 0.018, places=12)
        self.assertAlmostEqual(d0["eta_seal"], 0.94, places=12)
        self.assertAlmostEqual(d0["flow_ratio"], 2.16e-4, places=15)
        self.assertAlmostEqual(d0["flow_cut_pct"], 99.9784, places=10)
        self.assertAlmostEqual(d0["stiffness_surrogate_pct"], 96.4, places=12)
        self.assertAlmostEqual(d0["w_limit_mm"], 0.45, places=12)
        self.assertTrue(d0["sealed"])
        self.assertEqual(
            tuple(r["value"] for r in e09_folio.FOLIO["readouts"]),
            d0["readouts"],
        )

        # Window boundary w_0 = 0.45 mm at k_heal = 1.20x and walkthrough points
        d_lim = self.v.evaluate_e09_state(0.45, 1.20)
        self.assertTrue(d_lim["sealed"])
        self.assertAlmostEqual(d_lim["eta_seal"], 1.0 - 0.06 ** (2.0 / 3.0), places=12)
        self.assertAlmostEqual(d_lim["flow_ratio"], 0.0036, places=12)

        d_wide = self.v.evaluate_e09_state(0.60, 1.20)
        self.assertFalse(d_wide["sealed"])
        self.assertAlmostEqual(d_wide["eta_seal"], 1.0 - math.sqrt(0.06), places=12)
        self.assertAlmostEqual(d_wide["flow_ratio"], 0.06 ** 1.5, places=12)

        # Lucas-Washburn planar slit vs cylindrical ratio 2/sqrt(3) and RK4 4th-order convergence
        z_cyl = self.v.lucas_washburn_depth_m(0.30, 1.0, geometry="cylindrical")
        z_slit = self.v.lucas_washburn_depth_m(0.30, 1.0, geometry="planar_slit")
        self.assertAlmostEqual(z_slit / z_cyl, 2.0 / math.sqrt(3.0), places=12)
        t_cov_cyl = self.v.lucas_washburn_wetting_time_s(0.30, 0.050, geometry="cylindrical")
        t_cov_slit = self.v.lucas_washburn_wetting_time_s(0.30, 0.050, geometry="planar_slit")
        self.assertAlmostEqual(t_cov_cyl / t_cov_slit, 4.0 / 3.0, places=12)
        self.assertAlmostEqual(t_cov_cyl, 0.529766, places=5)

        rk_100 = self.v.integrate_lucas_washburn_rk4(0.30, 0.05, 1.0, 100, geometry="cylindrical")
        rk_200 = self.v.integrate_lucas_washburn_rk4(0.30, 0.05, 1.0, 200, geometry="cylindrical")
        self.assertAlmostEqual(rk_200, z_cyl, places=7)
        self.assertAlmostEqual(abs(rk_100 - z_cyl) / abs(rk_200 - z_cyl), 16.0, delta=1.5)

        # Independent RK4 closure ODE convergence
        cl_70 = self.v.integrate_closure_ode_rk4(0.30, 1.20, days=28.0, steps=70)
        cl_140 = self.v.integrate_closure_ode_rk4(0.30, 1.20, days=28.0, steps=140)
        cl_560 = self.v.integrate_closure_ode_rk4(0.30, 1.20, days=28.0, steps=560)
        self.assertAlmostEqual(cl_560, 0.018, places=11)
        self.assertAlmostEqual(abs(cl_70 - 0.018) / abs(cl_140 - 0.018), 16.0, delta=0.8)

    def test_strict_input_validation_and_opt_safe_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, r"w0_mm must be a finite real number"):
            self.v.evaluate_e09_state(True, 1.20)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"w0_mm must be a finite real number"):
            self.v.evaluate_e09_state(math.nan, 1.20)
        with self.assertRaisesRegex(ValueError, r"k_heal must be a finite real number"):
            self.v.evaluate_e09_state(0.30, math.inf)
        with self.assertRaisesRegex(ValueError, r"w0_mm must lie in \[0\.1, 0\.8\]"):
            self.v.evaluate_e09_state(0.05, 1.20)
        with self.assertRaisesRegex(ValueError, r"w0_mm must lie in \[0\.1, 0\.8\]"):
            self.v.evaluate_e09_state(0.85, 1.20)
        with self.assertRaisesRegex(ValueError, r"k_heal must lie in \[0\.4, 2\.2\]"):
            self.v.evaluate_e09_state(0.30, 0.30)
        with self.assertRaisesRegex(ValueError, r"theta_deg must lie in \[0, 90\)"):
            self.v.lucas_washburn_depth_m(0.30, 1.0, theta_deg=90.0)
        with self.assertRaisesRegex(ValueError, r"geometry must be 'cylindrical' or 'planar_slit'"):
            self.v.lucas_washburn_depth_m(0.30, 1.0, geometry="unknown")
        with self.assertRaisesRegex(ValueError, r"t_s must be non-negative"):
            self.v.lucas_washburn_depth_m(0.30, -0.1)
        with self.assertRaisesRegex(ValueError, r"require 0 < t0_s < t1_s"):
            self.v.integrate_lucas_washburn_rk4(0.30, 0.0, 1.0, 40)
        with self.assertRaisesRegex(ValueError, r"steps must be an integer >= 4"):
            self.v.integrate_closure_ode_rk4(0.30, 1.20, steps=2)
        with self.assertRaisesRegex(ValueError, r"require 0 <= w_rem_mm <= w0_mm"):
            self.v.cubic_parallel_plate_flow_ratio(0.50, 0.30)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        self.assertTrue(all(c["ok"] for c in normal["checks"]))
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        failed_names = {c["check"] for c in planted["checks"] if not c["ok"]}
        passed_names = {c["check"] for c in planted["checks"] if c["ok"]}
        expected_failed = {
            "default_benchmark_closure_cubic_flow_and_surrogate",
            "window_boundary_and_walkthrough_benchmarks",
            "full_domain_monotonicity_and_cubic_flow_dominance",
        }
        expected_passed = {
            "lucas_washburn_slit_vs_cylindrical_and_rk4_convergence",
            "closure_ode_rk4_fourth_order_convergence",
            "boundary_rounding_strict_inequality",
            "strict_input_domain_validation",
        }
        self.assertEqual(failed_names, expected_failed)
        self.assertEqual(passed_names, expected_passed)

        opt_proc = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_proc.returncode, 0)
        opt_payload = json.loads(opt_proc.stdout)
        self.assertEqual(opt_payload["status"], "FAIL")
        self.assertEqual(
            {c["check"] for c in opt_payload["checks"] if not c["ok"]},
            expected_failed,
        )

    def test_node_js_solver_matches_python_verifier_across_grid_clamps_and_bilingual_toggle(self) -> None:
        js_src = SOLVERS_MJS.read_text(encoding="utf-8")
        e09_block = js_src[js_src.index('if (slug === "e09")'):]
        e09_block = e09_block[: e09_block.index('if (slug === "e10")')]
        self.assertNotIn(".innerHTML", e09_block)
        self.assertNotIn(".style.", e09_block)
        self.assertIn('initEngSlug === "e09"', js_src)

        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available")
        cmd_prefix, env = found

        ids = [
            "tp-eng-phi", "tp-eng-radius", "tp-eng-phi-val", "tp-eng-radius-val",
            "tp-inline-phi", "tp-readout-kappa", "tp-readout-deff", "tp-readout-eng-r2",
            "tp-readout-perc-box", "tp-readout-perc", "tp-e09-heal-curve", "tp-e09-leak-curve",
            "tp-e09-op-dot", "tp-e09-limit-line", "tp-e09-svg-crack-text", "tp-e09-cwi-text",
            "tp-e09-svg-title",
        ]
        grid_cases = [
            (round(0.10 + 0.05 * i, 2), round(0.40 + 0.15 * j, 2))
            for i in range(15)
            for j in range(13)
        ] + [
            (0.30, 1.20),
            (0.45, 1.20),
            (0.60, 1.20),
            (0.30, 0.50),
            (0.30, 2.00),
            # Exact slider boundary-rounding pairs where 0.375 * k_heal rounds half-up to w_0 at 2dp
            (0.32, 0.85),
            (0.34, 0.90),
            (0.36, 0.95),
            (0.38, 1.00),
            (0.62, 1.65),
            (0.64, 1.70),
            (0.66, 1.75),
            (0.68, 1.80),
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
  location: {{ pathname: '/engineering/e09/' }},
  addEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.add(fn); }},
  removeEventListener(ev, fn) {{ if (ev === 'tp-lang-change') langListeners.delete(fn); }},
}};
globalThis.window = winObj;
const sharedDocEl = new El('html');
sharedDocEl.nodeType = 1;
const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_MJS.resolve().as_uri())});

async function runSuite(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['tp-eng-phi'].value = '0.30';
  nodes['tp-eng-radius'].value = '1.20';
  const badge = new El('badge');
  badge.attrs['data-svg-live-telemetry'] = 'true';
  sharedDocEl.setAttribute('lang', lang);
  let currentSlug = 'e01';

  // First mount on e01 with different slider values to verify re-mount cleanup on window & docEl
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

  // Now re-mount on e09
  currentSlug = 'e09';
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
    heal_d: nodes['tp-e09-heal-curve'].getAttribute('d'),
    leak_d: nodes['tp-e09-leak-curve'].getAttribute('d'),
    dot_cx: nodes['tp-e09-op-dot'].getAttribute('cx'),
    dot_cy: nodes['tp-e09-op-dot'].getAttribute('cy'),
    lim_x1: nodes['tp-e09-limit-line'].getAttribute('x1'),
    lim_x2: nodes['tp-e09-limit-line'].getAttribute('x2'),
    svg_crack: nodes['tp-e09-svg-crack-text'].textContent,
    svg_cwi: nodes['tp-e09-svg-cwi-text'] ? nodes['tp-e09-svg-cwi-text'].textContent : nodes['tp-e09-cwi-text'].textContent,
    svg_title: nodes['tp-e09-svg-title'].textContent,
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
  const grid = {json.dumps(grid_cases)}.map(([w, k], idx) => evalPair(w, k, idx % 2 === 1));
  const clamps = {{
    nan_both: evalPair('NaN', 'bad'),
    below_min: evalPair(-1.0, 0.0),
    above_max: evalPair(5.0, 9.0, true),
  }};
  evalPair(0.30, 1.20);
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

        ref0 = self.v.evaluate_e09_state(0.30, 1.20)
        self.assertEqual(tuple(payload["en"]["boot"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["es"]["boot"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggled"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]["readouts"]), ref0["readouts"])
        self.assertEqual(payload["en"]["boot"]["heal_d"], ref0["heal_curve_d"])
        self.assertEqual(payload["en"]["boot"]["leak_d"], ref0["leak_curve_d"])
        self.assertEqual(payload["en"]["boot"]["dot_cx"], ref0["op_dot_cx"])
        self.assertEqual(payload["en"]["boot"]["dot_cy"], ref0["op_dot_cy"])
        self.assertEqual(payload["en"]["boot"]["lim_x1"], ref0["limit_line_x"])
        self.assertEqual(payload["en"]["boot"]["lim_x2"], ref0["limit_line_x"])
        self.assertEqual(payload["en"]["boot"]["svg_crack"], ref0["svg_crack_en"])
        self.assertEqual(payload["es"]["boot"]["svg_crack"], ref0["svg_crack_es"])
        self.assertEqual(payload["en"]["boot"]["svg_cwi"], ref0["svg_cwi_en"])
        self.assertEqual(payload["es"]["boot"]["svg_cwi"], ref0["svg_cwi_es"])
        self.assertEqual(
            payload["en"]["boot"]["aria_text"],
            "Initial crack aperture w_0 equals 0.30 millimeters",
        )
        self.assertEqual(
            payload["es"]["boot"]["aria_text"],
            "Apertura inicial de fisura w_0 igual a 0.30 milímetros",
        )
        self.assertIn("Cierre ilustrativo de fisura por calcita bacteriana", payload["es"]["boot"]["svg_title"])
        self.assertIn("Illustrative 28-day bacterial calcite crack closure", payload["en"]["boot"]["svg_title"])
        self.assertEqual(payload["en"]["listenerCount"], 1)
        self.assertEqual(payload["en"]["observerCount"], 1)
        self.assertEqual(tuple(payload["en"]["eventBack"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["es"]["eventBack"]["readouts"]), ref0["readouts_es"])
        self.assertEqual(payload["en"]["boot"]["alert"], "false")
        self.assertIn("[LIVE E09] Calcite Closure (η_seal):", payload["en"]["boot"]["badge"])
        self.assertIn("[LIVE E09] Cierre por calcita (η_seal):", payload["es"]["boot"]["badge"])

        ref_min = self.v.evaluate_e09_state(0.10, 0.40)
        ref_max = self.v.evaluate_e09_state(0.80, 2.20)
        self.assertEqual(tuple(payload["en"]["clamps"]["nan_both"]["readouts"]), ref0["readouts"])
        self.assertEqual(tuple(payload["en"]["clamps"]["below_min"]["readouts"]), ref_min["readouts"])
        self.assertEqual(tuple(payload["en"]["clamps"]["above_max"]["readouts"]), ref_max["readouts"])

        for (w_val, k_val), row_en, row_es in zip(grid_cases, payload["en"]["grid"], payload["es"]["grid"]):
            py_ref = self.v.evaluate_e09_state(w_val, k_val)
            self.assertEqual(tuple(row_en["readouts"]), py_ref["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_ref["readouts_es"])
            self.assertEqual(row_en["heal_d"], py_ref["heal_curve_d"])
            self.assertEqual(row_en["leak_d"], py_ref["leak_curve_d"])
            self.assertEqual(row_en["dot_cx"], py_ref["op_dot_cx"])
            self.assertEqual(row_en["dot_cy"], py_ref["op_dot_cy"])
            self.assertEqual(row_en["lim_x1"], py_ref["limit_line_x"])
            self.assertEqual(row_en["alert"], "false" if py_ref["sealed"] else "true")
            # Printed inequality must never contradict printed w_0 (e.g. w_0=0.38 with w_0 > 0.38)
            m_lim = re.search(r"w_0\s*[≤>]\s*([0-9.]+)\s*mm", row_en["readouts"][3])
            self.assertIsNotNone(m_lim, row_en["readouts"][3])
            printed_lim = float(m_lim.group(1))
            printed_w0 = float(row_en["aria_now"])
            if py_ref["sealed"]:
                self.assertLessEqual(printed_w0, printed_lim, f"({w_val}, {k_val}): {row_en['readouts'][3]}")
            else:
                self.assertGreater(printed_w0, printed_lim, f"({w_val}, {k_val}): {row_en['readouts'][3]}")

    def test_built_html_skill_scite_boundaries_and_contraction(self) -> None:
        for quote in HEADLINES["e09"]["support_en"]:
            self.assertIn(quote, e09_folio.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(HEADLINES["e09"]["support_es"], e09_folio.ES_TRANSLATION["subtitle_es"])
        self.assertEqual(e09_folio.PLATE_CAPTION["alt"], PLATE_ALTS["e09"])
        self.assertLessEqual(len(e09_folio.PLATE_CAPTION["alt"]), 125)
        self.assertLessEqual(len(e09_folio.PLATE_CAPTION["alt_es"]), 125)

        self.assertTrue(SKILL_MD.is_file(), f"Missing {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("## Check it yourself", skill_txt)
        self.assertIn("verify_e09_washburn_calcite.py", skill_txt)
        self.assertIn("not a structural, concrete, or materials design method", skill_txt.lower())

        e09_src = (ROOT / "tools" / "folios" / "engineering" / "e09.py").read_text(encoding="utf-8")
        for forbidden in (
            "continuum_verify.py",
            "Gemini 4 Argon",
            "design study",
            "estudio de diseño",
            "design idea",
            "idea de diseño",
            "over 90% calcite closure",
            "superior al 90%",
            "typically",
            "supuestos verificados",
            "verified assumptions",
        ):
            self.assertNotIn(forbidden.lower(), e09_src.lower())

        self.assertTrue(
            e09_folio.ES_TRANSLATION["act4_deepening_es"][0].isupper(),
            e09_folio.ES_TRANSLATION["act4_deepening_es"][:40],
        )
        t_en, d_en, t_es, d_es = FOLIO_SEO["e09"]
        self.assertNotIn("pseudofirmus", d_en.lower())
        self.assertNotIn("pseudofirmus", d_es.lower())
        self.assertIn("not a design method", d_en.lower())
        self.assertIn("no método de diseño", d_es.lower())

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIn("not a structural or materials design method", en_txt.lower())
        self.assertIn("no un método de diseño estructural", es_txt.lower())
        self.assertIn('id="tp-e09-svg-title"', en_txt)
        self.assertIn('id="tp-e09-heal-curve"', en_txt)
        self.assertIn('id="tp-e09-leak-curve"', en_txt)
        self.assertIn('id="tp-e09-limit-line"', en_txt)
        ref_svg = self.v.evaluate_e09_state(0.30, 1.20)
        self.assertIn(f'd="{ref_svg["heal_curve_d"]}"', en_txt)
        self.assertIn(f'd="{ref_svg["leak_curve_d"]}"', en_txt)
        self.assertIn(f'cx="{ref_svg["op_dot_cx"]}" cy="{ref_svg["op_dot_cy"]}"', en_txt)
        self.assertIn(f'x1="{ref_svg["limit_line_x"]}"', en_txt)
        self.assertIn("Cierre de fisura por calcita (modelo, η_seal)", es_txt)
        self.assertIn("Monografía independiente de materiales civiles", es_txt)
        self.assertNotIn("Igual que una cortadura activa plaquetas", es_txt)

        # Both HTMLParser <p> words and test_informatico_public regex words must shrink vs baselines
        en_c = _ParagraphWordCounter()
        en_c.feed(en_txt)
        es_c = _ParagraphWordCounter()
        es_c.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_c.paragraphs)
        es_words = sum(len(p.split()) for p in es_c.paragraphs)

        self.assertLess(en_words, 2449, f"EN <p> words {en_words} not shorter than 2449 baseline")
        self.assertLess(es_words, 2860, f"ES <p> words {es_words} not shorter than 2860 baseline")

        en_re_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_txt, re.S)
        es_re_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_txt, re.S)
        en_re_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_re_paras)
        es_re_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_re_paras)
        self.assertGreaterEqual(en_re_words, 2700, f"EN regex words {en_re_words} < 2700")
        self.assertLess(en_re_words, 3373, f"EN regex words {en_re_words} not shorter than 3373")
        self.assertGreaterEqual(es_re_words, 2700, f"ES regex words {es_re_words} < 2700")
        self.assertLess(es_re_words, 3785, f"ES regex words {es_re_words} not shorter than 3785")

        declared_wc = int(e09_folio.FOLIO["word_count"].lstrip("~").split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs actual {en_words}")
        self.assertGreaterEqual(len(en_c.paragraphs), 52)
        self.assertGreaterEqual(len(es_c.paragraphs), 52)


if __name__ == "__main__":
    unittest.main()
