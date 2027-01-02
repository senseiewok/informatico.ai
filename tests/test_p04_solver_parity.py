#!/usr/bin/env python3
"""Solver parity, ideal 1:1 Donnan & bisection checks, planted-defect, and bilingual tests for Folio P.04."""
from __future__ import annotations

import html
from html.parser import HTMLParser
import importlib.util
import json
import math
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.headlines import supports  # noqa: E402
from folios.learning_tools_physics import LEARNING_TOOLS_PHYSICS  # noqa: E402
from folios.physics import p04  # noqa: E402
from law_glosses import LAW_GLOSSES  # noqa: E402

VERIFIER = ROOT / "skills" / "physics" / "p04" / "verify_p04_donnan_brush.py"
SKILL_MD = ROOT / "skills" / "physics" / "p04" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "physics" / "p04" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p04" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p04_donnan_brush", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class _ParagraphWordCounter(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_p = False
        self._buf: list[str] = []
        self.p_texts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "p":
            self._in_p = True
            self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "p" and self._in_p:
            self._in_p = False
            txt = " ".join("".join(self._buf).split())
            if txt:
                self.p_texts.append(txt)

    def handle_data(self, data: str) -> None:
        if self._in_p:
            self._buf.append(data)


class P04SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate(self) -> None:
        self.assertEqual(p04.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(p04.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(p04.FOLIO["date_redated"], "2026-11-02")

    def test_exact_donnan_regimes_bisection_and_readouts(self) -> None:
        d_def = self.v.evaluate_donnan_brush(1.0, 1.0)
        d_hyp = self.v.evaluate_donnan_brush(2.0, 0.5)
        d_part = self.v.evaluate_donnan_brush(0.5, 1.0)
        d_cf = self.v.evaluate_donnan_brush(0.0, 2.5)
        d_ext = self.v.evaluate_donnan_brush(0.0, 3.0)

        self.assertAlmostEqual(d_def["pi_brush0_pa"], 303.0527, delta=1e-3)
        self.assertAlmostEqual(d_def["pi_muc_pa"], 200.0, delta=1e-9)
        self.assertAlmostEqual(d_def["h_pcl_um"], 7.00, delta=1e-12)
        self.assertFalse(d_def["alert"])

        # Zero dead zone in hyper-secretory domain (J_net > 0.50)
        self.assertAlmostEqual(d_hyp["j_net_ueq_cm2_h"], 3.25, delta=1e-12)
        self.assertLess(d_hyp["mucus_solids_pct"], 1.0)
        self.assertAlmostEqual(d_hyp["pi_muc_pa"], 31.25, delta=0.05)

        # Compressed regimes match independent bisection
        self.assertAlmostEqual(d_part["pi_muc_pa"], 392.81, delta=0.05)
        self.assertAlmostEqual(d_part["h_pcl_um"], 6.1483, delta=0.002)
        self.assertAlmostEqual(d_part["h_pcl_um"], self.v.bisect_equilibrium_height_um(d_part["pi_muc_pa"]), delta=1e-9)

        self.assertAlmostEqual(d_cf["pi_muc_pa"], 3523.00, delta=0.05)
        self.assertAlmostEqual(d_cf["h_pcl_um"], 2.0509, delta=0.002)
        self.assertAlmostEqual(d_cf["h_pcl_um"], self.v.bisect_equilibrium_height_um(d_cf["pi_muc_pa"]), delta=1e-9)
        self.assertTrue(d_cf["alert"])

        self.assertAlmostEqual(d_ext["pi_muc_pa"], 5844.86, delta=0.05)
        self.assertAlmostEqual(d_ext["h_pcl_um"], 1.5911, delta=0.002)
        self.assertAlmostEqual(d_ext["h_pcl_um"], self.v.bisect_equilibrium_height_um(d_ext["pi_muc_pa"]), delta=1e-9)

        printed = tuple(r["value"] for r in p04.FOLIO["readouts"])
        self.assertEqual(printed, d_def["readouts"])

    def test_negative_controls_and_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, "g_cl must be finite and within"):
            self.v.evaluate_donnan_brush(-0.1, 1.0)
        with self.assertRaisesRegex(ValueError, "g_cl must be finite and within"):
            self.v.evaluate_donnan_brush(float("nan"), 1.0)
        with self.assertRaisesRegex(ValueError, "g_na must be finite and within"):
            self.v.evaluate_donnan_brush(1.0, 0.2)
        with self.assertRaisesRegex(ValueError, "pi_muc_pa must be finite and positive"):
            self.v.equilibrium_height_from_pressure_um(0.0)
        with self.assertRaisesRegex(ValueError, "h_um must be finite and positive"):
            self.v.donnan_osmotic_pressure_pa(0.0)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        failed_names = {c["name"] for c in planted["checks"] if not c["ok"]}
        self.assertGreaterEqual(
            failed_names,
            {"donnan_exact_identities", "partial_compression_and_bisection", "collapse_regimes_and_bisection"},
        )

        opt_fail = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(VERIFIER), "--planted-defect"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(opt_fail.returncode, 0)
        opt_payload = json.loads(opt_fail.stdout)
        self.assertEqual(opt_payload["status"], "FAIL")
        self.assertGreaterEqual(
            {c["name"] for c in opt_payload["checks"] if not c["ok"]},
            {"donnan_exact_identities", "partial_compression_and_bisection", "collapse_regimes_and_bisection"},
        )

    def test_node_js_solver_matches_python_verifier_across_points(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        p04_block = js[js.index('if (slug === "p04")'):]
        p04_block = p04_block[: p04_block.index('if (slug === "p05")')]
        self.assertNotIn(".innerHTML", p04_block)
        self.assertNotIn(".style.", p04_block)
        self.assertIn('initPhysSlug === "p04"', js)
        self.assertIn('curPhysSlug === "p04"', js)

        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status", "out-status-box",
            "tp-p04-op-dot", "tp-p04-banner-text", "tp-p04-sub-text",
        ]
        cases = [[1.0, 1.0], [2.0, 0.5], [0.5, 1.0], [0.0, 2.5], [0.0, 3.0], [1.5, 1.8], ["NaN", "NaN"]]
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
  nodes['p-slider-atp'].value = '1.0';
  nodes['p-slider-vm'].value = '1.0';
  const liveBadge = new El('badge');
  globalThis.window = {{ location: {{ pathname: '/physics/p04/' }}, addEventListener() {{}} }};
  const docEl = new El('html');
  docEl.nodeType = 1;
  docEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p04' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p04' }};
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
    cx: nodes['tp-p04-op-dot'].getAttribute('cx'),
    cy: nodes['tp-p04-op-dot'].getAttribute('cy'),
    badge: liveBadge.textContent,
  }};
  const rows = [];
  for (const [gcl, gna] of {json.dumps(cases)}) {{
    nodes['p-slider-atp'].value = String(gcl);
    nodes['p-slider-vm'].value = String(gna);
    nodes['p-slider-atp'].listeners.input();
    nodes['p-slider-vm'].listeners.input();
    rows.push({{
      readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
      alert: nodes['out-status-box'].getAttribute('data-alert'),
      cx: nodes['tp-p04-op-dot'].getAttribute('cx'),
      cy: nodes['tp-p04-op-dot'].getAttribute('cy'),
      banner: nodes['tp-p04-banner-text'].textContent,
    }});
  }}
  // Toggle lang dynamically and verify MutationObserver re-renders
  nodes['p-slider-atp'].value = '1.0';
  nodes['p-slider-vm'].value = '1.0';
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
        d0 = self.v.evaluate_donnan_brush(1.0, 1.0)
        self.assertEqual(tuple(payload["en"]["initSnap"]["readouts"]), d0["readouts"])
        self.assertEqual(tuple(payload["es"]["initSnap"]["readouts"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggled"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]), d0["readouts"])
        self.assertEqual(payload["en"]["initSnap"]["alert"], "false")
        self.assertIn("[LIVE P04]", payload["en"]["initSnap"]["badge"])

        expected_pts = [(1.0, 1.0), (2.0, 0.5), (0.5, 1.0), (0.0, 2.5), (0.0, 3.0), (1.5, 1.8), (1.0, 1.0)]
        for (gcl, gna), row_en, row_es in zip(expected_pts, payload["en"]["rows"], payload["es"]["rows"]):
            py_res = self.v.evaluate_donnan_brush(gcl, gna)
            self.assertEqual(tuple(row_en["readouts"]), py_res["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_res["readouts_es"])
            self.assertEqual(row_en["alert"], "true" if py_res["alert"] else "false")
            self.assertEqual(float(row_en["cx"]), py_res["svg_op_x"])
            self.assertEqual(float(row_en["cy"]), py_res["svg_op_y"])

    def test_bilingual_boundaries_headlines_and_shorter_word_count(self) -> None:
        for q in supports("p04", "en"):
            self.assertIn(q, p04.LONGFORM_DATA["act1_plain_bridge"])
        for q in supports("p04", "es"):
            self.assertIn(q, p04.ES_TRANSLATION["plain_es"])
        # The quiz that carried these two numbers left the site on 2026-12-25; the article prose itself has to state them.
        prose = json.dumps({k: v for k, v in p04.LONGFORM_DATA.items() if k != "svg"}, ensure_ascii=False)
        self.assertIn("2.05 μm", prose)
        self.assertIn("303.1 Pa", prose)
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("verify_p04_donnan_brush.py", skill_txt)
        self.assertIn(p04.FOLIO["governing_law"], skill_txt)
        self.assertIn("not medical advice or a clinical predictor or assessment method", skill_txt)

        gloss_p04 = LEARNING_TOOLS_PHYSICS["p04"]["glossary"]
        self.assertEqual([g["symbol"] for g in gloss_p04], ["PCL", "Π_Donnan", "CFTR", "ENaC"])
        self.assertIn("Periciliary Brush", gloss_p04[0]["term_en"])
        self.assertIn("ideal 1:1 Donnan brush", gloss_p04[0]["plain_en"])
        self.assertIn("g_Cl", gloss_p04[2]["plain_en"])
        self.assertIn("g_Na", gloss_p04[3]["plain_en"])

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn(html.escape(p04.FOLIO["governing_law"]), en_txt)
        self.assertIn(html.escape(p04.FOLIO["governing_law"]), es_txt)
        self.assertIn(LAW_GLOSSES["p04"]["en"], en_txt)
        self.assertIn(LAW_GLOSSES["p04"]["es"], es_txt)
        self.assertNotIn("dh_PCL/dt", en_txt)
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIn("not medical advice or a clinical predictor", en_txt)
        self.assertIn("no asesoría médica ni predictor clínico", es_txt)
        self.assertIn("ClinicalTrials.gov does not evaluate safety or efficacy", en_txt)
        self.assertIn("ClinicalTrials.gov no evalúa seguridad ni eficacia", es_txt)
        self.assertIn("NCT06478706", p04.ES_TRANSLATION["bridge_es"])
        self.assertIn("sheep", en_txt)
        self.assertIn("ovejas", es_txt)
        self.assertNotIn("10.1021/acscatal.0c04525", en_txt)
        p04_src = (ROOT / "tools" / "folios" / "physics" / "p04.py").read_text(encoding="utf-8")
        self.assertNotIn("Gemini 4 Argon", p04_src)
        self.assertNotIn("battlefield", p04_src.lower())

        en_counter = _ParagraphWordCounter()
        en_counter.feed(en_txt)
        es_counter = _ParagraphWordCounter()
        es_counter.feed(es_txt)
        en_words = sum(len(p.split()) for p in en_counter.p_texts)
        es_words = sum(len(p.split()) for p in es_counter.p_texts)
        # Strictly shorter than origin/main post-#305 baselines (2,824 EN / 3,230 ES) while >= 2,400 EN / 2,350 ES
        self.assertGreaterEqual(en_words, 2400, f"EN words {en_words} fell below 2400")
        self.assertLess(en_words, 2824, f"EN words {en_words} not shorter than origin/main baseline 2824")
        self.assertGreaterEqual(es_words, 2350, f"ES words {es_words} fell below 2350")
        self.assertLess(es_words, 3230, f"ES words {es_words} not shorter than origin/main baseline 3230")
        declared_wc = int(p04.FOLIO["word_count"].split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs actual {en_words}")
        self.assertGreaterEqual(len(en_counter.p_texts), 52)
        self.assertGreaterEqual(len(es_counter.p_texts), 52)


if __name__ == "__main__":
    unittest.main()
