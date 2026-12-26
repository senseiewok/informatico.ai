#!/usr/bin/env python3
"""Parity, Stinson cylindrical-tube Bessel cross-checks, negative-control, safety-boundary,
stepper-preset, and browser JS solver tests for Engineering Folio E.03."""
from __future__ import annotations

import cmath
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

from folios.engineering import e03 as e03_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "engineering" / "e03" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "engineering" / "e03" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "engineering" / "e03" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"

NU_AIR_M2_S = 1.516e-5
GAMMA_AIR = 1.40
PRANDTL_AIR = 0.71
F0_RES_HZ = 160.0
R_REF_MM = 0.65
RE_REF = 1.04
Q_X_REF = 4.0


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


def _require_positive(value: object, name: str) -> float:
    out = _require_number(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _require_closed_interval(value: object, name: str, lo: float, hi: float) -> float:
    out = _require_number(value, name)
    if not (lo <= out <= hi):
        raise ValueError(f"{name} must lie inside [{lo}, {hi}], got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _bessel_j(order: int, z: complex, terms: int = 64) -> complex:
    """Convergent power series for cylindrical Bessel J_n(z) (n in {0, 1}) on |z| <= 36."""
    if order not in (0, 1):
        raise ValueError(f"order must be 0 or 1, got {order!r}")
    if not (math.isfinite(z.real) and math.isfinite(z.imag)) or abs(z) > 36.0:
        raise ValueError(f"|z| must be finite and <= 36.0 for 64-term series stability, got |z|={abs(z)!r}")
    half = 0.5 * z
    term = (half ** order) / float(math.factorial(order))
    total = term
    neg_q = -(half * half)
    for k in range(1, terms):
        term *= neg_q / float(k * (k + order))
        total += term
        if abs(term) <= 1e-16 * max(1.0, abs(total)):
            break
    return total


def evaluate_stinson_cylindrical_tube(
    freq_hz: object = 160.0,
    r_neck_mm: object = 0.65,
    *,
    nu_m2_s: object = NU_AIR_M2_S,
    prandtl: object = PRANDTL_AIR,
    gamma: object = GAMMA_AIR,
) -> dict[str, float | complex]:
    """Exact Stinson (1991, DOI 10.1121/1.400379) cylindrical-tube viscothermal functions (exp(+i*omega*t))."""
    f_val = _require_positive(freq_hz, "freq_hz")
    r_mm = _require_positive(r_neck_mm, "r_neck_mm")
    nu = _require_positive(nu_m2_s, "nu_m2_s")
    pr = _require_positive(prandtl, "prandtl")
    gam = _require_positive(gamma, "gamma")
    if gam <= 1.0:
        raise ValueError(f"gamma ({gam}) must exceed 1.0")

    omega = 2.0 * math.pi * f_val
    r_m = r_mm * 1e-3
    delta_v_m = math.sqrt((2.0 * nu) / omega)
    delta_h_m = delta_v_m / math.sqrt(pr)
    womersley = r_m * math.sqrt(omega / nu)

    eta_v = r_m * cmath.sqrt(-1j * omega / nu)
    eta_t = r_m * cmath.sqrt(-1j * omega * pr / nu)
    f_visc = 1.0 - (2.0 * _bessel_j(1, eta_v)) / (eta_v * _bessel_j(0, eta_v))
    f_therm = 1.0 - (2.0 * _bessel_j(1, eta_t)) / (eta_t * _bessel_j(0, eta_t))

    rho_eff_norm = 1.0 / f_visc
    k_eff_norm = gam / (gam - (gam - 1.0) * f_therm)
    z_char_norm = cmath.sqrt(rho_eff_norm * k_eff_norm)
    return {
        "delta_v_mm": delta_v_m * 1000.0,
        "delta_h_mm": delta_h_m * 1000.0,
        "womersley": womersley,
        "r_over_delta_v": r_m / delta_v_m,
        "rho_eff_norm": rho_eff_norm,
        "k_eff_norm": k_eff_norm,
        "z_char_norm": z_char_norm,
        "viscous_resistance_per_length_norm": (1j * womersley * womersley * rho_eff_norm).real / (r_m * r_m),
    }


def evaluate_e03_surrogate_solver(
    freq_hz: object = 160.0,
    r_neck_mm: object = 0.65,
    *,
    require_matched_band: bool = False,
) -> dict[str, object]:
    """Reference reduced solver matching solvers.mjs slug === 'e03'."""
    f_raw = _require_closed_interval(freq_hz, "freq_hz", 80.0, 400.0)
    r_neck = _require_closed_interval(r_neck_mm, "r_neck_mm", 0.20, 2.50)
    f_int = int(Decimal.from_float(f_raw).quantize(Decimal(1), rounding=ROUND_HALF_UP))

    dv = math.sqrt(NU_AIR_M2_S / (math.pi * f_int)) * 1000.0
    r_ratio = r_neck / R_REF_MM
    re_z = RE_REF / (r_ratio ** 1.35)
    im_z = Q_X_REF * ((f_int / F0_RES_HZ) - (F0_RES_HZ / f_int))
    r_sq = ((re_z - 1.0) ** 2 + im_z ** 2) / ((re_z + 1.0) ** 2 + im_z ** 2)
    alpha_p = 1.0 - r_sq

    if require_matched_band and alpha_p < 0.90:
        raise ValueError(f"Absorption fell below 0.90 model band: alpha = {alpha_p:.4f}")

    at_res = f_int == 160
    im_sign = "+" if im_z >= -1e-9 else "−"
    im_abs_str = _js_to_fixed(abs(im_z), 2)
    alpha_band = alpha_p >= 0.90
    alpha_4dp = _js_to_fixed(alpha_p, 4)
    alpha_str = _js_to_fixed(alpha_p, 5) if (not alpha_band and alpha_4dp == "0.9000") else alpha_4dp
    if alpha_p >= 0.99:
        regime = "NEAR CRITICAL MATCH (α ≥ 0.99, model)"
    elif alpha_band:
        regime = "HIGH-ABSORPTION BAND (0.90 ≤ α < 0.99, model)"
    elif re_z > 1.0:
        regime = "OVERDAMPED OR DETUNED (α < 0.90, model)"
    else:
        regime = "UNDERDAMPED OR DETUNED (α < 0.90, model)"

    dv_str = _js_to_fixed(dv, 3)
    re_str = _js_to_fixed(re_z, 2)
    r0 = f"{dv_str} mm (at {f_int} Hz, model)"
    r1 = f"Z_s / Z_0 = {re_str} {im_sign} {im_abs_str} i (model{', at f_0' if at_res else ''})"
    r2 = f"α = {alpha_str} ({'≥ 0.90 model band' if alpha_band else '< 0.90 detuned, model'})"
    r3 = regime

    pts = []
    for f_sw in range(80, 401, 5):
        im_sw = Q_X_REF * ((f_sw / F0_RES_HZ) - (F0_RES_HZ / f_sw))
        r_sw = ((re_z - 1.0) ** 2 + im_sw ** 2) / ((re_z + 1.0) ** 2 + im_sw ** 2)
        a_sw = 1.0 - r_sw
        x_sw = 60.0 + ((f_sw - 80.0) / 320.0) * 560.0
        y_sw = 180.0 - 148.0 * a_sw
        pts.append(f"{'M' if f_sw == 80 else 'L'} {_js_to_fixed(x_sw, 1)} {_js_to_fixed(y_sw, 1)}")
    curve_d = " ".join(pts)

    x_op = 60.0 + ((f_int - 80.0) / 320.0) * 560.0
    y_op = 180.0 - 148.0 * alpha_p

    return {
        "f_int": f_int,
        "dv_mm": dv,
        "re_z": re_z,
        "im_z": im_z,
        "alpha": alpha_p,
        "alpha_band": alpha_band,
        "phi_label": f"{f_int} Hz",
        "rad_label": f"{_js_to_fixed(r_neck, 2)} mm",
        "inline_phi": f"Drive Frequency = {f_int} Hz",
        "inline_aria_now": str(f_int),
        "inline_aria_text": f"Drive Frequency = {f_int} Hz",
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false" if alpha_band else "true",
        "curve_d": curve_d,
        "dot_cx": _js_to_fixed(x_op, 1),
        "dot_cy": _js_to_fixed(y_op, 1),
        "dot_fill": "var(--tp-verdigris)" if alpha_band else "var(--tp-minium)",
        "svg_peak": f"Model α(f) = {alpha_str} at f = {f_int} Hz (δ_v = {dv_str} mm)",
        "svg_status": f"Z_s/Z_0 = {re_str} {im_sign} {im_abs_str}i · {regime}",
        "live_badge": f"[LIVE E03] Normal-Incidence Absorption (α): {r2}",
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


class E03SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "e03") {', js_src)
        self.assertIn("const fHz = !Number.isNaN(p0) ? Math.min(400.0, Math.max(80.0, p0)) : 160.0;", js_src)
        self.assertIn("const rNeck = !Number.isNaN(p1) ? Math.min(2.50, Math.max(0.20, p1)) : 0.65;", js_src)
        self.assertIn("const imZ = 4.0 * (fInt / 160.0 - 160.0 / fInt);", js_src)
        self.assertIn('folioId === "E.03"', js_src)
        self.assertIn('getElementById("tp-svg-stage-1")', js_src)
        self.assertIn('getElementById("tp-e03-op-dot")', js_src)
        self.assertIn('getElementById("tp-e03-peak-text")', js_src)
        self.assertIn('getElementById("tp-e03-status-text")', js_src)
        self.assertIn('syncSvgStageTelemetry("e03", "Normal-Incidence Absorption (α): " + outR2.textContent)', js_src)
        self.assertIn('initEngSlug === "e03"', js_src)

    def test_stinson_bessel_tube_cross_check_and_worked_states(self) -> None:
        stinson = evaluate_stinson_cylindrical_tube(160.0, 0.65)
        self.assertAlmostEqual(
            float(stinson["delta_v_mm"]),
            math.sqrt(NU_AIR_M2_S / (math.pi * 160.0)) * 1000.0,
            places=12,
        )
        self.assertAlmostEqual(float(stinson["delta_v_mm"]), 0.173666, places=6)
        self.assertAlmostEqual(float(stinson["womersley"]), 5.29314, places=4)
        self.assertAlmostEqual(float(stinson["r_over_delta_v"]), 3.74282, places=4)
        self.assertIn("3.74", e03_folio.FOLIO["steps"][1])
        self.assertIn("5.29", e03_folio.FOLIO["steps"][1])
        self.assertIn("5.29", e03_folio.LONGFORM_DATA["act2_deepening"])
        rho_eff = complex(stinson["rho_eff_norm"])
        k_eff = complex(stinson["k_eff_norm"])
        self.assertGreater(rho_eff.real, 1.20)
        self.assertGreater(rho_eff.imag, -0.50)
        self.assertLess(rho_eff.imag, 0.0)
        self.assertGreater(k_eff.real, 1.0)
        self.assertLess(k_eff.real, GAMMA_AIR)

        wide = evaluate_stinson_cylindrical_tube(400.0, 2.50)
        self.assertLess(abs(complex(wide["rho_eff_norm"]).real - 1.0), 0.06)

        ref = evaluate_e03_surrogate_solver(160.0, 0.65, require_matched_band=True)
        self.assertEqual(
            (ref["r0"], ref["r1"], ref["r2"], ref["r3"], ref["alert"]),
            (
                "0.174 mm (at 160 Hz, model)",
                "Z_s / Z_0 = 1.04 + 0.00 i (model, at f_0)",
                "α = 0.9996 (≥ 0.90 model band)",
                "NEAR CRITICAL MATCH (α ≥ 0.99, model)",
                "false",
            ),
        )
        for idx, key in enumerate(("r0", "r1", "r2", "r3")):
            self.assertEqual(e03_folio.FOLIO["readouts"][idx]["value"], ref[key])

        over = evaluate_e03_surrogate_solver(160.0, 0.20)
        self.assertEqual(
            (over["r1"], over["r2"], over["r3"], over["alert"]),
            (
                "Z_s / Z_0 = 5.11 + 0.00 i (model, at f_0)",
                "α = 0.5478 (< 0.90 detuned, model)",
                "OVERDAMPED OR DETUNED (α < 0.90, model)",
                "true",
            ),
        )
        under = evaluate_e03_surrogate_solver(160.0, 2.50)
        self.assertEqual(
            (under["r1"], under["r2"], under["r3"], under["alert"]),
            (
                "Z_s / Z_0 = 0.17 + 0.00 i (model, at f_0)",
                "α = 0.4942 (< 0.90 detuned, model)",
                "UNDERDAMPED OR DETUNED (α < 0.90, model)",
                "true",
            ),
        )
        exp2_txt = e03_folio.LONGFORM_DATA["walkthrough"][1]
        for tok in ("5.11", "0.5478", "0.17", "0.4942"):
            self.assertIn(tok, exp2_txt)

        # Verify frequency detuning drops alpha cleanly below the 0.90 band on both sides of 160 Hz
        detuned_low = evaluate_e03_surrogate_solver(80.0, 0.65)
        detuned_high = evaluate_e03_surrogate_solver(400.0, 0.65)
        self.assertIn("− 6.00 i", str(detuned_low["r1"]))
        self.assertNotIn("at f_0", str(detuned_low["r1"]))
        self.assertEqual(detuned_low["alert"], "true")
        self.assertLess(float(detuned_low["alpha"]), 0.15)
        self.assertEqual(detuned_high["alert"], "true")
        self.assertLess(float(detuned_high["alpha"]), 0.10)

        for i in range(65):
            f_v = 80.0 + 5.0 * i
            for j in range(47):
                r_v = round(0.20 + 0.05 * j, 2)
                res = evaluate_e03_surrogate_solver(f_v, r_v)
                alpha_val = float(res["alpha"])
                self.assertGreater(alpha_val, 0.0)
                self.assertLessEqual(alpha_val, 1.0)

    def test_built_html_skill_frontmatter_scite_and_contraction_bounds(self) -> None:
        self.assertEqual(e03_folio.FOLIO["primary_kernel"], "tools/folios/engineering/e03.py")
        self.assertEqual(e03_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(e03_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(e03_folio.FOLIO["current_edition"], "REV 1.3")
        self.assertEqual(e03_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertNotIn("spec_plate", e03_folio.FOLIO)
        self.assertLessEqual(len(e03_folio.PLATE_CAPTION["alt"]), 125)
        self.assertIn("uncalibrated", e03_folio.META_3D[0].lower())

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_txt, re.S)
        self.assertIsNotNone(fm_match, "Missing YAML frontmatter in SKILL.md")
        for line in (fm_match.group(1) if fm_match else "").splitlines():
            _key, sep, rest = line.partition(": ")
            self.assertEqual(sep, ": ", f"Malformed frontmatter line: {line}")
            self.assertNotIn(": ", rest, f"Unquoted nested colon in SKILL.md frontmatter: {line}")
            self.assertNotIn("<", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
            self.assertNotIn(">", rest, f"Raw angle bracket in SKILL.md frontmatter: {line}")
        self.assertIn("not an acoustic, hvac, or structural design method", skill_txt.lower())
        self.assertIn("none of its model estimates", skill_txt.lower())
        self.assertIn("1.516e-5", skill_txt)
        self.assertNotIn("delta_l", skill_txt)

        cache_data = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi, exp_pubs in (
            ("10.1146/annurev-matsci-070616-124032", 674),
            ("10.1121/1.400379", 692),
            ("10.1038/srep19519", 350),
        ):
            rec = cache_data.get(f"scite:{doi}")
            self.assertIsNotNone(rec, f"Missing scite:{doi} in folio-citations.cache.json")
            self.assertEqual(rec["citing_publications"], exp_pubs)
            self.assertEqual(rec["contrasting"], 0)

        ref = evaluate_e03_surrogate_solver(160.0, 0.65)
        expected_readouts = (ref["r0"], ref["r1"], ref["r2"], ref["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            raw_bytes = page.read_bytes()
            txt = raw_bytes.decode("utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(tok.replace("<", "&lt;").replace(">", "&gt;"), scope, page.name)
            self.assertIn(f'<span id="tp-eng-phi-val">{ref["phi_label"]}</span>', txt)
            self.assertIn(f'<span id="tp-eng-radius-val">{ref["rad_label"]}</span>', txt)
            self.assertIn(f'<span id="tp-inline-phi" class="tp-scrub">{ref["inline_phi"]}</span>', txt)
            self.assertEqual(txt.count('data-custom-curve="1"'), 1)
            self.assertIn(f'd="{ref["curve_d"]}"', txt)
            self.assertIn('id="tp-e03-svg-title"', txt)
            self.assertNotRegex(txt, r'href="https://(?:doi\.org|scite\.ai/reports)/[^"]*[\]\[\s,;:]"')

            main_match = re.search(r"<main\b[^>]*>(.*?)</main>", txt, re.S)
            self.assertIsNotNone(main_match, f"Missing <main> element in {page}")
            main_txt = main_match.group(1) if main_match else txt
            self.assertNotIn("continuum_verify.py", main_txt)
            self.assertNotIn("design study", main_txt.lower())
            self.assertNotIn("design sketch", main_txt.lower())
            self.assertNotRegex(main_txt, r"(?i)\b(?:analysed|modelled|neighbours|labelled)\b")
            self.assertIn("no un método de diseño acústico ni estructural", txt.lower())
            self.assertIn("ninguno de sus números puede usarse en una obra o ducto real", txt.lower())

            p_words = _count_visible_p_words(page)
            declared_wc = int(e03_folio.FOLIO["word_count"].split()[0].replace(",", ""))
            if lang == "en":
                self.assertLessEqual(abs(p_words - declared_wc), 80, f"word_count {declared_wc} drifted from {p_words}")
            else:
                self.assertLessEqual(p_words, declared_wc + 750, f"ES word_count {p_words} exceeded +750 expansion over {declared_wc}")
            self.assertGreaterEqual(p_words, 4200, f"{page.name} fell below 4,200 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLess(p_words, 4677, f"improve mode must shorten EN <p> words (< 4677, got {p_words})")
                self.assertLess(len(raw_bytes), 204200, f"improve mode must shorten EN bytes (< 204200, got {len(raw_bytes)})")  # +MathML Core (#229) + Law 25 JSON/hooks (#254) + Law 24 playground/Deep Lab + ES.17 (#279) + Atlas/ES.18/C.01/E.18/A.19/ES.21/ES.22/ES.23/ES.24 contents
                self.assertIn("not an acoustic or structural design method", txt.lower())
                self.assertIn("none of its assumed model numbers may be used on a real building or duct", txt.lower())
                self.assertIn("674 citing publications in scite on 2026-12-01", txt.lower())
                self.assertIn("692 citing publications in scite on 2026-12-01", txt.lower())
                self.assertIn("350 citing publications in scite on 2026-12-01", txt.lower())
            else:
                self.assertLess(p_words, 5000, f"ES-MX <p> words (< 5000 including Law 25 ES learning blocks, got {p_words})")
                self.assertLess(len(raw_bytes), 209100, f"improve mode must shorten ES-MX bytes (< 209100, got {len(raw_bytes)})")  # +MathML Core (#229) + Law 25 JSON/hooks (#254) + Law 24 playground/Deep Lab + ES.17 (#279) + Atlas/ES.18/C.01/E.18/A.19/ES.21/ES.22/ES.23/ES.24 contents

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"freq_hz must be a finite real number"):
            evaluate_e03_surrogate_solver(freq_hz=False)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"freq_hz must be finite"):
            evaluate_e03_surrogate_solver(freq_hz=math.nan)
        with self.assertRaisesRegex(ValueError, r"r_neck_mm must be finite"):
            evaluate_e03_surrogate_solver(r_neck_mm=math.inf)
        with self.assertRaisesRegex(ValueError, r"freq_hz must lie inside \[80.0, 400.0\]"):
            evaluate_e03_surrogate_solver(freq_hz=50.0)
        with self.assertRaisesRegex(ValueError, r"freq_hz must lie inside \[80.0, 400.0\]"):
            evaluate_e03_surrogate_solver(freq_hz=450.0)
        with self.assertRaisesRegex(ValueError, r"r_neck_mm must lie inside \[0.2, 2.5\]"):
            evaluate_e03_surrogate_solver(r_neck_mm=0.10)
        with self.assertRaisesRegex(ValueError, r"Absorption fell below 0\.90 model band"):
            evaluate_e03_surrogate_solver(freq_hz=160.0, r_neck_mm=0.20, require_matched_band=True)
        with self.assertRaisesRegex(ValueError, r"freq_hz must be strictly positive"):
            evaluate_stinson_cylindrical_tube(freq_hz=0.0)
        with self.assertRaisesRegex(ValueError, r"nu_m2_s must be strictly positive"):
            evaluate_stinson_cylindrical_tube(nu_m2_s=-1.0)
        with self.assertRaisesRegex(ValueError, r"gamma .* must exceed 1\.0"):
            evaluate_stinson_cylindrical_tube(gamma=1.0)
        with self.assertRaisesRegex(ValueError, r"\|z\| must be finite and <= 36\.0"):
            evaluate_stinson_cylindrical_tube(freq_hz=10000.0, r_neck_mm=5.0)

    def test_browser_solvers_mjs_matches_python_reference_across_full_3055_grid_steppers_and_clamps(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (80 + 5 * i, round(0.20 + 0.05 * j, 2))
            for i in range(65)
            for j in range(47)
        ]
        harness = f"""
class El {{
  constructor(id, val = '', text = '', min = '', max = '', step = '') {{
    this.id = id;
    this.value = String(val);
    this.textContent = text;
    this.min = String(min);
    this.max = String(max);
    this.step = String(step);
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
    this.children = [];
    this.classList = {{ add() {{}}, remove() {{}}, toggle() {{}} }};
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  dispatchEvent(ev) {{
    const arr = this.listeners[ev.type] || [];
    for (const fn of arr) fn(ev);
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
  appendChild(c) {{ this.children.push(c); return c; }}
  closest(sel) {{
    if (sel === '[data-folio-id]') return mountEl;
    if (sel === '.tp-plate') return plateEl;
    if (sel === '.tp-stepper') return stepperEl;
    return null;
  }}
  querySelector(sel) {{
    if (sel === 'svg.tp-svg-stage') return null;
    if (sel === '.tp-stepper') return stepperEl;
    if (sel === '[data-auto-sweep]') return null;
    return null;
  }}
  querySelectorAll(sel) {{
    if (sel === 'input[type="range"]') return [nodes['tp-eng-phi'], nodes['tp-eng-radius']];
    if (sel === '.tp-step-btn[data-step-desc]') return stepBtns;
    return [];
  }}
}}
const mountEl = new El('tp-folio-mount');
mountEl.setAttribute('data-folio-id', 'E.03');
mountEl.setAttribute('data-folio-slug', 'e03');
const plateEl = new El('tp-e03-plate');
const stepperEl = new El('tp-e03-stepper');
const stepBtns = [0, 1, 2, 3].map((i) => {{
  const b = new El('step-' + i);
  b.setAttribute('data-step-desc', 'Stage ' + (i + 1));
  return b;
}});
const badge = new El('tp-live-badge');
badge.attrs['data-svg-live-telemetry'] = 'true';
const nodes = {{
  'tp-folio-mount': mountEl,
  'tp-eng-phi': new El('tp-eng-phi', '160', '', '80', '400', '5'),
  'tp-eng-radius': new El('tp-eng-radius', '0.65', '', '0.2', '2.5', '0.05'),
  'tp-eng-phi-val': new El('tp-eng-phi-val'),
  'tp-eng-radius-val': new El('tp-eng-radius-val'),
  'tp-inline-phi': new El('tp-inline-phi', '', 'Drive Frequency = 160 Hz'),
  'tp-readout-kappa': new El('tp-readout-kappa'),
  'tp-readout-deff': new El('tp-readout-deff'),
  'tp-readout-eng-r2': new El('tp-readout-eng-r2'),
  'tp-readout-perc-box': new El('tp-readout-perc-box'),
  'tp-readout-perc': new El('tp-readout-perc'),
  'tp-svg-stage-1': new El('tp-svg-stage-1'),
  'tp-e03-op-dot': new El('tp-e03-op-dot'),
  'tp-e03-peak-text': new El('tp-e03-peak-text'),
  'tp-e03-status-text': new El('tp-e03-status-text'),
  'tp-live-badge': badge,
}};
globalThis.window = {{
  location: {{ pathname: '/engineering/e03/' }},
  addEventListener() {{}},
  dispatchEvent() {{}},
  matchMedia: () => ({{ matches: true }}),
}};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e03' : null) }},
  addEventListener() {{}},
  createElement: (tag) => new El(tag),
  createElementNS: (_ns, tag) => new El(tag),
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel.includes('data-svg-live-telemetry')) return badge;
    if (sel.includes('data-folio-slug')) return mountEl;
    return null;
  }},
  querySelectorAll: (sel) => {{
    if (sel === '.tp-scrub') return [nodes['tp-inline-phi']];
    if (sel === 'input[type="range"]') return [nodes['tp-eng-phi'], nodes['tp-eng-radius']];
    if (sel === '.tp-plate') return [plateEl];
    if (sel === '.tp-step-btn[data-step-desc]') return stepBtns;
    return [];
  }},
}};
const {{ initPlateSolvers }} = await import({json.dumps(solvers_uri)});
initPlateSolvers();
const snap = () => ({{
  s0_val: nodes['tp-eng-phi'].value,
  s1_val: nodes['tp-eng-radius'].value,
  phi_label: nodes['tp-eng-phi-val'].textContent,
  rad_label: nodes['tp-eng-radius-val'].textContent,
  inline_phi: nodes['tp-inline-phi'].textContent,
  inline_aria_now: nodes['tp-inline-phi'].getAttribute('aria-valuenow'),
  inline_aria_text: nodes['tp-inline-phi'].getAttribute('aria-valuetext'),
  r0: nodes['tp-readout-kappa'].textContent,
  r1: nodes['tp-readout-deff'].textContent,
  r2: nodes['tp-readout-eng-r2'].textContent,
  r3: nodes['tp-readout-perc'].textContent,
  alert: nodes['tp-readout-perc-box'].getAttribute('data-alert'),
  curve_d: nodes['tp-svg-stage-1'].getAttribute('d'),
  dot_cx: nodes['tp-e03-op-dot'].getAttribute('cx'),
  dot_cy: nodes['tp-e03-op-dot'].getAttribute('cy'),
  dot_fill: nodes['tp-e03-op-dot'].getAttribute('fill'),
  svg_peak: nodes['tp-e03-peak-text'].textContent,
  svg_status: nodes['tp-e03-status-text'].textContent,
  live_badge: badge.textContent,
  s0_listener_count: (nodes['tp-eng-phi'].listeners['input'] || []).length,
  s1_listener_count: (nodes['tp-eng-radius'].listeners['input'] || []).length,
}});
const boot = snap();
const runCase = (v0, v1, useS1 = false) => {{
  nodes['tp-eng-phi'].value = String(v0);
  nodes['tp-eng-radius'].value = String(v1);
  if (useS1) nodes['tp-eng-radius'].dispatchEvent(new Event('input'));
  else nodes['tp-eng-phi'].dispatchEvent(new Event('input'));
  return snap();
}};
const grid = [];
for (let i = 0; i < 65; i += 1) {{
  const f = 80 + 5 * i;
  for (let j = 0; j < 47; j += 1) {{
    const r = Number((0.20 + 0.05 * j).toFixed(2));
    grid.push(runCase(f, r, (i * 47 + j) % 2 === 1));
  }}
}}
const clamps = {{
  nan_both: runCase('bad-freq', 'bad-radius'),
  empty_both: runCase('', ''),
  nan_freq_only: runCase('NaN', 2.50, true),
  nan_rad_only: runCase(200, 'NaN', false),
  below_min: runCase(0.0, -1.5),
  neg_inf: runCase('-Infinity', '-Infinity'),
  above_max: runCase(999.0, 12.0, true),
  pos_inf: runCase('Infinity', 'Infinity', true),
}};
const stages = [];
for (const btn of stepBtns) {{
  btn.dispatchEvent(new Event('click'));
  stages.push(snap());
}}
console.log(JSON.stringify({{ boot, grid, clamps, stages }}));
"""
        proc = subprocess.run(
            [*cmd_prefix, "--input-type=module", "-e", harness],
            capture_output=True,
            text=True,
            encoding="utf-8",
            env=env,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, f"Node harness failed:\n{proc.stderr}")
        payload = json.loads(proc.stdout.strip().splitlines()[-1])

        boot = payload["boot"]
        self.assertGreaterEqual(boot["s0_listener_count"], 2)
        self.assertGreaterEqual(boot["s1_listener_count"], 2)
        ref_boot = evaluate_e03_surrogate_solver(160.0, 0.65)
        keys = (
            "phi_label",
            "rad_label",
            "inline_phi",
            "inline_aria_now",
            "inline_aria_text",
            "r0",
            "r1",
            "r2",
            "r3",
            "alert",
            "curve_d",
            "dot_cx",
            "dot_cy",
            "dot_fill",
            "svg_peak",
            "svg_status",
            "live_badge",
        )
        for k in keys:
            self.assertEqual(boot[k], ref_boot[k], f"Boot hydration mismatch on {k}")

        ref_nan_f = evaluate_e03_surrogate_solver(160.0, 2.50)
        ref_nan_r = evaluate_e03_surrogate_solver(200.0, 0.65)
        ref_min = evaluate_e03_surrogate_solver(80.0, 0.20)
        ref_max = evaluate_e03_surrogate_solver(400.0, 2.50)
        clamp_expectations = (
            ("nan_both", ref_boot),
            ("empty_both", ref_boot),
            ("nan_freq_only", ref_nan_f),
            ("nan_rad_only", ref_nan_r),
            ("below_min", ref_min),
            ("neg_inf", ref_min),
            ("above_max", ref_max),
            ("pos_inf", ref_max),
        )
        for cname, expected_ref in clamp_expectations:
            for k in keys:
                self.assertEqual(payload["clamps"][cname][k], expected_ref[k], f"Clamp {cname} mismatch on {k}")

        expected_stages = (
            (160.0, 2.50),
            (160.0, 0.65),
            (160.0, 0.65),
            (250.0, 0.65),
        )
        self.assertEqual(len(payload["stages"]), 4)
        for idx, ((exp_f, exp_r), st_out) in enumerate(zip(expected_stages, payload["stages"])):
            exp_ref = evaluate_e03_surrogate_solver(exp_f, exp_r)
            for k in keys:
                self.assertEqual(st_out[k], exp_ref[k], f"Stage {idx + 1} preset mismatch on {k}")

        self.assertEqual(len(payload["grid"]), len(grid_cases))
        for (f_v, r_v), js_out in zip(grid_cases, payload["grid"]):
            py_out = evaluate_e03_surrogate_solver(f_v, r_v)
            for k in keys:
                self.assertEqual(js_out[k], py_out[k], f"Grid mismatch at f={f_v}, r={r_v}, key={k}")


if __name__ == "__main__":
    unittest.main()
