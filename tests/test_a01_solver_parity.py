#!/usr/bin/env python3
"""Parity, isolated negative-control, and browser JS solver tests for Architecture Folio A.01."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import html.parser
import json
import math
import os
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from folios.architecture import a01 as a01_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a01" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a01" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "architecture" / "a01" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"


class _ParagraphExtractor(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._buf: list[str] = []
        self.paragraphs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "p":
            self._depth += 1
            if self._depth == 1:
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "p" and self._depth > 0:
            self._depth -= 1
            if self._depth == 0:
                text = " ".join("".join(self._buf).split())
                if text:
                    self.paragraphs.append(text)

    def handle_data(self, data: str) -> None:
        if self._depth > 0:
            self._buf.append(data)


def _count_visible_p_words(page: Path) -> tuple[int, int]:
    parser = _ParagraphExtractor()
    parser.feed(page.read_text(encoding="utf-8"))
    return sum(len(p.split()) for p in parser.paragraphs), len(parser.paragraphs)


def _require_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return out


def _require_positive(value: object, name: str) -> float:
    out = _require_number(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _js_round_half_up(val: float) -> int:
    return int(math.floor(val + 0.5))


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def evaluate_parabolic_vault_equilibrium(
    span_l_m: float = 18.0,
    rise_f_m: float = 4.5,
    line_load_q_kn_m: float = 24.0,
    thickness_t_m: float = 0.6,
    eccentricity_e_m: float = 0.032,
) -> dict[str, object]:
    l_m = _require_positive(span_l_m, "span_l_m")
    f_m = _require_positive(rise_f_m, "rise_f_m")
    q_kn_m = _require_positive(line_load_q_kn_m, "line_load_q_kn_m")
    t_m = _require_positive(thickness_t_m, "thickness_t_m")
    e_m = _require_number(eccentricity_e_m, "eccentricity_e_m")
    if abs(e_m) > t_m / 2.0 + 1e-12:
        raise ValueError(
            f"eccentricity_e_m={e_m} exceeds masonry half-thickness t/2={t_m / 2.0} (outside stone section)"
        )

    thrust_h_kn = (q_kn_m * l_m * l_m) / (8.0 * f_m)
    reaction_v_kn = (q_kn_m * l_m) / 2.0
    crown_moment_residual_kn_m = reaction_v_kn * (l_m / 2.0) - q_kn_m * (l_m / 2.0) * (l_m / 4.0) - thrust_h_kn * f_m
    kern_limit_m = t_m / 6.0
    in_middle_third = abs(e_m) <= kern_limit_m + 1e-12
    sf_geom = math.inf if abs(e_m) == 0.0 else t_m / (2.0 * abs(e_m))
    return {
        "thrust_h_kn": round(thrust_h_kn, 1),
        "thrust_h_unrounded_kn": thrust_h_kn,
        "reaction_v_kn": round(reaction_v_kn, 1),
        "crown_moment_residual_kn_m": crown_moment_residual_kn_m,
        "kern_limit_mm": round(kern_limit_m * 1000.0, 3),
        "in_middle_third": in_middle_third,
        "sf_geom": sf_geom,
        "sf_geom_2dp": None if math.isinf(sf_geom) else float(_js_to_fixed(sf_geom, 2)),
    }


def evaluate_magnus_dew_point(temp_c: float = 20.0, rh_pct: float = 50.0) -> dict[str, float]:
    t_c = _require_number(temp_c, "temp_c")
    if not (-45.0 <= t_c <= 60.0):
        raise ValueError(f"temp_c must lie in [-45, 60] C for Magnus correlation, got {t_c}")
    rh = _require_number(rh_pct, "rh_pct")
    if not (0.0 < rh <= 100.0):
        raise ValueError(f"rh_pct must lie in (0, 100], got {rh}")
    a_mag = 17.62
    b_mag = 243.12
    gamma = math.log(rh / 100.0) + (a_mag * t_c) / (b_mag + t_c)
    t_dew_c = (b_mag * gamma) / (a_mag - gamma)
    return {
        "t_dew_unrounded_c": t_dew_c,
        "t_dew_1dp_c": round(t_dew_c, 1),
    }


def evaluate_a01_browser_slider(
    rise_f_m: float = 4.5,
    asym_e_m: float = 0.032,
) -> dict[str, object]:
    """Mirror src/modules/solvers.mjs a01 branch, including Number.isFinite fallback and integer-mm kern check."""
    rise_raw = _require_number(rise_f_m, "rise_f_m")
    asym_raw = _require_number(asym_e_m, "asym_e_m")
    if rise_raw < 0.0:
        raise ValueError(f"rise_f_m must be non-negative (>= 0), got {rise_raw}")
    if asym_raw < -0.5:
        raise ValueError(f"asym_e_m out of test range (< -0.5), got {asym_raw}")

    rise = rise_raw if rise_raw > 0.0 else 4.5
    asym = asym_raw if asym_raw >= 0.0 else 0.032
    span = 18.0
    thickness = 0.6
    q_load = 24.0
    thrust_h = (q_load * span * span) / (8.0 * rise)
    asym_mm = _js_round_half_up(abs(asym) * 1000.0)
    kern_mm = _js_round_half_up((thickness / 6.0) * 1000.0)
    safe = asym_mm <= kern_mm

    if not safe:
        r2 = "OUTSIDE MIDDLE THIRD (|e| > t/6, MODEL)"
    elif asym_mm == 0:
        r2 = "INSIDE MIDDLE THIRD (e = 0 mm, CENTERED)"
    else:
        sf = (thickness * 1000.0) / (2.0 * asym_mm)
        r2 = f"INSIDE MIDDLE THIRD (SF {_js_to_fixed(sf, 2)})"

    apex_y = _js_round_half_up(103.0 - (rise - 2.5) * 24.0)
    shift_x = _js_round_half_up(260.0 + asym * 320.0)
    pole_x = max(4, min(75, _js_round_half_up(95.0 - (thrust_h / 216.0) * 50.0)))
    return {
        "rise_label": f"{_js_to_fixed(rise, 2)} m",
        "load_label": f"{asym_mm} mm",
        "inline_rise": f"f = {_js_to_fixed(rise, 2)} m",
        "r0": f"{_js_to_fixed(thrust_h, 1)} kN",
        "r1": f"{asym_mm} / {kern_mm} mm",
        "r2": r2,
        "r3": "T_si = 16.4 °C > T_dew = 9.3 °C",
        "alert": "false" if safe else "true",
        "arch_d": f"M 60 190 Q {shift_x} {apex_y} 460 190",
        "pole_x": str(pole_x),
        "cremona_label": f"O (H={_js_to_fixed(thrust_h, 0)} kN)",
        "asym_mm": asym_mm,
        "apex_y": apex_y,
    }


def _find_node_cmd() -> tuple[list[str], dict[str, str]] | None:
    node_bin = shutil.which("node")
    if node_bin:
        return [node_bin], dict(os.environ)
    local_app = os.environ.get("LOCALAPPDATA", "")
    if local_app:
        vscode_exe = Path(local_app) / "Programs" / "Microsoft VS Code" / "Code.exe"
        if vscode_exe.is_file():
            env = dict(os.environ)
            env["ELECTRON_RUN_AS_NODE"] = "1"
            return [str(vscode_exe)], env
    return None


class A01SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn("const rawRise = parseFloat(archSpanInput.value);", js_src)
        self.assertIn("const rawAsym = parseFloat(archLoadInput.value);", js_src)
        self.assertIn("const asym = Number.isFinite(rawAsym) && rawAsym >= 0 ? rawAsym : 0.032;", js_src)
        self.assertIn("const asymMm = Math.round(Math.abs(asym) * 1000);", js_src)
        self.assertIn("const safe = asymMm <= kernMm;", js_src)
        self.assertIn("const apexY = Math.round(103 - (rise - 2.5) * 24);", js_src)
        self.assertIn("const poleX = Math.max(4, Math.min(75, Math.round(95 - (thrustH / 216.0) * 50)));", js_src)
        self.assertRegex(js_src, r'initArchSlug\s*===\s*"a01"')

    def test_funicular_statics_dewpoint_and_built_html_ssr_hydration_parity(self) -> None:
        self.assertEqual(a01_folio.FOLIO["primary_kernel"], "tools/folios/architecture/a01.py")
        self.assertEqual(a01_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(a01_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(a01_folio.FOLIO["current_edition"], "REV 1.4")
        self.assertEqual(a01_folio.FOLIO["date_redated"], "2026-11-14")

        # Exact rational check of H = qL^2/(8f) and SF = t/(2|e|)
        h_exact = Fraction(24 * 18 * 18, 1) / (8 * Fraction(9, 2))
        self.assertEqual(h_exact, Fraction(216, 1))
        sf_32_exact = Fraction(600, 2 * 32)
        self.assertEqual(sf_32_exact, Fraction(75, 8))
        sf_100_exact = Fraction(600, 2 * 100)
        self.assertEqual(sf_100_exact, Fraction(3, 1))

        base = evaluate_parabolic_vault_equilibrium(18.0, 4.5, 24.0, 0.6, 0.032)
        self.assertEqual(base["thrust_h_kn"], 216.0)
        self.assertEqual(base["reaction_v_kn"], 216.0)
        self.assertAlmostEqual(float(base["crown_moment_residual_kn_m"]), 0.0, places=11)
        self.assertTrue(base["in_middle_third"])
        self.assertEqual(base["sf_geom_2dp"], 9.38)

        low_rise = evaluate_parabolic_vault_equilibrium(18.0, 2.5, 24.0, 0.6, 0.0)
        high_rise = evaluate_parabolic_vault_equilibrium(18.0, 6.5, 24.0, 0.6, 0.100)
        hinge_edge = evaluate_parabolic_vault_equilibrium(18.0, 4.5, 24.0, 0.6, 0.300)
        self.assertEqual(low_rise["thrust_h_kn"], 388.8)
        self.assertTrue(math.isinf(float(low_rise["sf_geom"])))
        self.assertEqual(high_rise["thrust_h_kn"], 149.5)
        self.assertTrue(high_rise["in_middle_third"])
        self.assertEqual(high_rise["sf_geom_2dp"], 3.00)
        self.assertFalse(hinge_edge["in_middle_third"])
        self.assertEqual(hinge_edge["sf_geom_2dp"], 1.00)

        dew = evaluate_magnus_dew_point(20.0, 50.0)
        self.assertEqual(dew["t_dew_1dp_c"], 9.3)
        self.assertAlmostEqual(16.4 - dew["t_dew_unrounded_c"], 7.13, delta=0.05)

        ev_zero = evaluate_a01_browser_slider(4.5, 0.0)
        ev_ref = evaluate_a01_browser_slider(4.5, 0.032)
        ev_kern = evaluate_a01_browser_slider(4.5, 0.1)
        ev_outside = evaluate_a01_browser_slider(4.5, 0.104)
        self.assertEqual(ev_zero["load_label"], "0 mm")
        self.assertEqual(ev_zero["r1"], "0 / 100 mm")
        self.assertEqual(ev_zero["r2"], "INSIDE MIDDLE THIRD (e = 0 mm, CENTERED)")
        self.assertEqual(ev_zero["alert"], "false")
        self.assertEqual(ev_kern["r1"], "100 / 100 mm")
        self.assertEqual(ev_kern["r2"], "INSIDE MIDDLE THIRD (SF 3.00)")
        self.assertEqual(ev_kern["alert"], "false")
        self.assertEqual(ev_outside["r1"], "104 / 100 mm")
        self.assertEqual(ev_outside["r2"], "OUTSIDE MIDDLE THIRD (|e| > t/6, MODEL)")
        self.assertEqual(ev_outside["alert"], "true")

        # Full 81 x 41 = 3,321 slider grid check
        for i_f in range(81):
            f_pt = round(2.5 + i_f * 0.05, 2)
            for i_e in range(41):
                e_pt = round(i_e * 0.004, 3)
                ev_pt = evaluate_a01_browser_slider(f_pt, e_pt)
                mm = int(ev_pt["asym_mm"])
                if mm <= 100:
                    self.assertTrue(str(ev_pt["r2"]).startswith("INSIDE MIDDLE THIRD"), f"({f_pt}, {e_pt}) -> {ev_pt['r2']}")
                    self.assertEqual(ev_pt["alert"], "false")
                else:
                    self.assertEqual(ev_pt["r2"], "OUTSIDE MIDDLE THIRD (|e| > t/6, MODEL)")
                    self.assertEqual(ev_pt["alert"], "true")

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("not a structural design method", skill_txt.lower())
        self.assertIn("none of its numbers may be used on a real structure", skill_txt.lower())
        self.assertIn("388.8 kn", skill_txt.lower())
        self.assertIn("149.5 kn", skill_txt.lower())

        expected_readouts = (ev_ref["r0"], ev_ref["r1"], ev_ref["r2"], ev_ref["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(str(tok).replace(">", "&gt;"), scope, page.name)

            # Exact SSR-to-hydration parity on controls, alert target, and SVG custom curves
            self.assertIn('<span id="tp-arch-rise-val">4.50 m</span>', txt)
            self.assertIn('<span id="tp-arch-load-val">32 mm</span>', txt)
            self.assertIn('<span id="tp-inline-rise" class="tp-scrub">f = 4.50 m</span>', txt)
            self.assertIn('id="tp-readout-arch-r2-box" data-alert="false"', txt)
            self.assertIn('<path data-custom-curve="1" d="M 45 198 Q 260 22 475 198"', txt)
            self.assertIn('<path data-custom-curve="1" d="M 55 192 Q 260 44 465 192"', txt)
            self.assertIn(f'id="tp-svg-thrust-line" data-custom-curve="1" d="{ev_ref["arch_d"]}"', txt)
            self.assertIn(f'id="tp-svg-cremona-pole" cx="{ev_ref["pole_x"]}"', txt)
            self.assertIn(f'id="tp-svg-cremona-label" x="15" y="162" font-size="11" fill="currentColor">{ev_ref["cremona_label"]}</text>', txt)

            self.assertIn("<tr><th scope=\"row\">1676</th>", txt)
            self.assertIn("funicular polyhedral frames", txt.lower())
            self.assertNotIn("polyhedral shells", txt.lower())
            self.assertNotIn("tectonic_verify.py", txt)
            self.assertNotIn("CSI 07 27 00", txt)
            self.assertNotIn("Glaser vapor-pressure profile", txt)
            self.assertNotIn("meta de diseño", txt.lower())
            self.assertIsNone(re.search(r"\boften\b", txt, re.I), f"Unsourced 'often' in {page}")

            p_words, p_count = _count_visible_p_words(page)
            self.assertGreaterEqual(p_count, 52, f"{page.name} paragraph count {p_count} < 52")
            if lang == "en":
                self.assertIn("sidenote a.01-b remain fixed text", txt.lower())
                self.assertLess(p_words, 4295, f"improve mode must shorten EN <p> words (< 4295, got {p_words})")
                self.assertIn("not a structural design method", txt.lower())
                self.assertIn("none of its numbers may be used on a real structure", txt.lower())
                self.assertIn("388.8 to 149.5 kn", txt.lower())
            else:
                self.assertIn("a.01-b", txt.lower())
                self.assertIn("texto fijo", txt.lower())
                self.assertLess(p_words, 4328, f"improve mode must shorten ES-MX <p> words (< 4328, got {p_words})")
                self.assertIn("no un método de diseño estructural", txt.lower())
                self.assertIn("ninguna de sus cifras puede usarse en una estructura real", txt.lower())
                self.assertIn("388.8 a 149.5 kn", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"span_l_m must be a finite real number"):
            evaluate_parabolic_vault_equilibrium(span_l_m=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"span_l_m must be strictly positive"):
            evaluate_parabolic_vault_equilibrium(span_l_m=0.0)
        with self.assertRaisesRegex(ValueError, r"rise_f_m must be strictly positive"):
            evaluate_parabolic_vault_equilibrium(rise_f_m=-1.5)
        with self.assertRaisesRegex(ValueError, r"line_load_q_kn_m must be finite"):
            evaluate_parabolic_vault_equilibrium(line_load_q_kn_m=math.nan)
        with self.assertRaisesRegex(ValueError, r"thickness_t_m must be strictly positive"):
            evaluate_parabolic_vault_equilibrium(thickness_t_m=0.0)
        with self.assertRaisesRegex(ValueError, r"exceeds masonry half-thickness t/2"):
            evaluate_parabolic_vault_equilibrium(thickness_t_m=0.6, eccentricity_e_m=0.301)
        with self.assertRaisesRegex(ValueError, r"rh_pct must lie in \(0, 100\]"):
            evaluate_magnus_dew_point(temp_c=20.0, rh_pct=0.0)
        with self.assertRaisesRegex(ValueError, r"temp_c must lie in \[-45, 60\]"):
            evaluate_magnus_dew_point(temp_c=85.0, rh_pct=50.0)
        with self.assertRaisesRegex(ValueError, r"rise_f_m must be non-negative"):
            evaluate_a01_browser_slider(rise_f_m=-0.1, asym_e_m=0.032)

    def test_check_folio_citations_audits_why_it_matters_inline_dois(self) -> None:
        import check_folio_citations as cfc

        folios = cfc.load_informatico_folios()
        a01_rec = next(f for f in folios if f["slug"] == "a01")
        self.assertIn(a01_folio.LONGFORM_DATA["why_it_matters"], a01_rec["why_it_matters"])
        poisoned = dict(a01_rec)
        poisoned["why_it_matters"] = a01_rec["why_it_matters"] + " (DOI 10.9999/planted-missing-doi-a01)."
        findings = cfc.check([poisoned])
        self.assertTrue(
            any("INLINE-DOI-NOT-FOUND 10.9999/planted-missing-doi-a01" in f for f in findings),
            f"Planted why_it_matters DOI escaped check_folio_citations: {findings}",
        )

    def test_browser_solvers_mjs_matches_python_reference_across_full_3321_state_grid(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (round(2.5 + i_f * 0.05, 2), round(i_e * 0.004, 3))
            for i_f in range(81)
            for i_e in range(41)
        ] + [(0.0, 0.032), (4.5, -0.02)]
        harness = f"""
class ClassList {{
  constructor() {{ this.set = new Set(); }}
  add(...xs) {{ xs.forEach((x) => this.set.add(x)); }}
  remove(...xs) {{ xs.forEach((x) => this.set.delete(x)); }}
  contains(x) {{ return this.set.has(x); }}
  toggle(x, force) {{
    const on = force === undefined ? !this.set.has(x) : Boolean(force);
    if (on) this.set.add(x); else this.set.delete(x);
    return on;
  }}
}}
class El {{
  constructor(id, val = '', txt = '', attrs = {{}}) {{
    this.id = id;
    this.value = String(val);
    this.step = '0.01';
    this.textContent = String(txt);
    this.dataset = {{}};
    this.style = {{ setProperty() {{}}, removeProperty() {{}}, getPropertyValue() {{ return ''; }} }};
    this.attrs = {{ ...attrs }};
    this.listeners = {{}};
    this.classList = new ClassList();
    this.children = [];
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  dispatch(ev) {{
    for (const fn of (this.listeners[ev] || [])) fn();
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
  removeAttribute(k) {{ delete this.attrs[k]; }}
  appendChild(c) {{ this.children.push(c); return c; }}
  closest() {{ return null; }}
  querySelector() {{ return null; }}
  querySelectorAll() {{ return []; }}
}}
const archRing = new El('arch-ring', '', '', {{ 'data-custom-curve': '1', stroke: 'currentColor', d: 'M 45 198 Q 260 22 475 198' }});
const kernBand = new El('kern-band', '', '', {{ 'data-custom-curve': '1', stroke: 'var(--tp-verdigris)', d: 'M 55 192 Q 260 44 465 192' }});
const thrustPath = new El('tp-svg-thrust-line', '', '', {{ 'data-custom-curve': '1', stroke: 'var(--tp-minium)', d: 'M 60 190 Q 270 55 460 190' }});
const svgStage = new El('svg-stage');
svgStage.querySelectorAll = (sel) => (sel.includes('path') ? [archRing, kernBand, thrustPath] : []);
const plateEl = new El('plate-a01');
const nodes = {{
  'tp-arch-rise': new El('tp-arch-rise', '4.5'),
  'tp-arch-load': new El('tp-arch-load', '0.032'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2-box': new El('tp-readout-arch-r2-box'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status', '', 'T_si = 16.4 °C > T_dew = 9.3 °C'),
  'tp-svg-thrust-line': thrustPath,
  'tp-svg-cremona-h': new El('tp-svg-cremona-h'),
  'tp-svg-cremona-r1': new El('tp-svg-cremona-r1'),
  'tp-svg-cremona-r2': new El('tp-svg-cremona-r2'),
  'tp-svg-cremona-pole': new El('tp-svg-cremona-pole'),
  'tp-svg-cremona-label': new El('tp-svg-cremona-label'),
}};
plateEl.querySelector = (sel) => (sel === 'svg.tp-svg-stage' ? svgStage : null);
plateEl.querySelectorAll = (sel) => (sel === 'input[type="range"]' ? [nodes['tp-arch-rise'], nodes['tp-arch-load']] : []);
globalThis.requestAnimationFrame = () => 1;
globalThis.cancelAnimationFrame = () => {{}};
globalThis.window = {{
  location: {{ pathname: '/architecture/a01/', search: '' }},
  matchMedia: () => ({{ matches: false, addEventListener() {{}} }}),
  addEventListener() {{}},
  requestAnimationFrame: globalThis.requestAnimationFrame,
  cancelAnimationFrame: globalThis.cancelAnimationFrame,
}};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en', classList: new ClassList() }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a01' : null) }},
  addEventListener() {{}},
  createElementNS: (_ns, tag) => new El(tag),
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'a01' }} : null),
  querySelectorAll: (sel) => {{
    if (sel === '.tp-plate') return [plateEl];
    if (sel === 'input[type="range"]') return [nodes['tp-arch-rise'], nodes['tp-arch-load']];
    return [];
  }},
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const initSnapshot = {{
  riseLabel: nodes['tp-arch-rise-val'].textContent,
  loadLabel: nodes['tp-arch-load-val'].textContent,
  inlineRise: nodes['tp-inline-rise'].textContent,
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-r2-box'].getAttribute('data-alert'),
  thermalBoxAlert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  archD: nodes['tp-svg-thrust-line'].getAttribute('d'),
  poleX: nodes['tp-svg-cremona-pole'].getAttribute('cx'),
  cremonaLabel: nodes['tp-svg-cremona-label'].textContent,
  transforms: [archRing.getAttribute('transform'), kernBand.getAttribute('transform'), thrustPath.getAttribute('transform')],
}};
// Verify Slider 2 listener at e = 0.0 m, 0.1 m (100 mm), and 0.104 m (104 mm)
nodes['tp-arch-load'].value = '0';
nodes['tp-arch-load'].dispatch('input');
const zeroSnap = [nodes['tp-arch-load-val'].textContent, nodes['tp-readout-kern'].textContent, nodes['tp-readout-arch-r2'].textContent, nodes['tp-readout-arch-r2-box'].getAttribute('data-alert'), nodes['tp-readout-arch-box'].getAttribute('data-alert')];
nodes['tp-arch-load'].value = '0.1';
nodes['tp-arch-load'].dispatch('input');
const kernSnap = [nodes['tp-arch-load-val'].textContent, nodes['tp-readout-kern'].textContent, nodes['tp-readout-arch-r2'].textContent, nodes['tp-readout-arch-r2-box'].getAttribute('data-alert'), nodes['tp-readout-arch-box'].getAttribute('data-alert')];
nodes['tp-arch-load'].value = '0.104';
nodes['tp-arch-load'].dispatch('input');
const outSnap = [nodes['tp-arch-load-val'].textContent, nodes['tp-readout-kern'].textContent, nodes['tp-readout-arch-r2'].textContent, nodes['tp-readout-arch-r2-box'].getAttribute('data-alert'), nodes['tp-readout-arch-box'].getAttribute('data-alert')];

const cases = [];
for (let iF = 0; iF < 81; iF++) {{
  const fPt = Number((2.5 + iF * 0.05).toFixed(2));
  for (let iE = 0; iE < 41; iE++) {{
    cases.push([fPt, Number((iE * 0.004).toFixed(3))]);
  }}
}}
cases.push([0.0, 0.032], [4.5, -0.02]);
const results = {{}};
for (let idx = 0; idx < cases.length; idx++) {{
  const [fVal, eVal] = cases[idx];
  nodes['tp-arch-rise'].value = String(fVal);
  nodes['tp-arch-load'].value = String(eVal);
  if (idx % 2 === 0) nodes['tp-arch-rise'].dispatch('input');
  else nodes['tp-arch-load'].dispatch('input');
  results[`${{fVal}}_${{eVal}}`] = [
    nodes['tp-arch-rise-val'].textContent,
    nodes['tp-arch-load-val'].textContent,
    nodes['tp-inline-rise'].textContent,
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
    nodes['tp-readout-arch-r2-box'].getAttribute('data-alert'),
    nodes['tp-svg-thrust-line'].getAttribute('d'),
    nodes['tp-svg-cremona-pole'].getAttribute('cx'),
    nodes['tp-svg-cremona-label'].textContent,
  ];
}}
console.log(JSON.stringify({{
  init: initSnapshot,
  zeroSnap,
  kernSnap,
  outSnap,
  postTransforms: [archRing.getAttribute('transform'), kernBand.getAttribute('transform'), thrustPath.getAttribute('transform')],
  gridCount: cases.length,
  results,
}}));
"""
        res = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        js_map = json.loads(res.stdout)

        folio_ro = [r["value"] for r in a01_folio.FOLIO["readouts"]]
        init_js = js_map["init"]
        self.assertEqual([init_js["r0"], init_js["r1"], init_js["r2"], init_js["r3"]], folio_ro)
        self.assertEqual(init_js["riseLabel"], "4.50 m")
        self.assertEqual(init_js["loadLabel"], "32 mm")
        self.assertEqual(init_js["inlineRise"], "f = 4.50 m")
        self.assertEqual(init_js["alert"], "false")
        self.assertEqual(init_js["thermalBoxAlert"], "false")
        self.assertEqual(init_js["archD"], "M 60 190 Q 270 55 460 190")
        self.assertEqual(init_js["poleX"], "45")
        self.assertEqual(init_js["cremonaLabel"], "O (H=216 kN)")
        self.assertEqual(init_js["transforms"], [None, None, None])
        self.assertEqual(js_map["postTransforms"], [None, None, None])

        self.assertEqual(js_map["zeroSnap"], ["0 mm", "0 / 100 mm", "INSIDE MIDDLE THIRD (e = 0 mm, CENTERED)", "false", "false"])
        self.assertEqual(js_map["kernSnap"], ["100 mm", "100 / 100 mm", "INSIDE MIDDLE THIRD (SF 3.00)", "false", "false"])
        self.assertEqual(js_map["outSnap"], ["104 mm", "104 / 100 mm", "OUTSIDE MIDDLE THIRD (|e| > t/6, MODEL)", "true", "false"])

        self.assertEqual(js_map["gridCount"], 3323)
        results = js_map["results"]
        for f_val, e_val in grid_cases:
            py_ev = evaluate_a01_browser_slider(f_val, e_val)
            key_f = int(f_val) if float(f_val).is_integer() else f_val
            key_e = int(e_val) if float(e_val).is_integer() else e_val
            got = results[f"{key_f}_{key_e}"]
            expected = [
                py_ev["rise_label"],
                py_ev["load_label"],
                py_ev["inline_rise"],
                py_ev["r0"],
                py_ev["r1"],
                py_ev["r2"],
                py_ev["r3"],
                py_ev["alert"],
                py_ev["arch_d"],
                py_ev["pole_x"],
                py_ev["cremona_label"],
            ]
            self.assertEqual(got, expected, f"JS/Python mismatch at ({f_val}, {e_val})")


if __name__ == "__main__":
    unittest.main()
