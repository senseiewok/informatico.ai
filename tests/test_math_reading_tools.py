"""Tests and planted-defect controls for math-reading-tools.

MIT License (c) 2026 Informatico.ai
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
TOOLS_PY = ROOT / "tools" / "build_math_reading_tools_data.py"
DATA_JSON = ROOT / "src" / "data" / "math_reading_tools.json"
MJS_PATH = ROOT / "src" / "modules" / "math-reading-tools.mjs"
CSS_PATH = ROOT / "src" / "math-reading-tools.css"
TEST_PATH = Path(__file__).resolve()

sys.path.insert(0, str(ROOT / "tools"))
import build_math_reading_tools_data as builder  # noqa: E402

FORBIDDEN_UI_PATTERN = re.compile(
    r"\b(?:best|fastest|most powerful|amazing|revolutionary|perfect|miracle|"
    r"guaranteed|guarantee|certified|certify|proven|proves?|verified|verify|"
    r"whole numbers|QED|mejor|revolucionario|milagro|garantizado|certificado|"
    r"verificado|demostrado)\b|[!¡]",
    re.IGNORECASE,
)
DISALLOWED_DOM_STYLE_PATTERN = re.compile(
    r"\.(?:innerHTML|outerHTML|style)\b|insertAdjacentHTML\s*\(|setAttribute\s*\(\s*['\"]style['\"]"
)
REQUIRED_TOOL_A_CAPTION = (
    "This draws what you pasted. It does not run Lean and it does not check anything."
)
REQUIRED_TOOL_A_CAPTION_ES = (
    "Esto dibuja lo que pegaste. No ejecuta Lean ni comprueba nada."
)


def _find_node() -> str | None:
    return shutil.which("node")


def _module_uri() -> str:
    posix = MJS_PATH.resolve().as_posix()
    if not posix.startswith("/"):
        posix = "/" + posix
    return "file://" + quote(posix, safe="/:")


def _run_node_harness(script: str) -> dict:
    node = _find_node()
    if not node:
        raise unittest.SkipTest("node is not installed on PATH; skipping JS harness")
    proc = subprocess.run(
        [node, "--input-type=module", "-e", script],
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=30,
    )
    if proc.returncode != 0:
        raise AssertionError(f"Node exited {proc.returncode}:\n{proc.stderr}\n{proc.stdout}")
    return json.loads(proc.stdout)


def audit_axiom_classification(classifications: dict[str, str]) -> list[str]:
    """Ensure standard Lean axioms stay neutral."""
    errors = []
    for std_ax in ("propext", "Classical.choice", "Quot.sound"):
        tone = classifications.get(std_ax)
        if tone != "neutral":
            errors.append(f"Standard axiom {std_ax} has tone {tone!r}, expected 'neutral'")
    return errors


def audit_tool_a_caption(source_text: str) -> list[str]:
    """Ensure Tool A's required honesty caption is present."""
    errors = []
    if REQUIRED_TOOL_A_CAPTION not in source_text:
        errors.append("Missing required English Tool A caption")
    if REQUIRED_TOOL_A_CAPTION_ES not in source_text:
        errors.append("Missing required Spanish Tool A caption")
    return errors


def audit_svg_accessibility(source_text: str) -> list[str]:
    """Ensure every rendered SVG sets role='img', <title>, and aria-labelledby."""
    errors = []
    if 'role: "img"' not in source_text and "role: 'img'" not in source_text:
        errors.append("Missing role='img' on SVG element")
    if 'svgEl("title"' not in source_text and "svgEl('title'" not in source_text:
        errors.append("Missing <title> inside SVG")
    if '"aria-labelledby"' not in source_text and "'aria-labelledby'" not in source_text:
        errors.append("Missing aria-labelledby on SVG")
    return errors


def audit_strings_for_forbidden_words(strings_obj: dict) -> list[str]:
    """Check bilingual UI strings recursively for superlatives, !, whole numbers, or proof claims."""
    hits = []

    def walk(node, path: str) -> None:
        if isinstance(node, str):
            m = FORBIDDEN_UI_PATTERN.search(node)
            if m:
                hits.append(f"{path}: matched {m.group(0)!r} in {node!r}")
        elif isinstance(node, dict):
            for k, v in node.items():
                walk(v, f"{path}.{k}")
        elif isinstance(node, list):
            for idx, v in enumerate(node):
                walk(v, f"{path}[{idx}]")

    walk(strings_obj, "STRINGS")
    return hits


def audit_no_dom_or_style_mutations(source_text: str) -> list[str]:
    """Reject innerHTML, outerHTML, insertAdjacentHTML, .style., and style attributes."""
    return [m.group(0) for m in DISALLOWED_DOM_STYLE_PATTERN.finditer(source_text)]


class MathReadingToolsTests(unittest.TestCase):
    def test_files_exist_with_lf_and_no_private_paths(self) -> None:
        targets = (TOOLS_PY, DATA_JSON, MJS_PATH, CSS_PATH, TEST_PATH)
        private_pat = re.compile(r"C:\\Users\\|/home/[a-z0-9_]+|senseiewok\.ai", re.IGNORECASE)
        for path in targets:
            self.assertTrue(path.is_file(), f"Missing {path}")
            raw = path.read_bytes()
            self.assertNotIn(b"\r", raw, f"CR byte found in {path.name}; expected LF")
            txt = raw.decode("utf-8")
            self.assertIsNone(private_pat.search(txt), f"Private path or domain in {path.name}")

    def test_data_file_sha256_matches_and_has_169_pairs(self) -> None:
        ok, msg = builder.verify_bundle_file(DATA_JSON)
        self.assertTrue(ok, msg)
        bundle = json.loads(DATA_JSON.read_text(encoding="utf-8"))
        pairs = bundle["payload"]["nat_arithmetic"]["pairs"]
        self.assertEqual(len(pairs), 169)
        seen = {(r["a"], r["b"]) for r in pairs}
        self.assertEqual(len(seen), 169)
        for a in range(13):
            for b in range(13):
                self.assertIn((a, b), seen)

    def test_node_syntax_check_passes(self) -> None:
        node = _find_node()
        if not node:
            self.skipTest("node is not installed on PATH; skipping node --check")
        proc = subprocess.run(
            [node, "--check", str(MJS_PATH)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)

    def test_node_pure_functions_against_recorded_lean_data(self) -> None:
        mod_uri = _module_uri()
        data_uri = json.dumps(str(DATA_JSON.resolve()))
        js = f"""
import fs from 'node:fs';
import * as m from {json.dumps(mod_uri)};

const bundle = JSON.parse(fs.readFileSync({data_uri}, 'utf8'));
const check = await m.verifyDataBundle(bundle);
const grid = m.verifyNatGrid(bundle.payload.nat_arithmetic.pairs);

const axiomResults = bundle.payload.axiom_cases.map((c) => ({{
  id: c.id,
  parsed: m.parseAxiomLines(c.output),
}}));

const msgResults = bundle.payload.message_cases.map((c) => ({{
  id: c.id,
  parsed: m.parseLeanMessages(c.output),
}}));

const extraCompiler = ['Lean.ofReduceBool', 'Lean.trustCompiler'].map((n) => m.classifyAxiom(n));
const singleQuotedMsgs = m.parseLeanMessages(
  "foo.lean:2:4: error(lean.unknownIdentifier): Unknown identifier 'stepB'\\n" +
  "foo.lean:4:0: warning: declaration uses 'sorry'"
);

const natSamples = {{
  subUnderflow: m.computeNatComparison(3, 5),
  divZero: m.computeNatComparison(7, 0),
  modZero: m.computeNatComparison(7, 0),
  fraction: m.computeNatComparison(7, 2),
  exact: m.computeNatComparison(8, 2),
}};

function materializeStrings(obj) {{
  if (typeof obj === 'function') {{
    return [obj('A', 'B', 'C', 'D', 'E'), obj('A', null)];
  }}
  if (obj && typeof obj === 'object') {{
    return Object.fromEntries(Object.entries(obj).map(([k, v]) => [k, materializeStrings(v)]));
  }}
  return obj;
}}

const stringsCheck = materializeStrings({{
  en: m.STRINGS.en,
  es: m.STRINGS.es,
}});

const extraKeyCheck = await m.verifyDataBundle({{ ...bundle, extraKey: true }});
const badAxiomBrackets = m.parseAxiomLines(
  "'foo' depends on axioms: []\\n'foo' depends on axioms: [bad name]"
);

console.log(JSON.stringify({{
  check,
  grid,
  axiomResults,
  msgResults,
  extraCompiler,
  singleQuotedMsgs,
  natSamples,
  stringsCheck,
  extraKeyCheck,
  badAxiomBrackets,
}}));
"""
        out = _run_node_harness(js)
        self.assertTrue(out["check"]["ok"], out["check"])
        self.assertEqual(out["grid"]["total"], 169)
        self.assertEqual(out["grid"]["agreed"], 169)
        self.assertEqual(out["grid"]["mismatches"], [])

        ax_by_id = {row["id"]: row["parsed"] for row in out["axiomResults"]}
        self.assertEqual(len(ax_by_id["no_axioms"]["theorems"]), 1)
        self.assertEqual(ax_by_id["no_axioms"]["theorems"][0]["axioms"], [])

        std_ax = ax_by_id["standard_axioms"]["theorems"][0]["axioms"]
        self.assertEqual([a["name"] for a in std_ax], ["propext", "Classical.choice", "Quot.sound"])
        self.assertTrue(all(a["tone"] == "neutral" for a in std_ax))

        sorry_ax = ax_by_id["sorry_axiom"]["theorems"][0]["axioms"]
        self.assertEqual(sorry_ax[0]["name"], "sorryAx")
        self.assertEqual(sorry_ax[0]["tone"], "red")
        self.assertEqual(sorry_ax[0]["roleKey"], "toneSorryLabel")

        native_ax = ax_by_id["native_axiom"]["theorems"][0]["axioms"]
        self.assertEqual(native_ax[0]["tone"], "red")
        self.assertEqual(native_ax[0]["roleKey"], "toneCompilerLabel")

        custom_ax = ax_by_id["custom_axiom"]["theorems"][0]["axioms"]
        self.assertEqual(custom_ax[0]["tone"], "amber")
        self.assertEqual(custom_ax[0]["roleKey"], "toneCustomLabel")

        self.assertEqual(len(ax_by_id["multi_sample"]["theorems"]), 5)
        self.assertEqual(len(ax_by_id["multi_sample"]["unrecognized"]), 1)
        self.assertIn("declaration uses `sorry`", ax_by_id["multi_sample"]["unrecognized"][0])

        for item in out["extraCompiler"]:
            self.assertEqual(item["tone"], "red")
            self.assertEqual(item["roleKey"], "toneCompilerLabel")

        msg_by_id = {row["id"]: row["parsed"] for row in out["msgResults"]}
        self.assertEqual(msg_by_id["unknown_identifier"][0]["kind"], "unknown_identifier")
        self.assertEqual(msg_by_id["unknown_identifier"][0]["name"], "stepB")
        self.assertEqual(msg_by_id["unknown_constant"][0]["kind"], "unknown_constant")
        self.assertEqual(msg_by_id["unknown_constant"][0]["name"], "stepB")
        self.assertEqual(msg_by_id["unsolved_goals"][0]["kind"], "unsolved_goals")
        self.assertIn("⊢ P", msg_by_id["unsolved_goals"][0]["verbatim"])
        self.assertEqual(msg_by_id["declaration_uses_sorry"][0]["kind"], "declaration_uses_sorry")
        self.assertTrue(all(not x["recognized"] for x in msg_by_id["unrecognized_type_mismatch"]))
        self.assertEqual(out["singleQuotedMsgs"][0]["kind"], "unknown_identifier")
        self.assertEqual(out["singleQuotedMsgs"][1]["kind"], "declaration_uses_sorry")

        self.assertEqual(out["natSamples"]["subUnderflow"]["sub"]["lean"], 0)
        self.assertEqual(out["natSamples"]["subUnderflow"]["sub"]["usual"], -2)
        self.assertEqual(out["natSamples"]["divZero"]["div"]["lean"], 0)
        self.assertEqual(out["natSamples"]["modZero"]["mod"]["lean"], 7)
        self.assertEqual(out["natSamples"]["fraction"]["div"]["usualKind"], "fraction")
        self.assertEqual(out["natSamples"]["fraction"]["div"]["usualNumerator"], 7)
        self.assertEqual(out["natSamples"]["fraction"]["div"]["usualDenominator"], 2)

        self.assertEqual(audit_strings_for_forbidden_words(out["stringsCheck"]), [])
        self.assertFalse(out["extraKeyCheck"]["ok"])
        self.assertEqual(out["extraKeyCheck"]["reason"], "invalid_schema")
        self.assertEqual(out["badAxiomBrackets"]["theorems"], [])
        self.assertEqual(len(out["badAxiomBrackets"]["unrecognized"]), 2)

    def test_planted_defect_1_tampered_data_file_caught(self) -> None:
        bundle = json.loads(DATA_JSON.read_text(encoding="utf-8"))
        bundle["payload"]["nat_arithmetic"]["pairs"][0]["sub"] = 99
        with tempfile.TemporaryDirectory() as tmp_dir:
            bad_path = Path(tmp_dir) / "bad.json"
            bad_path.write_bytes(json.dumps(bundle).encode("utf-8"))
            ok, msg = builder.verify_bundle_file(bad_path)
            self.assertFalse(ok)
            self.assertIn("SHA-256 mismatch", msg)

        mod_uri = _module_uri()
        data_uri = json.dumps(str(DATA_JSON.resolve()))
        js = f"""
import fs from 'node:fs';
import * as m from {json.dumps(mod_uri)};
const bundle = JSON.parse(fs.readFileSync({data_uri}, 'utf8'));
bundle.payload.nat_arithmetic.pairs[0].sub = 99;
const res = await m.verifyDataBundle(bundle);
console.log(JSON.stringify(res));
"""
        out = _run_node_harness(js)
        self.assertFalse(out["ok"])
        self.assertEqual(out["reason"], "hash_mismatch")

    def test_planted_defect_2_flipped_standard_axiom_caught(self) -> None:
        mod_uri = _module_uri()
        js = f"""
import * as m from {json.dumps(mod_uri)};
const res = Object.fromEntries(
  ['propext', 'Classical.choice', 'Quot.sound'].map((n) => [n, m.classifyAxiom(n).tone])
);
console.log(JSON.stringify(res));
"""
        real_tones = _run_node_harness(js)
        self.assertEqual(audit_axiom_classification(real_tones), [])
        flipped = dict(real_tones)
        flipped["propext"] = "red"
        errs = audit_axiom_classification(flipped)
        self.assertEqual(len(errs), 1)
        self.assertIn("propext", errs[0])

    def test_planted_defect_3_deleted_caption_caught(self) -> None:
        mjs_text = MJS_PATH.read_text(encoding="utf-8")
        self.assertEqual(audit_tool_a_caption(mjs_text), [])
        planted = mjs_text.replace(REQUIRED_TOOL_A_CAPTION, "Draws axioms.")
        errs = audit_tool_a_caption(planted)
        self.assertTrue(errs)

    def test_planted_defect_4_missing_svg_title_or_role_caught(self) -> None:
        mjs_text = MJS_PATH.read_text(encoding="utf-8")
        self.assertEqual(audit_svg_accessibility(mjs_text), [])
        planted = mjs_text.replace('svgEl("title"', 'svgEl("desc"')
        self.assertTrue(audit_svg_accessibility(planted))

    def test_planted_defect_5_wrongly_clamped_nat_subtraction_caught(self) -> None:
        mod_uri = _module_uri()
        data_uri = json.dumps(str(DATA_JSON.resolve()))
        js = f"""
import fs from 'node:fs';
import * as m from {json.dumps(mod_uri)};
const bundle = JSON.parse(fs.readFileSync({data_uri}, 'utf8'));
// Plant a wrong Lean rule on the pair stream (negative subtraction for a < b)
const plantedPairs = bundle.payload.nat_arithmetic.pairs.map((r) => ({{ ...r }}));
for (let i = 0; i < 4; i += 1) {{
  const idx = plantedPairs.findIndex((r) => r.a === 0 && r.b === i + 1);
  plantedPairs[idx].sub = -(i + 1);
}}
const res = m.verifyNatGrid(plantedPairs);
console.log(JSON.stringify(res));
"""
        out = _run_node_harness(js)
        self.assertEqual(out["agreed"], 165)
        self.assertEqual(len(out["mismatches"]), 4)
        self.assertEqual(len(out["mismatches"][:3]), 3)

    def test_planted_defect_6_unrecognized_line_guessed_caught(self) -> None:
        mod_uri = _module_uri()
        js = f"""
import * as m from {json.dumps(mod_uri)};
const res = m.parseAxiomLines("'foo' depends on something weird: [propext]\\nnot an axiom line");
console.log(JSON.stringify(res));
"""
        out = _run_node_harness(js)
        self.assertEqual(out["theorems"], [])
        self.assertEqual(
            out["unrecognized"],
            ["'foo' depends on something weird: [propext]", "not an axiom line"],
        )

        # Planted defect: a guessing parser tries to recover 'foo' instead of leaving it verbatim.
        def planted_guessing_parser(line: str) -> dict:
            if "depends on" in line:
                return {"recognized": True, "theorem": "foo"}
            return {"recognized": False, "raw": line}

        planted_out = planted_guessing_parser("'foo' depends on something weird: [propext]")
        self.assertTrue(planted_out["recognized"])
        self.assertNotEqual(out["theorems"] != [], planted_out["recognized"])

    def test_planted_defect_7_forbidden_superlative_or_hype_caught(self) -> None:
        mod_uri = _module_uri()
        js = f"""
import * as m from {json.dumps(mod_uri)};
function materialize(obj) {{
  if (typeof obj === 'function') return [obj('A', 'B', 'C', 'D', 'E'), obj('A', null)];
  if (obj && typeof obj === 'object') {{
    return Object.fromEntries(Object.entries(obj).map(([k, v]) => [k, materialize(v)]));
  }}
  return obj;
}}
console.log(JSON.stringify(materialize(m.STRINGS)));
"""
        strings_obj = _run_node_harness(js)
        self.assertEqual(audit_strings_for_forbidden_words(strings_obj), [])
        planted = json.loads(json.dumps(strings_obj))
        planted["en"]["toolA"]["subtitle"] = "The best tool for Lean!"
        hits = audit_strings_for_forbidden_words(planted)
        self.assertGreaterEqual(len(hits), 1)

    def test_planted_defect_8_innerhtml_or_style_mutation_caught(self) -> None:
        mjs_text = MJS_PATH.read_text(encoding="utf-8")
        self.assertEqual(audit_no_dom_or_style_mutations(mjs_text), [])
        for bad_snippet in (
            "node.innerHTML = '<p>x</p>';",
            "node.style.color = 'red';",
            "node.setAttribute('style', 'color:red');",
        ):
            self.assertTrue(audit_no_dom_or_style_mutations(bad_snippet), bad_snippet)

    def test_css_contract_theme_targets_focus_and_reduced_motion(self) -> None:
        css = CSS_PATH.read_text(encoding="utf-8")
        self.assertIn("prefers-color-scheme: dark", css)
        self.assertIn("min-height: 44px", css)
        self.assertIn("min-width: 44px", css)
        self.assertIn(":focus-visible", css)
        self.assertIn("prefers-reduced-motion: no-preference", css)
        self.assertNotIn("url(", css)
        for m in re.finditer(r"font-size\s*:\s*([0-9.]+)px", css):
            self.assertGreaterEqual(float(m.group(1)), 12.0)


if __name__ == "__main__":
    unittest.main()
