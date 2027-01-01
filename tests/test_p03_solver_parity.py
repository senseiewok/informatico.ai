#!/usr/bin/env python3
"""Solver parity, Carreau/de Gennes/Ogston 3D MC verification, negative controls, and bilingual checks for Folio P.03."""
from __future__ import annotations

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

from folios.physics import p03  # noqa: E402

VERIFIER = ROOT / "skills" / "physics" / "p03" / "verify_p03_mucus_rheology.py"
SKILL_MD = ROOT / "skills" / "physics" / "p03" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "physics" / "p03" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "physics" / "p03" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_p03_mucus_rheology", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class P03SolverAndGroundingParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_no_cosmetic_redate(self) -> None:
        self.assertEqual(p03.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(p03.FOLIO["date_published"], "2026-11-01")
        self.assertEqual(p03.FOLIO["date_redated"], "2026-11-02")

    def test_default_and_regimes_match_folio_readouts(self) -> None:
        d0 = self.v.evaluate_mucus_rheology(2.0, 65.0)
        d5 = self.v.evaluate_mucus_rheology(5.0, 65.0)
        d8 = self.v.evaluate_mucus_rheology(8.0, 65.0)
        d_small_hi = self.v.evaluate_mucus_rheology(10.0, 20.0)
        d_caged_low = self.v.evaluate_mucus_rheology(3.0, 150.0)

        self.assertAlmostEqual(d0["xi_mesh_nm"], 140.0, delta=1e-6)
        self.assertAlmostEqual(d5["xi_mesh_nm"], 70.4163, delta=1e-3)
        self.assertAlmostEqual(d8["xi_mesh_nm"], 49.4975, delta=1e-3)
        self.assertAlmostEqual(d0["alpha"], 0.8143, delta=5e-4)
        self.assertAlmostEqual(d8["alpha"], 0.1523, delta=5e-4)
        self.assertAlmostEqual(d0["ogston_static_void_k"], 0.8443, delta=5e-4)
        self.assertAlmostEqual(d8["ogston_static_void_k"], 0.2581, delta=5e-4)
        self.assertAlmostEqual(d0["eta_0_pa_s"], 0.0547, delta=5e-4)
        self.assertAlmostEqual(d0["eta_cilia_10s_pa_s"], 0.0340, delta=5e-4)
        self.assertAlmostEqual(d8["eta_cilia_10s_pa_s"], 1.0618, delta=1e-3)
        self.assertAlmostEqual(d8["eta_cough_100s_pa_s"], 0.2128, delta=1e-3)

        self.assertFalse(d_small_hi["sterically_caged"])
        self.assertTrue(d_small_hi["plug_solids"])
        self.assertTrue(d_caged_low["sterically_caged"])
        self.assertFalse(d_caged_low["plug_solids"])

        printed = tuple(r["value"] for r in p03.FOLIO["readouts"])
        self.assertEqual(printed, d0["readouts"])

    def test_negative_controls_and_planted_defect(self) -> None:
        with self.assertRaisesRegex(ValueError, r"solids_pct must be in"):
            self.v.evaluate_mucus_rheology(0.0, 65.0)
        with self.assertRaisesRegex(ValueError, r"dp_nm must be positive"):
            self.v.evaluate_mucus_rheology(2.0, -5.0)
        with self.assertRaisesRegex(ValueError, r"shear_rate_s must be non-negative"):
            self.v.carreau_viscosity_pa_s(2.0, -1.0)

        normal = self.v.run_verification(planted_defect=False)
        self.assertEqual(normal["status"], "PASS")
        planted = self.v.run_verification(planted_defect=True)
        self.assertEqual(planted["status"], "FAIL")
        self.assertIn("de Gennes mesh shrinkage monotonicity failed", planted["failures"])
        self.assertTrue(any("Carreau shear-thinning failed" in f for f in planted["failures"]))
        self.assertTrue(any("3D Crofton Ogston MC CF benchmark mismatch" in f for f in planted["failures"]))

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
        p03_block = js[js.index('if (slug === "p03")'):]
        p03_block = p03_block[: p03_block.index('if (slug === "p04")')]
        self.assertNotIn(".innerHTML", p03_block)
        self.assertNotIn(".style.", p03_block)
        self.assertNotIn("φ =", p03_block)
        self.assertIn('initPhysSlug === "p03"', js)
        self.assertIn('curPhysSlug === "p03"', js)

        ids = [
            "p-slider-atp", "p-slider-vm", "out-atp", "out-vm", "tp-inline-atp",
            "out-eff", "out-ratio", "out-r2", "out-status", "out-status-box",
            "tp-p03-active-line", "tp-p03-banner-text", "tp-p03-sub-text",
        ]
        cases = [[2.0, 65.0], [5.0, 65.0], [8.0, 65.0], [10.0, 20.0], [3.0, 150.0], [1.0, 20.0], ["NaN", "NaN"]]
        harness = f"""
class El {{
  constructor(id) {{ this.id = id; this.value = ''; this.textContent = ''; this.dataset = {{}}; this.attrs = {{}}; this.listeners = {{}}; }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
async function runLang(lang) {{
  const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
  nodes['p-slider-atp'].value = '2.0';
  nodes['p-slider-vm'].value = '65.0';
  const liveBadge = new El('badge');
  globalThis.window = {{ location: {{ pathname: '/physics/p03/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? lang : null) }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'p03' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'p03' }};
      if (sel.includes('data-svg-live-telemetry')) return liveBadge;
      if (sel.startsWith('#')) return nodes[sel.slice(1)] || null;
      return null;
    }},
    querySelectorAll: () => [],
  }};
  const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});
  initPlateSolvers(globalThis.document);
  const snap = () => ({{
    badge: liveBadge.textContent,
    inline: nodes['tp-inline-atp'].textContent,
    readouts: [nodes['out-eff'].textContent, nodes['out-ratio'].textContent, nodes['out-r2'].textContent, nodes['out-status'].textContent],
    alert: nodes['out-status-box'].attrs['data-alert'] || '',
    y2: nodes['tp-p03-active-line'].attrs.y2 || '',
    banner: nodes['tp-p03-banner-text'].textContent,
    sub: nodes['tp-p03-sub-text'].textContent,
  }});
  const init = snap();
  const rows = [];
  for (const [a, b] of {json.dumps(cases)}) {{
    nodes['p-slider-atp'].value = String(a);
    nodes['p-slider-vm'].value = String(b);
    nodes['p-slider-atp'].listeners['input']();
    rows.push(snap());
  }}
  return {{ init, rows }};
}}
console.log(JSON.stringify({{ en: await runLang('en'), es: await runLang('es-MX') }}));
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

        svg = p03.LONGFORM_DATA["svg"]
        init_en = payload["en"]["init"]
        self.assertEqual(init_en["badge"], f"[LIVE P03] {p03.FOLIO['readouts'][0]['value']}")
        self.assertEqual(init_en["inline"], "w = 2.0%")
        self.assertIn(f'y2="{init_en["y2"]}"', svg)
        self.assertIn(f'>{init_en["banner"]}</text>', svg)
        self.assertIn(f'>{init_en["sub"]}</text>', svg)

        pts = [(2.0, 65.0), (5.0, 65.0), (8.0, 65.0), (10.0, 20.0), (3.0, 150.0), (1.0, 20.0), (2.0, 65.0)]
        for (w, dp), js_row in zip(pts, payload["en"]["rows"]):
            py_res = self.v.evaluate_mucus_rheology(w, dp)
            self.assertEqual(tuple(js_row["readouts"]), py_res["readouts"])
            self.assertEqual(js_row["alert"], "true" if py_res["sterically_caged"] else "false")

        self.assertIn("modelo", payload["es"]["init"]["readouts"][0])
        self.assertEqual(
            payload["es"]["init"]["readouts"][3],
            self.v.evaluate_mucus_rheology(2.0, 65.0)["regime_es"],
        )

    def test_grounding_and_clean_prose_invariants(self) -> None:
        from folios.headlines import supports

        for q in supports("p03", "en"):
            self.assertIn(q, p03.LONGFORM_DATA["act1_plain_bridge"])
        for q in supports("p03", "es"):
            self.assertIn(q, p03.ES_TRANSLATION["plain_es"])

        raw_blob = json.dumps([p03.FOLIO, p03.LONGFORM_DATA, p03.ES_TRANSLATION], ensure_ascii=False)
        self.assertNotIn("300 nm", raw_blob)
        self.assertNotIn("0.94", raw_blob)
        self.assertNotIn("0.38", raw_blob)
        self.assertNotIn("68 nm", raw_blob)
        self.assertNotIn("79.3286", raw_blob)
        self.assertIn("ClinicalTrials.gov does not evaluate safety or efficacy", p03.LONGFORM_DATA["cf_bridge"])
        self.assertIn("NCT04378153", p03.LONGFORM_DATA["cf_bridge"])
        self.assertIn("NCT06350474", p03.LONGFORM_DATA["cf_bridge"])
        self.assertIn("not medical advice", p03.LONGFORM_DATA["cf_bridge"])
        self.assertIn("no asesoría médica", p03.ES_TRANSLATION["bridge_es"])
        self.assertTrue(any("no asesoría médica" in r for r in p03.ES_TRANSLATION["rules_es"]))

        if EN_HTML.exists() and ES_HTML.exists():
            en_txt = EN_HTML.read_text(encoding="utf-8")
            es_txt = ES_HTML.read_text(encoding="utf-8")
            self.assertIn("verify_p03_mucus_rheology.py", en_txt)
            self.assertIn("verify_p03_mucus_rheology.py", es_txt)
            self.assertTrue(SKILL_MD.exists())
            skill_txt = SKILL_MD.read_text(encoding="utf-8")
            self.assertIn("verify_p03_mucus_rheology.py", skill_txt)
            self.assertIn("not medical advice", skill_txt)


if __name__ == "__main__":
    unittest.main()
