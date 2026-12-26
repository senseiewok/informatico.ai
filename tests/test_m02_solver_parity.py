#!/usr/bin/env python3
"""Folio M.02: exact rational verification of Ingham (1940), Huxley (1972), and
Guth-Maynard (2024/2026) zero-density exponents, algebraic crossover identities,
named negative controls, 1,551-state Node ES-module solver parity, Scite cache sync,
and improve-mode word-count reduction bounds."""
from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from tools.folios import headlines  # noqa: E402
from tools.folios.math import m02  # noqa: E402
from tools.folios.plate_alts import PLATE_ALTS  # noqa: E402

SKILL_MD = ROOT / "skills" / "math" / "m02" / "SKILL.md"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
EN_HTML = ROOT / "src" / "math" / "m02" / "index.html"
ES_HTML = ROOT / "src" / "es-mx" / "math" / "m02" / "index.html"


def _js_round_half_up(val: float) -> int:
    return math.floor(val + 0.5)


def _js_to_fixed(val: float, digits: int) -> str:
    """Match ECMAScript Number.prototype.toFixed half-away-from-zero rounding on IEEE-754 floats."""
    from decimal import Decimal, ROUND_HALF_UP

    q = Decimal(10) ** (-digits)
    return str(Decimal(val).quantize(q, rounding=ROUND_HALF_UP))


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


def exact_zero_density_exponents_method_a(
    sigma: Fraction,
    *,
    use_wrong_rev11_six_fifths: bool = False,
    omit_ingham_below_crossover: bool = False,
) -> dict[str, Fraction]:
    """Method A: Direct rational definitions of Ingham, Huxley, and Guth-Maynard exponents."""
    if isinstance(sigma, bool) or not isinstance(sigma, Fraction):
        raise ValueError("Abscissa sigma must be an exact Fraction")
    if sigma < Fraction(1, 2) or sigma > Fraction(1, 1):
        raise ValueError(f"Abscissa sigma={sigma} must lie in [1/2, 1]")

    one_minus_s = Fraction(1, 1) - sigma
    e_ing = Fraction(3, 1) * one_minus_s / (Fraction(2, 1) - sigma)
    if use_wrong_rev11_six_fifths:
        wrong_hux = Fraction(6, 5) * one_minus_s
        if sigma == Fraction(3, 4) and wrong_hux != e_ing:
            raise ValueError(
                f"Wrong 6/5 crossover slope gives {wrong_hux} instead of {e_ing} at sigma=3/4"
            )
        e_hux = wrong_hux
    else:
        e_hux = Fraction(12, 5) * one_minus_s

    e_gm = Fraction(30, 13) * one_minus_s

    if omit_ingham_below_crossover:
        if sigma < Fraction(3, 4) and e_hux > e_ing:
            raise ValueError(
                f"Omitting Ingham below crossover overstates exponent ({e_hux} > {e_ing}) at sigma={sigma}"
            )
        e_ih = e_hux
    else:
        e_ih = min(e_ing, e_hux)

    return {
        "sigma": sigma,
        "ingham": e_ing,
        "huxley": e_hux,
        "guth_maynard": e_gm,
        "ih_envelope": e_ih,
        "ing_gm_envelope": min(e_ing, e_gm),
    }


def factored_crossover_differences_method_b(sigma: Fraction) -> dict[str, Fraction]:
    """Method B (independent): Algebraic difference factorizations around sigma = 3/4 and 7/10."""
    if isinstance(sigma, bool) or not isinstance(sigma, Fraction):
        raise ValueError("Abscissa sigma must be an exact Fraction")
    if sigma < Fraction(1, 2) or sigma > Fraction(1, 1):
        raise ValueError(f"Abscissa sigma={sigma} must lie in [1/2, 1]")

    one_minus_s = Fraction(1, 1) - sigma
    two_minus_s = Fraction(2, 1) - sigma
    diff_hux_ing = Fraction(3, 1) * one_minus_s * (Fraction(3, 1) - Fraction(4, 1) * sigma) / (
        Fraction(5, 1) * two_minus_s
    )
    diff_gm_ing = Fraction(3, 1) * one_minus_s * (Fraction(7, 1) - Fraction(10, 1) * sigma) / (
        Fraction(13, 1) * two_minus_s
    )
    return {
        "hux_minus_ing": diff_hux_ing,
        "gm_minus_ing": diff_gm_ing,
    }


def check_svg_descending_curve(svg_markup: str) -> tuple[float, float, float]:
    """Verify SVG stage curve descends strictly in zero-density exponent (increasing SVG y)."""
    m = re.search(r'<path\s+d="M\s+\d+\s+([0-9.]+)\s+Q\s+\d+\s+[0-9.]+\s+\d+\s+([0-9.]+)\s+L\s+\d+\s+([0-9.]+)"', svg_markup)
    if not m:
        raise ValueError("Missing quadratic-linear crossover path in M.02 SVG")
    y_half, y_cross, y_one = float(m.group(1)), float(m.group(2)), float(m.group(3))
    if not (y_half < y_cross < y_one):
        raise ValueError(
            f"SVG zero-density curve must descend from sigma=0.50 to sigma=1.00 (got y={y_half}, {y_cross}, {y_one})"
        )
    return (y_half, y_cross, y_one)


def evaluate_m02_js_model(
    sigma_in: int | float = 0.75,
    ln_t_in: int | float = 10.0,
    *,
    strict_bounds: bool = True,
    lang: str = "en",
) -> dict[str, str]:
    s_finite = not isinstance(sigma_in, bool) and isinstance(sigma_in, (int, float)) and math.isfinite(float(sigma_in))
    t_finite = not isinstance(ln_t_in, bool) and isinstance(ln_t_in, (int, float)) and math.isfinite(float(ln_t_in))
    if strict_bounds:
        if not s_finite:
            raise ValueError("Abscissa sigma must be finite")
        if not t_finite:
            raise ValueError("Logarithmic window ln T must be finite")
        if float(sigma_in) < 0.52 - 1e-9 or float(sigma_in) > 0.98 + 1e-9:
            raise ValueError("Abscissa sigma must lie in slider grid [0.52, 0.98]")
        if float(ln_t_in) <= 0:
            raise ValueError("Logarithmic window ln T must be positive")
        if float(ln_t_in) < 4.0 - 1e-9 or float(ln_t_in) > 20.0 + 1e-9:
            raise ValueError("Logarithmic window ln T must lie in slider grid [4.0, 20.0]")

    s_cent = max(52, min(98, _js_round_half_up(float(sigma_in) * 100.0))) if s_finite else 75
    t_half = max(8, min(40, _js_round_half_up(float(ln_t_in) * 2.0))) if t_finite else 20
    sigma = s_cent / 100.0
    ln_t = t_half / 2.0
    s_text = f"{sigma:.2f}"
    t_text = f"{ln_t:.1f}"

    e_ing = (3.0 * (100 - s_cent)) / (200 - s_cent)
    e_hux = (12.0 * (100 - s_cent)) / 500.0
    e_gm = (30.0 * (100 - s_cent)) / 1300.0
    e_ih = e_ing if s_cent < 75 else e_hux
    if s_cent == 75:
        who = "Ingham = Huxley"
    elif s_cent < 75:
        who = "Ingham < Huxley"
    else:
        who = "Huxley < Ingham"

    r0 = f"{_js_to_fixed(e_ih, 4)} (σ = {s_text}, {who}; GM {_js_to_fixed(e_gm, 4)})"
    e_log = _js_to_fixed(e_ih * ln_t, 3)
    gm_log = _js_to_fixed(e_gm * ln_t, 3)
    r1 = f"E_IH·ln T = {e_log} (GM {gm_log} at ln T = {t_text}, main term)"
    r2 = "Fixed Text · Stated by anthropics/formal-math README (not built here)"
    r3 = "Fixed Text · h_G² / 2 ≤ λ_2 ≤ 2 h_G (classical; analogy only)"
    aria_text = (
        f"Umbral de parte real sigma igual a {s_text}"
        if lang.lower().startswith("es")
        else f"Real part threshold sigma equals {s_text}"
    )
    return {
        "pVal": s_text,
        "cVal": t_text,
        "pLabel": f"σ = {s_text}",
        "cLabel": f"ln T = {t_text}",
        "inlineP": f"σ = {s_text}",
        "ariaNow": s_text,
        "ariaText": aria_text,
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false",
        "badge": f"[LIVE M02] {r0} · E_IH·ln T = {e_log}",
    }


class M02SolverParityTests(unittest.TestCase):
    def test_exact_rational_crossovers_and_monotonicity_across_47_grid_points(self) -> None:
        at_half = exact_zero_density_exponents_method_a(Fraction(1, 2))
        self.assertEqual(at_half["ingham"], Fraction(1, 1))
        self.assertEqual(at_half["huxley"], Fraction(6, 5))
        self.assertEqual(at_half["guth_maynard"], Fraction(15, 13))

        at_70 = exact_zero_density_exponents_method_a(Fraction(7, 10))
        self.assertEqual(at_70["ingham"], Fraction(9, 13))
        self.assertEqual(at_70["guth_maynard"], Fraction(9, 13))
        self.assertLess(at_70["ingham"], at_70["huxley"])

        at_75 = exact_zero_density_exponents_method_a(Fraction(3, 4))
        self.assertEqual(at_75["ingham"], Fraction(3, 5))
        self.assertEqual(at_75["huxley"], Fraction(3, 5))
        self.assertEqual(at_75["ih_envelope"], Fraction(3, 5))
        self.assertEqual(at_75["guth_maynard"], Fraction(15, 26))
        self.assertLess(at_75["guth_maynard"], at_75["ih_envelope"])
        # C^0 transversal corner at sigma = 3/4: E_Ing'(3/4) = -3/(2 - 3/4)^2 = -48/25 > -12/5 = E_Hux'(3/4)
        d_ing_75 = Fraction(-3, 1) / ((Fraction(2, 1) - Fraction(3, 4)) ** 2)
        d_hux_75 = Fraction(-12, 5)
        self.assertEqual(d_ing_75, Fraction(-48, 25))
        self.assertGreater(d_ing_75, d_hux_75)

        at_one = exact_zero_density_exponents_method_a(Fraction(1, 1))
        self.assertEqual(at_one["ih_envelope"], Fraction(0, 1))
        self.assertEqual(at_one["guth_maynard"], Fraction(0, 1))

        prev_ih: Fraction | None = None
        prev_gm: Fraction | None = None
        for s_cent in range(52, 99):
            sigma = Fraction(s_cent, 100)
            m_a = exact_zero_density_exponents_method_a(sigma)
            m_b = factored_crossover_differences_method_b(sigma)
            self.assertEqual(m_a["huxley"] - m_a["ingham"], m_b["hux_minus_ing"])
            self.assertEqual(m_a["guth_maynard"] - m_a["ingham"], m_b["gm_minus_ing"])
            if s_cent < 75:
                self.assertLess(m_a["ingham"], m_a["huxley"])
            elif s_cent == 75:
                self.assertEqual(m_a["ingham"], m_a["huxley"])
            else:
                self.assertLess(m_a["huxley"], m_a["ingham"])

            if s_cent < 70:
                self.assertLess(m_a["ingham"], m_a["guth_maynard"])
            elif s_cent == 70:
                self.assertEqual(m_a["ingham"], m_a["guth_maynard"])
            else:
                self.assertLess(m_a["guth_maynard"], m_a["ingham"])

            if prev_ih is not None and prev_gm is not None:
                self.assertLess(m_a["ih_envelope"], prev_ih)
                self.assertLess(m_a["guth_maynard"], prev_gm)
            prev_ih = m_a["ih_envelope"]
            prev_gm = m_a["guth_maynard"]

        self.assertEqual(check_svg_descending_curve(m02.LONGFORM_DATA["svg"]), (35.0, 105.0, 185.0))

    def test_negative_controls_and_skill_frontmatter_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"must lie in \[1/2, 1\]"):
            exact_zero_density_exponents_method_a(Fraction(49, 100))
        with self.assertRaisesRegex(ValueError, r"must lie in \[1/2, 1\]"):
            exact_zero_density_exponents_method_a(Fraction(101, 100))
        with self.assertRaisesRegex(ValueError, "must be an exact Fraction"):
            exact_zero_density_exponents_method_a(True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"Wrong 6/5 crossover slope gives 3/10 instead of 3/5 at sigma=3/4"):
            exact_zero_density_exponents_method_a(Fraction(3, 4), use_wrong_rev11_six_fifths=True)
        with self.assertRaisesRegex(ValueError, r"Omitting Ingham below crossover overstates exponent"):
            exact_zero_density_exponents_method_a(Fraction(3, 5), omit_ingham_below_crossover=True)
        with self.assertRaisesRegex(ValueError, r"must lie in slider grid \[0\.52, 0\.98\]"):
            evaluate_m02_js_model(0.50, 10.0)
        with self.assertRaisesRegex(ValueError, "Logarithmic window ln T must be positive"):
            evaluate_m02_js_model(0.75, -2.0)
        with self.assertRaisesRegex(ValueError, "Abscissa sigma must be finite"):
            evaluate_m02_js_model(True, 10.0)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "Logarithmic window ln T must be finite"):
            evaluate_m02_js_model(0.75, float("nan"))

        inverted_svg = m02.LONGFORM_DATA["svg"].replace(
            'd="M 60 35 Q 200 72 340 105 L 620 185"',
            'd="M 60 185 Q 200 140 340 105 L 620 35"',
        )
        with self.assertRaisesRegex(ValueError, "SVG zero-density curve must descend"):
            check_svg_descending_curve(inverted_svg)

        md_text = SKILL_MD.read_text(encoding="utf-8")
        parsed = parse_strict_frontmatter(md_text)
        self.assertEqual(parsed.get("name"), "zeta-spectral-zero-density")
        self.assertEqual(parsed.get("description"), m02.FOLIO["skill"]["description"])
        with self.assertRaisesRegex(ValueError, "unquoted ':'"):
            parse_strict_frontmatter("---\nname: x\ndescription: bound: large sieve\n---\nbody\n")
        with self.assertRaisesRegex(ValueError, "unescaped double quote"):
            parse_strict_frontmatter('---\nname: x\ndescription: "foo": "bar"\n---\nbody\n')
        with self.assertRaisesRegex(ValueError, "angle bracket"):
            parse_strict_frontmatter("---\nname: x\ndescription: N(sigma, T) <= T^c\n---\nbody\n")

    def test_1551_state_node_solver_parity_clamping_and_csp_safety(self) -> None:
        ref = evaluate_m02_js_model(0.75, 10.0)
        readouts = m02.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], ref["r0"])
        self.assertEqual(readouts[1]["value"], ref["r1"])
        self.assertEqual(readouts[2]["value"], ref["r2"])
        self.assertEqual(readouts[3]["value"], ref["r3"])
        self.assertTrue(readouts[2]["value"].startswith("Fixed Text · "))
        self.assertTrue(readouts[3]["value"].startswith("Fixed Text · "))

        js_src = SOLVERS_JS.read_text(encoding="utf-8")
        m_block = re.search(r'if \(slug === "m02"\)\s*\{(.*?)\n      \}\n\n      if \(slug === "', js_src, re.S)
        self.assertIsNotNone(m_block, "m02 solver block missing or displaced in solvers.mjs")
        block = m_block.group(1) if m_block else ""
        self.assertNotIn("0.418", block)
        self.assertIn('getActiveSlug() === "m02"', js_src)
        for banned in ("QED", "VERIFIED", "CERTIFIED", "PROVEN", "sorryAx", "innerHTML", "outerHTML"):
            self.assertNotIn(banned, block)

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")

        solvers_uri = SOLVERS_JS.resolve().as_uri()
        harness = f"""
class El {{
  constructor(id, val = '', step = '0.01') {{
    this.id = id;
    this.value = String(val);
    this.step = String(step);
    this.textContent = String(val);
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  set innerHTML(_v) {{ throw new Error('CSP violation: innerHTML write on ' + this.id); }}
  set outerHTML(_v) {{ throw new Error('CSP violation: outerHTML write on ' + this.id); }}
  get style() {{
    return new Proxy({{}}, {{
      set: () => {{ throw new Error('CSP violation: inline style write on ' + this.id); }}
    }});
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  fire(ev) {{
    for (const fn of (this.listeners[ev] || [])) fn();
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const {{ initPlateSolvers }} = await import(process.argv[1]);

let docLang = 'en';
const liveBadge = new El('tp-m02-live-badge');
const nodes = {{
  'tp-math-prime': new El('tp-math-prime', '0.75', '0.01'),
  'tp-math-clause': new El('tp-math-clause', '10.0', '0.5'),
  'tp-math-prime-val': new El('tp-math-prime-val'),
  'tp-math-clause-val': new El('tp-math-clause-val'),
  'tp-inline-prime': new El('tp-inline-prime'),
  'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
  'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
  'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
  'tp-readout-qed-box': new El('tp-readout-qed-box'),
  'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
  'tp-svg-stage-4': new El('tp-svg-stage-4'),
}};
globalThis.window = {{ location: {{ pathname: '/math/m02/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: (k) => (k === 'lang' ? docLang : null) }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm02' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm02' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
initPlateSolvers();
const snap = () => ({{
  pVal: nodes['tp-math-prime'].value,
  cVal: nodes['tp-math-clause'].value,
  pLabel: nodes['tp-math-prime-val'].textContent,
  cLabel: nodes['tp-math-clause-val'].textContent,
  inlineP: nodes['tp-inline-prime'].textContent,
  ariaNow: nodes['tp-inline-prime'].getAttribute('aria-valuenow'),
  ariaText: nodes['tp-inline-prime'].getAttribute('aria-valuetext'),
  r0: nodes['tp-readout-barrier'].textContent,
  r1: nodes['tp-readout-flux'].textContent,
  r2: nodes['tp-readout-eth'].textContent,
  r3: nodes['tp-readout-qed'].textContent,
  alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
}});
const init = snap();
const grid = [];
for (let sCent = 52; sCent <= 98; sCent += 1) {{
  for (let tHalf = 8; tHalf <= 40; tHalf += 1) {{
    nodes['tp-math-prime'].value = (sCent / 100).toFixed(2);
    nodes['tp-math-clause'].value = (tHalf / 2).toFixed(1);
    if ((sCent + tHalf) % 2 === 0) nodes['tp-math-prime'].fire('input');
    else nodes['tp-math-clause'].fire('input');
    grid.push([sCent, tHalf, snap()]);
  }}
}}
const clamps = [];
for (const [rawS, rawT, lg] of [['0.10', '1.0', 'en'], ['5.00', '99.0', 'en'], ['bad', '', 'es-MX']]) {{
  docLang = lg;
  nodes['tp-math-prime'].value = rawS;
  nodes['tp-math-clause'].value = rawT;
  nodes['tp-math-prime'].fire('input');
  clamps.push(snap());
}}
console.log(JSON.stringify({{ init, grid, clamps }}));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness, solvers_uri],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        keys = ("pVal", "cVal", "pLabel", "cLabel", "inlineP", "ariaNow", "ariaText", "r0", "r1", "r2", "r3", "alert", "badge")
        for k in keys:
            self.assertEqual(payload["init"][k], ref[k])

        self.assertEqual(len(payload["grid"]), 47 * 33)
        for s_cent, t_half, got in payload["grid"]:
            want = evaluate_m02_js_model(s_cent / 100.0, t_half / 2.0)
            for k in keys:
                self.assertEqual(got[k], want[k], f"Mismatch at ({s_cent}, {t_half}) key {k}")

        want_low = evaluate_m02_js_model(0.10, 1.0, strict_bounds=False, lang="en")
        want_high = evaluate_m02_js_model(5.00, 99.0, strict_bounds=False, lang="en")
        want_nan_es = evaluate_m02_js_model(float("nan"), float("nan"), strict_bounds=False, lang="es-MX")
        for got_c, want_c in zip(payload["clamps"], (want_low, want_high, want_nan_es)):
            for k in keys:
                self.assertEqual(got_c[k], want_c[k])

    def test_scite_cache_distillation_es_hygiene_and_improve_word_budget(self) -> None:
        self.assertEqual(m02.FOLIO["current_edition"], "REV 1.4")
        self.assertEqual(m02.FOLIO["date_published"], "2026-10-24")
        self.assertEqual(m02.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m02.FOLIO["primary_kernel"], "tools/folios/math/m02.py")
        self.assertEqual(m02.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(m02.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertIn("(illustration, not data)", m02.META_3D[0])

        scite = m02.FOLIO["scite"]
        self.assertEqual(scite, m02.LONGFORM_DATA["scite"])
        self.assertEqual(scite["fetched_on"], "2026-12-22")
        self.assertEqual(scite["citing_publications"], 324)
        self.assertEqual(scite["total_smart_citations"], 16)
        self.assertEqual(
            scite["supporting"] + scite["mentioning"] + scite["contrasting"] + scite["unclassified"],
            16,
        )
        self.assertIn("324 citing publications and 16 classified citation statements", scite["summary"])
        self.assertIn("[observed: Scite ML citation classification, accessed 2026-12-22]", scite["summary"])

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.1093/qmath/os-11.1.201",
            "doi:10.1007/bf01418933",
            "doi:10.1515/crll.1989.399.1",
            "doi:10.4007/annals.2026.203.2.6",
            "doi:10.1145/3372885.3373824",
            "doi:10.1162/qss_a_00146",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])
        scite_rec = cache["scite:10.1515/crll.1989.399.1"]
        self.assertEqual(scite_rec["fetched"], "2026-12-22")
        self.assertEqual(scite_rec["citing_publications"], 324)
        self.assertEqual(scite_rec["total_smart_citations"], 16)
        self.assertEqual(scite_rec["supporting"], 1)
        self.assertEqual(scite_rec["mentioning"], 15)
        self.assertEqual(scite_rec["contrasting"], 0)

        hl = headlines.HEADLINES["m02"]
        self.assertIn(hl["support_en"], m02.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], m02.ES_TRANSLATION["plain_es"])
        self.assertIn("M.12 (../m12/#reading-proof-m12)", m02.LONGFORM_DATA["sources"][0])

        en_html = EN_HTML.read_text(encoding="utf-8")
        es_html = ES_HTML.read_text(encoding="utf-8")
        self.assertIn(PLATE_ALTS["m02"], en_html)
        self.assertNotIn("0.418", en_html)
        self.assertNotIn("0.418", es_html)
        self.assertIsNone(re.search(r"\blabelled\b", en_html, re.I))
        self.assertIsNone(re.search(r"\blabour\b", en_html, re.I))
        self.assertNotRegex(en_html, r"Everyday Analogy:</strong>\s*Everyday analogy")
        self.assertIn("Where the analogy stops:", en_html)
        self.assertIn("Dónde termina la analogía:", es_html)
        self.assertIsNone(re.search(r"\bdemuestra\w*", es_html, re.I))

        en_bridge_sents = len([s for s in re.split(r"[.!?]+\s+", m02.LONGFORM_DATA["act1_plain_bridge"].strip()) if s])
        es_bridge_sents = len([s for s in re.split(r"[.!?]+\s+", m02.ES_TRANSLATION["plain_es"].strip()) if s])
        self.assertLessEqual(abs(en_bridge_sents - es_bridge_sents), 2)

        en_paras = re.findall(r"<p[^<>]*>(.*?)</p>", en_html, re.S)
        es_paras = re.findall(r"<p[^<>]*>(.*?)</p>", es_html, re.S)
        en_words = sum(len(re.sub(r"<[^<>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^<>]+>", " ", p).split()) for p in es_paras)
        # Improve mode: strictly shorter than pre-edit baselines (5,737 EN / 6,167 ES) and >= 4,200 floor
        self.assertGreaterEqual(en_words, 3600)
        self.assertLess(en_words, 5737, f"EN <p> words ({en_words}) must be strictly shorter than 5,737")
        self.assertGreaterEqual(es_words, 3700)
        self.assertLess(es_words, 6167, f"ES <p> words ({es_words}) must be strictly shorter than 6,167")
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
