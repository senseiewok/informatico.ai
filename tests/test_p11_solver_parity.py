#!/usr/bin/env python3
"""Solver parity, GF(2) rotated surface-code stabilizer algebra, distance, planted-defect, and bilingual tests for Folio P.11."""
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
from folios.physics import p11  # noqa: E402

VERIFIER = ROOT / "skills" / "physics" / "p11" / "verify_p11_surface_code_femoco.py"
SKILL_MD = ROOT / "skills" / "physics" / "p11" / "SKILL.md"
CHECKER_TXT = ROOT / "src" / "checkers" / "verify_p11_surface_code_femoco.py.txt"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "physics" / "p11" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p11" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p11_surface_code_femoco", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _count_p_words_and_paras(html_text: str) -> tuple[int, int]:
    cleaned = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", html_text, flags=re.S)
    paras = re.findall(r"<p\b[^>]*>(.*?)</p>", cleaned, re.S)
    words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in paras)
    return words, len(paras)


class P11SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate(self) -> None:
        self.assertEqual(p11.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(p11.FOLIO["date_published"], "2026-11-07")
        self.assertEqual(p11.FOLIO["date_redated"], "2026-11-07")

    def test_rotated_surface_code_gf2_algebra_and_distances(self) -> None:
        for d in (3, 5, 7, 27):
            code = self.v.build_rotated_surface_code(d)
            half = (d * d - 1) // 2
            self.assertEqual(code["non_commuting_pairs"], 0)
            self.assertEqual(code["n_x_checks"], half)
            self.assertEqual(code["n_z_checks"], half)
            self.assertEqual(code["rank_x"], half)
            self.assertEqual(code["rank_z"], half)
            self.assertEqual(code["encoded_k"], 1)
            self.assertEqual(code["n_bare_patch"], 2 * d * d - 1)
            self.assertEqual(code["n_tile_2d2"], 2 * d * d)
            self.assertTrue(code["xl_commutes_z"])
            self.assertTrue(code["zl_commutes_x"])
            self.assertTrue(code["logical_anticommute"])

            dist = self.v.syndrome_graph_logical_distances(code)
            self.assertTrue(dist["hz_graph_incidence_ok"])
            self.assertTrue(dist["hx_graph_incidence_ok"])
            self.assertEqual(dist["d_x"], d)
            self.assertEqual(dist["d_z"], d)
            self.assertEqual(dist["correction_radius_t"], (d - 1) // 2)
            if d <= 5:
                self.assertEqual(self.v.exhaustive_coset_min_weights(code), (d, d))

    def test_threshold_regimes_and_default_readouts(self) -> None:
        d_def = self.v.evaluate_p11_model(27, 0.001)
        d_shallow = self.v.evaluate_p11_model(5, 0.001)
        d_th = self.v.evaluate_p11_model(27, 0.01)
        d_above_5 = self.v.evaluate_p11_model(5, 0.012)
        d_above_27 = self.v.evaluate_p11_model(27, 0.012)
        d_cap = self.v.evaluate_p11_model(31, 0.015)

        self.assertAlmostEqual(d_def["p_logical"], 3.0e-16, delta=1e-28)
        self.assertEqual(d_def["n_phys_2d2"], 1458)
        self.assertEqual(d_def["n_phys_bare_patch"], 1457)
        self.assertEqual(d_def["regime"], "sub_threshold_target")
        self.assertFalse(d_def["alert"])
        self.assertEqual(tuple(r["value"] for r in p11.FOLIO["readouts"]), d_def["readouts"])

        self.assertEqual(d_shallow["regime"], "sub_threshold_shallow")
        self.assertAlmostEqual(d_shallow["p_logical"], 3.0e-5, delta=1e-16)
        self.assertTrue(d_shallow["alert"])
        self.assertIn("BELOW 1% THRESHOLD", d_shallow["readouts"][3])

        self.assertEqual(d_th["regime"], "at_threshold")
        self.assertAlmostEqual(d_th["p_logical"], 0.03, delta=1e-15)
        self.assertTrue(d_th["alert"])

        self.assertEqual(d_above_5["regime"], "above_threshold")
        self.assertEqual(d_above_27["regime"], "above_threshold")
        self.assertGreater(d_above_27["p_logical"], d_above_5["p_logical"])
        self.assertTrue(d_cap["capped_at_half"])
        self.assertAlmostEqual(d_cap["p_logical"], 0.5, delta=1e-15)

        fp = self.v.estimate_femoco_footprint(27, 114, 180)
        self.assertEqual(fp["total_logical_tiles"], 294)
        self.assertEqual(fp["total_physical_qubits"], 428652)

    def test_negative_controls_and_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, "d must be an odd integer"):
            self.v.build_rotated_surface_code(4)
        with self.assertRaisesRegex(ValueError, "d must be an odd integer"):
            self.v.evaluate_p11_model(6, 0.001)
        with self.assertRaisesRegex(ValueError, "p_phys must be within"):
            self.v.evaluate_p11_model(27, 0.0)
        with self.assertRaisesRegex(ValueError, "p_phys must be within"):
            self.v.evaluate_p11_model(27, 0.02)
        with self.assertRaisesRegex(ValueError, "p_phys must be finite:"):
            self.v.evaluate_p11_model(27, float("nan"))
        with self.assertRaisesRegex(ValueError, "p_th must be finite and in"):
            self.v.evaluate_p11_model(27, 0.001, p_th=1.0)
        with self.assertRaisesRegex(ValueError, "Exhaustive coset enumeration is bounded"):
            self.v.exhaustive_coset_min_weights(self.v.build_rotated_surface_code(7))

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        expected_planted = {
            "rotated_stabilizer_gf2_commutation_and_rank": False,
            "minimum_logical_distance_coset_and_bfs": False,
            "default_benchmark_readouts": False,
            "four_regime_threshold_crossover": False,
            "tile_accounting_and_input_guards": True,
        }
        self.assertEqual({c["name"]: c["ok"] for c in planted["checks"]}, expected_planted)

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
        self.assertEqual({c["name"]: c["ok"] for c in opt_payload["checks"]}, expected_planted)

    def test_node_js_solver_matches_python_verifier_across_points(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        js = SOLVERS_JS.read_text(encoding="utf-8")
        p11_block = js[js.index('if (slug === "p11")'):]
        p11_block = p11_block[: p11_block.index('if (slug === "p12")')]
        self.assertNotIn(".innerHTML", p11_block)
        self.assertNotIn(".style.", p11_block)
        self.assertIn('initPhysSlug === "p11"', js)
        self.assertIn('curPhysSlug === "p11"', js)

        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status", "out-status-box",
            "tp-p11-params-text", "tp-p11-plog-text", "tp-p11-op-dot", "tp-p11-supp-bar",
        ]
        cases = [
            [27, 0.001], [5, 0.001], [5, 0.005], [19, 0.001], [27, 0.01],
            [5, 0.012], [27, 0.012], [31, 0.015], [2, 0.0001], [8, 0.001], ["NaN", "NaN"],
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
  nodes['p-slider-atp'].value = '27';
  nodes['p-slider-vm'].value = '0.001';
  const liveBadge = new El('badge');
  globalThis.window = {{ location: {{ pathname: '/physics/p11/' }}, addEventListener() {{}} }};
  const docEl = new El('html');
  docEl.nodeType = 1;
  docEl.setAttribute('lang', lang);
  globalThis.document = {{
    documentElement: docEl,
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p11' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p11' }};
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
    cx: nodes['tp-p11-op-dot'].getAttribute('cx'),
    barW: nodes['tp-p11-supp-bar'].getAttribute('width'),
    badge: liveBadge.textContent,
  }};
  const rows = [];
  for (const [dc, pp] of {json.dumps(cases)}) {{
    nodes['p-slider-atp'].value = String(dc);
    nodes['p-slider-vm'].value = String(pp);
    nodes['p-slider-atp'].listeners.input();
    rows.push({{
      readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
      alert: nodes['out-status-box'].getAttribute('data-alert'),
      cx: nodes['tp-p11-op-dot'].getAttribute('cx'),
      barW: nodes['tp-p11-supp-bar'].getAttribute('width'),
      svgParams: nodes['tp-p11-params-text'].textContent,
      svgPlog: nodes['tp-p11-plog-text'].textContent,
    }});
  }}
  nodes['p-slider-atp'].value = '27';
  nodes['p-slider-vm'].value = '0.001';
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
        d0 = self.v.evaluate_p11_model(27, 0.001)
        self.assertEqual(tuple(payload["en"]["initSnap"]["readouts"]), d0["readouts"])
        self.assertEqual(tuple(payload["es"]["initSnap"]["readouts"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["en"]["toggled"]), d0["readouts_es"])
        self.assertEqual(tuple(payload["es"]["toggled"]), d0["readouts"])
        self.assertEqual(payload["en"]["initSnap"]["alert"], "false")
        self.assertIn("[LIVE P11]", payload["en"]["initSnap"]["badge"])

        expected_pts = [
            (27, 0.001), (5, 0.001), (5, 0.005), (19, 0.001), (27, 0.01),
            (5, 0.012), (27, 0.012), (31, 0.015), (5, 0.0005), (9, 0.001), (27, 0.001),
        ]
        for (dc, pp), row_en, row_es in zip(expected_pts, payload["en"]["rows"], payload["es"]["rows"]):
            py_res = self.v.evaluate_p11_model(dc, pp)
            self.assertEqual(tuple(row_en["readouts"]), py_res["readouts"])
            self.assertEqual(tuple(row_es["readouts"]), py_res["readouts_es"])
            self.assertEqual(row_en["alert"], "true" if py_res["alert"] else "false")
            self.assertEqual(float(row_en["cx"]), py_res["svg_op_x"])
            self.assertGreaterEqual(py_res["svg_op_x"], 366.0)
            self.assertLessEqual(py_res["svg_op_x"], 552.0)
            self.assertEqual(float(row_en["barW"]), py_res["svg_bar_w"])
            self.assertIn("2d²−1", row_en["svgParams"])
            self.assertIn("2d²−1", row_es["svgParams"])

    def test_bilingual_boundaries_headlines_and_shorter_word_count(self) -> None:
        self.assertIn(HEADLINES["p11"]["support_en"], p11.LONGFORM_DATA["act1_plain_bridge"])
        for sup_es in HEADLINES["p11"]["support_es"]:
            self.assertIn(sup_es, p11.ES_TRANSLATION["plain_es"])
        self.assertIn("verify_p11_surface_code_femoco.py", SKILL_MD.read_text(encoding="utf-8"))
        self.assertTrue(CHECKER_TXT.is_file())

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertNotIn("Se demuestran qubits lógicos", es_txt)
        self.assertNotIn("[⚛ Quantum · WEF]", en_txt)
        self.assertNotIn("[⚛ Quantum · WEF]", es_txt)
        self.assertIn('max="0.015"', en_txt)
        p11_src = (ROOT / "tools" / "folios" / "physics" / "p11.py").read_text(encoding="utf-8")
        self.assertNotIn("Gemini 4 Argon", p11_src)

        en_words, en_paras = _count_p_words_and_paras(en_txt)
        es_words, es_paras = _count_p_words_and_paras(es_txt)
        # Strictly shorter than pre-improve true-<p> baselines (3,070 EN / 3,510 ES)
        self.assertGreaterEqual(en_words, 2500, f"EN true <p> words {en_words} too low")
        self.assertLess(en_words, 3070, f"EN true <p> words {en_words} not shorter than baseline 3070")
        self.assertGreaterEqual(es_words, 2500, f"ES true <p> words {es_words} too low")
        self.assertLess(es_words, 3510, f"ES true <p> words {es_words} not shorter than baseline 3510")
        self.assertEqual(p11.FOLIO["word_count"], p11.LONGFORM_DATA["word_count"])
        self.assertEqual(p11.FOLIO["reading_time"], p11.LONGFORM_DATA["reading_time"])
        declared_wc = int(p11.LONGFORM_DATA["word_count"].split()[0].replace(",", ""))
        self.assertLessEqual(abs(en_words - declared_wc), 80, f"declared {declared_wc} vs actual {en_words}")
        self.assertGreaterEqual(en_paras, 52)
        self.assertGreaterEqual(es_paras, 52)


if __name__ == "__main__":
    unittest.main()
