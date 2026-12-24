#!/usr/bin/env python3
"""Parity, safety-boundary, negative-control, Node solver, and Scite cache tests for Civil Engineering Folio E.14."""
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
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.engineering import e14  # noqa: E402
from folios.headlines import HEADLINES  # noqa: E402
from folios.learning_tools_engineering import LEARNING_TOOLS_ENGINEERING  # noqa: E402

E14_PY = ROOT / "tools" / "folios" / "engineering" / "e14.py"
VERIFIER = ROOT / "skills" / "engineering" / "e14" / "verify_e14_unsaturated_suction.py"
SKILL_MD = ROOT / "skills" / "engineering" / "e14" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_JS = ROOT / "src" / "modules" / "playgrounds-engineering.mjs"
EN_HTML = ROOT / "src" / "engineering" / "e14" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "engineering" / "e14" / "index.html"

EXPECTED_E14_DOIS = (
    "10.1029/wr012i003p00513",
    "10.1139/t78-029",
    "10.2136/sssaj1980.03615995004400050002x",
    "10.1029/2000wr900090",
    "10.1029/2008wr006976",
    "10.1029/2009wr008646",
    "10.1162/qss_a_00146",
)


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e14_unsaturated_suction", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _expected_readouts(res: dict) -> tuple[str, str, str, str]:
    sigma_s = res["exact_suction_stress_kpa"]
    s_text = "0.00" if abs(sigma_s) < 0.005 else f"{sigma_s:.2f}".replace("-", "−")
    return (
        f"S_e = {res['exact_effective_saturation_se']:.3f} · K_r = {res['exact_relative_conductivity_kr']:.4f} (model)",
        f"{s_text} kPa (σ'_n = {res['exact_effective_normal_stress_kpa']:.2f} kPa, model)",
        f"FS = {res['exact_factor_of_safety']:.3f} (τ = {res['exact_shear_demand_kpa']:.2f} kPa, model)",
        str(res["regime"]),
    )


def parse_strict_frontmatter(md_text: str) -> dict[str, str]:
    """Stdlib YAML frontmatter check matching strict PyYAML scalar rules."""
    fm = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", md_text, re.S)
    if not fm:
        raise ValueError("missing YAML frontmatter")
    parsed: dict[str, str] = {}
    for raw_line in fm.group(1).splitlines():
        key, sep, val = raw_line.partition(":")
        if sep != ":" or not key.strip():
            raise ValueError(f"invalid YAML mapping line: {raw_line!r}")
        val = val.strip()
        if val:
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                q = val[0]
                inner = val[1:-1]
                if q == '"' and re.search(r'(?<!\\)"', inner):
                    raise ValueError(f"unescaped double quote inside quoted frontmatter {key.strip()}: {val}")
                if q == "'" and re.search(r"(?<!')'(?!')", inner):
                    raise ValueError(f"unescaped single quote inside quoted frontmatter {key.strip()}: {val}")
                val = inner.replace("''", "'") if q == "'" else inner.replace('\\"', '"')
            else:
                if ": " in val or val.endswith(":"):
                    raise ValueError(f"unquoted ':' mapping in frontmatter {key.strip()}: {val}")
                if re.search(r"(?:^|\s)#", val):
                    raise ValueError(f"unquoted YAML comment '#' in frontmatter {key.strip()}: {val}")
                if val[0] in "[{*&!|>%@`":
                    raise ValueError(f"unquoted YAML indicator {val[0]!r} in frontmatter {key.strip()}")
            if "<" in val or ">" in val:
                raise ValueError(f"angle bracket in frontmatter {key.strip()}: {val}")
        parsed[key.strip()] = val
    return parsed


class E14ImproveParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_edition_dates_preserved_no_cosmetic_redate(self) -> None:
        self.assertEqual(e14.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(e14.FOLIO["date_published"], "2026-11-21")
        self.assertEqual(e14.FOLIO["date_redated"], "2026-11-21")

    def test_failure_mode_safety_boundary_and_no_screening_or_design_study_labels(self) -> None:
        forbidden_rx = re.compile(r"\b(?:screening|design study|cribado|detección)\b", re.I)
        for path in (E14_PY, SKILL_MD, VERIFIER, EN_HTML, ES_HTML):
            txt = path.read_text(encoding="utf-8")
            m = forbidden_rx.search(txt)
            self.assertIsNone(m, f"Forbidden failure-mode label {m.group(0) if m else ''} in {path.name}")
            self.assertNotIn("10.194", txt, f"Misrounded 10.194 cm H2O/kPa in {path.name}")

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")

        self.assertIn("explanation, not a design method", e14.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertIn("none of its numbers may be used on a real structure", e14.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertIn("explanation, not a design method", en_txt.lower())
        self.assertIn("none of its numbers may be used on a real structure", en_txt.lower())
        self.assertIn("10.197 cm H2O", en_txt)

        self.assertIn("no un método de diseño", e14.ES_TRANSLATION["plain_es"].lower())
        self.assertIn("ninguna cifra puede usarse en un talud o estructura real", e14.ES_TRANSLATION["plain_es"].lower())
        self.assertIn("no un método de diseño", es_txt.lower())
        self.assertIn("ninguna cifra puede usarse en un talud o estructura real", es_txt.lower())
        self.assertIn("10.197 cm H2O", es_txt)

        self.assertIn("explanation, not a design method", e14.FOLIO["skill"]["rules"][0].lower())
        self.assertIn("explicación, no un método de diseño", e14.ES_TRANSLATION["rules_es"][0].lower())
        self.assertIn("explanation, not a design method", skill_txt.lower())
        self.assertIn("none of these steady-suction, constant-gamma model numbers", skill_txt.lower())

    def test_skill_frontmatter_is_strict_yaml_safe(self) -> None:
        md_text = SKILL_MD.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "unsaturated-suction-slope")
        self.assertEqual(parsed.get("description"), e14.FOLIO["skill"]["description"])
        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: slope: value\n---\nbody\n")

    def test_scite_cache_parity_and_headline_supports(self) -> None:
        self.assertEqual(e14.FOLIO["scite"], e14.LONGFORM_DATA["scite"])
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))

        doi_re = re.compile(r"10\.\d{4,9}/[^\s,;\"')\]\\<]+")
        found_dois: list[str] = []
        for src in e14.LONGFORM_DATA["sources"]:
            m_doi = doi_re.search(src)
            m_yr = re.search(r"\((\d{4})\)", src)
            self.assertIsNotNone(m_doi, src)
            self.assertIsNotNone(m_yr, src)
            assert m_doi and m_yr
            doi = m_doi.group(0).rstrip(".").lower()
            found_dois.append(doi)
            cr = cache.get(f"doi:{doi}")
            self.assertIsNotNone(cr, f"Missing doi:{doi} in folio-citations.cache.json")
            self.assertTrue(cr["found"], doi)
            self.assertEqual(int(m_yr.group(1)), cr["year"], src)

            sc = cache.get(f"scite:{doi}")
            self.assertIsNotNone(sc, f"Missing scite:{doi} in folio-citations.cache.json")
            self.assertTrue(sc["found"], doi)
            self.assertFalse(sc["retracted"], doi)
            self.assertEqual(
                sc["supporting"] + sc["mentioning"] + sc["contrasting"] + sc["unclassified"],
                sc["total_smart_citations"],
                doi,
            )
        self.assertEqual(tuple(found_dois), EXPECTED_E14_DOIS)

        scite = e14.FOLIO["scite"]
        vg_scite = cache["scite:10.2136/sssaj1980.03615995004400050002x"]
        for key in ("citing_publications", "supporting", "mentioning", "contrasting", "unclassified", "total_smart_citations"):
            self.assertEqual(scite[key], vg_scite[key], key)
        self.assertNotEqual(scite["citing_publications"], scite["total_smart_citations"])
        self.assertEqual(scite["fetched_on"], vg_scite["fetched"])
        self.assertIn(f"{vg_scite['citing_publications']:,} citing publications", scite["summary"])
        self.assertIn(f"{vg_scite['total_smart_citations']:,} classified citation statements", scite["summary"])
        self.assertIn(f"[observed: Scite ML citation classification, accessed {vg_scite['fetched']}]", scite["summary"])

        hl = HEADLINES["e14"]
        self.assertIn(hl["support_en"], e14.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], e14.ES_TRANSLATION["plain_es"])

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        expected_strip = (
            f"fetched {vg_scite['fetched']} · {vg_scite['citing_publications']:,} citing · "
            f"{vg_scite['supporting']:,} supporting · {vg_scite['mentioning']:,} mentioning · 0 retractions"
        )
        self.assertIn(expected_strip, en_txt)
        self.assertIn(expected_strip, es_txt)
        self.assertNotRegex(en_txt, r"Everyday Analogy:</strong>\s*Everyday analogy")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)

        en_sents = len([s for s in re.split(r"[.!?]+\s+", e14.LONGFORM_DATA["act1_plain_bridge"].strip()) if s])
        es_sents = len([s for s in re.split(r"[.!?]+\s+", e14.ES_TRANSLATION["plain_es"].strip()) if s])
        self.assertLessEqual(abs(en_sents - es_sents), 2)

    def test_bilingual_numeric_parity(self) -> None:
        for token in ("1.60", "1.557", "24 kPa", "0.962", "2 kPa", "2.68", "0.936", "40 kPa"):
            self.assertIn(token, e14.DISPATCH["body"])
            self.assertIn(token, e14.ES_TRANSLATION["disc_body_es"])
        for token in ("0.02", "19.0", "0.145", "18.0", "40.0 kPa", "5.2%", "0.052", "36°", "0.936", "2.320"):
            self.assertIn(token, e14.LONGFORM_DATA["act2_deepening"])
            self.assertIn(token, e14.ES_TRANSLATION["act2_deepening_es"])

    def test_verifier_assert_raises_regex_tolerance_pins_and_overflow_safety(self) -> None:
        for label, kw, expected_rx in self.v.BOUND_REJECTION_CASES:
            with self.subTest(case=label):
                with self.assertRaisesRegex(ValueError, expected_rx):
                    self.v.evaluate_unsaturated_slope(**kw)
        for label, args, expected_rx in self.v.PEAK_REJECTION_CASES:
            with self.subTest(peak_case=label):
                with self.assertRaisesRegex(ValueError, expected_rx):
                    self.v.compute_sand_peak_suction_kpa(*args)
        for label, kw, expected_rx in self.v.CRIT_REJECTION_CASES:
            with self.subTest(crit_case=label):
                with self.assertRaisesRegex(ValueError, expected_rx):
                    self.v.compute_critical_suction_kpa(**kw)

        # Large-exponent and asymptotic n = 2 overflow safety
        steep_n = self.v.evaluate_unsaturated_slope(
            matric_suction_psi_kpa=120.0, alpha_vg_inv_kpa=0.145, van_genuchten_n=300.0
        )
        self.assertEqual(steep_n["exact_effective_saturation_se"], 0.0)
        self.assertEqual(steep_n["exact_suction_stress_kpa"], 0.0)
        self.assertTrue(math.isfinite(steep_n["exact_factor_of_safety"]))

        asym_n2 = self.v.evaluate_unsaturated_slope(
            matric_suction_psi_kpa=1e160, alpha_vg_inv_kpa=0.02, van_genuchten_n=2.0
        )
        self.assertAlmostEqual(asym_n2["exact_suction_stress_kpa"], -50.0, places=9)

        # Product underflow (1e-200 * 1e-200) and product overflow (1e160 * 1e200) log-space safety
        tiny_prod = self.v.evaluate_unsaturated_slope(
            matric_suction_psi_kpa=1e-200, alpha_vg_inv_kpa=1e-200, van_genuchten_n=1.60
        )
        self.assertEqual(tiny_prod["exact_effective_saturation_se"], 1.0)
        self.assertEqual(tiny_prod["exact_relative_conductivity_kr"], 1.0)
        self.assertAlmostEqual(tiny_prod["exact_suction_stress_kpa"], -1e-200, places=210)

        huge_prod = self.v.evaluate_unsaturated_slope(
            matric_suction_psi_kpa=1e200, alpha_vg_inv_kpa=1e160, van_genuchten_n=1.5
        )
        self.assertAlmostEqual(huge_prod["exact_effective_saturation_se"] / 1e-180, 1.0, places=12)
        self.assertAlmostEqual(huge_prod["exact_suction_stress_kpa"] / (-1e20), 1.0, places=12)
        self.assertTrue(huge_prod["slope_pass"])

        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        report = json.loads(ok.stdout)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["pinned_failures"], [])
        self.assertAlmostEqual(report["dry_loam_psi_120"]["suction_stress_kpa"], -65.34, places=2)
        self.assertAlmostEqual(report["clean_sand_psi_peak_kpa"], 7.964, places=3)
        self.assertAlmostEqual(report["clean_sand_peak"]["suction_stress_kpa"], -4.52, places=2)
        self.assertAlmostEqual(report["clean_sand_peak"]["factor_of_safety"], 1.025, places=3)
        self.assertAlmostEqual(report["loam_critical_suction_kpa"], 3.27, places=2)
        self.assertAlmostEqual(report["clean_sand_dry_40kpa_chi1_defect"]["factor_of_safety"], 2.320, places=3)

        bad = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER), "--planted-defect"],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertNotEqual(bad.returncode, 0)
        bad_report = json.loads(bad.stdout)
        self.assertEqual(bad_report["status"], "FAIL")

    def test_default_readouts_node_solver_and_playground_parity(self) -> None:
        nominal = self.v.evaluate_unsaturated_slope(24.0, 34.0)
        self.assertEqual(tuple(r["value"] for r in e14.FOLIO["readouts"]), _expected_readouts(nominal))

        pg_src = PLAYGROUNDS_JS.read_text(encoding="utf-8")
        pg_body = pg_src[pg_src.index("function e14(pg)"):pg_src.index("function e15(pg)")]
        for token in (
            "psi: 40.0, beta: 36.0, alpha: 0.145, n: 2.68, gamma: 18.0, c: 0.0, phi: 32.0",
            "psi: 24.0, beta: 34.0, alpha: 0.02, n: 1.60, gamma: 19.0, c: 2.0, phi: 28.0",
            "psi: 2.0, beta: 34.0, alpha: 0.02, n: 1.60, gamma: 19.0, c: 2.0, phi: 28.0",
        ):
            self.assertIn(token, pg_body)
        self.assertNotIn("innerHTML", pg_body)

        poe = LEARNING_TOOLS_ENGINEERING["e14"]["poe"]
        self.assertIn("Monsoon Rain", poe["try_cta_en"])
        self.assertIn("Deep Lab", poe["try_cta_en"])
        self.assertNotIn("slider to 2.0 kPa in the playground", poe["try_cta_en"])
        self.assertIn("Lluvia Monzónica", poe["try_cta_es"])
        self.assertIn("Laboratorio Profundo", poe["try_cta_es"])

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        cases = [
            (24.0, 34.0),
            (2.0, 34.0),
            (0.0, 34.0),
            (4.0, 34.0),
            (6.0, 34.0),
            (120.0, 34.0),
            (0.0, 24.0),
            (24.0, 42.0),
        ]
        ids = [
            "tp-eng-phi",
            "tp-eng-radius",
            "tp-eng-phi-val",
            "tp-eng-radius-val",
            "tp-inline-phi",
            "tp-readout-kappa",
            "tp-readout-deff",
            "tp-readout-eng-r2",
            "tp-readout-perc-box",
            "tp-readout-perc",
            "tp-svg-eng-point",
        ]
        harness = f"""
class El {{
  constructor(id) {{ this.id = id; this.value = ''; this.textContent = ''; this.dataset = {{}}; this.attrs = {{}}; this.listeners = {{}}; }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
nodes['tp-eng-phi'].value = '24.0';
nodes['tp-eng-radius'].value = '34.0';
const liveBadge = new El('badge');
globalThis.window = {{ location: {{ pathname: '/engineering/e14/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e14' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => sel === '[data-folio-slug]' ? {{ getAttribute: () => 'e14' }} : sel.includes('data-svg-live-telemetry') ? liveBadge : null,
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});
initPlateSolvers();
const snap = () => ({{ badge: liveBadge.textContent, ...Object.fromEntries(Object.values(nodes).map((n) => [n.id, {{ text: n.textContent, ...n.attrs }}])) }});
const out = {{ init: snap(), rows: [] }};
for (const [psi, beta] of {json.dumps(cases)}) {{
  nodes['tp-eng-phi'].value = String(psi);
  nodes['tp-eng-radius'].value = String(beta);
  nodes['tp-eng-phi'].listeners['input']();
  out.rows.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True, text=True, encoding="utf-8", timeout=20, check=True,
        )
        payload = json.loads(proc.stdout)
        readout_ids = ("tp-readout-kappa", "tp-readout-deff", "tp-readout-eng-r2", "tp-readout-perc")
        self.assertEqual(
            tuple(payload["rows"][0][k]["text"] for k in readout_ids),
            tuple(r["value"] for r in e14.FOLIO["readouts"]),
        )
        m_circle = re.search(r'<circle id="tp-svg-eng-point" cx="(\d+)" cy="(\d+)"', e14.LONGFORM_DATA["svg"])
        self.assertIsNotNone(m_circle)
        assert m_circle is not None
        self.assertEqual(payload["rows"][0]["tp-svg-eng-point"]["cx"], m_circle.group(1))
        self.assertEqual(payload["rows"][0]["tp-svg-eng-point"]["cy"], m_circle.group(2))
        for (psi, beta), got in zip(cases, payload["rows"]):
            py_res = self.v.evaluate_unsaturated_slope(matric_suction_psi_kpa=psi, slope_beta_deg=beta)
            want = _expected_readouts(py_res)
            self.assertEqual(tuple(got[k]["text"] for k in readout_ids), want, (psi, beta))
            self.assertEqual(got["tp-readout-perc-box"]["data-alert"], "false" if py_res["slope_pass"] else "true")
            self.assertEqual(got["tp-eng-phi-val"]["text"], f"{psi:.1f} kPa")
            self.assertEqual(got["tp-eng-radius-val"]["text"], f"{beta:.1f}°")
            self.assertEqual(got["tp-inline-phi"]["text"], f"ψ = {psi:.1f} kPa")
            want_cx = str(max(48, min(348, round(48 + (psi / 120.0) * 300))))
            want_cy = str(max(36, min(184, round(184 - (abs(py_res["exact_suction_stress_kpa"]) / 70.0) * 144))))
            self.assertEqual(got["tp-svg-eng-point"]["cx"], want_cx)
            self.assertEqual(got["tp-svg-eng-point"]["cy"], want_cy)


if __name__ == "__main__":
    unittest.main()
