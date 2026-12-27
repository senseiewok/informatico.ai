#!/usr/bin/env python3
"""Independent offline verifier for Folio A.13 (Isler-Inspired Thin Spherical-Cap Buckling Model).

Standard library only. Recomputes the idealized spherical-cap geometry (rational chord radius
R = 3341/105 m), uniform plan-projected Laplace-Young crown membrane stress, Zoelly (1915) closed-sphere
classical linear-elastic radial buckling pressure, and an assumed empirical-style imperfection knockdown
curve gamma_kd(R/t) = 0.14 + 0.32 exp(-0.1 sqrt(R/t)).

Usage:
  python skills/architecture/a13/verify_a13_isler_buckling.py
  python skills/architecture/a13/verify_a13_isler_buckling.py --planted-defect
  python skills/architecture/a13/verify_a13_isler_buckling.py --planted-defect=no-knockdown

Explanatory model only, not a structural design method; none of its numbers may be used on a real structure.
"""
from __future__ import annotations

from fractions import Fraction
from html.parser import HTMLParser
import json
import math
import re
import sys
from pathlib import Path

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no site pages to compare with
PAGES = (
    ROOT / "src" / "architecture" / "a13" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a13" / "index.html",
)

VALID_DEFECTS = {"", "linear-scaling", "no-knockdown"}
STANDARD_GRAVITY_M_S2 = 9.80665
VOID_HTML_TAGS = frozenset(
    {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
)


def parse_cli_defect(argv: list[str]) -> str:
    """Strict CLI parser: rejects empty `--planted-defect=`, unknown flags, and extra arguments."""
    if not argv:
        return ""
    if len(argv) == 1:
        arg = argv[0]
        if arg == "--planted-defect":
            return "linear-scaling"
        if arg.startswith("--planted-defect="):
            mode = arg.split("=", 1)[1]
            if not mode or mode not in (VALID_DEFECTS - {""}):
                raise ValueError(f"Invalid planted defect {mode!r}; expected one of {sorted(VALID_DEFECTS - {''})}")
            return mode
        raise ValueError(f"Unknown CLI argument {arg!r}")
    if len(argv) == 2 and argv[0] == "--planted-defect":
        mode = argv[1]
        if not mode or mode not in (VALID_DEFECTS - {""}):
            raise ValueError(f"Invalid planted defect {mode!r}; expected one of {sorted(VALID_DEFECTS - {''})}")
        return mode
    raise ValueError(f"Unexpected CLI arguments: {argv!r}")


def _require_defect_mode(planted_defect: object) -> str:
    if not isinstance(planted_defect, str) or planted_defect not in VALID_DEFECTS:
        raise ValueError(f"Unknown planted_defect {planted_defect!r}; expected one of {sorted(VALID_DEFECTS)}")
    return planted_defect


def _require_real(value: object, name: str, *, allow_zero: int = 0) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be a finite real number")
    if (val < 0.0) if allow_zero else (val <= 0.0):
        op = "non-negative" if allow_zero else "strictly positive"
        raise ValueError(f"{name} must be {op}")
    return val


def spherical_cap_radius_m(span_m: float, rise_m: float) -> float:
    s = _require_real(span_m, "span_m")
    f = _require_real(rise_m, "rise_m")
    if f >= s / 2.0:
        raise ValueError("rise_m must be strictly less than span_m / 2 for a minor spherical cap")
    return (s ** 2 + 4.0 * (f ** 2)) / (8.0 * f)


def zoelly_classical_pressure_kn_m2(
    elastic_modulus_gpa: float,
    poisson_ratio: float,
    thickness_m: float,
    radius_m: float,
    *,
    planted_defect: str = "",
) -> float:
    mode = _require_defect_mode(planted_defect)
    e_gpa = _require_real(elastic_modulus_gpa, "elastic_modulus_gpa")
    nu = _require_real(poisson_ratio, "poisson_ratio", allow_zero=1)
    if nu >= 0.5:
        raise ValueError("poisson_ratio must lie in [0, 0.5)")
    t_m = _require_real(thickness_m, "thickness_m")
    r_m = _require_real(radius_m, "radius_m")
    c_factor = 1.0 / math.sqrt(3.0 * (1.0 - nu ** 2))
    e_kpa = e_gpa * 1e6
    ratio = t_m / r_m
    exponent = 1 if mode == "linear-scaling" else 2
    return 2.0 * c_factor * e_kpa * (ratio ** exponent)


def illustrative_knockdown_gamma(radius_m: float, thickness_m: float, *, planted_defect: str = "") -> float:
    mode = _require_defect_mode(planted_defect)
    r_m = _require_real(radius_m, "radius_m")
    t_m = _require_real(thickness_m, "thickness_m")
    if mode == "no-knockdown":
        return 1.0
    r_over_t = r_m / t_m
    return 0.14 + 0.32 * math.exp(-0.1 * math.sqrt(r_over_t))


def evaluate_isler_spherical_cap(
    span_m: float = 31.6,
    rise_m: float = 4.2,
    thickness_mm: float = 90.0,
    elastic_modulus_gpa: float = 30.0,
    poisson_ratio: float = 0.20,
    concrete_density_kg_m3: float = 2400.0,
    superimposed_load_kn_m2: float = 1.20,
    *,
    planted_defect: str = "",
) -> dict[str, float]:
    mode = _require_defect_mode(planted_defect)
    s_m = _require_real(span_m, "span_m")
    f_m = _require_real(rise_m, "rise_m")
    if f_m >= s_m / 2.0:
        raise ValueError("rise_m must be strictly less than span_m / 2 for a minor spherical cap")
    t_mm = _require_real(thickness_mm, "thickness_mm")
    e_gpa = _require_real(elastic_modulus_gpa, "elastic_modulus_gpa")
    nu = _require_real(poisson_ratio, "poisson_ratio", allow_zero=1)
    if nu >= 0.5:
        raise ValueError("poisson_ratio must lie in [0, 0.5)")
    rho = _require_real(concrete_density_kg_m3, "concrete_density_kg_m3")
    q_sup = _require_real(superimposed_load_kn_m2, "superimposed_load_kn_m2", allow_zero=1)

    t_m = t_mm / 1000.0
    radius_m = spherical_cap_radius_m(s_m, f_m)
    cos_phi0 = (radius_m - f_m) / radius_m
    phi0_rad = math.acos(cos_phi0)
    rim_secant = 1.0 / cos_phi0

    q_sw_kn_m2 = (rho * STANDARD_GRAVITY_M_S2 * t_m) / 1000.0
    q_total_kn_m2 = q_sw_kn_m2 + q_sup
    sigma_mem_mpa = ((q_total_kn_m2 * radius_m) / (2.0 * t_m)) / 1000.0

    p_cl_kn_m2 = zoelly_classical_pressure_kn_m2(
        e_gpa, nu, t_m, radius_m, planted_defect=mode
    )
    gamma_kd = illustrative_knockdown_gamma(radius_m, t_m, planted_defect=mode)
    p_act_kn_m2 = gamma_kd * p_cl_kn_m2
    lambda_b = p_act_kn_m2 / q_total_kn_m2

    return {
        "span_m": s_m,
        "rise_m": f_m,
        "thickness_mm": t_mm,
        "radius_m": radius_m,
        "r_over_t": radius_m / t_m,
        "edge_half_angle_deg": math.degrees(phi0_rad),
        "rim_secant": rim_secant,
        "q_sw_kn_m2": q_sw_kn_m2,
        "q_total_kn_m2": q_total_kn_m2,
        "membrane_stress_mpa": sigma_mem_mpa,
        "classical_buckling_kpa": p_cl_kn_m2,
        "knockdown_gamma": gamma_kd,
        "actual_buckling_kpa": p_act_kn_m2,
        "buckling_ratio_lambda": lambda_b,
        "thickness_reduction_vs_450mm_pct": (1.0 - t_m / 0.45) * 100.0,
    }


class _ReadoutExtractor(HTMLParser):
    """Extract visible text per `.tp-readout-v` slot, ignoring HTML5 void elements."""

    def __init__(self) -> None:
        super().__init__()
        self._depth = 0
        self._buf: list[str] = []
        self.readouts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_l = tag.lower()
        cls = dict(attrs).get("class") or ""
        if self._depth > 0:
            if tag_l not in VOID_HTML_TAGS:
                self._depth += 1
        elif "tp-readout-v" in cls.split():
            if tag_l in VOID_HTML_TAGS:
                self.readouts.append("")
            else:
                self._depth = 1
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if self._depth > 0 and tag.lower() not in VOID_HTML_TAGS:
            self._depth -= 1
            if self._depth == 0:
                self.readouts.append(" ".join("".join(self._buf).split()))

    def handle_data(self, data: str) -> None:
        if self._depth > 0 and data:
            self._buf.append(data)


def check_html_readouts(ref: dict[str, float], *, pages: tuple[Path, ...] = PAGES) -> list[str]:
    errs: list[str] = []
    slot_prefixes = (
        f"{ref['membrane_stress_mpa']:.3f} MPa (",
        f"{ref['classical_buckling_kpa']:.1f} kN/m² (",
        f"γ_kd = {ref['knockdown_gamma']:.3f} ⇒ p_cr = {ref['actual_buckling_kpa']:.1f} kN/m² (",
        f"{ref['buckling_ratio_lambda']:.1f} (",
    )
    for page in pages:
        label = page.relative_to(ROOT).as_posix() if page.is_relative_to(ROOT) else page.name
        if not page.is_file():
            errs.append(f"Missing built HTML page: {label}")
            continue
        parser = _ReadoutExtractor()
        parser.feed(page.read_text(encoding="utf-8"))
        parser.close()
        if len(parser.readouts) < 4:
            errs.append(f"{label} has {len(parser.readouts)} readout slots (< 4)")
            continue
        for idx, prefix in enumerate(slot_prefixes):
            if not parser.readouts[idx].startswith(prefix):
                errs.append(f"{label} slot {idx} mismatch: expected prefix {prefix!r}, got {parser.readouts[idx]!r}")
    return errs


def _close(a: float, b: float, tol: float) -> bool:
    return abs(a - b) <= tol


def main(argv: list[str] | None = None) -> int:
    try:
        defect = parse_cli_defect(sys.argv[1:] if argv is None else argv)
    except ValueError as exc:
        print(json.dumps({"status": "FAIL", "folio_id": "A.13", "error": str(exc)}))
        return 1

    ref = evaluate_isler_spherical_cap(planted_defect=defect)
    thin_neg = evaluate_isler_spherical_cap(thickness_mm=15.0, planted_defect=defect)
    t60 = evaluate_isler_spherical_cap(thickness_mm=60.0, planted_defect=defect)
    t120 = evaluate_isler_spherical_cap(thickness_mm=120.0, planted_defect=defect)
    exp1 = evaluate_isler_spherical_cap(thickness_mm=140.0, elastic_modulus_gpa=30.0, planted_defect=defect)
    exp2 = evaluate_isler_spherical_cap(thickness_mm=90.0, elastic_modulus_gpa=15.0, planted_defect=defect)
    exp3 = evaluate_isler_spherical_cap(thickness_mm=40.0, elastic_modulus_gpa=15.0, planted_defect=defect)

    failures: list[str] = []

    # Rational chord radius R = (31.6^2 + 4 * 4.2^2) / (8 * 4.2) = 3341 / 105 m.
    r_rat = Fraction(316, 10) ** 2 + 4 * (Fraction(42, 10) ** 2)
    r_rat /= 8 * Fraction(42, 10)
    if r_rat != Fraction(3341, 105) or not _close(ref["radius_m"], float(r_rat), 1e-12):
        failures.append(f"Chord radius mismatch against 3341/105 m: got {ref['radius_m']}")

    expected_ref = (
        ("radius_m", 31.82, 0.005),
        ("r_over_t", 353.5, 0.05),
        ("edge_half_angle_deg", 29.8, 0.05),
        ("rim_secant", 1.152, 0.0005),
        ("q_sw_kn_m2", 2.118, 0.0005),
        ("q_total_kn_m2", 3.318, 0.0005),
        ("membrane_stress_mpa", 0.587, 0.0005),
        ("classical_buckling_kpa", 282.9, 0.05),
        ("knockdown_gamma", 0.189, 0.0005),
        ("actual_buckling_kpa", 53.4, 0.05),
        ("buckling_ratio_lambda", 16.1, 0.05),
        ("thickness_reduction_vs_450mm_pct", 80.0, 1e-9),
    )
    for key, want, tol in expected_ref:
        if not _close(ref[key], want, tol):
            failures.append(f"Reference {key}: expected {want} (±{tol}), got {ref[key]:.6f}")

    worked_checks = (
        ("t60.classical_buckling_kpa_3dp", t60["classical_buckling_kpa"], 125.714, 0.0005),
        ("t120.classical_buckling_kpa_3dp", t120["classical_buckling_kpa"], 502.855, 0.001),
        ("exp1(140,30).classical_buckling_kpa", exp1["classical_buckling_kpa"], 684.4, 0.05),
        ("exp1(140,30).actual_buckling_kpa", exp1["actual_buckling_kpa"], 144.3, 0.05),
        ("exp1(140,30).knockdown_gamma", exp1["knockdown_gamma"], 0.211, 0.0005),
        ("exp1(140,30).buckling_ratio_lambda", exp1["buckling_ratio_lambda"], 32.1, 0.05),
        ("exp1(140,30).membrane_stress_mpa", exp1["membrane_stress_mpa"], 0.511, 0.0005),
        ("exp2(90,15).classical_buckling_kpa", exp2["classical_buckling_kpa"], 141.4, 0.05),
        ("exp2(90,15).actual_buckling_kpa", exp2["actual_buckling_kpa"], 26.7, 0.05),
        ("exp2(90,15).buckling_ratio_lambda", exp2["buckling_ratio_lambda"], 8.0, 0.05),
        ("exp3(40,15).r_over_t", exp3["r_over_t"], 795.5, 0.05),
        ("exp3(40,15).classical_buckling_kpa", exp3["classical_buckling_kpa"], 27.9, 0.05),
        ("exp3(40,15).knockdown_gamma", exp3["knockdown_gamma"], 0.159, 0.0005),
        ("exp3(40,15).actual_buckling_kpa", exp3["actual_buckling_kpa"], 4.4, 0.05),
        ("exp3(40,15).buckling_ratio_lambda", exp3["buckling_ratio_lambda"], 2.1, 0.05),
    )
    for label, got, want, tol in worked_checks:
        if not _close(got, want, tol):
            failures.append(f"Worked value {label}: expected {want} (±{tol}), got {got:.6f}")

    scale_ratio = t120["classical_buckling_kpa"] / t60["classical_buckling_kpa"]
    if not _close(scale_ratio, 4.0, 1e-12):
        failures.append(f"Zoelly quadratic thickness scaling violated: 120mm/60mm ratio={scale_ratio:.12f} != 4.0")

    if not (thin_neg["knockdown_gamma"] < t60["knockdown_gamma"] < ref["knockdown_gamma"] < exp1["knockdown_gamma"]):
        failures.append("Knockdown monotonicity violated across 15 < 60 < 90 < 140 mm")

    if thin_neg["buckling_ratio_lambda"] >= 3.0:
        failures.append(
            f"Negative control failed: 15 mm shell stayed at lambda_b={thin_neg['buckling_ratio_lambda']:.3f} >= 3.0"
        )

    negative_cases = (
        ({"thickness_mm": 0.0}, r"thickness_mm must be strictly positive"),
        ({"elastic_modulus_gpa": -5.0}, r"elastic_modulus_gpa must be strictly positive"),
        ({"poisson_ratio": 0.5}, r"poisson_ratio must lie in \[0, 0\.5\)"),
        ({"span_m": bool(1)}, r"span_m must be a finite real number"),
        ({"rise_m": float("nan")}, r"rise_m must be a finite real number"),
        ({"span_m": 20.0, "rise_m": 10.0}, r"rise_m must be strictly less than span_m / 2"),
        ({"span_m": 20.0, "rise_m": 15.0}, r"rise_m must be strictly less than span_m / 2"),
        ({"planted_defect": "bad-mode"}, r"Unknown planted_defect"),
    )
    for bad_kwargs, pattern in negative_cases:
        try:
            evaluate_isler_spherical_cap(**bad_kwargs)
            failures.append(f"Negative test {bad_kwargs} did not raise ValueError")
        except ValueError as exc:
            if not re.search(pattern, str(exc)):
                failures.append(f"Negative test {bad_kwargs} raised unexpected message {str(exc)!r} !~ {pattern!r}")

    if IN_REPO:
        failures.extend(check_html_readouts(ref))

    ok = len(failures) == 0
    payload = {
        "status": "PASS" if ok else "FAIL",
        "folio_id": "A.13",
        "planted_defect": defect or None,
        "reference_90mm": {k: round(v, 4) for k, v in ref.items()},
        "negative_control_15mm": {k: round(v, 4) for k, v in thin_neg.items()},
        "zoelly_doubling_ratio": round(scale_ratio, 6),
        "failures": failures,
    }
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
