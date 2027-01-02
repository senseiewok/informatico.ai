#!/usr/bin/env python3
"""The site may only claim a verifier where one exists and can fail.

A skill is `verified` when a hand-written verify_*.py is on disk; otherwise it is plain text and its
page must say its values are stated in the essay. On 2026-11-13, 54 generated scripts that printed
PASS without computing anything were removed. These tests keep that from coming back.
"""
from __future__ import annotations

import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from folios.classics import SPECIAL_FEATURES  # noqa: E402  (special features live under a pillar but are not folios)
SRC = ROOT / "src"
SKILLS = ROOT / "skills"
PILLARS = ("engineering", "architecture", "physics", "math")
# Phrases that assert a script checked something. None may appear on the page of a text skill.
FORBIDDEN = (
    "Verified deterministically",
    "Kernel Verification",
    "PASS · VERIFIED",
    "machine-checked falsification rules",
    "zero drift across all 48",
    "certified by our offline verification kernel",
    "Download Python Tool",
    "Download Python Verifier",
    "data-py-source",
    "Primary Verification Kernel",
)

_spec = importlib.util.spec_from_file_location("verify_all", SKILLS / "verify_all_48_folios.py")
runner = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(runner)


def has_verifier(pillar: str, slug: str) -> bool:
    return any((SKILLS / pillar / slug).glob("verify_*.py"))


def pillar_pages() -> list[tuple[str, str, Path]]:
    out = []
    for pillar in PILLARS:
        for page in sorted((SRC / pillar).glob("*/index.html")):
            slug = page.parent.name
            if slug in SPECIAL_FEATURES:
                continue  # special features have their own verifier tests (skills/classics/)
            out.append((pillar, slug, page))
            twin = SRC / "es-mx" / pillar / slug / "index.html"
            if twin.is_file():
                out.append((pillar, slug, twin))
    return out


class VerifierClaimTests(unittest.TestCase):
    def test_every_verifier_on_disk_can_fail(self) -> None:
        scripts = runner.discover()
        self.assertTrue(scripts)
        for path in scripts:
            source = path.read_text(encoding="utf-8")
            self.assertIn("--planted-defect", source, path.name)
            self.assertFalse(runner.reacts_only_to_the_flag(source), f"{path.name}: planted-defect mode only prints or exits")
            self.assertNotRegex(source, r'return \{\s*"status": "PASS",\s*"verdict": "PASS",', f"{path.name}: unconditional PASS")

    def test_the_guard_catches_the_cheapest_fake_and_accepts_a_real_one(self) -> None:
        fake = 'import sys, json\nif "--planted-defect" in sys.argv:\n    sys.exit(1)\nprint(json.dumps({"status": "PASS"}))\n'
        fake2 = ('import sys, json\nplanted = "--planted-defect" in sys.argv\nif planted:\n    print(json.dumps({"status": "FAIL"}))\n'
                 '    raise SystemExit(1)\nprint(json.dumps({"status": "PASS"}))\n')
        real = ('import sys, json\n\ndef area(w, h, planted_defect=False):\n    return w * h + (1 if planted_defect else 0)\n\n'
                'planted = "--planted-defect" in sys.argv\nok = area(3, 4, planted_defect=planted) == 12\n'
                'print(json.dumps({"status": "PASS" if ok else "FAIL"}))\nsys.exit(0 if ok else 1)\n')
        self.assertTrue(runner.reacts_only_to_the_flag(fake))
        self.assertTrue(runner.reacts_only_to_the_flag(fake2))
        self.assertFalse(runner.reacts_only_to_the_flag(real))

    def test_no_pillar_or_bounty_skill_has_a_generated_script(self) -> None:
        for folder in PILLARS + ("bounties",):
            for script in (SKILLS / folder).glob("*/verify_*.py"):
                self.assertIn("--planted-defect", script.read_text(encoding="utf-8"),
                              f"{script.relative_to(ROOT).as_posix()} cannot fail; the generator must never write one")

    def test_text_skill_pages_claim_no_verifier(self) -> None:
        pages = pillar_pages()
        self.assertGreaterEqual(len(pages), 96)
        for pillar, slug, page in pages:
            if has_verifier(pillar, slug):
                continue
            text = page.read_text(encoding="utf-8")
            rel = page.relative_to(SRC).as_posix()
            for phrase in FORBIDDEN:
                self.assertNotIn(phrase, text, f"{rel} still says {phrase!r}")
            self.assertNotRegex(text, rf"skills/{pillar}/{slug}/verify_[a-z0-9_]+\.py", f"{rel} names a script that does not exist")
            self.assertIn("Stated in the essay", text, f"{rel} must say where its reference values come from")

    def test_text_skill_files_say_what_is_not_checked(self) -> None:
        for pillar in PILLARS:
            for skill in sorted((SKILLS / pillar).glob("*/SKILL.md")):
                text = skill.read_text(encoding="utf-8")
                rel = skill.relative_to(ROOT).as_posix()
                self.assertNotIn("Primary Verification Kernel", text, rel)
                self.assertNotIn("Tectonic Identity", text, rel)
                if has_verifier(pillar, skill.parent.name):
                    self.assertIn("## Check it yourself", text, rel)
                else:
                    self.assertIn("## What is and is not checked", text, rel)
                    self.assertIn("No script in this repository recomputes them yet", text, rel)

    def test_repository_docs_link_no_missing_verifier(self) -> None:
        for doc in ("README.md", "bounties/PUBLISHING_PROOF.md", "SECURITY.md", "CONTRIBUTING.md", "AGENTS.md"):
            text = (ROOT / doc).read_text(encoding="utf-8")
            for target in re.findall(r"\]\((skills/[^)\s]+verify_[^)\s]+\.py)\)", text):
                self.assertTrue((ROOT / target).is_file(), f"{doc} links a verifier that does not exist: {target}")
            self.assertNotIn("54/54", text, doc)
            self.assertNotIn("89/89", text, doc)

    def test_home_counts_verifiers_from_disk(self) -> None:
        count = len(runner.discover())
        # The sentence moved from the cover's hero to /about/ ("For builders and coders") on 2026-11-28.
        home = (SRC / "index.html").read_text(encoding="utf-8")
        about = (SRC / "about" / "index.html").read_text(encoding="utf-8")
        self.assertIn(f"{count} verifiers can be run from a clone; the ", about)  # no Mathematics verifier left once M.13-M.15 were withdrawn (2026-11-17)
        self.assertNotIn("verifiers can be run from a clone", home)
        self.assertNotIn("hands you a live model, Python verifier, and AI SKILL.md", home)
        self.assertNotIn("hands you a live model, Python verifier, and AI SKILL.md", about)

    def test_pillar_skill_frontmatter_roundtrips_without_yaml_truncation(self) -> None:
        import json
        import build_longform_folios as builder
        from folios import FOLIOS_BY_PILLAR

        try:
            import yaml  # type: ignore
        except ImportError:
            yaml = None

        yaml_reserved = {"true", "false", "null", "yes", "no", "on", "off", "~"}

        def assert_valid_frontmatter(md_path, expected: str | None = None) -> None:
            md = md_path.read_text(encoding="utf-8")
            fm = re.match(r"^---\n(.*?)\n---\n", md, re.S)
            self.assertIsNotNone(fm, f"{md_path}: missing frontmatter")
            desc_lines = [ln for ln in fm.group(1).splitlines() if ln.startswith("description:")]
            self.assertEqual(len(desc_lines), 1, f"{md_path}")
            self.assertTrue(desc_lines[0].startswith("description: "), f"{md_path}: missing space after description:")
            raw_val = desc_lines[0][len("description: "):].strip()
            self.assertTrue(raw_val, f"{md_path}: empty description")
            if raw_val[0] in ('"', "'"):
                self.assertTrue(raw_val.startswith('"') and raw_val.endswith('"'), f"{md_path}: malformed quoted scalar")
                parsed_val = json.loads(raw_val)
            else:
                self.assertIsNone(re.search(r":(?:\s|$)", raw_val), f"{md_path}: unquoted colon indicator")
                self.assertIsNone(re.search(r"(?:^|\s)#", raw_val), f"{md_path}: unquoted '#'")
                self.assertNotIn(raw_val.lower(), yaml_reserved, f"{md_path}: unquoted reserved YAML scalar")
                self.assertNotIn(raw_val, {"-", "?"}, f"{md_path}: unquoted block indicator")
                self.assertNotIn(raw_val[0], "[{*&!|>%@`\"'", f"{md_path}: unquoted leading YAML indicator")
                self.assertFalse(raw_val.startswith(("- ", "? ")), f"{md_path}: unquoted sequence/mapping prefix")
                parsed_val = raw_val
            if expected is not None:
                self.assertEqual(parsed_val, expected, f"{md_path}")
            if yaml is not None:
                loaded = yaml.safe_load(fm.group(1))
                self.assertIsInstance(loaded.get("description"), str, f"{md_path}")
                if expected is not None:
                    self.assertEqual(loaded["description"], expected, f"{md_path}")

        for pillar, items in FOLIOS_BY_PILLAR.items():
            for f in items:
                slug = f["slug"]
                expected = builder.decf_title(f["skill"]["description"])
                assert_valid_frontmatter(SKILLS / pillar / slug / "SKILL.md", expected)
        for extra_group in ("bounties", "toolchain"):
            for md_path in sorted((SKILLS / extra_group).glob("*/SKILL.md")):
                assert_valid_frontmatter(md_path)
        for edge in ("", "a:\tb", "-", "?", "yes", "foo #3-SAT", "cable net: masses"):
            quoted = builder._yaml_quote_scalar(edge)
            self.assertEqual(json.loads(quoted), edge)


if __name__ == "__main__":
    unittest.main()
