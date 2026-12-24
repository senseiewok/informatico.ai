#!/usr/bin/env python3
"""Parity, negative-control, and grounding regression tests for Mathematics Folio M.14."""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.math import m14  # noqa: E402
from folios.plate_alts import PLATE_ALTS  # noqa: E402
from folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402

VERIFIER = ROOT / "skills" / "math" / "m14" / "verify_m14_sphere_packing.py"
SKILL_MD = ROOT / "skills" / "math" / "m14" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "math" / "m14" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m14" / "index.html"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m14_sphere_packing", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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


class M14ImproveParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_edition_dates_and_plate_alt_preserved(self) -> None:
        self.assertEqual(m14.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(m14.FOLIO["date_published"], "2026-11-21")
        self.assertEqual(m14.FOLIO["date_redated"], "2026-11-21")
        self.assertEqual(m14.PLATE_CAPTION["alt"], PLATE_ALTS["m14"])

    def test_skill_frontmatter_is_strict_yaml_safe_with_planted_defects(self) -> None:
        md_text = SKILL_MD.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "sphere-packing-cohn-elkies")
        self.assertEqual(parsed.get("description"), m14.FOLIO["skill"]["description"])
        try:
            import yaml  # type: ignore  # noqa: PLC0415
        except ImportError:
            yaml = None
        if yaml is not None:
            fm_raw = md_text.split("---", 2)[1]
            y_parsed = yaml.safe_load(fm_raw)
            self.assertEqual(y_parsed["description"], m14.FOLIO["skill"]["description"])

        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: bound: radial function\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: bound:\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unescaped double quote"):
            parse_strict_frontmatter('---\nname: x\ndescription: "foo": "bar"\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "angle bracket"):
            parse_strict_frontmatter("---\nname: x\ndescription: f(x) <= 0\n---\nbody\n")

    def test_scite_separation_playground_direction_and_spanish_fraction(self) -> None:
        scite = m14.FOLIO["scite"]
        self.assertEqual(scite["citing_publications"], 377)
        self.assertEqual(scite["total_smart_citations"], 549)
        self.assertEqual(
            scite["supporting"] + scite["mentioning"] + scite["contrasting"] + scite["unclassified"],
            549,
        )
        self.assertIn("377 citing publications and 549 classified citation statements", scite["summary"])
        self.assertIn("[observed: Scite ML citation classification, accessed 2026-11-21]", scite["summary"])

        self.assertIn("quinta parte", m14.ES_TRANSLATION["act1_dropcap_es"])
        self.assertNotIn("veintava parte", m14.ES_TRANSLATION["act1_dropcap_es"])

        pg = PLAYGROUNDS_META["m14"]
        self.assertIn("thins out across 3D, 8D, and 24D", pg["prompt_en"])
        self.assertNotIn("densifies", pg["prompt_en"].lower())
        self.assertIn("en 3D, 8D y 24D", pg["prompt_es"])

        en_txt = EN_HTML.read_text(encoding="utf-8")
        es_txt = ES_HTML.read_text(encoding="utf-8")
        self.assertNotRegex(en_txt, r"Everyday Analogy:</strong>\s*Everyday analogy")
        self.assertNotRegex(es_txt, r"Analog&iacute;a cotidiana:</strong>\s*Una analog[íi]a cotidiana")
        self.assertIn("Where the analogy stops:", en_txt)
        self.assertIn("Dónde termina la analogía:", es_txt)
        self.assertIsNone(re.search(r"\bdemuestra\w*", es_txt, re.I))
        en_bridge_sents = len([s for s in re.split(r"[.!?]+\s+", m14.LONGFORM_DATA["act1_plain_bridge"].strip()) if s])
        es_bridge_sents = len([s for s in re.split(r"[.!?]+\s+", m14.ES_TRANSLATION["plain_es"].strip()) if s])
        self.assertLessEqual(abs(en_bridge_sents - es_bridge_sents), 2)

    def test_verifier_negative_controls_and_planted_defect_cli(self) -> None:
        with self.assertRaisesRegex(ValueError, r"Dimension d must be an integer in 2\.\.24"):
            self.v.ce_rational_params(True, 3)
        with self.assertRaisesRegex(ValueError, r"Dimension d must be an integer in 2\.\.24"):
            self.v.ce_rational_params(1, 3)
        with self.assertRaisesRegex(ValueError, r"P_hat\(0\)=0 <= 0"):
            self.v.verify_cohn_elkies_poly(8, [Fraction(0), Fraction(1)])
        with self.assertRaisesRegex(ValueError, r"Cohn-Elkies dual negativity"):
            self.v.verify_cohn_elkies_bound(4, Fraction(7, 4), [Fraction(19, 2)], planted_defect=True)
        inter_grid = self.v.mul_poly_exact(
            [Fraction(2), Fraction(1)],
            [Fraction(1, 64) - Fraction(1, 100), Fraction(-1, 4), Fraction(1)],
        )
        with self.assertRaisesRegex(ValueError, r"odd-multiplicity root on \(0, \+inf\)"):
            self.v.verify_cohn_elkies_poly(8, inter_grid)
        post_grid = self.v.mul_poly_exact([Fraction(2), Fraction(1)], [Fraction(9999), Fraction(-200), Fraction(1)])
        with self.assertRaisesRegex(ValueError, r"odd-multiplicity root on \(0, \+inf\)"):
            self.v.verify_cohn_elkies_poly(8, post_grid)
        with self.assertRaisesRegex(ValueError, r"dual tail negativity"):
            self.v.verify_cohn_elkies_poly(8, [Fraction(100000), Fraction(0), Fraction(0), Fraction(0), Fraction(-1, 1000)])
        with self.assertRaisesRegex(ValueError, r"non-zero leading term"):
            self.v.verify_cohn_elkies_poly(8, [Fraction(1), Fraction(0)])
        even_phat = self.v.mul_poly_exact([Fraction(100), Fraction(-20), Fraction(1)], [Fraction(400), Fraction(-40), Fraction(1)])
        with self.assertRaisesRegex(ValueError, r"Cohn-Elkies primal tail violation"):
            self.v.verify_cohn_elkies_poly(8, even_phat)
        with self.assertRaisesRegex(ValueError, r"Shifted polynomial P\(u_cut \+ w\)"):
            self.v.verify_cohn_elkies_bound(8, Fraction(2), [Fraction(10), Fraction(22)], u_cut_override=Fraction(4))

        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        report = json.loads(ok.stdout)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["dimensions_checked"], 23)
        self.assertEqual(report["states_checked"], 46)
        self.assertEqual(
            report["kissing_enumerated"],
            {"A2": 6, "D3": 12, "D4": 24, "D5": 40, "E6": 72, "E7": 126, "E8": 240},
        )
        self.assertEqual(report["golay_g24"]["leech_kissing_number"], 196560)

        bad = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER), "--planted-defect"],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertNotEqual(bad.returncode, 0)
        bad_report = json.loads(bad.stdout)
        self.assertEqual(bad_report["status"], "FAIL")
        for tag in ("dual_negativity:", "inter_grid_sturm:", "dual_negative_tail:", "even_degree_positive_tail:", "premature_cutoff_shift:"):
            self.assertIn(tag, bad_report["error"])

    def test_solvers_js_46_state_parity_and_no_uncited_names(self) -> None:
        js = SOLVERS_JS.read_text(encoding="utf-8")
        self.assertIn('getActiveSlug() === "m14"', js)
        m_block = re.search(r'if \(slug === "m14"\)\s*\{(.*?)\n      \}\n\n      if \(slug === "m02"\)', js, re.S)
        self.assertIsNotNone(m_block, "m14 solver block not found in solvers.mjs")
        block = m_block.group(1) if m_block else ""
        self.assertIn('syncSvgStageTelemetry("m14", barrierOut.textContent)', block)
        for uncited in ("FEJES TÓTH", "Blichfeldt", "Minkowski"):
            self.assertNotIn(uncited, block)

        row_rx = re.compile(
            r"^\s*(\d+):\s*\{\s*3:\s*\{\s*b:\s*([0-9.]+),\s*rc:\s*([0-9.]+)\s*\},\s*5:\s*\{\s*b:\s*([0-9.]+),\s*rc:\s*([0-9.]+)\s*\}\s*\}",
            re.M,
        )
        js_rows = {int(m.group(1)): (float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5))) for m in row_rx.finditer(block)}
        self.assertEqual(len(js_rows), 23)
        report = self.v.run_verification(planted_defect=False)
        for d in range(2, 25):
            b3_js, rc3_js, b5_js, rc5_js = js_rows[d]
            entry = report["all_dimensions"][str(d)]
            lat_d = entry["lattice"]["density"]
            self.assertLess(lat_d, b5_js)
            self.assertLess(b5_js, b3_js)
            self.assertAlmostEqual(b3_js, entry["deg3"]["density_upper_bound"], places=8)
            self.assertAlmostEqual(rc3_js, round(entry["deg3"]["r_cut"], 4), places=4)
            self.assertAlmostEqual(b5_js, entry["deg5"]["density_upper_bound"], places=8)
            self.assertAlmostEqual(rc5_js, round(entry["deg5"]["r_cut"], 4), places=4)

        b24_5 = js_rows[24][2]
        leech_d = report["lattices"]["d24_Leech"]["density"]
        self.assertEqual(f"{b24_5 / leech_d:.4f}x", "4.6410x")
        self.assertEqual(m14.FOLIO["readouts"][1]["label"], "Laguerre Cohn–Elkies Upper Bound")
        self.assertEqual(m14.FOLIO["readouts"][1]["value"], "0.303541 (M = 5, r_cut = 1.6683, model)")

        truncated_js = re.sub(r"^\s*24:\s*\{\s*3:\s*\{[^\n]+$", "", js, count=1, flags=re.M)
        with self.assertRaisesRegex(AssertionError, r"M14_CE_TABLE keys drifted"):
            self.v.verify_solvers_js_table(truncated_js, report["all_dimensions"])

    def test_citation_exact_years_and_sidenote_solver_accuracy(self) -> None:
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        doi_re = re.compile(r"10\.\d{4,9}/[^\s,;\"')\]\\<]+")
        for src in m14.LONGFORM_DATA["sources"]:
            m_doi = doi_re.search(src)
            m_yr = re.search(r"\((\d{4})\)", src)
            if m_doi and m_yr:
                doi_key = "doi:" + m_doi.group(0).rstrip(".").lower()
                self.assertIn(doi_key, cache)
                self.assertEqual(int(m_yr.group(1)), cache[doi_key]["year"], src)

        for field_val in (m14.LONGFORM_DATA["act4_deepening"], m14.ES_TRANSLATION["act4_deepening_es"]):
            self.assertNotIn("Li (2024", field_val)
            self.assertIn("Li (2025", field_val)
            self.assertIsNone(re.search(r"\b(?:proved|demostró)\b", field_val, re.I))

        sn2_en = m14.FOLIO["sidenote_2"]["body"]
        sn2_es = m14.ES_TRANSLATION["sidenote_2_es"]["body"]
        self.assertNotIn("(norm² = 32 in (1/√8) ℤ²⁴)", sn2_en)
        self.assertNotIn("(norma² = 32 en (1/√8) ℤ²⁴)", sn2_es)
        self.assertIn("unscaled", sn2_en)
        self.assertIn("sin escalar", sn2_es)
        self.assertIn("codeword enumeration", sn2_en)
        self.assertIn("enumeración directa de palabras", sn2_es)

        self.assertIn("f̂(0) > 0", m14.LONGFORM_DATA["act1_body"])
        self.assertIn("f̂(0) > 0", m14.ES_TRANSLATION["act1_body_es"])

        self.assertNotIn("radial profile", m14.LONGFORM_DATA["walkthrough"][2])
        self.assertNotIn("perfil radial", m14.ES_TRANSLATION["walkthrough_es"][2])
        self.assertIn("beso", m14.ES_TRANSLATION["act1_body_es"].lower())


if __name__ == "__main__":
    unittest.main()
