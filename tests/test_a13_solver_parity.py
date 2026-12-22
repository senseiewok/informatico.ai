#!/usr/bin/env python3
"""Folio A.13: exact rational chord radius, Zoelly + illustrative knockdown invariants,
assertRaisesRegex negative controls (including minor-cap rise < span/2 & strict CLI flags),
651-state Node ES-module solvers.mjs parity (with CSP style-mutation trap & tp-lang-change),
slot-anchored HTML readout verification, SKILL.md strict YAML frontmatter, 2026-11-22 Rule 5
safety boundaries, Spanish Pace-3 equation-free primer, and improve-mode word-count reduction."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from html.parser import HTMLParser
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from skills.architecture.a13 import verify_a13_isler_buckling as verifier  # noqa: E402
from tools.folios.architecture import a13  # noqa: E402
from tools.folios import headlines, learning_tools_architecture, plate_alts, seo_copy  # noqa: E402

SKILL_MD = ROOT / "skills" / "architecture" / "a13" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "architecture" / "a13" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "architecture" / "a13" / "index.html"

BASELINE_EN_P_WORDS = 5546
BASELINE_ES_P_WORDS = 6458


def _js_round_half_up(val: float) -> int:
    return math.floor(val + 0.5)


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits)
    return str(Decimal(val).quantize(q, rounding=ROUND_HALF_UP))


class _ParagraphCounter(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._in_p = 0
        self._buf: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "p":
            if self._in_p == 0:
                self._buf = []
            self._in_p += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "p" and self._in_p > 0:
            self._in_p -= 1
            if self._in_p == 0:
                self.paragraphs.append(" ".join("".join(self._buf).split()))

    def handle_data(self, data: str) -> None:
        if self._in_p > 0 and data:
            self._buf.append(data)


class _AnalogyBoxExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._depth = 0
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        cls = dict(attrs).get("class") or ""
        if self._depth > 0:
            if tag.lower() not in verifier.VOID_HTML_TAGS:
                self._depth += 1
        elif "tp-analogy-box" in cls.split():
            self._depth = 1

    def handle_endtag(self, tag: str) -> None:
        if self._depth > 0 and tag.lower() not in verifier.VOID_HTML_TAGS:
            self._depth -= 1

    def handle_data(self, data: str) -> None:
        if self._depth > 0 and data:
            self._chunks.append(data)

    def text(self) -> str:
        return " ".join("".join(self._chunks).split())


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


def evaluate_a13_js_model(raw_t: float | None, raw_e: float | None, *, lang: str = "en") -> dict[str, str]:
    t_finite = raw_t is not None and math.isfinite(float(raw_t))
    e_finite = raw_e is not None and math.isfinite(float(raw_e))
    t_mm = min(140.0, max(40.0, _js_round_half_up(float(raw_t) / 5.0) * 5.0)) if t_finite else 90.0
    e_gpa = float(min(45, max(15, _js_round_half_up(float(raw_e))))) if e_finite else 30.0

    res = verifier.evaluate_isler_spherical_cap(thickness_mm=t_mm, elastic_modulus_gpa=e_gpa)
    t_txt = _js_to_fixed(t_mm, 1)
    e_txt = _js_to_fixed(e_gpa, 1)
    is_es = lang.lower().startswith("es")
    r0 = f"{_js_to_fixed(res['membrane_stress_mpa'], 3)} MPa (Crown, Model Service Load)"
    r1 = f"{_js_to_fixed(res['classical_buckling_kpa'], 1)} kN/m² (Idealized Linear Elastic)"
    r2 = f"γ_kd = {_js_to_fixed(res['knockdown_gamma'], 3)} ⇒ p_cr = {_js_to_fixed(res['actual_buckling_kpa'], 1)} kN/m² (Model)"
    r3 = f"{_js_to_fixed(res['buckling_ratio_lambda'], 1)} (Model Value · Not a Structural Check)"
    alert = "false" if res["buckling_ratio_lambda"] >= 3.0 else "true"
    inline_text = (
        f"Espesor de la Corona del Cascarón = {t_txt} mm"
        if is_es
        else f"Shell Crown Thickness = {t_txt} mm"
    )
    aria_text = (
        f"Espesor de la corona del cascarón igual a {t_txt} milímetros"
        if is_es
        else f"Shell crown thickness equals {t_txt} millimeters"
    )

    def bar_geom(p_kpa: float) -> tuple[str, str, str]:
        h = 116.0 * math.sqrt(min(1.0, max(0.0, p_kpa) / 1050.0))
        y = 168.0 - h
        return _js_to_fixed(y, 2), _js_to_fixed(h, 2), _js_to_fixed(y - 6.0, 2)

    pcl_y, pcl_h, pcl_ly = bar_geom(res["classical_buckling_kpa"])
    act_y, act_h, act_ly = bar_geom(res["actual_buckling_kpa"])
    q_y, q_h, q_ly = bar_geom(res["q_total_kn_m2"])
    return {
        "tVal": t_txt,
        "eVal": e_txt,
        "tLabel": f"{t_txt} mm",
        "eLabel": f"{e_txt} GPa",
        "inlineT": inline_text,
        "ariaNow": t_txt,
        "ariaText": aria_text,
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": alert,
        "badge": f"[LIVE A13] {r2} · λ_b = {_js_to_fixed(res['buckling_ratio_lambda'], 1)}",
        "strokeW": _js_to_fixed(2.0 + (t_mm / 90.0) * 2.5, 2),
        "pclY": pcl_y,
        "pclH": pcl_h,
        "pclLblY": pcl_ly,
        "pclLbl": f"{_js_to_fixed(res['classical_buckling_kpa'], 1)} kPa",
        "actY": act_y,
        "actH": act_h,
        "actLblY": act_ly,
        "actLbl": f"{_js_to_fixed(res['actual_buckling_kpa'], 1)} kPa",
        "qY": q_y,
        "qH": q_h,
        "qLblY": q_ly,
        "qLbl": f"{_js_to_fixed(res['q_total_kn_m2'], 2)} kPa",
    }


class A13SolverParityTests(unittest.TestCase):
    def test_exact_chord_radius_worked_60mm_and_assert_raises_regex_negative_controls(self) -> None:
        r_frac = (Fraction(316, 10) ** 2 + 4 * Fraction(42, 10) ** 2) / (8 * Fraction(42, 10))
        self.assertEqual(r_frac, Fraction(3341, 105))
        ref = verifier.evaluate_isler_spherical_cap()
        self.assertAlmostEqual(ref["radius_m"], float(r_frac), places=12)
        self.assertAlmostEqual(ref["thickness_reduction_vs_450mm_pct"], 80.0, places=9)

        # Verify 3-decimal unrounded 60 mm worked-example baseline (125.714 kN/m^2, not 125.716).
        r60 = verifier.evaluate_isler_spherical_cap(thickness_mm=60.0)
        self.assertAlmostEqual(r60["classical_buckling_kpa"], 125.71385788, places=6)
        we = learning_tools_architecture.LEARNING_TOOLS_ARCHITECTURE["a13"]["worked_example"]
        self.assertIn("125.714 kN/m²", we["step2_body_en"])
        self.assertIn("125.714 kN/m²", we["step2_body_es"])
        self.assertNotIn("125.716", we["step2_body_en"])
        self.assertNotIn("125.716", we["step2_body_es"])

        with self.assertRaisesRegex(ValueError, r"thickness_mm must be strictly positive"):
            verifier.evaluate_isler_spherical_cap(thickness_mm=0.0)
        with self.assertRaisesRegex(ValueError, r"elastic_modulus_gpa must be strictly positive"):
            verifier.evaluate_isler_spherical_cap(elastic_modulus_gpa=-10.0)
        with self.assertRaisesRegex(ValueError, r"poisson_ratio must lie in \[0, 0\.5\)"):
            verifier.evaluate_isler_spherical_cap(poisson_ratio=0.5)
        with self.assertRaisesRegex(ValueError, r"span_m must be a finite real number"):
            verifier.evaluate_isler_spherical_cap(span_m=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"rise_m must be a finite real number"):
            verifier.evaluate_isler_spherical_cap(rise_m=float("inf"))
        with self.assertRaisesRegex(ValueError, r"rise_m must be strictly less than span_m / 2"):
            verifier.evaluate_isler_spherical_cap(span_m=20.0, rise_m=10.0)
        with self.assertRaisesRegex(ValueError, r"rise_m must be strictly less than span_m / 2"):
            verifier.evaluate_isler_spherical_cap(span_m=20.0, rise_m=15.0)
        with self.assertRaisesRegex(ValueError, r"Unknown planted_defect"):
            verifier.evaluate_isler_spherical_cap(planted_defect="bad-mode")

    def test_planted_defect_modes_and_invalid_cli_args_fail_closed(self) -> None:
        script = str(ROOT / "skills/architecture/a13/verify_a13_isler_buckling.py")
        for args in (
            ["--planted-defect"],
            ["--planted-defect=no-knockdown"],
            ["--planted-defect="],
            ["--planted-defect=unknown-mode"],
            ["--planted-defect", "unknown-mode"],
            ["--unknown-flag"],
        ):
            res = subprocess.run(
                [sys.executable, "-O", script, *args],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=20,
            )
            self.assertNotEqual(res.returncode, 0, f"{args} unexpectedly passed")

    def test_slot_anchored_readout_checker_handles_void_tags_and_catches_swapped_slots(self) -> None:
        ref = verifier.evaluate_isler_spherical_cap()
        with tempfile.TemporaryDirectory() as td:
            good = Path(td) / "good.html"
            swapped = Path(td) / "swapped.html"
            good.write_text(
                '<div class="tp-readout-v">0.587 MPa (Crown)<br></div>'
                '<div class="tp-readout-v">282.9 kN/m² (Classical)</div>'
                '<div class="tp-readout-v">γ_kd = 0.189 ⇒ p_cr = 53.4 kN/m² (Model)</div>'
                '<div class="tp-readout-v">16.1 (Model Value)</div>',
                encoding="utf-8",
            )
            swapped.write_text(
                '<div class="tp-readout-v">282.9 kN/m² (Classical)</div>'
                '<div class="tp-readout-v">0.587 MPa (Crown)</div>'
                '<div class="tp-readout-v">γ_kd = 0.189 ⇒ p_cr = 53.4 kN/m² (Model)</div>'
                '<div class="tp-readout-v">216.1 (Corrupted Prefix)</div>',
                encoding="utf-8",
            )
            self.assertEqual(verifier.check_html_readouts(ref, pages=(good,)), [])
            errs = verifier.check_html_readouts(ref, pages=(swapped,))
            self.assertGreaterEqual(len(errs), 3, errs)

    def test_rule5_safety_boundaries_plate_alt_parity_spanish_pace3_and_strict_frontmatter(self) -> None:
        raw_src = (ROOT / "tools/folios/architecture/a13.py").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\bdesign study\b|\bestudio de dise[ñn]o\b", raw_src, re.I))
        self.assertEqual(a13.FOLIO["current_edition"], "REV 1.0")
        self.assertEqual(a13.PLATE_CAPTION["alt"], plate_alts.PLATE_ALTS["a13"])
        self.assertEqual(a13.PLATE_CAPTION["caption"], plate_alts.PLATE_CAPTION_OVERRIDES["a13"])
        self.assertIn("not a design method", a13.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertIn("none of its numbers may be used on a real structure", a13.LONGFORM_DATA["act1_dropcap"].lower())
        self.assertIn("ninguno de sus números", a13.ES_TRANSLATION["plain_es"].lower())
        self.assertIn("no un método de diseño", a13.ES_TRANSLATION["act1_dropcap_es"].lower())
        self.assertIn("not a design method", seo_copy.FOLIO_SEO["a13"][1].lower())
        self.assertIn("no método de diseño", seo_copy.FOLIO_SEO["a13"][3].lower())
        self.assertIn(headlines.HEADLINES["a13"]["support_en"], a13.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(headlines.HEADLINES["a13"]["support_es"], a13.ES_TRANSLATION["plain_es"])

        # Pace 3 (.tp-analogy-box) in both EN and ES-MX must name both sliders in plain words with zero equations/subscripts.
        for html_path, slider_word in ((EN_HTML, "Concrete Elastic Modulus"), (ES_HTML, "Módulo Elástico del Concreto")):
            ext = _AnalogyBoxExtractor()
            ext.feed(html_path.read_text(encoding="utf-8"))
            ext.close()
            box_txt = ext.text()
            self.assertIn(slider_word, box_txt)
            self.assertIsNone(re.search(r"[=^√]|\b[A-Za-z]_[A-Za-z0-9]+\b", box_txt), f"Formula leaked into Pace 3 of {html_path}: {box_txt}")

        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        fm = parse_strict_frontmatter(skill_txt)
        self.assertEqual(fm["name"], "isler-thin-shell-buckling")
        self.assertIn("not a design method", skill_txt.lower())
        self.assertIn("none of its numbers may be used on a real structure", skill_txt.lower())

        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: method: fixing ratios\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unescaped double quote"):
            parse_strict_frontmatter('---\nname: x\ndescription: "foo": "bar"\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "unescaped single quote"):
            parse_strict_frontmatter("---\nname: x\ndescription: 'foo'bar'\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unquoted YAML indicator"):
            parse_strict_frontmatter("---\nname: x\ndescription: [broken\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "angle bracket"):
            parse_strict_frontmatter("---\nname: x\ndescription: bound |e| <= t/6\n---\nbody\n")

    def test_improve_mode_word_count_strictly_shorter_above_monograph_floor(self) -> None:
        for path, baseline_words in ((EN_HTML, BASELINE_EN_P_WORDS), (ES_HTML, BASELINE_ES_P_WORDS)):
            p = _ParagraphCounter()
            p.feed(path.read_text(encoding="utf-8"))
            p.close()
            words = sum(len(par.split()) for par in p.paragraphs)
            self.assertGreaterEqual(len(p.paragraphs), 52, path.name)
            self.assertGreaterEqual(words, 4200, path.name)
            self.assertLess(words, baseline_words, f"{path} was not shortened ({words} >= {baseline_words})")

    def test_node_solvers_mjs_651_grid_parity_csp_safe_paths_and_lang_switch(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("node not installed")
        readouts = a13.FOLIO["readouts"]
        ref = evaluate_a13_js_model(90.0, 30.0)
        svg_src = a13.LONGFORM_DATA["svg"]
        self.assertEqual(svg_src.count('data-custom-curve="1"'), 3)

        harness = f"""
import {{ initPlateSolvers, initUniversalSvgAndControlAnimations }} from {json.dumps(SOLVERS_JS.as_uri())};
const noStyleProxy = new Proxy({{}}, {{
  set(_t, prop) {{ throw new Error('CSP style-src-attr violation on style.' + String(prop)); }}
}});
class El {{
  constructor(id, txt='', val='', attrs={{}}) {{
    this.id = id; this.textContent = txt; this.value = val;
    this.dataset = {{}}; this.attrs = {{ ...attrs }}; this.listeners = {{}};
    this.children = [];
    this.classList = {{ add() {{}}, remove() {{}}, toggle() {{ return false; }}, contains() {{ return false; }} }};
    this.style = {{ setProperty() {{}} }};
  }}
  setAttribute(k, v) {{
    if (k === 'style') throw new Error('CSP setAttribute style violation');
    this.attrs[k] = String(v);
  }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
  appendChild(c) {{ this.children.push(c); return c; }}
  closest(sel) {{ return sel === '[data-folio-id]' ? {{ getAttribute: () => 'A.13' }} : null; }}
  addEventListener(ev, fn) {{ (this.listeners[ev] = this.listeners[ev] || []).push(fn); }}
  fire(ev) {{ for (const fn of (this.listeners[ev] || [])) fn(); }}
  querySelector() {{ return null; }}
  querySelectorAll() {{ return []; }}
}}
let docLang = 'en';
const winListeners = {{}};
const liveBadge = new El('badge');
const pathHanging = new El('p0', '', '', {{ 'data-custom-curve': '1', stroke: 'var(--tp-stone)', d: 'M 54 152 Q 198 228 342 152' }});
const pathShell = new El('tp-a13-shell-curve', '', '', {{ 'data-custom-curve': '1', stroke: 'var(--tp-prussian)', d: 'M 54 152 Q 198 62 342 152', 'stroke-width': '4.50' }});
const pathDimple = new El('p2', '', '', {{ 'data-custom-curve': '1', stroke: 'var(--tp-minium)', d: 'M 164 98 Q 198 112 232 98' }});
for (const p of [pathHanging, pathShell, pathDimple]) p.style = noStyleProxy;
const svgPaths = [pathHanging, pathShell, pathDimple];
const riseSlider = new El('tp-arch-rise', '', '90.0', {{ min: '40.0', max: '140.0', step: '5.0' }});
const loadSlider = new El('tp-arch-load', '', '30.0', {{ min: '15.0', max: '45.0', step: '1.0' }});
const svgStage = new El('svg-a13');
svgStage.querySelectorAll = (sel) => (sel.includes('path') ? svgPaths : []);
const plateEl = new El('plate-a13');
plateEl.querySelector = (sel) => (sel === 'svg.tp-svg-stage' ? svgStage : null);
plateEl.querySelectorAll = (sel) => (sel === 'input[type="range"]' ? [riseSlider, loadSlider] : []);
const nodes = {{
  'tp-arch-rise': riseSlider,
  'tp-arch-load': loadSlider,
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust', {json.dumps(readouts[0]["value"])}),
  'tp-readout-kern': new El('tp-readout-kern', {json.dumps(readouts[1]["value"])}),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2', {json.dumps(readouts[2]["value"])}),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status', {json.dumps(readouts[3]["value"])}),
  'tp-a13-shell-curve': pathShell,
  'tp-a13-pcl-bar': new El('tp-a13-pcl-bar'),
  'tp-a13-act-bar': new El('tp-a13-act-bar'),
  'tp-a13-q-bar': new El('tp-a13-q-bar'),
  'tp-a13-pcl-lbl': new El('tp-a13-pcl-lbl'),
  'tp-a13-pact-lbl': new El('tp-a13-pact-lbl'),
  'tp-a13-q-lbl': new El('tp-a13-q-lbl'),
}};
globalThis.window = {{
  location: {{ pathname: '/architecture/a13/' }},
  matchMedia: () => ({{ matches: true }}),
  addEventListener(ev, fn) {{ (winListeners[ev] = winListeners[ev] || []).push(fn); }},
  fire(ev) {{ for (const fn of (winListeners[ev] || [])) fn(); }},
}};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? docLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a13' : null) }},
  createElement: (t) => new El(t),
  createElementNS: (_ns, t) => new El(t),
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'a13' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: (sel) => {{
    if (sel === '.tp-plate') return [plateEl];
    if (sel === 'input[type="range"]') return [riseSlider, loadSlider];
    return [];
  }},
}};
initPlateSolvers();
initUniversalSvgAndControlAnimations(globalThis.document);

// Negative control: verify an unguarded path WITHOUT data-custom-curve="1" triggers noStyleProxy.
let negativeCaught = false;
const badPath = new El('bad-p', '', '', {{ stroke: 'var(--tp-prussian)', d: 'M 0 0 L 10 10' }});
badPath.style = noStyleProxy;
const badSlider = new El('bad-s', '', '90.0', {{ min: '40.0', max: '140.0', step: '5.0' }});
const badSvg = new El('bad-svg');
badSvg.querySelectorAll = (sel) => (sel.includes('path') ? [badPath] : []);
const badPlate = new El('bad-plate');
badPlate.querySelector = (sel) => (sel === 'svg.tp-svg-stage' ? badSvg : null);
badPlate.querySelectorAll = (sel) => (sel === 'input[type="range"]' ? [badSlider] : []);
const badScope = {{
  querySelector: () => null,
  querySelectorAll: (sel) => (sel === '.tp-plate' ? [badPlate] : []),
}};
try {{
  initUniversalSvgAndControlAnimations(badScope);
  badSlider.fire('input');
}} catch (err) {{
  if (String(err).includes('CSP style-src-attr violation')) negativeCaught = true;
}}
if (!negativeCaught) throw new Error('Negative control failed: unguarded path did not trigger CSP trap');
const snap = () => ({{
  tVal: nodes['tp-arch-rise'].value,
  eVal: nodes['tp-arch-load'].value,
  tLabel: nodes['tp-arch-rise-val'].textContent,
  eLabel: nodes['tp-arch-load-val'].textContent,
  inlineT: nodes['tp-inline-rise'].textContent,
  ariaNow: nodes['tp-inline-rise'].getAttribute('aria-valuenow'),
  ariaText: nodes['tp-inline-rise'].getAttribute('aria-valuetext'),
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
  strokeW: nodes['tp-a13-shell-curve'].getAttribute('stroke-width'),
  pclY: nodes['tp-a13-pcl-bar'].getAttribute('y'),
  pclH: nodes['tp-a13-pcl-bar'].getAttribute('height'),
  pclLblY: nodes['tp-a13-pcl-lbl'].getAttribute('y'),
  pclLbl: nodes['tp-a13-pcl-lbl'].textContent,
  actY: nodes['tp-a13-act-bar'].getAttribute('y'),
  actH: nodes['tp-a13-act-bar'].getAttribute('height'),
  actLblY: nodes['tp-a13-pact-lbl'].getAttribute('y'),
  actLbl: nodes['tp-a13-pact-lbl'].textContent,
  qY: nodes['tp-a13-q-bar'].getAttribute('y'),
  qH: nodes['tp-a13-q-bar'].getAttribute('height'),
  qLblY: nodes['tp-a13-q-lbl'].getAttribute('y'),
  qLbl: nodes['tp-a13-q-lbl'].textContent,
}});
const init = snap();
const grid = [];
for (let tMm = 40; tMm <= 140; tMm += 5) {{
  for (let eGpa = 15; eGpa <= 45; eGpa += 1) {{
    nodes['tp-arch-rise'].value = tMm.toFixed(1);
    nodes['tp-arch-load'].value = eGpa.toFixed(1);
    if ((tMm + eGpa) % 2 === 0) nodes['tp-arch-rise'].fire('input');
    else nodes['tp-arch-load'].fire('input');
    for (const p of svgPaths) {{
      if (p.getAttribute('transform') !== null) throw new Error('Unexpected generic path transform on ' + p.id);
    }}
    grid.push([tMm, eGpa, snap()]);
  }}
}}
const clamps = [];
for (const [rawT, rawE, lg] of [['5.0', '2.0', 'en'], ['999.0', '99.0', 'en'], ['bad', '', 'es-MX']]) {{
  docLang = lg;
  nodes['tp-arch-rise'].value = rawT;
  nodes['tp-arch-load'].value = rawE;
  nodes['tp-arch-rise'].fire('input');
  clamps.push(snap());
}}
docLang = 'en';
window.fire('tp-lang-change');
const afterLangSwitchEn = snap();
docLang = 'es-MX';
window.fire('tp-lang-change');
const afterLangSwitchEs = snap();
console.log(JSON.stringify({{ init, grid, clamps, afterLangSwitchEn, afterLangSwitchEs }}));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        keys = tuple(ref.keys())
        for k in keys:
            self.assertEqual(payload["init"][k], ref[k], f"init mismatch on {k}")

        self.assertIn(f'id="tp-a13-pcl-bar" x="408" y="{ref["pclY"]}" width="54" height="{ref["pclH"]}"', svg_src)
        self.assertIn(f'id="tp-a13-act-bar" x="492" y="{ref["actY"]}" width="54" height="{ref["actH"]}"', svg_src)
        self.assertIn(f'id="tp-a13-q-bar" x="576" y="{ref["qY"]}" width="54" height="{ref["qH"]}"', svg_src)

        self.assertEqual(len(payload["grid"]), 21 * 31)
        for t_mm, e_gpa, got in payload["grid"]:
            want = evaluate_a13_js_model(float(t_mm), float(e_gpa))
            for k in keys:
                self.assertEqual(got[k], want[k], f"Mismatch at (t={t_mm}, E={e_gpa}) key {k}")
            q_h, act_h, pcl_h = float(got["qH"]), float(got["actH"]), float(got["pclH"])
            self.assertGreater(q_h, 5.0)
            self.assertLess(q_h, act_h)
            self.assertLess(act_h, pcl_h)
            for bar_y_key, lbl_y_key in (("pclY", "pclLblY"), ("actY", "actLblY"), ("qY", "qLblY")):
                bar_y, lbl_y = float(got[bar_y_key]), float(got[lbl_y_key])
                self.assertAlmostEqual(bar_y - lbl_y, 6.0, places=2)
                self.assertGreater(lbl_y, 44.0)

        self.assertEqual(payload["clamps"][0], evaluate_a13_js_model(40.0, 15.0, lang="en"))
        self.assertEqual(payload["clamps"][1], evaluate_a13_js_model(140.0, 45.0, lang="en"))
        self.assertEqual(payload["clamps"][2], evaluate_a13_js_model(None, None, lang="es-MX"))
        self.assertEqual(payload["afterLangSwitchEn"], evaluate_a13_js_model(90.0, 30.0, lang="en"))
        self.assertEqual(payload["afterLangSwitchEs"], evaluate_a13_js_model(90.0, 30.0, lang="es-MX"))


if __name__ == "__main__":
    unittest.main()
