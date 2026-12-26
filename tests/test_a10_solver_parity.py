#!/usr/bin/env python3
"""Parity, 3D spherical-kinematics cross-check, negative-control, and JS solver tests for Architecture Folio A.10."""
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

from folios.architecture import a10 as a10_folio  # noqa: E402

PAGES = (
    (ROOT / "src" / "architecture" / "a10" / "index.html", "en"),
    (ROOT / "src" / "es-mx" / "architecture" / "a10" / "index.html", "es"),
)
SKILL_MD = ROOT / "skills" / "architecture" / "a10" / "SKILL.md"
SOLVERS_MJS_PATH = ROOT / "src" / "modules" / "solvers.mjs"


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


def _require_open_interval(value: object, name: str, lo: float, hi: float) -> float:
    out = _require_number(value, name)
    if not (lo < out < hi):
        raise ValueError(f"{name} must lie strictly inside ({lo}, {hi}), got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _cross3(u: tuple[float, float, float], v: tuple[float, float, float]) -> tuple[float, float, float]:
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def _unit3(u: tuple[float, float, float]) -> tuple[float, float, float]:
    mag = math.sqrt(u[0] * u[0] + u[1] * u[1] + u[2] * u[2])
    if mag <= 1e-15:
        raise ValueError("Degenerate zero-length facet cross-product vector")
    return (u[0] / mag, u[1] / mag, u[2] / mag)


def _dot3(u: tuple[float, float, float], v: tuple[float, float, float]) -> float:
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def evaluate_kawasaki_maekawa_vertex(
    sector_angles_deg: tuple[float, float, float, float],
    mountain_count: int = 3,
    valley_count: int = 1,
) -> dict[str, float]:
    if len(sector_angles_deg) != 4:
        raise ValueError(f"sector_angles_deg must have exactly 4 angles, got {len(sector_angles_deg)}")
    angles = [_require_open_interval(a, f"sector_angle[{i}]", 0.0, 180.0) for i, a in enumerate(sector_angles_deg)]
    if isinstance(mountain_count, bool) or isinstance(valley_count, bool) or not isinstance(mountain_count, int) or not isinstance(valley_count, int):
        raise ValueError("mountain_count and valley_count must be integers")
    if mountain_count < 0 or valley_count < 0 or mountain_count + valley_count != 4:
        raise ValueError(
            f"degree-4 vertex requires mountain_count + valley_count == 4, got {mountain_count} + {valley_count}"
        )
    odd_sum = angles[0] + angles[2]
    even_sum = angles[1] + angles[3]
    if abs(odd_sum - 180.0) > 1e-9 or abs(even_sum - 180.0) > 1e-9:
        raise ValueError(
            f"Kawasaki alternating-angle violation: odd_sum={odd_sum}, even_sum={even_sum} (expected 180.0)"
        )
    if abs(mountain_count - valley_count) != 2:
        raise ValueError(
            f"Maekawa parity violation: |M - V| = {abs(mountain_count - valley_count)} != 2"
        )
    return {
        "odd_sum_deg": odd_sum,
        "even_sum_deg": even_sum,
        "parity_diff": float(abs(mountain_count - valley_count)),
    }


def miura_unit_cell_length_width(theta_deg: float, alpha_deg: float) -> tuple[float, float, float]:
    """Length and width of one Miura-ori cell (unit crease lengths) built from the 3D vertex.

    theta is the fold angle on the zigzag creases (gamma_1). The two lattice vectors are
    c1 - c3 (along the creases that are collinear when flat) and c2 - c4 (across them).
    Returns (length, width, lattice_dot), where lattice_dot must vanish.
    """
    th = math.radians(theta_deg)
    al = math.radians(alpha_deg)
    g2 = 2.0 * math.atan(math.cos(al) * math.tan(th / 2.0))
    c3 = (-1.0, 0.0, 0.0)
    c2 = (math.cos(al), math.sin(al) * math.cos(g2 / 2.0), math.sin(al) * math.sin(g2 / 2.0))
    c4 = (math.cos(al), -math.sin(al) * math.cos(g2 / 2.0), math.sin(al) * math.sin(g2 / 2.0))
    psi = 2.0 * math.atan(math.tan(al) * math.sin(g2 / 2.0))
    c1 = (math.cos(psi), 0.0, math.sin(psi))
    t1 = (c1[0] - c3[0], c1[1] - c3[1], c1[2] - c3[2])
    t2 = (c2[0] - c4[0], c2[1] - c4[1], c2[2] - c4[2])
    return math.sqrt(_dot3(t1, t1)), math.sqrt(_dot3(t2, t2)), _dot3(t1, t2)


def miura_poisson_ratio_by_differentiation(theta_deg: float, alpha_deg: float, step_deg: float = 1e-4) -> float:
    """nu = -(dW/W)/(dL/L), by a central difference on the 3D unit cell; no closed formula used."""
    l_lo, w_lo, _ = miura_unit_cell_length_width(theta_deg - step_deg, alpha_deg)
    l_hi, w_hi, _ = miura_unit_cell_length_width(theta_deg + step_deg, alpha_deg)
    return -(math.log(w_hi) - math.log(w_lo)) / (math.log(l_hi) - math.log(l_lo))


def evaluate_miura_kinematics_and_3d_oracle(
    theta_deg: float = 36.0,
    alpha_deg: float = 64.0,
    shgc_glass: float = 0.60,
    eta_shade: float = 0.845,
) -> dict[str, float]:
    """Evaluate A.10 scalar laws and cross-check against explicit 3D rigid-facet unit vectors."""
    th_deg = _require_open_interval(theta_deg, "theta_deg", 0.0, 180.0)
    al_deg = _require_open_interval(alpha_deg, "alpha_deg", 0.0, 90.0)
    g_bare = _require_open_interval(shgc_glass, "shgc_glass", 0.0, 1.0)
    eta = _require_open_interval(eta_shade, "eta_shade", 0.0, 1.0)

    th = math.radians(th_deg)
    al = math.radians(al_deg)

    # Method 1: Folio A.10 scalar equations
    gamma2_rad = 2.0 * math.atan(math.cos(al) * math.tan(th / 2.0))
    gamma2_deg = math.degrees(gamma2_rad)
    # The cell width is 2 b sin(alpha) cos(gamma_2 / 2): the smaller fold gamma_2 belongs here, not theta.
    cos_phi = min(0.9999, math.sin(al) * math.cos(gamma2_rad / 2.0))
    phi_deg = math.degrees(math.acos(cos_phi))
    tan_phi = math.sqrt(max(0.0, 1.0 - cos_phi * cos_phi)) / cos_phi
    nu_xy = -(tan_phi * tan_phi)
    shgc = g_bare * (1.0 - eta * math.cos(th))
    reduction_pct = eta * math.cos(th) * 100.0

    # Method 2: Independent 3D unit-sphere crease & facet-normal construction
    # Fold collinear crease c3 = (-1, 0, 0) by dihedral gamma2_rad; reconstruct c1 in x-z symmetry plane
    c3 = (-1.0, 0.0, 0.0)
    c2 = (math.cos(al), math.sin(al) * math.cos(gamma2_rad / 2.0), math.sin(al) * math.sin(gamma2_rad / 2.0))
    c4 = (math.cos(al), -math.sin(al) * math.cos(gamma2_rad / 2.0), math.sin(al) * math.sin(gamma2_rad / 2.0))
    psi = 2.0 * math.atan(math.tan(al) * math.sin(gamma2_rad / 2.0))
    c1 = (math.cos(psi), 0.0, math.sin(psi))

    sector_residual = max(
        abs(_dot3(c1, c2) - math.cos(al)),
        abs(_dot3(c2, c3) + math.cos(al)),
        abs(_dot3(c3, c4) + math.cos(al)),
        abs(_dot3(c4, c1) - math.cos(al)),
    )
    n1 = _unit3(_cross3(c1, c2))
    n2 = _unit3(_cross3(c2, c3))
    n3 = _unit3(_cross3(c3, c4))
    n4 = _unit3(_cross3(c4, c1))
    dihedral_c2_rad = math.acos(max(-1.0, min(1.0, _dot3(n1, n2))))
    dihedral_c4_rad = math.acos(max(-1.0, min(1.0, _dot3(n3, n4))))
    dihedral_c3_rad = math.acos(max(-1.0, min(1.0, _dot3(n2, n3))))
    dihedral_c1_rad = math.acos(max(-1.0, min(1.0, _dot3(n4, n1))))
    dihedral_residual_rad = max(
        abs(dihedral_c2_rad - th),
        abs(dihedral_c4_rad - th),
        abs(dihedral_c3_rad - gamma2_rad),
        abs(dihedral_c1_rad - gamma2_rad),
    )

    return {
        "phi_1dp_deg": float(_js_to_fixed(phi_deg, 1)),
        "nu_xy_unrounded": nu_xy,
        "nu_xy_2dp": float(_js_to_fixed(nu_xy, 2)),
        "gamma2_unrounded_deg": gamma2_deg,
        "gamma2_1dp_deg": float(_js_to_fixed(gamma2_deg, 1)),
        "shgc_unrounded": shgc,
        "shgc_2dp": float(_js_to_fixed(shgc, 2)),
        "reduction_1dp_pct": float(_js_to_fixed(reduction_pct, 1)),
        "sector_residual": sector_residual,
        "dihedral_residual_rad": dihedral_residual_rad,
    }


def evaluate_a10_browser_slider(
    theta_deg: float = 36.0,
    alpha_deg: float = 64.0,
) -> dict[str, str]:
    """Mirror src/modules/solvers.mjs a10 branch, including 0/NaN fallbacks and SVG readouts."""
    th_raw = _require_number(theta_deg, "theta_deg")
    al_raw = _require_number(alpha_deg, "alpha_deg")
    if th_raw < 0.0:
        raise ValueError(f"theta_deg must be non-negative (>= 0), got {th_raw}")
    if al_raw < 0.0:
        raise ValueError(f"alpha_deg must be non-negative (>= 0), got {al_raw}")

    th_eff = th_raw if th_raw > 0.0 else 36.0
    al_eff = al_raw if al_raw > 0.0 else 64.0
    al_rad = math.radians(al_eff)
    th_rad = math.radians(th_eff)
    gamma2_rad = 2.0 * math.atan(math.cos(al_rad) * math.tan(th_rad / 2.0))
    gamma2 = math.degrees(gamma2_rad)
    cos_phi = min(0.9999, math.sin(al_rad) * math.cos(gamma2_rad / 2.0))
    tan_phi = math.sqrt(max(0.0, 1.0 - cos_phi * cos_phi)) / cos_phi
    nu_xy = -(tan_phi * tan_phi)
    shgc = 0.60 * (1.0 - 0.845 * math.cos(th_rad))
    red_pct = 84.5 * math.cos(th_rad)

    nu_str = _js_to_fixed(nu_xy, 2).replace("-", "−")
    shgc_str = _js_to_fixed(shgc, 2)
    red_str = _js_to_fixed(red_pct, 1)
    gamma2_str = _js_to_fixed(gamma2, 1)

    t_norm = max(0.0, min(1.0, (th_eff - 10.0) / 70.0))
    dot_x = 380.0 + t_norm * 245.0
    dot_y = 62.0 + min(1.0, abs(nu_xy) / 1.80) * 116.0
    knots: list[str] = []
    for th_knot in range(10, 81, 10):
        g2_k = 2.0 * math.atan(math.cos(al_rad) * math.tan(math.radians(th_knot) / 2.0))
        cp_k = min(0.9999, math.sin(al_rad) * math.cos(g2_k / 2.0))
        tp_k = math.sqrt(max(0.0, 1.0 - cp_k * cp_k)) / cp_k
        nu_k = tp_k * tp_k
        kx = 380.0 + ((th_knot - 10.0) / 70.0) * 245.0
        ky = 62.0 + min(1.0, nu_k / 1.80) * 116.0
        knots.append(f"{_js_to_fixed(kx, 1)} {_js_to_fixed(ky, 1)}")

    return {
        "theta_label": f"{_js_to_fixed(th_eff, 1)}°",
        "alpha_label": f"{_js_to_fixed(al_eff, 1)}°",
        "inline_theta": f"Origami Deployment Fold Angle = {_js_to_fixed(th_eff, 1)}°",
        "r0": f"{nu_str} (Model, −tan² φ)",
        "r1": f"{shgc_str} (Model, −{red_str}% vs Bare Glazing)",
        "r2": f"{gamma2_str}° (Model, γ_1 = θ)",
        "r3": "1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)",
        "alert": "false",
        "svg_cell": f"ν_xy = −tan² φ ≈ {nu_str} (Model) · SHGC = {shgc_str} (Model)",
        "svg_shgc": f"Model Solar Heat Gain vs Bare Glazing: −{red_str}%",
        "curve_d": f"M {' L '.join(knots)}",
        "dot_cx": _js_to_fixed(dot_x, 1),
        "dot_cy": _js_to_fixed(dot_y, 1),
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


class A10SolverAndSafetyBoundaryTests(unittest.TestCase):
    def test_solvers_mjs_static_wiring_without_node_dependency(self) -> None:
        self.assertTrue(SOLVERS_MJS_PATH.is_file(), f"Missing {SOLVERS_MJS_PATH}")
        js_src = SOLVERS_MJS_PATH.read_text(encoding="utf-8")
        self.assertIn('if (slug === "a10") {', js_src)
        self.assertIn("const rawTheta = parseFloat(archSpanInput.value);", js_src)
        self.assertIn("const rawAlpha = parseFloat(archLoadInput.value);", js_src)
        self.assertIn("const shgc = 0.60 * (1.0 - 0.845 * Math.cos(thetaRad));", js_src)
        self.assertIn("1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)", js_src)
        self.assertIn('getElementById("tp-a10-svg-cell-text")', js_src)
        self.assertIn('getElementById("tp-a10-poisson-curve")', js_src)
        self.assertIn('getElementById("tp-a10-op-dot")', js_src)
        self.assertRegex(js_src, r'initArchSlug\s*===\s*"a10"')

    def test_miura_3d_spherical_oracle_and_built_html_boundaries(self) -> None:
        self.assertEqual(a10_folio.FOLIO["primary_kernel"], "tools/folios/architecture/a10.py")
        self.assertEqual(a10_folio.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(a10_folio.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(a10_folio.FOLIO["current_edition"], "REV 1.1")
        self.assertEqual(a10_folio.FOLIO["date_redated"], "2026-11-14")
        self.assertNotIn("spec_plate", a10_folio.FOLIO)
        self.assertLessEqual(len(a10_folio.PLATE_CAPTION["alt"]), 125)
        self.assertIn("uncalibrated", a10_folio.META_3D[1].lower())

        km = evaluate_kawasaki_maekawa_vertex((64.0, 116.0, 116.0, 64.0), 3, 1)
        self.assertAlmostEqual(km["odd_sum_deg"], 180.0, places=9)
        self.assertAlmostEqual(km["even_sum_deg"], 180.0, places=9)
        self.assertEqual(km["parity_diff"], 2.0)

        ref = evaluate_miura_kinematics_and_3d_oracle(36.0, 64.0)
        self.assertEqual(ref["phi_1dp_deg"], 27.2)
        self.assertEqual(ref["nu_xy_2dp"], -0.26)
        self.assertEqual(ref["gamma2_1dp_deg"], 16.2)
        self.assertEqual(ref["shgc_2dp"], 0.19)
        self.assertEqual(ref["reduction_1dp_pct"], 68.4)
        self.assertLess(ref["sector_residual"], 1e-13)
        self.assertLess(ref["dihedral_residual_rad"], 1e-13)

        low_th = evaluate_miura_kinematics_and_3d_oracle(10.0, 64.0)
        high_th = evaluate_miura_kinematics_and_3d_oracle(80.0, 64.0)
        low_al = evaluate_miura_kinematics_and_3d_oracle(36.0, 52.0)
        high_al = evaluate_miura_kinematics_and_3d_oracle(36.0, 78.0)
        self.assertEqual((low_th["shgc_2dp"], low_th["reduction_1dp_pct"], low_th["gamma2_1dp_deg"]), (0.10, 83.2, 4.4))
        self.assertEqual((high_th["shgc_2dp"], high_th["reduction_1dp_pct"], high_th["gamma2_1dp_deg"]), (0.51, 14.7, 40.4))
        self.assertEqual((low_al["nu_xy_2dp"], low_al["gamma2_1dp_deg"]), (-0.67, 22.6))
        self.assertEqual((high_al["nu_xy_2dp"], high_al["gamma2_1dp_deg"]), (-0.05, 7.7))

        for th_deg in range(10, 81, 2):
            for al_deg in range(52, 79):
                ev = evaluate_miura_kinematics_and_3d_oracle(float(th_deg), float(al_deg))
                self.assertLess(ev["nu_xy_unrounded"], 0.0, f"Non-auxetic result at ({th_deg}, {al_deg})")
                self.assertLess(ev["sector_residual"], 1e-12)
                self.assertLess(ev["dihedral_residual_rad"], 1e-12)
                # The closed formula must equal the ratio obtained by differentiating the 3D cell.
                self.assertLess(abs(miura_unit_cell_length_width(float(th_deg), float(al_deg))[2]), 1e-12)
                nu_diff = miura_poisson_ratio_by_differentiation(float(th_deg), float(al_deg))
                self.assertAlmostEqual(ev["nu_xy_unrounded"], nu_diff, places=6, msg=f"({th_deg}, {al_deg})")
        # Planted defect: putting the slider fold theta into cos(phi) is rejected by the same check.
        wrong_cos = math.sin(math.radians(64.0)) * math.cos(math.radians(36.0) / 2.0)
        wrong_nu = -(1.0 - wrong_cos * wrong_cos) / (wrong_cos * wrong_cos)
        self.assertGreater(abs(wrong_nu - miura_poisson_ratio_by_differentiation(36.0, 64.0)), 0.1)

        self.assertTrue(SKILL_MD.is_file(), f"Missing generated skill file: {SKILL_MD}")
        skill_txt = SKILL_MD.read_text(encoding="utf-8")
        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_txt, re.S)
        self.assertIsNotNone(fm_match, "Missing YAML frontmatter in SKILL.md")
        for line in (fm_match.group(1) if fm_match else "").splitlines():
            key, sep, rest = line.partition(": ")
            self.assertEqual(sep, ": ", f"Malformed frontmatter line: {line}")
            self.assertNotIn(": ", rest, f"Unquoted nested colon in SKILL.md frontmatter: {line}")
        self.assertIn("not a facade or structural design method", skill_txt.lower())
        self.assertIn("none of its assumed model numbers", skill_txt.lower())
        self.assertNotIn("250 eml", skill_txt.lower())

        ref_slider = evaluate_a10_browser_slider(36.0, 64.0)
        expected_readouts = (ref_slider["r0"], ref_slider["r1"], ref_slider["r2"], ref_slider["r3"])
        for page, lang in PAGES:
            self.assertTrue(page.is_file(), f"Missing built HTML page: {page}")
            txt = page.read_text(encoding="utf-8")
            strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
            self.assertIsNotNone(strip, f"Missing readout strip in {page}")
            scope = strip.group(0) if strip else txt
            for tok in expected_readouts:
                self.assertIn(tok, scope, page.name)
            self.assertIn('<span id="tp-arch-rise-val">36.0°</span>', txt)
            self.assertIn('<span id="tp-arch-load-val">64.0°</span>', txt)
            self.assertIn('<span id="tp-inline-rise" class="tp-scrub">Origami Deployment Fold Angle = 36.0°</span>', txt)
            self.assertIn('data-custom-curve="1"', txt)
            self.assertIn(f'd="{ref_slider["curve_d"]}"', txt)
            self.assertIn('cx="471.0" cy="78.9"', txt)
            main_match = re.search(r'<main\b[^>]*>(.*?)</main>', txt, re.S)
            self.assertIsNotNone(main_match, f"Missing <main> element in {page}")
            main_txt = main_match.group(1) if main_match else txt
            self.assertNotIn("tectonic_verify.py", main_txt)
            self.assertNotIn("design study", main_txt.lower())
            self.assertNotIn("estudio de diseño", main_txt.lower())
            self.assertNotIn("250 eml", main_txt.lower())

            p_words = _count_visible_p_words(page)
            declared_wc = int(a10_folio.FOLIO["word_count"].split()[0].replace(",", ""))
            # The declared count is the English one. The Spanish page prints its own, shorter slider guide.
            allowed = 60 if lang == "en" else 300
            self.assertLessEqual(abs(p_words - declared_wc), allowed, f"word_count {declared_wc} drifted from {p_words}")
            self.assertGreaterEqual(p_words, 2250, f"{page.name} fell below 2,250 visible <p> words ({p_words})")
            if lang == "en":
                self.assertLess(p_words, 4654, f"improve mode must shorten EN <p> words (< 4654, got {p_words})")
                self.assertIn("not a facade or structural design method", txt.lower())
                self.assertIn("none of its assumed model numbers may be used on a real building or structure", txt.lower())
                self.assertIn("1,110 citing publications", txt.lower())
            else:
                self.assertLess(p_words, 4732, f"improve mode must shorten ES-MX <p> words (< 4732, got {p_words})")
                self.assertIn("no un método de diseño estructural ni de fachadas", txt.lower())
                self.assertIn("ninguna de sus cifras puede usarse en una estructura real", txt.lower())

    def test_strict_input_validation_with_named_value_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"theta_deg must be a finite real number"):
            evaluate_miura_kinematics_and_3d_oracle(theta_deg=True)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, r"theta_deg must be finite"):
            evaluate_miura_kinematics_and_3d_oracle(theta_deg=math.nan)
        with self.assertRaisesRegex(ValueError, r"theta_deg must lie strictly inside \(0.0, 180.0\)"):
            evaluate_miura_kinematics_and_3d_oracle(theta_deg=0.0)
        with self.assertRaisesRegex(ValueError, r"theta_deg must lie strictly inside \(0.0, 180.0\)"):
            evaluate_miura_kinematics_and_3d_oracle(theta_deg=180.0)
        with self.assertRaisesRegex(ValueError, r"alpha_deg must lie strictly inside \(0.0, 90.0\)"):
            evaluate_miura_kinematics_and_3d_oracle(alpha_deg=90.0)
        with self.assertRaisesRegex(ValueError, r"shgc_glass must lie strictly inside \(0.0, 1.0\)"):
            evaluate_miura_kinematics_and_3d_oracle(shgc_glass=1.0)
        with self.assertRaisesRegex(ValueError, r"eta_shade must lie strictly inside \(0.0, 1.0\)"):
            evaluate_miura_kinematics_and_3d_oracle(eta_shade=0.0)
        with self.assertRaisesRegex(ValueError, r"Kawasaki alternating-angle violation"):
            evaluate_kawasaki_maekawa_vertex((64.0, 116.0, 110.0, 70.0), 3, 1)
        with self.assertRaisesRegex(ValueError, r"Maekawa parity violation"):
            evaluate_kawasaki_maekawa_vertex((64.0, 116.0, 116.0, 64.0), 2, 2)
        with self.assertRaisesRegex(ValueError, r"theta_deg must be non-negative"):
            evaluate_a10_browser_slider(theta_deg=-2.0, alpha_deg=64.0)
        with self.assertRaisesRegex(ValueError, r"alpha_deg must be non-negative"):
            evaluate_a10_browser_slider(theta_deg=36.0, alpha_deg=-1.0)

    def test_browser_solvers_mjs_matches_python_reference_and_folio_readouts_across_full_grid(self) -> None:
        found = _find_node_cmd()
        if found is None:
            self.skipTest("No Node/Electron runtime available for solvers.mjs parity check")
        cmd_prefix, env = found
        solvers_uri = SOLVERS_MJS_PATH.resolve().as_uri()
        grid_cases = [
            (float(th_pt), float(al_pt))
            for th_pt in range(10, 81, 2)
            for al_pt in range(52, 79)
        ] + [(36.0, 0.0), (0.0, 64.0)]
        harness = f"""
class El {{
  constructor(id, val = '') {{
    this.id = id;
    this.value = String(val);
    this.step = '2.0';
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
  'tp-arch-rise': new El('tp-arch-rise', '36.0'),
  'tp-arch-load': new El('tp-arch-load', '64.0'),
  'tp-arch-rise-val': new El('tp-arch-rise-val'),
  'tp-arch-load-val': new El('tp-arch-load-val'),
  'tp-inline-rise': new El('tp-inline-rise'),
  'tp-readout-thrust': new El('tp-readout-thrust'),
  'tp-readout-kern': new El('tp-readout-kern'),
  'tp-readout-arch-r2': new El('tp-readout-arch-r2'),
  'tp-readout-arch-box': new El('tp-readout-arch-box'),
  'tp-readout-arch-status': new El('tp-readout-arch-status'),
  'tp-a10-svg-cell-text': new El('tp-a10-svg-cell-text'),
  'tp-a10-shgc-text': new El('tp-a10-shgc-text'),
  'tp-a10-poisson-curve': new El('tp-a10-poisson-curve'),
  'tp-a10-op-dot': new El('tp-a10-op-dot'),
}};
globalThis.window = {{ location: {{ pathname: '/architecture/a10/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'a10' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'a10' }} : null),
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
  curveD: nodes['tp-a10-poisson-curve'].getAttribute('d'),
  dotCx: nodes['tp-a10-op-dot'].getAttribute('cx'),
  dotCy: nodes['tp-a10-op-dot'].getAttribute('cy'),
}};
// Verify Slider 2 listener alone drives updates at alpha = 52 deg (including curve d & dot y)
nodes['tp-arch-load'].value = '52';
nodes['tp-arch-load'].listeners['input']();
const alpha52Only = {{
  r0: nodes['tp-readout-thrust'].textContent,
  r2: nodes['tp-readout-arch-r2'].textContent,
  curveD: nodes['tp-a10-poisson-curve'].getAttribute('d'),
  dotCy: nodes['tp-a10-op-dot'].getAttribute('cy'),
}};
// Verify NaN strings fall back to A.10 defaults (36.0 deg, 64.0 deg), never A.01 defaults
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
const cases = {json.dumps(grid_cases)};
const results = {{}};
for (let idx = 0; idx < cases.length; idx++) {{
  const [th, al] = cases[idx];
  nodes['tp-arch-rise'].value = String(th);
  nodes['tp-arch-load'].value = String(al);
  if (idx % 2 === 0) nodes['tp-arch-rise'].listeners['input']();
  else nodes['tp-arch-load'].listeners['input']();
  results[`${{th}}_${{al}}`] = [
    nodes['tp-arch-rise-val'].textContent,
    nodes['tp-arch-load-val'].textContent,
    nodes['tp-inline-rise'].textContent,
    nodes['tp-readout-thrust'].textContent,
    nodes['tp-readout-kern'].textContent,
    nodes['tp-readout-arch-r2'].textContent,
    nodes['tp-readout-arch-status'].textContent,
    nodes['tp-readout-arch-box'].getAttribute('data-alert'),
    nodes['tp-a10-svg-cell-text'].textContent,
    nodes['tp-a10-shgc-text'].textContent,
    nodes['tp-a10-poisson-curve'].getAttribute('d'),
    nodes['tp-a10-op-dot'].getAttribute('cx'),
    nodes['tp-a10-op-dot'].getAttribute('cy'),
  ];
}}
console.log(JSON.stringify({{ init: initSnapshot, alpha52Only, nanFallback, gridCount: cases.length, results }}));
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

        folio_ro = [r["value"] for r in a10_folio.FOLIO["readouts"]]
        init_js = js_map["init"]
        self.assertEqual(init_js["riseLbl"], "36.0°")
        self.assertEqual(init_js["loadLbl"], "64.0°")
        self.assertEqual(init_js["inlineLbl"], "Origami Deployment Fold Angle = 36.0°")
        self.assertEqual([init_js["r0"], init_js["r1"], init_js["r2"], init_js["r3"]], folio_ro)
        self.assertEqual(init_js["alert"], "false")
        self.assertEqual((init_js["dotCx"], init_js["dotCy"]), ("471.0", "78.9"))

        a52 = js_map["alpha52Only"]
        a52_py = evaluate_a10_browser_slider(36.0, 52.0)
        self.assertEqual(a52["r0"], "−0.67 (Model, −tan² φ)")
        self.assertEqual(a52["r2"], "22.6° (Model, γ_1 = θ)")
        self.assertEqual(a52["curveD"], a52_py["curve_d"])
        self.assertNotEqual(a52["curveD"], init_js["curveD"])
        self.assertEqual(a52["dotCy"], a52_py["dot_cy"])

        nan_fb = js_map["nanFallback"]
        self.assertEqual(nan_fb["riseLbl"], "36.0°")
        self.assertEqual(nan_fb["loadLbl"], "64.0°")
        self.assertEqual(nan_fb["r0"], "−0.26 (Model, −tan² φ)")
        self.assertEqual(nan_fb["r1"], "0.19 (Model, −68.4% vs Bare Glazing)")
        self.assertEqual(nan_fb["r2"], "16.2° (Model, γ_1 = θ)")

        self.assertEqual(js_map["gridCount"], 974)
        results = js_map["results"]
        for th_val, al_val in grid_cases:
            py_ev = evaluate_a10_browser_slider(th_val, al_val)
            key_th = int(th_val) if float(th_val).is_integer() else th_val
            key_al = int(al_val) if float(al_val).is_integer() else al_val
            got = results[f"{key_th}_{key_al}"]
            expected = [
                py_ev["theta_label"],
                py_ev["alpha_label"],
                py_ev["inline_theta"],
                py_ev["r0"],
                py_ev["r1"],
                py_ev["r2"],
                py_ev["r3"],
                py_ev["alert"],
                py_ev["svg_cell"],
                py_ev["svg_shgc"],
                py_ev["curve_d"],
                py_ev["dot_cx"],
                py_ev["dot_cy"],
            ]
            self.assertEqual(got, expected, f"JS/Python mismatch at ({th_val}, {al_val})")


if __name__ == "__main__":
    unittest.main()
