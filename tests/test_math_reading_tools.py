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
    r"\.(?:innerHTML|outerHTML|style)\b|insertAdjacentHTML\s*\(|setAttribute\s*\(\s*['\"]style['\"]|"
    r"\beval\s*\(|new\s+Function\s*\("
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
    """Ensure every rendered SVG sets role='img', <title>, <desc>, and aria-labelledby/describedby."""
    errors = []
    if 'role: "img"' not in source_text and "role: 'img'" not in source_text:
        errors.append("Missing role='img' on SVG element")
    if 'svgEl("title"' not in source_text and "svgEl('title'" not in source_text:
        errors.append("Missing <title> inside SVG")
    if 'svgEl("desc"' not in source_text and "svgEl('desc'" not in source_text:
        errors.append("Missing <desc> inside SVG")
    if '"aria-labelledby"' not in source_text and "'aria-labelledby'" not in source_text:
        errors.append("Missing aria-labelledby on SVG")
    if '"aria-describedby"' not in source_text and "'aria-describedby'" not in source_text:
        errors.append("Missing aria-describedby on SVG")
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


GUESS_INPUT = ["'foo' depends on something weird: [propext]", "not an axiom line"]


def audit_unrecognized_kept_verbatim(input_lines: list[str], parsed: dict) -> list[str]:
    """Lines outside Lean's #print axioms grammar must come back verbatim, never as a theorem."""
    errors = []
    raws = {t.get("raw") for t in parsed["theorems"]}
    for line in input_lines:
        if line in raws:
            errors.append(f"guessed a theorem from {line!r}")
        if line not in parsed["unrecognized"]:
            errors.append(f"line not shown verbatim: {line!r}")
    return errors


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

// Not defined in Lean 4.36.0 (see reference_cases), so no special rule: amber like any other name.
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
    const X = {{ sub: 'C', div: 'C', mod: 'C', toString: () => 'C' }};
    return [obj('A', 'B', X, X, 'E'), obj('A', null, X, X)];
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
            self.assertEqual(item["tone"], "amber")
            self.assertEqual(item["roleKey"], "toneCustomLabel")
        self.assertEqual(ax_by_id["author_axiom_named_native"]["theorems"][0]["axioms"][0]["tone"], "amber")
        self.assertEqual(len(ax_by_id["wrapped_list"]["theorems"][0]["axioms"]), 4)
        self.assertEqual([t["theorem"] for t in ax_by_id["apostrophe_names"]["theorems"]], ["h''", "k'"])
        for cid, parsed in ax_by_id.items():
            if cid not in ("sorry_axiom", "multi_sample"):
                self.assertEqual(parsed["unrecognized"], [], cid)

        msg_by_id = {row["id"]: row["parsed"] for row in out["msgResults"]}
        self.assertEqual(msg_by_id["unknown_identifier"][0]["kind"], "unknown_identifier")
        self.assertEqual(msg_by_id["unknown_identifier"][0]["name"], "stepB")
        self.assertEqual(msg_by_id["unknown_constant"][0]["kind"], "unknown_constant")
        self.assertEqual(msg_by_id["unknown_constant"][0]["name"], "stepB")
        self.assertEqual(msg_by_id["unsolved_goals"][0]["kind"], "unsolved_goals")
        self.assertIn("⊢ P", msg_by_id["unsolved_goals"][0]["verbatim"])
        self.assertEqual(msg_by_id["declaration_uses_sorry"][0]["kind"], "declaration_uses_sorry")
        self.assertTrue(all(not x["recognized"] for x in msg_by_id["unrecognized_type_mismatch"]))
        # Lean 4.36.0 prints these names in backticks; the single-quoted form
        # was never recorded, so it is shown verbatim, not recognized.
        self.assertEqual(out["singleQuotedMsgs"][0]["kind"], "unrecognized")
        self.assertEqual(out["singleQuotedMsgs"][1]["kind"], "unrecognized")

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

        self.assertEqual(audit_unrecognized_kept_verbatim(GUESS_INPUT, out), [])

        # Planted defect: a guessing parser that recovers 'foo' from the odd line
        # (same output shape as parseAxiomLines). The audit must flag it.
        planted_out = {
            "theorems": [{"theorem": "foo", "axioms": [{"name": "propext", "tone": "neutral"}], "raw": GUESS_INPUT[0]}],
            "unrecognized": [GUESS_INPUT[1]],
        }
        errs = audit_unrecognized_kept_verbatim(GUESS_INPUT, planted_out)
        self.assertTrue(errs)
        self.assertTrue(any("guessed" in e for e in errs), errs)

    def test_planted_defect_7_forbidden_superlative_or_hype_caught(self) -> None:
        mod_uri = _module_uri()
        js = f"""
import * as m from {json.dumps(mod_uri)};
function materialize(obj) {{
  const X = {{ sub: 'C', div: 'C', mod: 'C', toString: () => 'C' }};
  if (typeof obj === 'function') return [obj('A', 'B', X, X, 'E'), obj('A', null, X, X)];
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
            "eval('1 + 1');",
            "new Function('return 1')();",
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


# ---------------------------------------------------------------------------
# Parser, wording, size and speed checks (review items 1 to 6).
# ---------------------------------------------------------------------------

def _css_rules(css: str) -> list[tuple[str | None, str, dict[str, str]]]:
    """Tiny CSS reader: (media prelude or None, selector text, declarations)."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    rules: list[tuple[str | None, str, dict[str, str]]] = []

    def parse_block(text: str, media: str | None) -> None:
        i = 0
        while i < len(text):
            brace = text.find("{", i)
            if brace < 0:
                return
            prelude = text[i:brace].strip()
            depth, j = 1, brace + 1
            while depth and j < len(text):
                depth += {"{": 1, "}": -1}.get(text[j], 0)
                j += 1
            body = text[brace + 1 : j - 1]
            if prelude.startswith("@media"):
                parse_block(body, prelude)
            elif not prelude.startswith("@"):
                decls = {}
                for part in body.split(";"):
                    if ":" in part:
                        k, v = part.split(":", 1)
                        decls[k.strip()] = v.strip()
                rules.append((media, prelude, decls))
            i = j

    parse_block(css, None)
    return rules


def _px(value: str) -> float:
    first = value.split()[0]
    if first.endswith("rem"):
        return float(first[:-3]) * 16
    if first.endswith("px"):
        return float(first[:-2])
    raise ValueError(value)


def _decl(rules, selector: str, prop: str, media_contains: str | None = None) -> float:
    found = None
    for media, sel, decls in rules:
        sels = [s.strip() for s in sel.split(",")]
        if selector in sels and prop in decls:
            if media_contains is None and media is None:
                found = decls[prop]
            elif media_contains and media and media_contains in media:
                found = decls[prop]
    if found is None:
        raise AssertionError(f"{selector} {prop} not found (media {media_contains})")
    return _px(found)


def svg_container_widths_at_320(css: str) -> dict[str, float]:
    """Content width of each SVG wrapper at a 320 px viewport, from the CSS box model."""
    rules = _css_rules(css)
    narrow = "max-width: 520px"
    root_pad = _decl(rules, ".mrt-root", "padding", narrow)
    card_pad = _decl(rules, ".mrt-card", "padding", narrow)
    card_border = _decl(rules, ".mrt-card", "border")
    svg_border = _decl(rules, ".mrt-svg", "border")
    widths = {}
    for name, box in (("axiom", ".mrt-theorem-box"), ("strip", ".mrt-example-box")):
        box_pad = _decl(rules, box, "padding")
        box_border = _decl(rules, box, "border")
        widths[name] = 320 - 2 * (root_pad + card_border + card_pad + box_border + box_pad + svg_border)
    return widths


def svg_font_units_in_source(mjs: str) -> list[float]:
    """Every font-size given to SVG text in the module, resolved to viewBox units."""
    consts = {m.group(1): float(m.group(2)) for m in re.finditer(r"export const (\w+) = (\d+(?:\.\d+)?);", mjs)}
    sizes = []
    for m in re.finditer(r'"font-size":\s*(?:"(\d+(?:\.\d+)?)"|String\((\w+)\))', mjs):
        sizes.append(float(m.group(1)) if m.group(1) else consts[m.group(2)])
    return sizes


class ReviewFixTests(unittest.TestCase):
    def _node(self, body: str) -> dict:
        js = f"""
import fs from 'node:fs';
import * as m from {json.dumps(_module_uri())};
const bundle = JSON.parse(fs.readFileSync({json.dumps(str(DATA_JSON.resolve()))}, 'utf8'));
const cases = Object.fromEntries(bundle.payload.axiom_cases.map((c) => [c.id, c]));
{body}
"""
        return _run_node_harness(js)

    def test_1_native_rule_is_the_lean_aux_axiom_shape(self) -> None:
        out = self._node("""
const names = ['native_example._native.native_decide.ax_1_1', 'Foo.bar._native.bv_decide.ax_2',
  'alternative_choice', 'nativeish_user', 'native', 'x._native.native_decide', 'x._native..ax_1',
  'Lean.ofReduceBool', 'Lean.trustCompiler'];
console.log(JSON.stringify({
  tones: Object.fromEntries(names.map((n) => [n, m.classifyAxiom(n).tone])),
  recordedNative: m.parseAxiomLines(cases.native_axiom.output).theorems[0].axioms[0],
  recordedAlt: m.parseAxiomLines(cases.author_axiom_named_native.output).theorems[0].axioms[0],
  reference: bundle.payload.reference_cases[0].output,
}));
""")
        tones = out["tones"]
        self.assertEqual(tones["native_example._native.native_decide.ax_1_1"], "red")
        self.assertEqual(tones["Foo.bar._native.bv_decide.ax_2"], "red")
        for amber in ("alternative_choice", "nativeish_user", "native", "x._native.native_decide",
                      "x._native..ax_1", "Lean.ofReduceBool", "Lean.trustCompiler"):
            self.assertEqual(tones[amber], "amber", amber)
        self.assertEqual(out["recordedNative"]["roleKey"], "toneCompilerLabel")
        self.assertEqual(out["recordedAlt"], {"name": "alternative_choice", "tone": "amber", "roleKey": "toneCustomLabel"})
        self.assertIn("Unknown identifier `Lean.ofReduceBool`", out["reference"])
        self.assertIn("Unknown identifier `Lean.trustCompiler`", out["reference"])
        mjs = MJS_PATH.read_text(encoding="utf-8")
        self.assertNotIn("CollectAxioms", mjs)
        self.assertNotIn("COMPILER_AXIOMS", mjs)

    def test_2_wrapped_axiom_list(self) -> None:
        out = self._node("""
const rec = cases.wrapped_list.output;
const lines = rec.split('\\n');
console.log(JSON.stringify({
  rec, parsed: m.parseAxiomLines(rec),
  unfinished: m.parseAxiomLines(lines.slice(0, 3).join('\\n')),
  brokenMiddle: m.parseAxiomLines([lines[0], ' not a name here,', lines[3]].join('\\n')),
  thenNext: m.parseAxiomLines(rec + "\\n'b' does not depend on any axioms"),
}));
""")
        self.assertGreaterEqual(out["rec"].count("\n"), 3, "recorded case is not wrapped")
        parsed = out["parsed"]
        self.assertEqual(parsed["unrecognized"], [])
        self.assertEqual(len(parsed["theorems"]), 1)
        self.assertEqual(
            [a["name"] for a in parsed["theorems"][0]["axioms"]],
            ["first_author_assumption_about_widgets", "fourth_author_assumption_about_widgets",
             "second_author_assumption_about_widgets", "third_author_assumption_about_widgets"],
        )
        self.assertTrue(all(a["tone"] == "amber" for a in parsed["theorems"][0]["axioms"]))
        # an unfinished list is shown verbatim, line by line, not guessed
        self.assertEqual(out["unfinished"]["theorems"], [])
        self.assertEqual(out["unfinished"]["unrecognized"], out["rec"].split("\n")[:3])
        self.assertEqual(out["brokenMiddle"]["theorems"], [])
        self.assertEqual(len(out["brokenMiddle"]["unrecognized"]), 3)
        self.assertEqual([t["theorem"] for t in out["thenNext"]["theorems"]],
                         ["a_rather_long_theorem_name_that_uses_several_author_assumptions", "b"])

    def test_3_theorem_names_with_apostrophes(self) -> None:
        out = self._node("console.log(JSON.stringify(m.parseAxiomLines(cases.apostrophe_names.output)));")
        self.assertEqual(out["unrecognized"], [])
        self.assertEqual([t["theorem"] for t in out["theorems"]], ["h''", "k'"])
        self.assertEqual(out["theorems"][0]["axioms"], [])
        self.assertEqual([a["name"] for a in out["theorems"][1]["axioms"]], ["h'"])

    def test_4_tool_c_needs_lean_header_and_says_only_what_was_printed(self) -> None:
        out = self._node("""
const p = (t) => m.parseLeanMessages(t).map((x) => [x.kind, x.recognized, x.verbatim]);
console.log(JSON.stringify({
  prose: p('there are no unsolved goals here'),
  bareUnknown: p('Unknown identifier `stepB`'),
  bareSorry: p("declaration uses `sorry`"),
  wrongSeverity: p('f.lean:1:1: warning: unsolved goals'),
  singleQuoted: p("foo.lean:2:4: error(lean.unknownIdentifier): Unknown identifier 'stepB'"),
  winPath: p('C:\\\\tmp\\\\a b.lean:3:7: error: unsolved goals\\n\\u22a2 P'),
  proseThenMsg: p('some prose\\nmore prose\\nf.lean:1:2: warning: declaration uses `sorry`'),
  header: m.parseDiagHeader('msg_unknown_id.lean:1:31: error(lean.unknownIdentifier): Unknown identifier `stepB`'),
}));
""")
        self.assertEqual(out["prose"], [["unrecognized", False, "there are no unsolved goals here"]])
        self.assertEqual(out["bareUnknown"][0][:2], ["unrecognized", False])
        self.assertEqual(out["bareSorry"][0][:2], ["unrecognized", False])
        self.assertEqual(out["wrongSeverity"][0][:2], ["unrecognized", False])
        self.assertEqual(out["singleQuoted"][0][:2], ["unrecognized", False])
        self.assertEqual(out["winPath"][0][:2], ["unsolved_goals", True])
        self.assertEqual([b[:2] for b in out["proseThenMsg"]],
                         [["unrecognized", False], ["declaration_uses_sorry", True]])
        self.assertEqual(out["proseThenMsg"][0][2], "some prose\nmore prose")
        self.assertEqual(out["header"]["line"], "1")
        self.assertEqual(out["header"]["col"], "31")
        self.assertEqual(out["header"]["severity"], "error")
        strings = STRINGS_CACHE()
        mjs = MJS_PATH.read_text(encoding="utf-8")
        for banned in ("stopped", "se detuvo", "porque", "núcleo o verificador", "del verificador", "pastillas",
                       "quien escribió la demostración", "compiler output"):
            self.assertNotIn(banned, mjs, banned)
        self.assertEqual(strings["es"]["toolC"]["inputLabel"], "Pega aquí la salida de Lean")

    def test_5_svg_text_is_at_least_11px_at_320px(self) -> None:
        mjs = MJS_PATH.read_text(encoding="utf-8")
        css = CSS_PATH.read_text(encoding="utf-8")
        sizes = svg_font_units_in_source(mjs)
        self.assertGreaterEqual(len(sizes), 10)
        view_w = float(re.search(r"export const SVG_VIEWBOX_WIDTH = (\d+);", mjs).group(1))
        self.assertEqual(len(re.findall(r"viewBox: `0 0 \$\{SVG_VIEWBOX_WIDTH\}", mjs)), 2)
        widths = svg_container_widths_at_320(css)
        narrowest = min(widths.values())
        self.assertGreater(narrowest, 200)
        smallest_px = min(sizes) * narrowest / view_w
        self.assertGreaterEqual(smallest_px, 11.0, f"{min(sizes)} units at {narrowest:.1f}px wide")
        # CSS must not override the SVG font-size attributes
        for media, sel, decls in _css_rules(css):
            if "svg" in sel:
                self.assertNotIn("font-size", decls, sel)
        # rendered (fake DOM): every SVG text carries a font-size attribute at or above the floor
        rendered = _run_fake_dom()
        for lang in ("en", "es"):
            for svg in rendered[lang]["svgs"]:
                for size in svg["textSizes"]:
                    self.assertGreaterEqual(size * narrowest / view_w, 11.0)
        # planted: 13-unit text at the same width falls below 11 px
        self.assertLess(13 * narrowest / view_w, 11.0)
        self.assertNotIn("13 px", mjs + css)

    def test_6_long_pastes_are_linear_and_capped(self) -> None:
        out = self._node("""
const inputs = {
  headerRedos: 'f:1:1: error(x'.repeat(Math.ceil(102400 / 14)),
  colons: ':1:1: '.repeat(Math.ceil(102400 / 6)),
  manyBlocks: 'f:1:1: error: unsolved goals\\n'.repeat(Math.ceil(102400 / 29)),
  openLists: "'a' depends on axioms: [b,\\n".repeat(Math.ceil(102400 / 27)),
  guillemets: "'a' depends on axioms: [«".repeat(Math.ceil(102400 / 25)),
  nativeName: "'a' depends on axioms: [" + 'x._native.'.repeat(10240) + 'ax_1]',
};
const times = {};
for (const [k, v] of Object.entries(inputs)) {
  const t0 = performance.now();
  const lim = m.limitInput(v);
  m.parseLeanMessages(lim.text);
  m.parseAxiomLines(lim.text);
  const t1 = performance.now();
  m.parseLeanMessages(v);
  m.parseAxiomLines(v);
  const t2 = performance.now();
  times[k] = { capped: t1 - t0, uncapped: t2 - t1, length: v.length, shortened: lim.shortened, kept: lim.text.length };
}
console.log(JSON.stringify({ times, max: m.MAX_INPUT_CHARS, debounce: m.INPUT_DEBOUNCE_MS,
  short: m.limitInput('abc'), surrogate: m.limitInput('a'.repeat(19999) + '\\u{1F600}').text.length }));
""")
        self.assertEqual(out["max"], 20000)
        self.assertEqual(out["debounce"], 250)
        self.assertEqual(out["short"], {"text": "abc", "shortened": False})
        self.assertEqual(out["surrogate"], 19999)
        for name, t in out["times"].items():
            self.assertGreaterEqual(t["length"], 102400, name)
            self.assertTrue(t["shortened"], name)
            self.assertLessEqual(t["kept"], 20000, name)
            self.assertLess(t["capped"], 200, f"{name}: {t}")
            self.assertLess(t["uncapped"], 200, f"{name}: {t}")


# ---------------------------------------------------------------------------
# Rendering checks: mount() under node with a minimal fake DOM.
# ---------------------------------------------------------------------------

FAKE_DOM_JS = r"""
import fs from 'node:fs';
import * as m from __MODULE__;

const BUNDLE_TEXT = fs.readFileSync(__DATA__, 'utf8');
globalThis.__styleWrites = [];

class FakeText {
  constructor(data) { this.nodeType = 3; this.data = String(data); }
  get textContent() { return this.data; }
}
class FakeClassList {
  constructor(el) { this.el = el; }
  _list() { return (this.el.getAttribute('class') || '').split(/\s+/).filter(Boolean); }
  add(...cs) { const s = new Set(this._list()); cs.forEach((c) => s.add(c)); this.el.setAttribute('class', [...s].join(' ')); }
  remove(...cs) { const s = new Set(this._list()); cs.forEach((c) => s.delete(c)); this.el.setAttribute('class', [...s].join(' ')); }
  contains(c) { return this._list().includes(c); }
}
class FakeEl {
  constructor(tag, ns) {
    this.nodeType = 1; this.tagName = String(tag).toLowerCase(); this.ns = ns || null;
    this.attrs = new Map(); this.children = []; this.listeners = {}; this.value = '';
  }
  get className() { return this.getAttribute('class') || ''; }
  set className(v) { this.attrs.set('class', String(v)); }
  get classList() { return new FakeClassList(this); }
  get style() { globalThis.__styleWrites.push('style-property:' + this.tagName); return {}; }
  set style(v) { globalThis.__styleWrites.push('style-property:' + this.tagName); }
  get offsetWidth() { return 0; }
  setAttribute(k, v) { if (k === 'style') globalThis.__styleWrites.push('style-attribute:' + this.tagName); this.attrs.set(k, String(v)); }
  getAttribute(k) { return this.attrs.has(k) ? this.attrs.get(k) : null; }
  appendChild(c) { this.children.push(c); return c; }
  replaceChildren(...cs) { this.children = []; cs.forEach((c) => this.appendChild(c)); }
  get textContent() { return this.children.map((c) => c.textContent).join(''); }
  set textContent(v) { this.children = [new FakeText(v)]; }
  addEventListener(type, fn) { (this.listeners[type] ||= []).push(fn); }
  fire(type) { for (const f of this.listeners[type] || []) f({ type, target: this }); }
}
globalThis.document = {
  createElement: (t) => new FakeEl(t),
  createElementNS: (ns, t) => new FakeEl(t, ns),
  createTextNode: (t) => new FakeText(t),
  documentElement: { getAttribute: () => 'en' },
};

// Manual timers, so the test decides when the debounce period has passed.
const timers = new Map();
let nextTimer = 1;
globalThis.setTimeout = (fn, ms) => { const id = nextTimer++; timers.set(id, { fn, ms }); return id; };
globalThis.clearTimeout = (id) => { timers.delete(id); };
function flushTimers() {
  const delays = [];
  while (timers.size) {
    const [id, t] = timers.entries().next().value;
    timers.delete(id); delays.push(t.ms); t.fn();
  }
  return delays;
}

function all(node, out = []) {
  if (node && node.nodeType === 1) { out.push(node); node.children.forEach((c) => all(c, out)); }
  return out;
}
const byClass = (node, c) => all(node).filter((e) => e.classList.contains(c));
const byTag = (node, t) => all(node).filter((e) => e.tagName === t);

function respond(status, bundle) {
  globalThis.fetch = async () => ({ ok: status >= 200 && status < 300, status, json: async () => bundle });
}

async function mounted(lang, bundle, status = 200, extraOpts = {}) {
  respond(status, bundle);
  const root = new FakeEl('div');
  const api = await m.mount(root, { lang, dataUrl: 'data.json', ...extraOpts });
  return { root, api };
}

function describe(root) {
  const sections = byTag(root, 'section');
  const [secA, secB, secC] = sections;
  const svgs = byTag(root, 'svg').map((svg) => {
    const title = svg.children.find((c) => c.tagName === 'title');
    const desc = svg.children.find((c) => c.tagName === 'desc');
    return {
      role: svg.getAttribute('role'),
      labelledby: svg.getAttribute('aria-labelledby'),
      describedby: svg.getAttribute('aria-describedby'),
      titleId: title ? title.getAttribute('id') : null,
      descId: desc ? desc.getAttribute('id') : null,
      titleText: title ? title.textContent : null,
      descText: desc ? desc.textContent : null,
      textSizes: byTag(svg, 'text').map((t) => Number(t.getAttribute('font-size'))),
      texts: byTag(svg, 'text').map((t) => t.textContent),
      isStrip: !!(title && /x - 5/.test(title.textContent)),
    };
  });
  return {
    rootLang: root.getAttribute('lang'),
    sectionCount: sections.length,
    theoremBoxCaptions: secA ? byClass(secA, 'mrt-theorem-box').map((b) => byClass(b, 'mrt-caption').map((c) => c.textContent)) : [],
    unrecognizedBoxCaptions: secA ? byClass(secA, 'mrt-unrecognized-box').map((b) => byClass(b, 'mrt-caption').map((c) => c.textContent)) : [],
    unrecognizedNotes: secA ? byClass(secA, 'mrt-unrecognized-box').flatMap((b) => byClass(b, 'mrt-plain').map((e) => e.textContent)) : [],
    theoremCount: secA ? byClass(secA, 'mrt-theorem-box').length : 0,
    messageCount: secC ? byClass(secC, 'mrt-message-box').length : 0,
    toolAResultPlain: secA ? byClass(secA, 'mrt-results').flatMap((r) => byClass(r, 'mrt-plain').map((e) => e.textContent)) : [],
    toolCResultPlain: secC ? byClass(secC, 'mrt-results').flatMap((r) => byClass(r, 'mrt-plain').map((e) => e.textContent)) : [],
    tableWraps: byClass(root, 'mrt-table-wrap').map((w) => ({
      role: w.getAttribute('role'),
      tabindex: w.getAttribute('tabindex'),
      ariaLabel: w.getAttribute('aria-label'),
    })),
    categoryCells: secA ? byTag(secA, 'tbody').flatMap((tb) => tb.children.map((tr) => tr.children[2].textContent)) : [],
    limitB: secB ? byClass(secB, 'mrt-limit').map((e) => e.textContent) : [],
    limitC: secC ? byClass(secC, 'mrt-limit').map((e) => e.textContent) : [],
    toolCPlain: secC ? byClass(secC, 'mrt-message-box').flatMap((b) => byClass(b, 'mrt-plain').map((e) => e.textContent)) : [],
    toolCVerbatim: secC ? byClass(secC, 'mrt-message-box').map((b) => byTag(b, 'pre')[0].textContent) : [],
    liveRegions: all(root).filter((e) => e.getAttribute('aria-live')).map((e) => ({ live: e.getAttribute('aria-live'), atomic: e.getAttribute('aria-atomic') })),
    liveBySection: sections.map((s) => all(s).filter((e) => e.getAttribute('aria-live') === 'polite').length),
    roleAlertCount: all(root).filter((e) => e.getAttribute('role') === 'alert').length,
    alertTexts: byClass(root, 'mrt-alert').map((e) => e.textContent),
    svgs,
    tables: byTag(root, 'table').length,
    tablesWithoutCaption: byTag(root, 'table').filter((tbl) => byTag(tbl, 'caption').length !== 1).length,
    rangeLabelsB: secB ? byTag(secB, 'input').filter((e) => e.getAttribute('type') === 'range').map((e) => e.getAttribute('aria-label')) : [],
    styleAttributes: all(root).filter((e) => e.getAttribute('style') !== null).length,
  };
}

const out = {};
const good = JSON.parse(BUNDLE_TEXT);
for (const lang of ['en', 'es']) {
  const { root, api } = await mounted(lang, JSON.parse(BUNDLE_TEXT));
  out[lang] = { ...describe(root), state: api.getState() };
}

// Hash failure: one changed recorded value, the old checksum kept.
{
  const bad = JSON.parse(BUNDLE_TEXT);
  bad.payload.nat_arithmetic.pairs[0].sub = 99;
  const { root, api } = await mounted('en', bad);
  out.hashFail = { ...describe(root), state: api.getState(), topLevel: root.children.map((c) => c.tagName + '.' + c.className) };
}
// HTTP 500.
{
  const { root, api } = await mounted('en', good, 500);
  out.http500 = { ...describe(root), state: api.getState(), topLevel: root.children.map((c) => c.tagName + '.' + c.className) };
}

// Typing: no re-render and no announcement until typing pauses; then one.
{
  const { root } = await mounted('en', JSON.parse(BUNDLE_TEXT));
  flushTimers();
  const [secA, secB, secC] = byTag(root, 'section');
  const ta = byTag(secA, 'textarea')[0];
  const liveA = all(secA).find((e) => e.getAttribute('aria-live')) || new FakeEl('p'); // missing region: caught by liveBySection
  const resultsA = byClass(secA, 'mrt-results')[0];
  const before = resultsA.children.slice();
  const liveBefore = liveA.textContent;
  for (const piece of ["'x", "'x'", "'x' does not depend on any axioms"]) { ta.value = piece; ta.fire('input'); }
  const sameAfterTyping = resultsA.children.length === before.length && resultsA.children.every((c, i) => c === before[i]);
  const liveDuringTyping = liveA.textContent;
  const delays = flushTimers();
  out.typingA = {
    sameAfterTyping, liveBefore, liveDuringTyping, liveAfter: liveA.textContent, delays,
    theoremBoxes: byClass(secA, 'mrt-theorem-box').length,
  };

  // Tool B: out-of-range value: shown, spoken once through the live region, no role=alert.
  const num = byTag(secB, 'input').filter((e) => e.getAttribute('type') === 'number')[0];
  const liveB = all(secB).find((e) => e.getAttribute('aria-live')) || new FakeEl('p'); // missing region: caught by liveBySection
  num.value = '150'; num.fire('input');
  const liveBDuring = liveB.textContent;
  const delaysB = flushTimers();
  out.rangeB = {
    liveBDuring, liveBAfter: liveB.textContent, delaysB,
    alertBoxes: byClass(secB, 'mrt-alert').length,
    roleAlertInB: all(secB).filter((e) => e.getAttribute('role') === 'alert').length,
  };

  // Tool C: 30,000 characters pasted -> shortened note shown and spoken.
  const tc = byTag(secC, 'textarea')[0];
  const liveC = all(secC).find((e) => e.getAttribute('aria-live')) || new FakeEl('p'); // missing region: caught by liveBySection
  tc.value = 'there are no unsolved goals here\n' + 'x'.repeat(30000);
  tc.fire('input');
  flushTimers();
  out.longC = {
    notes: byClass(secC, 'mrt-note').map((e) => e.textContent),
    live: liveC.textContent,
    plain: byClass(secC, 'mrt-message-box').flatMap((b) => byClass(b, 'mrt-plain').map((e) => e.textContent)),
    verbatimLength: byClass(secC, 'mrt-message-box').map((b) => byTag(b, 'pre')[0].textContent.length),
  };

  // Tool C: >20,000 spaces yields 0 message blocks and still keeps shortened note in liveC.
  tc.value = ' '.repeat(25000);
  tc.fire('input');
  flushTimers();
  out.shortenedEmptyC = {
    live: (all(secC).find((e) => e.getAttribute('aria-live')) || new FakeEl('p')).textContent,
    notes: byClass(secC, 'mrt-note').map((e) => e.textContent),
    messageBoxes: byClass(secC, 'mrt-message-box').length,
  };

  // Tool B strict integer parsing + badInput + setLang preservation of invalid input.
  const { root: bRoot, api: bApi } = await mounted('en', JSON.parse(BUNDLE_TEXT));
  const bSec = byTag(bRoot, 'section')[1];
  const bNum = byTag(bSec, 'input').filter((e) => e.getAttribute('type') === 'number')[0];
  const bRange = byTag(bSec, 'input').filter((e) => e.getAttribute('type') === 'range')[0];
  const strictCases = [];
  for (const rawVal of ['', '   ', '3.0', '1e1', '-0']) {
    bNum.value = rawVal;
    bNum.fire('input');
    flushTimers();
    strictCases.push({
      rawVal,
      alerts: byClass(bSec, 'mrt-alert').length,
      rangeVal: bRange.value,
    });
  }
  bNum.value = '4';
  bNum.validity = { badInput: true };
  bNum.fire('input');
  flushTimers();
  strictCases.push({ rawVal: 'badInput', alerts: byClass(bSec, 'mrt-alert').length, rangeVal: bRange.value });
  bNum.validity = { badInput: false };
  bNum.value = '-0';
  bNum.fire('input');
  flushTimers();
  bApi.setLang('es');
  const afterLangSec = byTag(bRoot, 'section')[1];
  const afterLangNum = byTag(afterLangSec, 'input').filter((e) => e.getAttribute('type') === 'number')[0];
  const afterLangRange = byTag(afterLangSec, 'input').filter((e) => e.getAttribute('type') === 'range')[0];
  out.strictB = {
    strictCases,
    langAfter: bRoot.getAttribute('lang'),
    preservedRawA: afterLangNum.value,
    preservedRangeA: afterLangRange.value,
    preservedAlerts: byClass(afterLangSec, 'mrt-alert').map((e) => e.textContent),
  };
  bApi.destroy();
  bApi.setLang('en');
  out.afterDestroyChildren = bRoot.children.length;
}
// preloadSamples: false starts Tool A and Tool C empty until Sample button is clicked.
{
  const { root } = await mounted('en', JSON.parse(BUNDLE_TEXT), 200, { preloadSamples: false });
  out.emptyInit = describe(root);
  const [secA, , secC] = byTag(root, 'section');
  byTag(secA, 'button')[0].fire('click');
  byTag(secC, 'button')[0].fire('click');
  out.emptyAfterSample = describe(root);
}
out.styleWrites = globalThis.__styleWrites;
console.log(JSON.stringify(out));
"""


def _run_fake_dom(module_path: Path = MJS_PATH) -> dict:
    js = FAKE_DOM_JS.replace("__MODULE__", json.dumps(_module_uri())).replace(
        "__DATA__", json.dumps(str(DATA_JSON.resolve()))
    )
    return _run_node_harness(js)


FORBIDDEN_LIMIT_EN = re.compile(r"\b(?:verif(?:y|ies|ied)|proves?|checks (?:the )?proofs?)\b", re.IGNORECASE)
FORBIDDEN_LIMIT_ES = re.compile(
    r"\b(?:verifica|verificó|demuestra|comprueba la demostración)\b", re.IGNORECASE
)
FIX_OR_CAUSE_WORDS = re.compile(
    r"\b(?:try|fix|should|replace|add|change|instead|remove|define|import|because|due to|"
    r"intenta|corrige|deberías|debes|reemplaza|agrega|cambia|quita|importa|porque|debido a|ya que)\b",
    re.IGNORECASE,
)


def audit_rendered_limits(desc: dict, lang: str) -> list[str]:
    """Always-visible limit lines: Tool A caption in every box, Tool B and C limit lines, no proof claims."""
    errors = []
    strings_caption = REQUIRED_TOOL_A_CAPTION if lang == "en" else REQUIRED_TOOL_A_CAPTION_ES
    boxes = desc["theoremBoxCaptions"] + desc["unrecognizedBoxCaptions"]
    if not desc["theoremBoxCaptions"]:
        errors.append("no Tool A theorem box drawn")
    for idx, caps in enumerate(boxes):
        if caps != [strings_caption]:
            errors.append(f"Tool A box {idx} caption drawn as {caps!r}")
    pattern = FORBIDDEN_LIMIT_EN if lang == "en" else FORBIDDEN_LIMIT_ES
    for name in ("limitB", "limitC"):
        lines = desc[name]
        if len(lines) != 1 or not lines[0].strip():
            errors.append(f"{name} not drawn exactly once: {lines!r}")
        for line in lines:
            if pattern.search(line):
                errors.append(f"{name} claims checking: {line!r}")
    return errors


class MountRenderingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.out = _run_fake_dom()

    def test_limit_lines_drawn_for_each_tool(self) -> None:
        for lang in ("en", "es"):
            self.assertEqual(audit_rendered_limits(self.out[lang], lang), [], lang)
        # planted: caption kept in STRINGS but not drawn in one box
        planted = json.loads(json.dumps(self.out["en"]))
        planted["theoremBoxCaptions"][0] = []
        self.assertTrue(audit_rendered_limits(planted, "en"))
        planted = json.loads(json.dumps(self.out["en"]))
        planted["limitC"] = ["This tool verifies the proof."]
        self.assertTrue(audit_rendered_limits(planted, "en"))

    def test_every_svg_has_role_img_and_title(self) -> None:
        for lang in ("en", "es"):
            svgs = self.out[lang]["svgs"]
            self.assertTrue(any(s["isStrip"] for s in svgs), "strip SVG not drawn")
            for s in svgs:
                self.assertEqual(s["role"], "img")
                self.assertTrue(s["titleId"])
                self.assertTrue(s["descId"])
                self.assertTrue(s["titleText"])
                self.assertTrue(s["descText"])
                self.assertEqual(s["labelledby"], s["titleId"])
                self.assertEqual(s["describedby"], s["descId"])
            self.assertEqual(self.out[lang]["tablesWithoutCaption"], 0)
            self.assertNotIn(STRINGS_CACHE()[lang]["toolB"]["labelA"], self.out[lang]["rangeLabelsB"])
            self.assertNotIn(STRINGS_CACHE()[lang]["toolB"]["labelB"], self.out[lang]["rangeLabelsB"])

    def test_strip_has_visible_legend(self) -> None:
        for lang in ("en", "es"):
            strip = next(s for s in self.out[lang]["svgs"] if s["isStrip"])
            tb = STRINGS_CACHE()[lang]["toolB"]
            self.assertIn(tb["colNatSub"], strip["texts"])
            self.assertIn(tb["colIntSub"], strip["texts"])

    def test_no_style_attribute_or_property(self) -> None:
        self.assertEqual(self.out["styleWrites"], [])
        for key in ("en", "es", "hashFail", "http500"):
            self.assertEqual(self.out[key]["styleAttributes"], 0, key)

    def test_one_polite_live_region_per_tool(self) -> None:
        for lang in ("en", "es"):
            self.assertEqual(self.out[lang]["liveBySection"], [1, 1, 1])
            for region in self.out[lang]["liveRegions"]:
                self.assertEqual(region, {"live": "polite", "atomic": "true"})
            self.assertEqual(self.out[lang]["roleAlertCount"], 0)

    def test_hash_failure_and_http_500_draw_nothing_but_the_alert(self) -> None:
        cases = {"hashFail": "loadErrorHash", "http500": "loadErrorFetch"}
        strings = STRINGS_CACHE()["en"]
        for key, msg_key in cases.items():
            res = self.out[key]
            self.assertFalse(res["state"]["ok"], key)
            self.assertEqual(res["topLevel"], ["div.mrt-alert"], key)
            self.assertEqual(res["roleAlertCount"], 1, key)
            self.assertEqual(res["sectionCount"], 0, key)
            self.assertEqual(res["svgs"], [], key)
            self.assertEqual(res["tables"], 0, key)
            self.assertIn(strings[msg_key], res["alertTexts"][0], key)
        self.assertTrue(self.out["en"]["state"]["ok"])

    def test_tool_a_category_cells_are_words_in_the_page_language(self) -> None:
        for lang in ("en", "es"):
            ta = STRINGS_CACHE()[lang]["toolA"]
            allowed = {ta[k] for k in ("categoryNeutral", "categorySorry", "categoryCompiler", "categoryCustom", "categoryNone")}
            cells = self.out[lang]["categoryCells"]
            self.assertTrue(cells)
            for cell in cells:
                self.assertIn(cell, allowed)
        self.assertEqual(STRINGS_CACHE()["en"]["toolA"]["categoryNeutral"], "neutral: standard axiom")
        self.assertEqual(STRINGS_CACHE()["en"]["toolA"]["categorySorry"], "red: unfinished")
        self.assertEqual(STRINGS_CACHE()["en"]["toolA"]["categoryCustom"], "amber: author-declared")

    def test_tool_c_plain_sentences_suggest_no_fix_and_no_cause(self) -> None:
        for lang in ("en", "es"):
            plain = self.out[lang]["toolCPlain"]
            self.assertTrue(plain)
            for sentence in plain:
                self.assertIsNone(FIX_OR_CAUSE_WORDS.search(sentence), sentence)
            # the verbatim original sits beside every plain reading
            self.assertEqual(len(self.out[lang]["toolCVerbatim"]), len(
                [p for p in plain if p not in (STRINGS_CACHE()[lang]["toolC"]["unknownIdFollowup"],)]
            ))
        self.assertTrue(FIX_OR_CAUSE_WORDS.search("Try defining stepB before line 1."))

    def test_typing_renders_and_announces_once_after_the_pause(self) -> None:
        t = self.out["typingA"]
        self.assertTrue(t["sameAfterTyping"], "results re-rendered on a keystroke")
        self.assertEqual(t["liveDuringTyping"], t["liveBefore"])
        self.assertEqual(t["delays"], [250])
        self.assertEqual(t["theoremBoxes"], 1)
        self.assertEqual(t["liveAfter"], "Updated axiom labels: 1 theorem parsed, 0 unrecognized lines.")

    def test_range_error_announced_once_without_role_alert(self) -> None:
        r = self.out["rangeB"]
        self.assertEqual(r["alertBoxes"], 1)
        self.assertEqual(r["roleAlertInB"], 0)
        self.assertEqual(r["liveBDuring"], "")
        self.assertEqual(r["delaysB"], [250])
        self.assertEqual(r["liveBAfter"], STRINGS_CACHE()["en"]["toolB"]["rangeError"])

    def test_long_paste_is_shortened_with_a_visible_note(self) -> None:
        c = self.out["longC"]
        note = "Input shortened: only the first 20,000 characters were read."
        self.assertEqual(c["notes"], [note])
        self.assertTrue(c["live"].endswith(note))
        self.assertEqual(c["verbatimLength"], [20000])
        self.assertEqual(c["plain"], [STRINGS_CACHE()["en"]["toolC"]["unrecognizedLine"]])

    def test_round2_strict_nat_input_and_lang_preservation(self) -> None:
        sb = self.out["strictB"]
        for case in sb["strictCases"]:
            self.assertEqual(case["alerts"], 1, case)
            self.assertEqual(case["rangeVal"], "3", case)
        self.assertEqual(sb["langAfter"], "es-MX")
        self.assertEqual(sb["preservedRawA"], "-0")
        self.assertEqual(sb["preservedRangeA"], "3")
        self.assertEqual(sb["preservedAlerts"], [STRINGS_CACHE()["es"]["toolB"]["rangeError"]])
        self.assertEqual(self.out["afterDestroyChildren"], 0)

    def test_round2_shortened_whitespace_keeps_note_in_live_region(self) -> None:
        sc = self.out["shortenedEmptyC"]
        note = "Input shortened: only the first 20,000 characters were read."
        self.assertEqual(sc["notes"], [note])
        self.assertEqual(sc["messageBoxes"], 0)
        self.assertTrue(sc["live"].startswith("Updated message reading: 0 items, 0 recognized."), sc["live"])
        self.assertTrue(sc["live"].endswith(note), sc["live"])

    def test_round2_strip_caption_distinguishes_lean_and_usual(self) -> None:
        strings = STRINGS_CACHE()
        self.assertIn("vs. usual integers", strings["en"]["toolB"]["stripCaption"])
        self.assertIn("frente a enteros habituales", strings["es"]["toolB"]["stripCaption"])
        self.assertEqual(strings["es"]["toolB"]["stripColHeader"], "Nat / Ent")

    def test_unrecognized_box_has_static_scope_note(self) -> None:
        for lang in ("en", "es"):
            expected = STRINGS_CACHE()[lang]["toolA"]["unrecognizedNote"]
            self.assertEqual(self.out[lang]["unrecognizedNotes"], [expected], lang)

    def test_table_wrappers_are_keyboard_focusable_regions_with_labels(self) -> None:
        for lang in ("en", "es"):
            wraps = self.out[lang]["tableWraps"]
            self.assertEqual(len(wraps), self.out[lang]["tables"], lang)
            self.assertGreaterEqual(len(wraps), 7, lang)
            for w in wraps:
                self.assertEqual(w["role"], "region", lang)
                self.assertEqual(w["tabindex"], "0", lang)
                self.assertTrue(w["ariaLabel"] and w["ariaLabel"].strip(), lang)
        css = CSS_PATH.read_text(encoding="utf-8")
        th_rule = next(decls for _, sel, decls in _css_rules(css) if sel == ".mrt-table th")
        self.assertNotEqual(th_rule.get("white-space"), "nowrap")

    def test_preload_samples_false_starts_empty_and_sample_button_loads(self) -> None:
        empty = self.out["emptyInit"]
        ta = STRINGS_CACHE()["en"]["toolA"]
        tc = STRINGS_CACHE()["en"]["toolC"]
        self.assertEqual(empty["theoremCount"], 0)
        self.assertEqual(empty["messageCount"], 0)
        self.assertIn(ta["emptyPrompt"], empty["toolAResultPlain"])
        self.assertIn(tc["emptyPrompt"], empty["toolCResultPlain"])
        after = self.out["emptyAfterSample"]
        self.assertGreater(after["theoremCount"], 0)
        self.assertGreater(after["messageCount"], 0)


_STRINGS = None


def STRINGS_CACHE() -> dict:  # noqa: N802
    """STRINGS from the module (functions dropped), read once through node."""
    global _STRINGS
    if _STRINGS is None:
        js = f"""
import * as m from {json.dumps(_module_uri())};
console.log(JSON.stringify(m.STRINGS));
"""
        _STRINGS = _run_node_harness(js)
    return _STRINGS


if __name__ == "__main__":
    unittest.main()
