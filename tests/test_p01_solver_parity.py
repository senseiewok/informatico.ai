#!/usr/bin/env python3
"""Solver parity, 3-state 2-cycle Hill-Keizer-Seifert Lyapunov/TUR, planted-defect, and bilingual tests for Folio P.01."""
from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.headlines import HEADLINES  # noqa: E402
from folios.physics import p01  # noqa: E402

VERIFIER = ROOT / "skills" / "physics" / "p01" / "verify_p01_keizer_fdt.py"
SKILL_MD = ROOT / "skills" / "physics" / "p01" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_p01_keizer_fdt.py.txt"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "physics" / "p01" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p01" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p01_keizer_fdt", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _count_p_words_and_paras(html_text: str) -> tuple[int, int]:
    cleaned = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", html_text, flags=re.S)
    paras = re.findall(r"<p\b[^>]*>(.*?)</p>", cleaned, re.S)
    words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in paras)
    return words, len(paras)


class P01SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate(self) -> None:
        self.assertEqual(p01.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(p01.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(p01.FOLIO["date_redated"], "2026-11-02")

    def test_hill_keizer_seifert_physics_and_regimes(self) -> None:
        wt = self.v.evaluate_p01_model(18.4, -30.0)
        hyper = self.v.evaluate_p01_model(18.4, -80.0)
        depol = self.v.evaluate_p01_model(18.4, 20.0)
        low = self.v.evaluate_p01_model(1.0, -30.0)
        eq = self.v.evaluate_p01_model(0.0, -30.0)
        trap = self.v.evaluate_p01_model(18.4, -30.0, k_b0=self.v.K_B0_UNCOUPLED_S_INV)
        trap_max = self.v.evaluate_p01_model(25.0, -30.0, k_b0=self.v.K_B0_UNCOUPLED_S_INV)
        rescued = self.v.evaluate_p01_model(18.4, -30.0, k_b0=self.v.K_B0_RESCUED_S_INV)

        self.assertAlmostEqual(wt["eta_c"], 0.8809, delta=1e-3)
        self.assertAlmostEqual(wt["r_df"], 1.1352, delta=1e-3)
        self.assertAlmostEqual(wt["p_open"], 0.1218, delta=1e-3)
        self.assertAlmostEqual(wt["q_tur"], 20.27, delta=0.05)
        self.assertEqual(wt["regime"], "stable_coupled")
        self.assertEqual(tuple(r["value"] for r in p01.FOLIO["readouts"]), wt["readouts_en"])

        self.assertGreater(hyper["eta_c"], wt["eta_c"])
        self.assertLess(depol["eta_c"], 0.75)
        self.assertEqual(depol["regime"], "weakly_coupled")
        self.assertEqual(low["regime"], "low_drive")
        self.assertGreaterEqual(low["q_tur"], 2.0)

        self.assertEqual(eq["regime"], "equilibrium")
        self.assertAlmostEqual(eq["j_prod"], 0.0, delta=1e-14)
        self.assertAlmostEqual(eq["q23_circulation"], 0.0, delta=1e-14)
        self.assertAlmostEqual(eq["sigma_edges_kb_s"], 0.0, delta=1e-14)

        self.assertEqual(trap["regime"], "uncoupled_trap")
        self.assertLess(trap["eta_c"], 0.12)
        self.assertGreater(trap["r_df"], 8.0)
        self.assertAlmostEqual(trap_max["eta_c"], trap["eta_c"], delta=1e-12)
        self.assertGreater(trap_max["sigma_edges_kb_s"], trap["sigma_edges_kb_s"])
        self.assertEqual(rescued["regime"], "stable_coupled")
        self.assertGreater(rescued["eta_c"], 0.85)

        for res in (wt, hyper, depol, low, eq, trap):
            self.assertLess(res["lyapunov_residual"], 1e-12)
            self.assertAlmostEqual(res["q23_circulation"], -res["j_prod"], delta=1e-12)

    def test_negative_controls_and_planted_defect(self) -> None:
        for args in [
            (-0.1, -30.0), (26.0, -30.0), (18.4, -85.0), (18.4, 25.0),
            (float("nan"), -30.0), (18.4, float("inf")),
        ]:
            with self.assertRaises(ValueError):
                self.v.evaluate_p01_model(args[0], args[1])

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0)
        self.assertEqual(json.loads(opt_fail.stdout)["status"], "FAIL")

    def test_node_js_solver_matches_python_verifier_across_points(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        p01_start = js.index("// Folio P.01: 3-state, 2-cycle Hill-Keizer-Seifert")
        p01_end = js.index("physAtpInput.addEventListener", p01_start)
        p01_block = js[p01_start:p01_end]
        self.assertNotIn(".innerHTML", p01_block)
        self.assertNotIn(".style.", p01_block)
        self.assertIn('initPhysSlug === "p01"', js)
        self.assertIn('curPhysSlug === "p01"', js)

        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status", "out-status-box",
            "tp-p01-cycle-ring", "tp-p01-drive-text", "tp-p01-op-dot", "tp-p01-status-text",
        ]
        cases = [
            [18.4, -30.0], [18.4, -80.0], [18.4, 20.0], [1.0, -30.0],
            [0.0, -30.0], [25.0, -30.0], [-5.0, -100.0], [40.0, 50.0], ["NaN", "NaN"],
        ]
        harness = f"""
class El {{
  constructor(id) {{ this.id = id; this.value = ''; this.textContent = ''; this.dataset = {{}}; this.attrs = {{}}; this.listeners = {{}}; }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
let lastObsCb = null;
globalThis.MutationObserver = class {{
  constructor(cb) {{ lastObsCb = cb; }}
  observe() {{}}
}};
async function runLang(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['p-slider-atp'].value = '18.4';
  nodes['p-slider-vm'].value = '-30';
  const liveBadge = new El('badge');
  globalThis.window = {{ location: {{ pathname: '/physics/p01/' }}, addEventListener() {{}} }};
  const docEl = new El('html');
  docEl.nodeType = 1;
  docEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p01' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p01' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});
  initPlateSolvers(globalThis.document);
  const initSnap = {{
    readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
    alert: nodes['out-status-box'].getAttribute('data-alert'),
    atp: nodes['out-atp'].textContent,
    vm: nodes['out-vm'].textContent,
    inline: nodes['tp-inline-atp'].textContent,
    cx: nodes['tp-p01-op-dot'].getAttribute('cx'),
    cy: nodes['tp-p01-op-dot'].getAttribute('cy'),
    badge: liveBadge.textContent,
  }};
  const rows = [];
  for (const [aa, vm] of {json.dumps(cases)}) {{
    nodes['p-slider-atp'].value = String(aa);
    nodes['p-slider-vm'].value = String(vm);
    nodes['p-slider-atp'].listeners.input();
    rows.push({{
      readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
      alert: nodes['out-status-box'].getAttribute('data-alert'),
      cx: nodes['tp-p01-op-dot'].getAttribute('cx'),
      cy: nodes['tp-p01-op-dot'].getAttribute('cy'),
    }});
  }}
  nodes['p-slider-atp'].value = '18.4';
  nodes['p-slider-vm'].value = '-30';
  docEl.setAttribute('lang', lang === 'en' ? 'es-MX' : 'en');
  if (lastObsCb) lastObsCb();
  const toggled = [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent];
  return {{ initSnap, rows, toggled }};
}}
const out = {{ en: await runLang('en'), es: await runLang('es-MX') }};
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        payload = json.loads(proc.stdout)
        d0 = self.v.evaluate_p01_model(18.4, -30.0)
        self.assertEqual(tuple(payload["en"]["initSnap"]["readouts"]), d0["readouts_en"])
        self.assertEqual(tuple(payload["es"]["initSnap"]["readouts"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggled"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]), d0["readouts_en"])
        self.assertEqual(payload["en"]["initSnap"]["alert"], "false")
        self.assertEqual(payload["en"]["initSnap"]["atp"], "18.4 k_B T")
        self.assertEqual(payload["en"]["initSnap"]["vm"], "-30 mV")
        self.assertEqual(payload["en"]["initSnap"]["inline"], "A_ATP = 18.4 k_B T")
        self.assertIn("[LIVE P01]", payload["en"]["initSnap"]["badge"])

        expected_pts = [
            (18.4, -30.0), (18.4, -80.0), (18.4, 20.0), (1.0, -30.0),
            (0.0, -30.0), (25.0, -30.0), (0.0, -80.0), (25.0, 20.0), (18.4, -30.0),
        ]
        for (aa, vm), row_en, row_es in zip(expected_pts, payload["en"]["rows"], payload["es"]["rows"]):
            py_res = self.v.evaluate_p01_model(aa, vm)
            self.assertEqual(tuple(row_en["readouts"]), py_res["readouts_en"])
            self.assertEqual(tuple(row_es["readouts"]), py_res["readouts_es"])
            expected_alert = "false" if py_res["regime"] == "stable_coupled" else "true"
            self.assertEqual(row_en["alert"], expected_alert)
            self.assertEqual(row_es["alert"], expected_alert)
            self.assertGreaterEqual(float(row_en["cx"]), 345.0)
            self.assertLessEqual(float(row_en["cx"]), 615.0)

    def test_bilingual_boundaries_headlines_and_grounding(self) -> None:
        self.assertIn(HEADLINES["p01"]["support_en"], p01.LONGFORM_DATA["act1_plain_bridge"])
        for sup_es in HEADLINES["p01"]["support_es"]:
            self.assertIn(sup_es, p01.ES_TRANSLATION["plain_es"])
        self.assertIn("verify_p01_keizer_fdt.py", SKILL_MD.read_text(encoding="utf-8"))
        self.assertTrue(CHECKER_TXT.is_file())

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertNotIn("modelled", en_txt)
        self.assertNotIn("demostraron", es_txt)
        self.assertIn("The analogy stops at thermal noise", en_txt)
        self.assertIn("La analogía termina donde empieza el ruido térmico", es_txt)
        self.assertIn('min="-80.0"', en_txt)
        self.assertIn("A_ATP = 18.4 k_B T", en_txt)
        p01_src = (ROOT / "tools" / "folios" / "physics" / "p01.py").read_text(encoding="utf-8")
        self.assertNotIn("Gemini 4 Argon", p01_src)

        en_words, _ = _count_p_words_and_paras(en_txt)
        es_words, _ = _count_p_words_and_paras(es_txt)
        self.assertEqual(p01.FOLIO["word_count"], p01.LONGFORM_DATA["word_count"])
        self.assertEqual(p01.FOLIO["reading_time"], p01.LONGFORM_DATA["reading_time"])
        self.assertGreater(en_words, 1500)
        self.assertGreater(es_words, 1500)


if __name__ == "__main__":
    unittest.main()
