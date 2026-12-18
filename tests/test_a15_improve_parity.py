"""Regression tests for Folio A.15 improve-mode grounding, YAML frontmatter, US-English parity, and playground labels."""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from folios.architecture import a15  # noqa: E402
from folios.plate_alts import PLATE_ALTS, PLATE_CAPTION_OVERRIDES  # noqa: E402
from folios.playgrounds_meta import PLAYGROUNDS_META  # noqa: E402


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


class A15ImproveParityTests(unittest.TestCase):
    def test_edition_and_plate_caption_stay_aligned_without_cosmetic_redating(self) -> None:
        self.assertEqual(a15.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(a15.FOLIO["date_published"], "2026-11-28")
        self.assertEqual(a15.FOLIO["date_redated"], "2026-11-28")
        self.assertEqual(a15.PLATE_CAPTION["alt"], PLATE_ALTS["a15"])
        self.assertEqual(a15.PLATE_CAPTION["caption"], PLATE_CAPTION_OVERRIDES["a15"])

    def test_skill_frontmatter_is_strict_yaml_safe_with_planted_defects(self) -> None:
        skill_path = ROOT / "skills" / "architecture" / "a15" / "SKILL.md"
        md_text = skill_path.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "force-density-cable-net")
        self.assertEqual(parsed.get("description"), a15.FOLIO["skill"]["description"])
        try:
            import yaml  # type: ignore  # noqa: PLC0415
        except ImportError:
            yaml = None
        if yaml is not None:
            fm_raw = md_text.split("---", 2)[1]
            y_parsed = yaml.safe_load(fm_raw)
            self.assertEqual(y_parsed["description"], a15.FOLIO["skill"]["description"])

        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: method: fixing ratios\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: method:\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unescaped double quote"):
            parse_strict_frontmatter('---\nname: x\ndescription: "foo": "bar"\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "angle bracket"):
            parse_strict_frontmatter("---\nname: x\ndescription: bound |e| <= t/6\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "angle bracket"):
            parse_strict_frontmatter('---\nname: x\ndescription: "bound |e| <= t/6"\n---\nbody\n')

    def test_us_english_and_non_design_boundaries_across_en_es_and_skill(self) -> None:
        uk_rx = re.compile(r"\b(?:centre|centres|metre|metres|centimetre|centimetres|neighbour|neighbours|cancelled)\b", re.I)
        for rel in (
            "src/architecture/a15/index.html",
            "src/es-mx/architecture/a15/index.html",
            "skills/architecture/a15/SKILL.md",
            "tools/folios/architecture/a15.py",
        ):
            txt = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIsNone(uk_rx.search(txt), f"UK spelling remained in {rel}: {uk_rx.search(txt)}")

        self.assertIn("not a design method", a15.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertIn("none of its numbers may be used on a real structure", a15.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertNotIn("Klaus Linkwitz", a15.LONGFORM_DATA["act1_dropcap"])
        self.assertNotIn("Hans-Jörg Schek", a15.LONGFORM_DATA["act1_dropcap"])
        self.assertIn("prestressed cable-net structures", a15.LONGFORM_DATA["act1_dropcap"])
        self.assertIn("no un método de diseño", a15.ES_TRANSLATION["plain_es"].lower())
        self.assertIn("estructura real", a15.ES_TRANSLATION["plain_es"].lower())
        rules_joined = " ".join(a15.FOLIO["skill"]["rules"]).lower()
        self.assertIn("not a design method", rules_joined)
        self.assertIn("none of its numbers may be used on a real structure", rules_joined)
        self.assertIn("fixed text", a15.FOLIO["readouts"][3]["label"].lower())

    def test_playground_avoids_minimal_surface_mislabel_and_keeps_en_es_numeric_parity(self) -> None:
        pg_meta = PLAYGROUNDS_META["a15"]
        for key in ("prompt_en", "prompt_es", "aria_en", "aria_es"):
            self.assertNotRegex(pg_meta[key], r"(?i)minimal\s+surface|superficie\s+m[íi]nima")

        pg_js = (ROOT / "src" / "modules" / "playgrounds-architecture.mjs").read_text(encoding="utf-8")
        m = re.search(r"function a15\(pg\)\s*\{(.*?)\n\}\n\n// =", pg_js, re.S)
        self.assertIsNotNone(m, "function a15(pg) block not found in playgrounds-architecture.mjs")
        block = m.group(1) if m else ""
        self.assertNotRegex(block, r"(?i)minimal\s+saddle|superficie\s+m[íi]nima|for all 7×7 nodes|catenar")
        self.assertIn("const peakM = (peak / 9).toFixed(1);", block)
        self.assertIn("peak mast ${peakM} m", block)
        self.assertIn("mástil máximo ${peakM} m", block)

    def test_verifier_passes_normal_rejects_planted_defects_and_raises_named_errors(self) -> None:
        v_path = ROOT / "skills" / "architecture" / "a15" / "verify_a15_force_density_net.py"
        spec = importlib.util.spec_from_file_location("verify_a15", v_path)
        assert spec and spec.loader
        v_mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(v_mod)

        with self.assertRaisesRegex(ValueError, r"Force density must be positive"):
            v_mod.force_density_solve(q_kn_m=0.0)
        with self.assertRaisesRegex(ValueError, r"at least 2 bays"):
            v_mod.force_density_solve(n_bays=1)
        with self.assertRaisesRegex(ValueError, r"Net side must be positive"):
            v_mod.force_density_solve(side_m=-5.0)

        ok = subprocess.run([sys.executable, str(v_path)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        for defect_flag in ("--planted-defect", "--planted-defect=sign-flip"):
            bad = subprocess.run([sys.executable, str(v_path), defect_flag], capture_output=True, text=True, encoding="utf-8")
            self.assertNotEqual(bad.returncode, 0, f"{defect_flag} unexpectedly passed")


if __name__ == "__main__":
    unittest.main()
