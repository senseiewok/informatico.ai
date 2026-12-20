#!/usr/bin/env python3
"""Parity, Hottel crossed-string closure, independent Method B polar ray-quadrature cross-check,
planted-defect (-O safe), negative-control, and full 2,296-state Node ES-module solver tests
for Architecture Folio A.18."""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.folios.architecture import a18  # noqa: E402

VERIFIER_A = ROOT / "skills" / "architecture" / "a18" / "verify_a18_courtyard_canyon.py"
CHECKER_B = ROOT / "skills" / "architecture" / "a18" / "check_a18_independent_ray_radiosity.py"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PAGES = (
    ROOT / "src" / "architecture" / "a18" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a18" / "index.html",
)
SKILL_MD = ROOT / "skills" / "architecture" / "a18" / "SKILL.md"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class A18CourtyardCanyonParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.va = _load_module("verify_a18_courtyard_canyon", VERIFIER_A)
        cls.vb = _load_module("check_a18_independent_ray_radiosity", CHECKER_B)

    def test_default_readouts_hottel_closure_and_method_b_ray_quadrature_parity(self) -> None:
        ref = self.va.evaluate_canyon_pair(8.0, 60.0)
        court = ref["courtyard"]
        glass = ref["glass_avenue"]
        self.assertLess(float(court["max_vf_row_err"]), 1e-13)
        self.assertLess(float(court["max_vf_recip_err"]), 1e-12)
        self.assertLess(float(court["max_ped_vf_err"]), 1e-13)
        self.assertLess(float(court["sw_closure_err_w_m"]), 1e-9)
        self.assertLess(float(glass["sw_closure_err_w_m"]), 1e-9)

        r0, r1, r2, r3 = self.va.format_readouts(ref)
        readouts = a18.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], r0)
        self.assertEqual(readouts[1]["value"], r1)
        self.assertEqual(readouts[2]["value"], r2)
        self.assertEqual(readouts[3]["value"], r3)

        mb_court = self.vb.solve_canyon_by_ray_quadrature(8.0, 60.0, "courtyard")
        mb_glass = self.vb.solve_canyon_by_ray_quadrature(8.0, 60.0, "glass_avenue")
        self.assertAlmostEqual(float(court["svf_floor"]), mb_court["svf_floor_quad"], delta=0.002)
        self.assertAlmostEqual(float(court["tmrt_c"]), mb_court["tmrt_c"], delta=0.08)
        self.assertAlmostEqual(float(glass["tmrt_c"]), mb_glass["tmrt_c"], delta=0.08)
        self.assertAlmostEqual(float(court["q_floor_night_w_m2"]), mb_court["q_floor_night_w_m2"], delta=0.10)

    def test_negative_inputs_and_optical_closure_raise_value_error(self) -> None:
        with self.assertRaisesRegex(ValueError, r"width_m must be a finite real number"):
            self.va.evaluate_profile_state(True, 60.0)
        with self.assertRaisesRegex(ValueError, r"beta_deg must be a finite real number"):
            self.va.evaluate_profile_state(8.0, float("nan"))
        with self.assertRaisesRegex(ValueError, r"width_m must satisfy 0\.5 < width_m <= 200\.0"):
            self.va.evaluate_profile_state(0.0, 60.0)
        with self.assertRaisesRegex(ValueError, r"beta_deg must lie strictly in \(5\.0, 89\.5\)"):
            self.va.evaluate_profile_state(8.0, 90.0)
        with self.assertRaisesRegex(ValueError, r"m_strips must be an integer >= 4"):
            self.va.build_canyon_strips(8.0, 12.0, 2)
        with self.assertRaisesRegex(ValueError, r"Unknown profile_key"):
            self.va.evaluate_profile_state(8.0, 60.0, "neon_facade")
        with self.assertRaisesRegex(ValueError, r"wall optical fractions must sum to 1\.0"):
            bad = dict(self.va.PROFILES["courtyard"])
            bad["wall_rho_diff"] = 0.70
            self.va.validate_optical_profile(bad)
        with self.assertRaisesRegex(ValueError, r"floor_rho_spec must be 0\.0"):
            bad2 = dict(self.va.PROFILES["courtyard"])
            bad2["floor_rho_spec"] = 0.10
            bad2["floor_rho_diff"] = 0.18
            self.va.validate_optical_profile(bad2)
        with self.assertRaisesRegex(ValueError, r"planted_defect must be one of"):
            self.va.run_checks("bad-defect")
        with self.assertRaisesRegex(ValueError, r"planted_defect must be one of"):
            self.va.run_checks(True)  # type: ignore[arg-type]

    def test_cli_verifiers_and_all_planted_defects_under_python_O(self) -> None:
        for script in (VERIFIER_A, CHECKER_B):
            ok = subprocess.run(
                [sys.executable, "-O", "-X", "utf8", str(script)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=35,
            )
            self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
            self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

        for flag in (
            ["--planted-defect"],
            ["--planted-defect", "ignore-nocturnal-sky-trap"],
            ["--planted-defect=ignore-specular-downbounce"],
            ["--planted-defect=ignore-nocturnal-sky-trap"],
            ["--planted-defect=unbounded-shortwave-closure"],
            ["--planted-defect="],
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
            self.assertEqual(json.loads(bad.stdout)["status"], "FAIL", flag)

        bad_b = subprocess.run(
            [sys.executable, "-O", "-X", "utf8", str(CHECKER_B), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=35,
        )
        self.assertNotEqual(bad_b.returncode, 0)
        self.assertEqual(json.loads(bad_b.stdout)["status"], "FAIL")

    def test_walkthrough_experiments_and_near_threshold_formatting(self) -> None:
        wt = a18.LONGFORM_DATA["walkthrough"]

        exp1 = self.va.format_readouts(self.va.evaluate_canyon_pair(8.0, 45.0))
        self.assertIn("100.0% Floor Shade", exp1[0])
        self.assertIn("41.91 °C ≤ 50.00 °C", exp1[1])
        self.assertIn("48.73 °C (+6.81 °C vs. Courtyard", exp1[2])
        for tok in ("41.91 °C", "48.73 °C", "+6.81 °C"):
            self.assertIn(tok, wt[0])

        exp2_10 = self.va.format_readouts(self.va.evaluate_canyon_pair(10.0, 60.0))
        exp2_105 = self.va.format_readouts(self.va.evaluate_canyon_pair(10.5, 60.0))
        exp2_20 = self.va.format_readouts(self.va.evaluate_canyon_pair(20.0, 60.0))
        self.assertIn("49.96 °C ≤ 50.00 °C", exp2_10[1])
        self.assertIn("50.28 °C > 50.00 °C", exp2_105[1])
        self.assertIn("DAYTIME RADIANT OVERHEAT", exp2_105[3])
        self.assertIn("64.82 °C (−4.38 °C Unshaded Albedo · Asphalt 60.26 °C", exp2_20[2])
        for tok in ("49.96 °C", "50.28 °C", "64.82 °C", "60.26 °C", "69.20 °C"):
            self.assertIn(tok, wt[1])

        exp3_7 = self.va.format_readouts(self.va.evaluate_canyon_pair(7.0, 60.0))
        exp3_65 = self.va.format_readouts(self.va.evaluate_canyon_pair(6.5, 60.0))
        exp3_4 = self.va.format_readouts(self.va.evaluate_canyon_pair(4.0, 60.0))
        self.assertIn("31.34 W/m² ≥ 30.00", exp3_7[3])
        self.assertIn("29.50 W/m² < 30.00 · NOCTURNAL SKY-TRAP DEFICIT", exp3_65[3])
        self.assertIn("19.02 W/m² < 30.00 · NOCTURNAL SKY-TRAP DEFICIT", exp3_4[3])
        for tok in ("31.34 W/m²", "29.50 W/m²", "19.02 W/m²"):
            self.assertIn(tok, wt[2])

        dual = self.va.format_readouts(self.va.evaluate_canyon_pair(4.5, 78.0))
        self.assertIn("DAY OVERHEAT & NIGHT SKY-TRAP", dual[3])

        # Continuous near-threshold synthetic check: must widen to 3 decimals rather than printing '50.00 > 50.00'
        synth_pair = {
            "courtyard": {
                "aspect_hw": 1.20,
                "floor_shade_pct": 69.0,
                "svf_floor": 0.3620,
                "tmrt_c": 50.004,
                "t_floor_day_c": 43.6,
                "albedo_eff": 0.177,
                "q_floor_night_w_m2": 29.997,
            },
            "glass_avenue": {"tmrt_c": 52.7, "t_floor_day_c": 54.4},
            "within_day_shade": False,
            "within_night_purge": False,
        }
        sr = self.va.format_readouts(synth_pair)
        self.assertIn("50.004 °C > 50.00 °C", sr[1])
        self.assertIn("29.997 W/m² < 30.00", sr[3])

    def test_node_es_module_representative_and_boundary_grid_solver_parity(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        solvers_uri = SOLVERS_JS.resolve().as_uri()
        w_steps = [4.0 + 0.5 * i for i in range(41)]
        b_steps = [25.0 + 5.0 * j for j in range(12)] + [42.0, 43.0, 58.0, 59.0, 64.0, 67.0, 69.0, 77.0, 78.0]
        b_unique = sorted(set(b_steps))
        grid_cases = [(w, b) for w in w_steps for b in b_unique]
        edge_cases = [
            ("NaN", "NaN", 8.0, 60.0),
            ("Infinity", "Infinity", 24.0, 80.0),
            ("-Infinity", "-Infinity", 4.0, 25.0),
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
const liveBadge = new El('tp-a18-live-badge');
const nodes = {{
  'tp-arch-rise': new El('tp-arch-rise', '8.0'),
  'tp-arch-load': new El('tp-arch-load', '60'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
  'tp-a18-wall-l': new El('tp-a18-wall-l'),
  'tp-a18-wall-r': new El('tp-a18-wall-r'),
  'tp-a18-floor': new El('tp-a18-floor'),
  'tp-a18-shadow': new El('tp-a18-shadow'),
  'tp-a18-bounce-ray': new El('tp-a18-bounce-ray'),
  'tp-a18-canyon-lbl': new El('tp-a18-canyon-lbl'),
  'tp-a18-court-bar': new El('tp-a18-court-bar'),
  'tp-a18-glass-bar': new El('tp-a18-glass-bar'),
  'tp-a18-night-bar': new El('tp-a18-night-bar'),
  'tp-a18-court-lbl': new El('tp-a18-court-lbl'),
  'tp-a18-glass-lbl': new El('tp-a18-glass-lbl'),
  'tp-a18-night-lbl': new El('tp-a18-night-lbl'),
  'tp-a18-status-lbl': new El('tp-a18-status-lbl'),
}};
let docLang = 'en';
globalThis.window = {{ location: {{ pathname: '/architecture/a18/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? docLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a18' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a18' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  wLabel: nodes['tp-arch-rise-val'].textContent,
  bLabel: nodes['tp-arch-load-val'].textContent,
  inlineW: nodes['tp-inline-rise'].textContent,
  ariaText: nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
}});
const out = {{ init: snap(), rows: [], edges: [], esInline: '' }};
for (const [wVal, bVal] of {json.dumps(grid_cases)}) {{
  nodes['tp-arch-rise'].value = String(wVal);
  nodes['tp-arch-load'].value = String(bVal);
  nodes['tp-arch-rise'].listeners['input']();
  out.rows.push(snap());
}}
for (const [rawW, rawB] of {json.dumps([(e[0], e[1]) for e in edge_cases])}) {{
  nodes['tp-arch-rise'].value = rawW;
  nodes['tp-arch-load'].value = rawB;
  nodes['tp-arch-rise'].listeners['input']();
  out.edges.push(snap());
}}
docLang = 'es-MX';
nodes['tp-arch-rise'].value = '8.0';
nodes['tp-arch-load'].value = '60';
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
        self.assertEqual(init["r0"], a18.FOLIO["readouts"][0]["value"])
        self.assertEqual(init["r1"], a18.FOLIO["readouts"][1]["value"])
        self.assertEqual(init["r2"], a18.FOLIO["readouts"][2]["value"])
        self.assertEqual(init["r3"], a18.FOLIO["readouts"][3]["value"])
        self.assertEqual(init["alert"], "false")
        self.assertEqual(
            init["badge"],
            f"[LIVE A18] Daytime Courtyard Walkway T_mrt: {a18.FOLIO['readouts'][1]['value']}",
        )
        self.assertEqual(payload["esInline"], "Ancho de Calle = 8.0 m")

        self.assertEqual(len(payload["rows"]), len(grid_cases))
        for idx, (w_val, b_val) in enumerate(grid_cases):
            py = self.va.evaluate_canyon_pair(w_val, b_val)
            r0, r1, r2, r3 = self.va.format_readouts(py)
            got = payload["rows"][idx]
            self.assertEqual(got["wLabel"], f"{self.va.fmt_fixed(w_val, 1)} m")
            self.assertEqual(got["bLabel"], f"{self.va.fmt_fixed(b_val, 0)}°")
            self.assertEqual(got["r0"], r0, f"r0 mismatch at W={w_val}, beta={b_val}")
            self.assertEqual(got["r1"], r1, f"r1 mismatch at W={w_val}, beta={b_val}")
            self.assertEqual(got["r2"], r2, f"r2 mismatch at W={w_val}, beta={b_val}")
            self.assertEqual(got["r3"], r3, f"r3 mismatch at W={w_val}, beta={b_val}")
            self.assertEqual(got["alert"], "true" if py["alert"] else "false")

        for idx, (_raw_w, _raw_b, exp_w, exp_b) in enumerate(edge_cases):
            py = self.va.evaluate_canyon_pair(exp_w, exp_b)
            r0, r1, r2, r3 = self.va.format_readouts(py)
            got = payload["edges"][idx]
            self.assertEqual((got["r0"], got["r1"], got["r2"], got["r3"]), (r0, r1, r2, r3))

    def test_built_pages_skill_frontmatter_and_scite_cache_hygiene(self) -> None:
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        s1981 = cache["scite:10.1002/joc.3370010304"]
        self.assertEqual(s1981["citing_publications"], a18.FOLIO["scite"]["citing_publications"])
        self.assertEqual(s1981["contrasting"], 1)
        self.assertNotEqual(
            a18.FOLIO["scite"]["citing_publications"],
            a18.FOLIO["scite"]["supporting"] + a18.FOLIO["scite"]["mentioning"] + a18.FOLIO["scite"]["contrasting"],
        )

        en_txt = PAGES[0].read_text(encoding="utf-8")
        es_txt = PAGES[1].read_text(encoding="utf-8")
        sk_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a design method", en_txt)
        self.assertIn("none of its numbers may be used on a real structure or as clinical heat-safety advice", en_txt)
        self.assertIn("no es un método de diseño", es_txt)
        self.assertIn(
            "ninguno de sus números debe usarse en una estructura real ni como orientación clínica o de seguridad ante el calor",
            es_txt,
        )
        self.assertIn("not an architectural, urban-design, or mechanical-cooling method", sk_txt)
        self.assertIn("or as clinical heat-safety advice", sk_txt)

        # Verify every DOI and Scite external link in compiled EN and ES-MX HTML resolves to an exact clean DOI
        import re

        allowed_dois = {
            "10.1002/joc.3370010304",
            "10.1023/a:1026029822517",
            "10.1016/j.buildenv.2005.01.013",
            "10.1016/j.buildenv.2021.108459",
            "10.1007/s12273-024-1153-2",
            "10.3390/en18205433",
            "10.1162/qss_a_00146",
        }
        for page_name, html_txt in (("en", en_txt), ("es-mx", es_txt)):
            doi_hrefs = re.findall(r'href="https://doi\.org/([^"]+)"', html_txt)
            scite_hrefs = re.findall(r'href="https://scite\.ai/reports/([^"]+)"', html_txt)
            self.assertGreaterEqual(len(doi_hrefs), 7, page_name)
            for d in doi_hrefs:
                self.assertIn(d.lower(), allowed_dois, f"Corrupted DOI href in {page_name}: {d!r}")
            for s in scite_hrefs:
                self.assertIn(s.lower(), allowed_dois, f"Corrupted Scite href in {page_name}: {s!r}")

        # Verify YAML frontmatter has zero unquoted colon hazard in description
        fm = sk_txt.split("---", 2)[1]
        for line in fm.splitlines():
            if line.startswith("description:"):
                desc_body = line.split("description:", 1)[1].strip()
                self.assertNotIn(": ", desc_body)

    def test_a18_headline_support_grounding_in_both_languages(self) -> None:
        from tests.test_headlines import quoted_in, support_zones
        from tools.folios.headlines import supports

        for lang, prefix in (("en", ""), ("es", "es-mx/")):
            zones = support_zones("a18", prefix)
            for quote in supports("a18", lang):
                self.assertTrue(
                    any(quoted_in(quote, z) for z in zones),
                    f"a18 {lang} support quote missing or negated: {quote!r}",
                )


if __name__ == "__main__":
    unittest.main()
