#!/usr/bin/env python3
"""Parity, finite-difference PDE cross-check, planted-defect, negative-control,
and structural safety-boundary tests for Engineering Folio E.17."""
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

from tools.folios.engineering import e17  # noqa: E402

VERIFIER = ROOT / "skills" / "engineering" / "e17" / "verify_e17_chloride_diffusion.py"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PAGES = (
    ROOT / "src" / "engineering" / "e17" / "index.html",
    ROOT / "src" / "es-mx" / "engineering" / "e17" / "index.html",
)
SKILL_MD = ROOT / "skills" / "engineering" / "e17" / "SKILL.md"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e17_chloride_diffusion", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _format_expected_readouts(res: dict) -> tuple[str, str, str, str]:
    c_int = float(res["exact_c_int_pct"])
    c_plug = float(res["exact_c_plug_pct"])
    c_plat = float(res["exact_c_plat_pct"])
    dt_int = float(res["exact_dt_int_star_yr"])
    dt_plug = float(res["exact_dt_plug_star_yr"])
    time_ratio = float(res["exact_time_ratio"])
    tau_int = float(res["exact_tau_int_mm2"])
    tau_ratio = float(res["exact_tau_plug_mm2"]) / tau_int

    def fmt_yr(y_val: float) -> str:
        return ">1,000 yr" if y_val >= 1000.0 else f"{y_val:.1f} yr"

    r0 = f"C_int = {c_int:.3f}% · Plug-In {c_plug:.3f}% (Plat. {c_plat:.3f}%, model)"
    r1 = f"Δt_int* = {fmt_yr(dt_int)} vs. Plug-In {fmt_yr(dt_plug)} ({time_ratio:.2f}×, model)"
    r2 = f"τ_int = {round(tau_int):,} mm² · τ_plug / τ_int = {tau_ratio:.3f} (model)"
    r3 = str(res["regime"])
    return r0, r1, r2, r3


class E17ChlorideDiffusionParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_default_readouts_and_crank_nicolson_pde_parity(self) -> None:
        ref = self.v.evaluate_chloride_ingress(0.30, 50.0)
        r0, r1, r2, r3 = _format_expected_readouts(ref)
        readouts = e17.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], r0)
        self.assertEqual(readouts[1]["value"], r1)
        self.assertEqual(readouts[2]["value"], r2)
        self.assertEqual(readouts[3]["value"], r3)

        fd_ref = self.v.solve_pde_rannacher_cn(0.30, 50.0)
        self.assertAlmostEqual(ref["exact_c_int_pct"], fd_ref["c_cover_fd_pct"], places=4)
        self.assertGreaterEqual(fd_ref["min_u_pct"], 0.05 - 1e-9)
        self.assertLessEqual(fd_ref["max_u_pct"], 0.80 + 1e-9)

        fd_plat = self.v.solve_pde_rannacher_cn(0.30, 50.0, plateau_age_yr=25.0)
        self.assertAlmostEqual(ref["exact_c_plat_pct"], fd_plat["c_cover_fd_pct"], places=4)

    def test_slider_grid_monotonicity_and_plugin_bias(self) -> None:
        m_steps = [round(0.05 * i, 2) for i in range(14)]
        dt_steps = [round(5.0 * j, 1) for j in range(1, 21)]
        for dt_val in dt_steps:
            prev_c = None
            for m_val in m_steps:
                out = self.v.evaluate_chloride_ingress(m_val, dt_val)
                if m_val == 0.0:
                    self.assertAlmostEqual(out["exact_c_int_pct"], out["exact_c_plug_pct"], places=12)
                else:
                    self.assertGreater(out["exact_c_int_pct"], out["exact_c_plug_pct"])
                    self.assertGreater(out["exact_dt_plug_star_yr"], out["exact_dt_int_star_yr"])
                if prev_c is not None:
                    self.assertLess(out["exact_c_int_pct"], prev_c)
                prev_c = out["exact_c_int_pct"]

    def test_negative_inputs_raise_expected_messages(self) -> None:
        with self.assertRaisesRegex(ValueError, r"aging_m must be a finite real number"):
            self.v.evaluate_chloride_ingress(True, 50.0)
        with self.assertRaisesRegex(ValueError, r"Aging exponent m must lie in \[0\.0, 1\.0\)"):
            self.v.evaluate_chloride_ingress(1.0, 50.0)
        with self.assertRaisesRegex(ValueError, r"Exposure duration exposure_yr must be positive"):
            self.v.evaluate_chloride_ingress(0.30, 0.0)
        with self.assertRaisesRegex(ValueError, r"Cover depth cover_mm must be positive"):
            self.v.evaluate_chloride_ingress(0.30, 50.0, cover_mm=-5.0)
        with self.assertRaisesRegex(ValueError, r"Chloride boundary concentrations must satisfy 0 <= c0 < cs"):
            self.v.evaluate_chloride_ingress(0.30, 50.0, c0_pct=0.80, cs_pct=0.50)
        with self.assertRaisesRegex(ValueError, r"Reference marker cref_pct must lie strictly between c0 and cs"):
            self.v.evaluate_chloride_ingress(0.30, 50.0, cref_pct=0.90)
        with self.assertRaisesRegex(ValueError, r"erfc target ratio must lie strictly in \(0, 1\)"):
            self.v.inverse_erfc(1.2)
        with self.assertRaisesRegex(ValueError, r"defect_mode must be one of"):
            self.v.evaluate_chloride_ingress(0.30, 50.0, defect_mode="bad_plateau")
        with self.assertRaisesRegex(ValueError, r"defect_mode must be one of"):
            self.v.run_checks(True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"Cover depth cover_mm must be positive"):
            self.v.solve_pde_rannacher_cn(0.30, 50.0, cover_mm=0.0)
        with self.assertRaisesRegex(ValueError, r"Cover depth cover_mm must be positive"):
            self.v.solve_pde_rannacher_cn(0.30, 50.0, cover_mm=-5.0)
        with self.assertRaisesRegex(ValueError, r"aging_m must be a finite real number"):
            self.v.solve_pde_rannacher_cn(True, 50.0)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"n_cn_steps must be an integer"):
            self.v.solve_pde_rannacher_cn(0.30, 50.0, n_cn_steps=True)  # type: ignore[arg-type]
        deep_cover = self.v.solve_pde_rannacher_cn(0.30, 5.0, cover_mm=650.0)
        self.assertAlmostEqual(deep_cover["c_cover_fd_pct"], 0.05, places=6)

    def test_cli_verifier_and_all_planted_defects(self) -> None:
        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

        for flag in (
            "--planted-defect",
            "--planted-defect=ignore-aging",
            "--planted-defect=bad-plateau",
        ):
            bad = subprocess.run(
                [sys.executable, "-X", "utf8", str(VERIFIER), flag],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            self.assertNotEqual(bad.returncode, 0, flag)
            self.assertEqual(json.loads(bad.stdout)["status"], "FAIL", flag)

    def test_node_es_module_solver_parity(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        solvers_uri = SOLVERS_JS.resolve().as_uri()
        cases = [(0.30, 50.0), (0.00, 50.0), (0.50, 50.0), (0.30, 20.0), (0.30, 100.0), (0.65, 50.0)]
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
const liveBadge = new El('tp-e17-live-badge');
const nodes = {{
  'tp-eng-phi': new El('tp-eng-phi', '0.30'),
  'tp-eng-radius': new El('tp-eng-radius', '50.0'),
  'tp-eng-phi-val': new El('tp-eng-phi-val'),
  'tp-eng-radius-val': new El('tp-eng-radius-val'),
  'tp-inline-phi': new El('tp-inline-phi'),
  'tp-readout-kappa': new El('tp-readout-kappa'),
  'tp-readout-deff': new El('tp-readout-deff'),
  'tp-readout-eng-r2': new El('tp-readout-eng-r2'),
  'tp-readout-perc-box': new El('tp-readout-perc-box'),
  'tp-readout-perc': new El('tp-readout-perc'),
  'tp-e17-int-curve': new El('tp-e17-int-curve'),
  'tp-e17-plug-curve': new El('tp-e17-plug-curve'),
  'tp-svg-eng-point': new El('tp-svg-eng-point'),
  'tp-e17-plug-point': new El('tp-e17-plug-point'),
  'tp-e17-int-bar': new El('tp-e17-int-bar'),
  'tp-e17-plug-bar': new El('tp-e17-plug-bar'),
  'tp-e17-plat-bar': new El('tp-e17-plat-bar'),
  'tp-e17-int-lbl': new El('tp-e17-int-lbl'),
  'tp-e17-plug-lbl': new El('tp-e17-plug-lbl'),
  'tp-e17-plat-lbl': new El('tp-e17-plat-lbl'),
  'tp-e17-status-lbl': new El('tp-e17-status-lbl'),
}};
globalThis.window = {{ location: {{ pathname: '/engineering/e17/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e17' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'e17' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  phiLabel: nodes['tp-eng-phi-val'].textContent,
  radLabel: nodes['tp-eng-radius-val'].textContent,
  inlinePhi: nodes['tp-inline-phi'].textContent,
  r0: nodes['tp-readout-kappa'].textContent,
  r1: nodes['tp-readout-deff'].textContent,
  r2: nodes['tp-readout-eng-r2'].textContent,
  r3: nodes['tp-readout-perc'].textContent,
  alert: nodes['tp-readout-perc-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
  intD: nodes['tp-e17-int-curve'].getAttribute('d'),
  plugD: nodes['tp-e17-plug-curve'].getAttribute('d'),
  cyInt: nodes['tp-svg-eng-point'].getAttribute('cy'),
  cyPlug: nodes['tp-e17-plug-point'].getAttribute('cy'),
  plugBarY: nodes['tp-e17-plug-bar'].getAttribute('y'),
  plugBarH: nodes['tp-e17-plug-bar'].getAttribute('height'),
  plugLblY: nodes['tp-e17-plug-lbl'].getAttribute('y'),
  status: nodes['tp-e17-status-lbl'].textContent,
}});
const out = {{ init: snap(), rows: [] }};
for (const [mVal, dtVal] of {json.dumps(cases)}) {{
  nodes['tp-eng-phi'].value = String(mVal);
  nodes['tp-eng-radius'].value = String(dtVal);
  nodes['tp-eng-phi'].listeners['input']();
  out.rows.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
            check=True,
        )
        payload = json.loads(proc.stdout)
        init = payload["init"]
        self.assertEqual(init["r0"], e17.FOLIO["readouts"][0]["value"])
        self.assertEqual(init["r1"], e17.FOLIO["readouts"][1]["value"])
        self.assertEqual(init["r2"], e17.FOLIO["readouts"][2]["value"])
        self.assertEqual(init["r3"], e17.FOLIO["readouts"][3]["value"])
        self.assertEqual(init["alert"], "true")
        self.assertEqual(init["badge"], f"[LIVE E17] {e17.FOLIO['readouts'][0]['value']}")
        svg_src = e17.LONGFORM_DATA["svg"]
        self.assertIn(f'id="tp-e17-int-curve" data-custom-curve="1" d="{init["intD"]}"', svg_src)
        self.assertIn(f'id="tp-e17-plug-curve" data-custom-curve="1" d="{init["plugD"]}"', svg_src)
        self.assertIn(f'id="tp-svg-eng-point" cx="200" cy="{init["cyInt"]}"', svg_src)
        self.assertIn(f'id="tp-e17-plug-point" cx="200" cy="{init["cyPlug"]}"', svg_src)
        self.assertIn(
            f'id="tp-e17-plug-bar" x="492" y="{init["plugBarY"]}" width="54" height="{init["plugBarH"]}"',
            svg_src,
        )
        self.assertIn(f'id="tp-e17-plug-lbl" x="519" y="{init["plugLblY"]}"', svg_src)
        self.assertIn(f'>{init["status"]}</text>', svg_src)

        for idx, (m_val, dt_val) in enumerate(cases):
            py = self.v.evaluate_chloride_ingress(m_val, dt_val)
            r0, r1, r2, r3 = _format_expected_readouts(py)
            got = payload["rows"][idx]
            self.assertEqual(got["phiLabel"], f"m = {m_val:.2f}")
            self.assertEqual(got["radLabel"], f"{dt_val:.1f} yr")
            self.assertEqual(got["inlinePhi"], f"m = {m_val:.2f}")
            self.assertEqual(got["r0"], r0)
            self.assertEqual(got["r1"], r1)
            self.assertEqual(got["r2"], r2)
            self.assertEqual(got["r3"], r3)
            self.assertEqual(got["alert"], "true" if py["exact_c_int_pct"] >= 0.40 else "false")

    def test_built_pages_skill_and_scite_cache_hygiene(self) -> None:
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        s2007 = cache["scite:10.1016/j.cemconres.2007.01.006"]
        self.assertEqual(s2007["citing_publications"], e17.FOLIO["scite"]["citing_publications"])
        self.assertNotEqual(
            e17.FOLIO["scite"]["citing_publications"],
            e17.FOLIO["scite"]["supporting"] + e17.FOLIO["scite"]["mentioning"] + e17.FOLIO["scite"]["contrasting"],
        )

        en_txt = PAGES[0].read_text(encoding="utf-8")
        es_txt = PAGES[1].read_text(encoding="utf-8")
        sk_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a design method", en_txt)
        self.assertIn("none of its numbers may be used on a real structure", en_txt)
        self.assertIn("no es un método de diseño", es_txt)
        self.assertIn("ninguno de sus números debe usarse en una estructura real", es_txt)
        self.assertIn("not a design method", sk_txt)
        for txt in (en_txt[en_txt.index("<main") :], es_txt[es_txt.index("<main") :], sk_txt):
            self.assertNotRegex(txt, r"(?i)design study|design sketch|\bscreening\b")


if __name__ == "__main__":
    unittest.main()
