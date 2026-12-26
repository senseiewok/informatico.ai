#!/usr/bin/env python3
"""Parity, Planck 8-13 um & Stefan transcendental cross-checks, negative-control, and JS solver tests for Architecture Folio A.08."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP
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

from folios.architecture import a08 as a08_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a08" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a08" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "architecture" / "a08" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"

# CODATA 2018 exact fundamental constants for independent Planck 8-13 um blackbody integration
H_PLANCK_J_S = 6.62607015e-34
C_LIGHT_M_S = 299792458.0
K_BOLTZMANN_J_K = 1.380649e-23


class _ParagraphWordCounter(html.parser.HTMLParser):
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


def _count_visible_p_words(page: Path) -> int:
    parser = _ParagraphWordCounter()
    parser.feed(page.read_text(encoding="utf-8"))
    return sum(len(p.split()) for p in parser.paragraphs)


def _require_number(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return out


def _require_closed_interval(value: object, name: str, lo: float, hi: float) -> float:
    out = _require_number(value, name)
    if not (lo <= out <= hi):
        raise ValueError(f"{name} must lie inside [{lo}, {hi}], got {out}")
    return out


def _require_positive(value: object, name: str) -> float:
    out = _require_number(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def integrate_planck_hemispheric_band_w_m2(
    temp_k: float = 300.0,
    lambda_min_um: float = 8.0,
    lambda_max_um: float = 13.0,
    n_panels: int = 400,
) -> float:
    """Independent composite-Simpson integration of hemispheric Planck exitance pi * B_lambda(T)."""
    t_k = _require_positive(temp_k, "temp_k")
    l_min = _require_positive(lambda_min_um, "lambda_min_um") * 1.0e-6
    l_max = _require_positive(lambda_max_um, "lambda_max_um") * 1.0e-6
    if l_max <= l_min:
        raise ValueError(f"lambda_max_um must exceed lambda_min_um, got {lambda_min_um}..{lambda_max_um}")
    if n_panels < 2 or n_panels % 2 != 0:
        raise ValueError(f"n_panels must be an even integer >= 2, got {n_panels}")

    c1 = 2.0 * math.pi * H_PLANCK_J_S * (C_LIGHT_M_S ** 2)
    c2 = (H_PLANCK_J_S * C_LIGHT_M_S) / K_BOLTZMANN_J_K
    h_step = (l_max - l_min) / n_panels

    def spectral_exitance(lam_m: float) -> float:
        x = c2 / (lam_m * t_k)
        return c1 / ((lam_m ** 5) * math.expm1(x))

    acc = spectral_exitance(l_min) + spectral_exitance(l_max)
    for i in range(1, n_panels):
        lam_i = l_min + i * h_step
        acc += (4.0 if i % 2 == 1 else 2.0) * spectral_exitance(lam_i)
    return (h_step / 3.0) * acc


def solve_stefan_neumann_parameter(
    stefan_number: float = 0.085,
    pcm_mass_kg_m2: float = 7.2,
    latent_heat_kj_kg: float = 210.0,
) -> dict[str, float]:
    """Solve lambda_s * exp(lambda_s^2) * erf(lambda_s) = Ste / sqrt(pi) by bisection and verify storage."""
    ste = _require_positive(stefan_number, "stefan_number")
    if ste > 5.0:
        raise ValueError(f"stefan_number exceeds latent-dominant building envelope range (<= 5.0), got {ste}")
    m_pcm = _require_positive(pcm_mass_kg_m2, "pcm_mass_kg_m2")
    l_f = _require_positive(latent_heat_kj_kg, "latent_heat_kj_kg")

    rhs = ste / math.sqrt(math.pi)

    def f(lam: float) -> float:
        return lam * math.exp(lam * lam) * math.erf(lam) - rhs

    lo, hi = 0.0, 2.5
    if f(hi) < 0.0:
        raise ValueError(f"Bracket upper bound insufficient for stefan_number={ste}")
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        if f(mid) < 0.0:
            lo = mid
        else:
            hi = mid
    lam_s = 0.5 * (lo + hi)
    q_kj_m2 = m_pcm * l_f
    q_wh_m2 = q_kj_m2 / 3.6
    return {
        "lambda_s": lam_s,
        "quasi_steady_approx": math.sqrt(0.5 * ste),
        "residual": abs(f(lam_s)),
        "storage_kj_m2": q_kj_m2,
        "storage_wh_m2": q_wh_m2,
    }


def evaluate_sky_cooling_balance(
    r_solar: float = 0.97,
    eps_lwir: float = 0.95,
    i_solar_w_m2: float = 1000.0,
    p_sky_ref_w_m2: float = 116.4,
    h_comb_w_m2_k: float = 13.9,
    require_net_cooling: bool = False,
) -> dict[str, float]:
    """Evaluate A.08 simplified noon radiative balance and check physical bounds."""
    r_sol = _require_closed_interval(r_solar, "r_solar", 0.0, 1.0)
    eps = _require_closed_interval(eps_lwir, "eps_lwir", 0.01, 1.0)
    i_sol = _require_positive(i_solar_w_m2, "i_solar_w_m2")
    p_ref = _require_positive(p_sky_ref_w_m2, "p_sky_ref_w_m2")
    h_c = _require_positive(h_comb_w_m2_k, "h_comb_w_m2_k")

    p_sun = (1.0 - r_sol) * i_sol
    p_sky = p_ref * (eps / 0.95)
    p_net = p_sky - p_sun
    delta_t_sub = -p_net / h_c
    if require_net_cooling and p_net <= 0.0:
        raise ValueError(
            f"Net radiative cooling failure: P_net = {p_net:.2f} W/m^2 <= 0 at R_solar={r_sol}, eps_LWIR={eps}"
        )
    return {
        "p_sun_1dp": float(_js_to_fixed(p_sun, 1)),
        "p_sky_unrounded": p_sky,
        "p_net_unrounded": p_net,
        "p_net_1dp": float(_js_to_fixed(p_net, 1)),
        "delta_t_1dp": float(_js_to_fixed(delta_t_sub, 1)),
        "breakeven_r_solar": 1.0 - (p_sky / i_sol),
    }


def evaluate_a08_browser_slider(
    r_solar: float = 0.97,
    eps_lwir: float = 0.95,
) -> dict[str, str]:
    """Mirror src/modules/solvers.mjs a08 branch, including 0/clamped fallbacks and SVG readouts."""
    r_raw = _require_number(r_solar, "r_solar")
    e_raw = _require_number(eps_lwir, "eps_lwir")
    if r_raw < 0.0:
        raise ValueError(f"r_solar must be non-negative (>= 0), got {r_raw}")
    if e_raw < 0.0:
        raise ValueError(f"eps_lwir must be non-negative (>= 0), got {e_raw}")

    r_eff = min(0.99, max(0.85, r_raw)) if r_raw > 0.0 else 0.97
    e_eff = min(0.99, max(0.65, e_raw)) if e_raw > 0.0 else 0.95
    r_milli = int(Decimal.from_float(r_eff * 1000.0).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    r_disp = _js_to_fixed(r_eff, 2) if r_milli % 10 == 0 else _js_to_fixed(r_eff, 3)

    p_sun = (1.0 - r_eff) * 1000.0
    p_sky = 116.4 * (e_eff / 0.95)
    p_net = p_sky - p_sun
    p_net_rounded = float(_js_to_fixed(p_net, 1))
    delta_t = -p_net / 13.9
    dt_rounded = float(_js_to_fixed(delta_t, 1))

    if p_net_rounded > 0.0:
        p_net_str = f"+{_js_to_fixed(p_net_rounded, 1)}"
    elif p_net_rounded < 0.0:
        p_net_str = f"−{_js_to_fixed(abs(p_net_rounded), 1)}"
    else:
        p_net_str = "0.0"

    if dt_rounded < 0.0:
        dt_str = f"−{_js_to_fixed(abs(dt_rounded), 1)} °C Below Ambient (Model)"
    elif dt_rounded > 0.0:
        dt_str = f"+{_js_to_fixed(dt_rounded, 1)} °C Above Ambient (Model)"
    else:
        dt_str = "0.0 °C At Ambient (Model)"

    is_cooling = p_net_rounded > 0.0
    plateau_y = _js_to_fixed(180.0 - e_eff * (136.0 / 0.95), 1)

    return {
        "r_label": f"R = {r_disp}",
        "eps_label": f"ε = {_js_to_fixed(e_eff, 2)}",
        "inline_r": f"R = {r_disp}",
        "r0": f"{_js_to_fixed(p_sun, 1)} W/m² (R_sol = {_js_to_fixed(r_eff * 100.0, 1)}%)",
        "r1": f"{p_net_str} W/m² (Noon Sun, Model)",
        "r2": dt_str,
        "r3": "NET COOLING IN MODEL (P_net > 0)" if is_cooling else "NET SOLAR HEATING IN MODEL (P_net ≤ 0)",
        "alert": "false" if is_cooling else "true",
        "svg_rsolar": f"Reflectance R_solar = {_js_to_fixed(r_eff * 100.0, 1)}% (Abs = {_js_to_fixed((1.0 - r_eff) * 100.0, 1)}%)",
        "svg_pnet": f"ε_LWIR = {_js_to_fixed(e_eff * 100.0, 1)}% · Model P_net = {p_net_str} W/m²",
        "curve_d": f"M 75 174 L 295 174 L 355 {plateau_y} L 585 {plateau_y} L 625 168",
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


class A08SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "a08") {', js_src)
        self.assertIn("const rawR = parseFloat(archSpanInput.value);", js_src)
        self.assertIn("const rawEps = parseFloat(archLoadInput.value);", js_src)
        self.assertIn("const pSky = 116.4 * (epsLwir / 0.95);", js_src)
        self.assertIn("const deltaT = -pNet / 13.9;", js_src)
        self.assertIn("NET COOLING IN MODEL (P_net > 0)", js_src)
        self.assertIn("NET SOLAR HEATING IN MODEL (P_net ≤ 0)", js_src)
        self.assertIn('getElementById("tp-a08-rsolar-text")', js_src)
        self.assertIn('getElementById("tp-a08-pnet-text")', js_src)
        self.assertIn('getElementById("tp-a08-emissivity-curve")', js_src)
        self.assertRegex(js_src, r'initArchSlug\s*===\s*"a08"')

    def test_planck_window_and_stefan_oracle_and_built_html_boundaries(self) -> None:
        self.assertEqual(a08_folio.FOLIO["primary_kernel"], "tools/folios/architecture/a08.py")
        self.assertEqual(a08_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(a08_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(a08_folio.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(a08_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertNotIn("spec_plate", a08_folio.FOLIO)
        self.assertLessEqual(len(a08_folio.PLATE_CAPTION["alt"]), 125)
        self.assertIn("uncalibrated", a08_folio.META_3D[1].lower())

        # Independent Planck 8-13 um blackbody bound check at 300 K
        bb_8_13 = integrate_planck_hemispheric_band_w_m2(300.0, 8.0, 13.0)
        p_win_ceiling = 116.4 / 0.95
        self.assertGreater(bb_8_13, 147.5)
        self.assertLess(bb_8_13, 148.5)
        self.assertGreater(bb_8_13, p_win_ceiling, "Assumed window exchange must sit below 300 K blackbody ceiling")
        eff_transmittance = p_win_ceiling / bb_8_13
        self.assertGreater(eff_transmittance, 0.80)
        self.assertLess(eff_transmittance, 0.86)

        # Independent Neumann-Stefan root & storage check
        stefan = solve_stefan_neumann_parameter(0.085, 7.2, 210.0)
        self.assertLess(stefan["residual"], 1e-14)
        self.assertAlmostEqual(stefan["lambda_s"], 0.203326, places=5)
        self.assertEqual(round(stefan["lambda_s"], 3), 0.203)
        self.assertLess(stefan["lambda_s"], stefan["quasi_steady_approx"])
        self.assertAlmostEqual(stefan["storage_kj_m2"], 1512.0, places=9)
        self.assertAlmostEqual(stefan["storage_wh_m2"], 420.0, places=9)

        # Worked states stated in prose and walkthrough
        ref = evaluate_sky_cooling_balance(0.97, 0.95, require_net_cooling=True)
        self.assertEqual((ref["p_sun_1dp"], ref["p_net_1dp"], ref["delta_t_1dp"]), (30.0, 86.4, -6.2))
        self.assertAlmostEqual(ref["breakeven_r_solar"], 0.8836, places=4)

        r88 = evaluate_sky_cooling_balance(0.88, 0.95)
        r85 = evaluate_sky_cooling_balance(0.85, 0.95)
        e70 = evaluate_sky_cooling_balance(0.97, 0.70, require_net_cooling=True)
        e96 = evaluate_sky_cooling_balance(0.97, 0.96, require_net_cooling=True)
        self.assertEqual((r88["p_sun_1dp"], r88["p_net_1dp"], r88["delta_t_1dp"]), (120.0, -3.6, 0.3))
        self.assertEqual((r85["p_sun_1dp"], r85["p_net_1dp"], r85["delta_t_1dp"]), (150.0, -33.6, 2.4))
        self.assertEqual((e70["p_net_1dp"], e70["delta_t_1dp"]), (55.8, -4.0))
        self.assertEqual((e96["p_net_1dp"], e96["delta_t_1dp"]), (87.6, -6.3))

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_txt, re.S)
        self.assertIsNotNone(fm_match, "Missing YAML frontmatter in SKILL.md")
        for line in (fm_match.group(1) if fm_match else "").splitlines():
            key, sep, rest = line.partition(": ")
            self.assertEqual(sep, ": ", f"Malformed frontmatter line: {line}")
            self.assertNotIn(": ", rest, f"Unquoted nested colon in SKILL.md frontmatter: {line}")
            self.assertNotIn("<", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
            self.assertNotIn(">", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
        self.assertIn("not a roof, envelope, or cooling design method", skill_txt.lower())
        self.assertIn("none of its assumed model numbers", skill_txt.lower())

        ref_slider = evaluate_a08_browser_slider(0.97, 0.95)
        expected_readouts = (ref_slider["r0"], ref_slider["r1"], ref_slider["r2"], ref_slider["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            raw_bytes = page.read_bytes()
            txt = raw_bytes.decode("utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(tok.replace(">", "&gt;"), scope, page.name)
            self.assertIn('<span id="tp-arch-rise-val">R = 0.97</span>', txt)
            self.assertIn('<span id="tp-arch-load-val">ε = 0.95</span>', txt)
            self.assertIn('<span id="tp-inline-rise" class="tp-scrub">R = 0.97</span>', txt)
            self.assertEqual(txt.count('data-custom-curve="1"'), 2)
            self.assertIn(f'd="{ref_slider["curve_d"]}"', txt)
            main_match = re.search(r'<main\b[^>]*>(.*?)</main>', txt, re.S)
            self.assertIsNotNone(main_match, f"Missing <main> element in {page}")
            main_txt = main_match.group(1) if main_match else txt
            self.assertNotIn("tectonic_verify.py", main_txt)
            self.assertNotIn("design study", main_txt.lower())
            self.assertNotIn("design model", main_txt.lower())
            self.assertNotIn("design proposal", main_txt.lower())
            self.assertNotIn("modelo de diseño", main_txt.lower())
            self.assertNotIn("propuesta de diseño", main_txt.lower())

            p_words = _count_visible_p_words(page)
            declared_wc = int(a08_folio.FOLIO["word_count"].split()[0].replace(",", ""))
            if lang == "en":
                self.assertLessEqual(abs(p_words - declared_wc), 80, f"word_count {declared_wc} drifted from {p_words}")
            else:
                self.assertLessEqual(p_words, declared_wc + 750, f"ES word_count {p_words} exceeded +750 expansion over {declared_wc}")
            self.assertGreaterEqual(p_words, 2500, f"{page.name} fell below 2,500 visible <p> words ({p_words})")
            main_bytes = len(main_txt.encode("utf-8"))
            if lang == "en":
                self.assertLess(p_words, 4786, f"improve mode must shorten EN <p> words (< 4786, got {p_words})")
                self.assertLess(main_bytes, 136000, f"A.08 EN <main> must stay compact (< 136000 B, got {main_bytes})")  # +MathML Core (#229) + Law 25 JSON/hooks (#254)
                self.assertIn("not a roof, envelope, or cooling design method", txt.lower())
                self.assertIn("none of its assumed model numbers may be used on a real building or structure", txt.lower())
                self.assertIn("3,848 citing publications", txt.lower())
            else:
                self.assertLess(p_words, 5150, f"ES-MX <p> words (< 5150 including Law 25 ES learning blocks, got {p_words})")
                self.assertLess(main_bytes, 141000, f"A.08 ES-MX <main> must stay compact (< 141000 B, got {main_bytes})")  # +MathML Core (#229) + Law 25 JSON/hooks (#254)
                self.assertIn("no un método de diseño estructural, de cubiertas ni de climatización", txt.lower())
                self.assertIn("ninguna de sus cifras puede usarse en una estructura real", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"r_solar must be a finite real number"):
            evaluate_sky_cooling_balance(r_solar=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"r_solar must be finite"):
            evaluate_sky_cooling_balance(r_solar=math.nan)
        with self.assertRaisesRegex(ValueError, r"r_solar must lie inside \[0.0, 1.0\]"):
            evaluate_sky_cooling_balance(r_solar=1.05)
        with self.assertRaisesRegex(ValueError, r"r_solar must lie inside \[0.0, 1.0\]"):
            evaluate_sky_cooling_balance(r_solar=-0.01)
        with self.assertRaisesRegex(ValueError, r"eps_lwir must lie inside \[0.01, 1.0\]"):
            evaluate_sky_cooling_balance(eps_lwir=0.0)
        with self.assertRaisesRegex(ValueError, r"h_comb_w_m2_k must be strictly positive"):
            evaluate_sky_cooling_balance(h_comb_w_m2_k=0.0)
        with self.assertRaisesRegex(ValueError, r"Net radiative cooling failure: P_net = -33.60 W/m\^2 <= 0"):
            evaluate_sky_cooling_balance(r_solar=0.85, eps_lwir=0.95, require_net_cooling=True)
        with self.assertRaisesRegex(ValueError, r"stefan_number must be strictly positive"):
            solve_stefan_neumann_parameter(stefan_number=0.0)
        with self.assertRaisesRegex(ValueError, r"stefan_number exceeds latent-dominant"):
            solve_stefan_neumann_parameter(stefan_number=6.0)
        with self.assertRaisesRegex(ValueError, r"lambda_max_um must exceed lambda_min_um"):
            integrate_planck_hemispheric_band_w_m2(300.0, 13.0, 8.0)
        with self.assertRaisesRegex(ValueError, r"r_solar must be non-negative"):
            evaluate_a08_browser_slider(r_solar=-0.1, eps_lwir=0.95)
        with self.assertRaisesRegex(ValueError, r"eps_lwir must be non-negative"):
            evaluate_a08_browser_slider(r_solar=0.97, eps_lwir=-0.2)

    def test_browser_solvers_mjs_matches_python_reference_and_folio_readouts_across_full_grid(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (round(0.85 + 0.005 * i, 3), round(0.65 + 0.01 * j, 2))
            for i in range(29)
            for j in range(35)
        ] + [(0.97, 0.0), (0.0, 0.95)]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '0.005';
    this.textContent = '';
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const nodes = {{
  'tp-arch-rise': new El('tp-arch-rise', '0.97'),
  'tp-arch-load': new El('tp-arch-load', '0.95'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
  'tp-a08-rsolar-text': new El('tp-a08-rsolar-text'),
  'tp-a08-pnet-text': new El('tp-a08-pnet-text'),
  'tp-a08-emissivity-curve': new El('tp-a08-emissivity-curve'),
}};
globalThis.window = {{ location: {{ pathname: '/architecture/a08/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a08' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'a08' }} : null),
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
if (typeof nodes['tp-arch-rise'].listeners['input'] !== 'function') {{
  throw new Error('Missing input listener on tp-arch-rise');
}}
if (typeof nodes['tp-arch-load'].listeners['input'] !== 'function') {{
  throw new Error('Missing input listener on tp-arch-load');
}}
const initSnapshot = {{
  riseLbl: nodes['tp-arch-rise-val'].textContent,
  loadLbl: nodes['tp-arch-load-val'].textContent,
  inlineLbl: nodes['tp-inline-rise'].textContent,
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  r3: nodes['tp-readout-arch-status'].textContent,
  alert: nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  curveD: nodes['tp-a08-emissivity-curve'].getAttribute('d'),
}};
// Verify Slider 2 listener alone drives updates at eps = 0.70
nodes['tp-arch-load'].value = '0.70';
nodes['tp-arch-load'].listeners['input']();
const eps70Only = {{
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  curveD: nodes['tp-a08-emissivity-curve'].getAttribute('d'),
}};
// Verify NaN strings fall back to A.08 defaults (0.97, 0.95), never A.01 defaults
nodes['tp-arch-rise'].value = 'NaN';
nodes['tp-arch-load'].value = 'NaN';
nodes['tp-arch-rise'].listeners['input']();
const nanFallback = {{
  riseLbl: nodes['tp-arch-rise-val'].textContent,
  loadLbl: nodes['tp-arch-load-val'].textContent,
  r0: nodes['tp-readout-thrust'].textContent,
  r1: nodes['tp-readout-kern'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
}};
// Verify out-of-range clamping and non-positive/empty/Infinity inputs in solvers.mjs
const edgeInputs = [
  ['1.25', '1.20'],
  ['0.50', '0.30'],
  ['-0.10', '-0.20'],
  ['Infinity', ''],
];
const edgeResults = edgeInputs.map(([rv, ev]) => {{
  nodes['tp-arch-rise'].value = rv;
  nodes['tp-arch-load'].value = ev;
  nodes['tp-arch-rise'].listeners['input']();
  return [
    nodes['tp-arch-rise-val'].textContent,
    nodes['tp-arch-load-val'].textContent,
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
    nodes['tp-readout-arch-box'].getAttribute('data-alert'),
  ];
}});
const cases = {json.dumps(grid_cases)};
const results = {{}};
for (let idx = 0; idx < cases.length; idx++) {{
  const [rVal, eVal] = cases[idx];
  nodes['tp-arch-rise'].value = String(rVal);
  nodes['tp-arch-load'].value = String(eVal);
  if (idx % 2 === 0) nodes['tp-arch-rise'].listeners['input']();
  else nodes['tp-arch-load'].listeners['input']();
  results[`${{rVal}}_${{eVal}}`] = [
    nodes['tp-arch-rise-val'].textContent,
    nodes['tp-arch-load-val'].textContent,
    nodes['tp-inline-rise'].textContent,
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
    nodes['tp-readout-arch-box'].getAttribute('data-alert'),
    nodes['tp-a08-rsolar-text'].textContent,
    nodes['tp-a08-pnet-text'].textContent,
    nodes['tp-a08-emissivity-curve'].getAttribute('d'),
  ];
}}
console.log(JSON.stringify({{ init: initSnapshot, eps70Only, nanFallback, edgeResults, gridCount: cases.length, results }}));
"""
        res = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=25,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        js_map = json.loads(res.stdout)

        folio_ro = [r["value"] for r in a08_folio.FOLIO["readouts"]]
        init_js = js_map["init"]
        self.assertEqual(init_js["riseLbl"], "R = 0.97")
        self.assertEqual(init_js["loadLbl"], "ε = 0.95")
        self.assertEqual(init_js["inlineLbl"], "R = 0.97")
        self.assertEqual([init_js["r0"], init_js["r1"], init_js["r2"], init_js["r3"]], folio_ro)
        self.assertEqual(init_js["alert"], "false")

        e70 = js_map["eps70Only"]
        e70_py = evaluate_a08_browser_slider(0.97, 0.70)
        self.assertEqual(e70["r1"], "+55.8 W/m² (Noon Sun, Model)")
        self.assertEqual(e70["r2"], "−4.0 °C Below Ambient (Model)")
        self.assertEqual(e70["curveD"], e70_py["curve_d"])
        self.assertNotEqual(e70["curveD"], init_js["curveD"])

        nan_fb = js_map["nanFallback"]
        self.assertEqual(nan_fb["riseLbl"], "R = 0.97")
        self.assertEqual(nan_fb["loadLbl"], "ε = 0.95")
        self.assertEqual(nan_fb["r0"], "30.0 W/m² (R_sol = 97.0%)")
        self.assertEqual(nan_fb["r1"], "+86.4 W/m² (Noon Sun, Model)")
        self.assertEqual(nan_fb["r2"], "−6.2 °C Below Ambient (Model)")

        edge_res = js_map["edgeResults"]
        # ('1.25', '1.20') clamps to (0.99, 0.99)
        self.assertEqual(edge_res[0][:2], ["R = 0.99", "ε = 0.99"])
        self.assertEqual(edge_res[0][5:], ["NET COOLING IN MODEL (P_net > 0)", "false"])
        # ('0.50', '0.30') clamps to (0.85, 0.65) -> net solar heating
        self.assertEqual(edge_res[1][:2], ["R = 0.85", "ε = 0.65"])
        self.assertEqual(
            edge_res[1][2:],
            [
                "150.0 W/m² (R_sol = 85.0%)",
                "−70.4 W/m² (Noon Sun, Model)",
                "+5.1 °C Above Ambient (Model)",
                "NET SOLAR HEATING IN MODEL (P_net ≤ 0)",
                "true",
            ],
        )
        # ('-0.10', '-0.20') and ('Infinity', '') fall back to (0.97, 0.95)
        self.assertEqual(edge_res[2][:2], ["R = 0.97", "ε = 0.95"])
        self.assertEqual(edge_res[3][:2], ["R = 0.97", "ε = 0.95"])

        self.assertEqual(js_map["gridCount"], 1017)
        results = js_map["results"]
        # Explicit ground-truth string assertions on net-heating and zero-rounded ΔT states
        self.assertEqual(
            results["0.88_0.95"][3:8],
            [
                "120.0 W/m² (R_sol = 88.0%)",
                "−3.6 W/m² (Noon Sun, Model)",
                "+0.3 °C Above Ambient (Model)",
                "NET SOLAR HEATING IN MODEL (P_net ≤ 0)",
                "true",
            ],
        )
        self.assertEqual(
            results["0.88_0.98"][3:8],
            [
                "120.0 W/m² (R_sol = 88.0%)",
                "+0.1 W/m² (Noon Sun, Model)",
                "0.0 °C At Ambient (Model)",
                "NET COOLING IN MODEL (P_net > 0)",
                "false",
            ],
        )
        for r_val, e_val in grid_cases:
            py_ev = evaluate_a08_browser_slider(r_val, e_val)
            key_r = int(r_val) if float(r_val).is_integer() else r_val
            key_e = int(e_val) if float(e_val).is_integer() else e_val
            got = results[f"{key_r}_{key_e}"]
            expected = [
                py_ev["r_label"],
                py_ev["eps_label"],
                py_ev["inline_r"],
                py_ev["r0"],
                py_ev["r1"],
                py_ev["r2"],
                py_ev["r3"],
                py_ev["alert"],
                py_ev["svg_rsolar"],
                py_ev["svg_pnet"],
                py_ev["curve_d"],
            ]
            self.assertEqual(got, expected, f"JS/Python mismatch at ({r_val}, {e_val})")


if __name__ == "__main__":
    unittest.main()
