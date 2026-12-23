# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.19 · Buckling, Imperfection Knockdown & Snap-Through Bifurcation Sieves.

Pure-Python stdlib rational (fractions.Fraction) and multi-solver elastic stability kernels:
  1. Gate 1 — Euler inverse-square slenderness, 16x end-support span (K in {1/2, 1, 2}), and
     the empirical Rankine-Gordon harmonic interaction bound P_RG = P_y * P_E / (P_y + P_E);
  2. Gate 2 — Supercritical vs. subcritical pitchfork normal forms and Koiter imperfection
     knockdowns: symmetric 2/3-power law 4(1 - lam_c)^3 = 27*a*(lam_c*xi)^2 and asymmetric
     1/2-power law (1 - lam_c)^2 = 4*c3*(lam_c*xi) (softening xi > 0), with exact rational
     parameterization by fold deflection w_c in Q;
  3. Gate 3 — Shallow two-bar von Mises truss snap-through cubic q(u) = u(u-1)(u-2) with
     exact algebraic limit point u_* = 1 - 1/sqrt(3), q_snap = 2/(3*sqrt(3)) (q_snap^2 = 4/27),
     landing equilibrium u_land = 1 + 2/sqrt(3), jump span D = sqrt(3), and exact rational
     kinetic energy release DeltaPi = q_snap*D + U(u_*) - U(u_land) = 2/3 + 1/12 = 3/4;
paired with three independent numerical cross-checks (exact closed-form / rational formulas,
2D Newton-Raphson on the fold system {V'=0, V''=0} + 4000-step composite midpoint Riemann quadrature
and direct potential evaluation, and the unapproximated cancellation-free finite-angle Biot two-bar
truss), a 14-theorem pure Lean 4 Prelude companion, and bilingual (EN / es-MX tu-form) monograph data
for Informatico.ai ES.19 (/essays/buckling-imperfection-snap-through-sieve/).
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
from fractions import Fraction
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

CODE = "ES.19"
SLUG = "buckling-imperfection-snap-through-sieve"
PLATE_SLUG = "essay19"

_SUB_SUP_DIGITS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻₀₁₂₃₄₅₆₇₈₉", "0123456789-0123456789")
_NUM_RE = re.compile(r"(?<![A-Za-z])[-−]?\d+(?:,\d{3})*(?:\.\d+)?(?:[eE][-−+]?\d+)?")

_LEAN_SECONDS = [0.0]


def _reject_bool(val: object, name: str) -> None:
    """Reject Python bools (which subclass int) at every numeric solver entry point."""
    if isinstance(val, bool):
        raise TypeError(f"{name} must be numeric, not bool")


def _require_finite_float(val: object, name: str) -> float:
    """Reject bools and non-finite floats (NaN, +/-Inf)."""
    _reject_bool(val, name)
    fval = float(val)  # type: ignore[arg-type]
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be a finite real number")
    return fval


def _require_fraction(val: object, name: str) -> Fraction:
    """Reject bools and non-finite floats before converting to exact Fraction."""
    _reject_bool(val, name)
    if isinstance(val, float) and not math.isfinite(val):
        raise ValueError(f"{name} must be finite")
    return Fraction(val)  # type: ignore[arg-type]


def extract_number_tokens(text: str) -> list[str]:
    """Extract normalized numeric tokens from prose or table cells for bilingual parity checks."""
    norm = text.translate(_SUB_SUP_DIGITS).replace("−", "-")
    tokens: list[str] = []
    for match in _NUM_RE.finditer(norm):
        raw = match.group(0).replace(",", "")
        try:
            tokens.append(format(Decimal(raw).normalize(), "f"))
        except InvalidOperation:
            tokens.append(raw)
    return sorted(tokens)


# ---------------------------------------------------------------------------
# 1. Rational Euler Slenderness & Empirical Rankine-Gordon Kernel (Gate 1)
# ---------------------------------------------------------------------------

def evaluate_euler_rankine_column(
    k_factor: Fraction | int,
    length_ratio: Fraction | int,
    p_yield: Fraction | int = Fraction(1, 1),
    p_euler_ref: Fraction | int = Fraction(1, 1),
    load_floor: Fraction | int = Fraction(3, 5),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate exact rational Euler load ratio and empirical Rankine-Gordon harmonic bound.

    Assumes an ideal prismatic Euler-Bernoulli strut (elastic, no shear deformation, no eccentricity,
    no local plate/flange buckling). Rankine-Gordon P_RG = P_y * P_E / (P_y + P_E) is an empirical
    harmonic interpolation between squash load P_y and elastic Euler load P_E, not a bifurcation law.
    If planted_defect=True, replaces P_RG with naive min(P_y, P_E) and replaces inverse-square
    length scaling with linear 1 / (K * r_L).
    """
    fk = _require_fraction(k_factor, "k_factor")
    fr = _require_fraction(length_ratio, "length_ratio")
    fpy = _require_fraction(p_yield, "p_yield")
    fpe0 = _require_fraction(p_euler_ref, "p_euler_ref")
    ffloor = _require_fraction(load_floor, "load_floor")
    if fk <= 0 or fr <= 0 or fpy <= 0 or fpe0 <= 0:
        raise ValueError("k_factor, length_ratio, p_yield, and p_euler_ref must be strictly positive")
    if ffloor <= 0:
        raise ValueError("load_floor must be strictly positive")

    denom = (fk * fr) * (fk * fr)
    p_euler = fpe0 / denom
    p_rg = (fpy * p_euler) / (fpy + p_euler)
    p_naive_min = min(fpy, p_euler)
    p_linear_length = fpe0 / (fk * fr)

    if not (p_rg < fpy and p_rg < p_euler):
        raise RuntimeError("Rankine-Gordon harmonic ceiling identity violated")

    if planted_defect:
        reported = min(fpy, p_linear_length)
    else:
        reported = p_rg

    return {
        "k_factor": float(fk),
        "k_factor_exact": f"{fk.numerator}/{fk.denominator}",
        "length_ratio": float(fr),
        "p_euler": float(p_euler),
        "p_euler_exact": f"{p_euler.numerator}/{p_euler.denominator}",
        "p_rg": float(p_rg),
        "p_rg_exact": f"{p_rg.numerator}/{p_rg.denominator}",
        "p_naive_min": float(p_naive_min),
        "p_naive_min_exact": f"{p_naive_min.numerator}/{p_naive_min.denominator}",
        "naive_over_rg": float(p_naive_min / p_rg),
        "naive_over_rg_exact": f"{(p_naive_min / p_rg).numerator}/{(p_naive_min / p_rg).denominator}",
        "reported_load": float(reported),
        "floor_pass": reported >= ffloor,
    }


# ---------------------------------------------------------------------------
# 2. Rational Koiter Imperfection Knockdown & Pitchfork Kernels (Gate 2)
# ---------------------------------------------------------------------------

def evaluate_koiter_symmetric_param(
    w_c: Fraction | int,
    a_coeff: Fraction | int = Fraction(1, 1),
    load_floor: Fraction | int = Fraction(9, 10),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational point on the symmetric subcritical Koiter knockdown curve.

    Potential: V_sym(w) = (1/2)(1 - lam)w^2 - (a/4)w^4 - lam * xi * w  (a > 0).
    Fold conditions V'(w_c) = 0, V''(w_c) = 0 yield:
      lam_c = 1 - 3 * a * w_c^2,   xi = 2 * a * w_c^3 / lam_c,
      4 * (1 - lam_c)^3 = 27 * a * (lam_c * xi)^2.
    If planted_defect=True, substitutes naive linear knockdown lam_lin = max(0, 1 - xi).
    """
    fw = _require_fraction(w_c, "w_c")
    fa = _require_fraction(a_coeff, "a_coeff")
    ffloor = _require_fraction(load_floor, "load_floor")
    if fw <= 0 or fa <= 0:
        raise ValueError("w_c and a_coeff must be strictly positive")
    lam_c = Fraction(1, 1) - 3 * fa * fw * fw
    if lam_c <= 0:
        raise ValueError("3 * a_coeff * w_c^2 must be strictly less than 1 so lam_c > 0")
    if ffloor <= 0 or ffloor > 1:
        raise ValueError("load_floor must lie in (0, 1]")

    xi = (2 * fa * fw * fw * fw) / lam_c
    gap = 1 - lam_c
    lhs = 4 * gap * gap * gap
    rhs = 27 * fa * (lam_c * xi) * (lam_c * xi)
    if lhs != rhs:
        raise RuntimeError("Koiter symmetric fold polynomial identity mismatch")

    lam_linear = max(Fraction(0, 1), Fraction(1, 1) - xi)
    loss_ratio = gap / xi
    reported = lam_linear if planted_defect else lam_c
    return {
        "w_c": float(fw),
        "w_c_exact": f"{fw.numerator}/{fw.denominator}",
        "a_coeff": float(fa),
        "lam_c": float(lam_c),
        "lam_c_exact": f"{lam_c.numerator}/{lam_c.denominator}",
        "xi": float(xi),
        "xi_exact": f"{xi.numerator}/{xi.denominator}",
        "drop_exact": f"{gap.numerator}/{gap.denominator}",
        "lam_linear": float(lam_linear),
        "loss_over_linear": float(loss_ratio),
        "loss_over_linear_exact": f"{loss_ratio.numerator}/{loss_ratio.denominator}",
        "reported_lam": float(reported),
        "floor_pass": reported >= ffloor,
    }


def evaluate_koiter_asymmetric_param(
    w_c: Fraction | int,
    c3_coeff: Fraction | int = Fraction(1, 1),
    load_floor: Fraction | int = Fraction(9, 10),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational point on the asymmetric quadratic Koiter knockdown curve (softening xi > 0).

    Potential: V_asym(w) = (1/2)(1 - lam)w^2 - (c3/3)w^3 - lam * xi * w  (c3 > 0, xi > 0).
    Fold conditions V'(w_c) = 0, V''(w_c) = 0 yield:
      lam_c = 1 - 2 * c3 * w_c,   xi = c3 * w_c^2 / lam_c,
      (1 - lam_c)^2 = 4 * c3 * (lam_c * xi).
    Note: for xi < 0 in this 1D cubic potential, the branch stiffens monotonically with no fold.
    """
    fw = _require_fraction(w_c, "w_c")
    fc3 = _require_fraction(c3_coeff, "c3_coeff")
    ffloor = _require_fraction(load_floor, "load_floor")
    if fw <= 0 or fc3 <= 0:
        raise ValueError("w_c and c3_coeff must be strictly positive")
    lam_c = Fraction(1, 1) - 2 * fc3 * fw
    if lam_c <= 0:
        raise ValueError("2 * c3_coeff * w_c must be strictly less than 1 so lam_c > 0")
    if ffloor <= 0 or ffloor > 1:
        raise ValueError("load_floor must lie in (0, 1]")

    xi = (fc3 * fw * fw) / lam_c
    gap = 1 - lam_c
    if gap * gap != 4 * fc3 * (lam_c * xi):
        raise RuntimeError("Koiter asymmetric fold polynomial identity mismatch")

    lam_linear = max(Fraction(0, 1), Fraction(1, 1) - xi)
    loss_ratio = gap / xi
    reported = lam_linear if planted_defect else lam_c
    return {
        "w_c": float(fw),
        "w_c_exact": f"{fw.numerator}/{fw.denominator}",
        "c3_coeff": float(fc3),
        "lam_c": float(lam_c),
        "lam_c_exact": f"{lam_c.numerator}/{lam_c.denominator}",
        "xi": float(xi),
        "xi_exact": f"{xi.numerator}/{xi.denominator}",
        "drop_exact": f"{gap.numerator}/{gap.denominator}",
        "lam_linear": float(lam_linear),
        "loss_over_linear": float(loss_ratio),
        "loss_over_linear_exact": f"{loss_ratio.numerator}/{loss_ratio.denominator}",
        "reported_lam": float(reported),
        "floor_pass": reported >= ffloor,
    }


def solve_koiter_fold_2d_newton(
    kind: str,
    xi: float,
    coeff: float = 1.0,
) -> dict[str, float]:
    """Independent 2D Newton-Raphson solver on the fold system F(w, lam) = (V'(w, lam), V''(w, lam)) = 0.

    Achieves quadratic convergence (unlike degenerate 1D double-root Newton) and strictly brackets
    lam_c in (0, 1). Guards xi = 0 (exact bifurcation limit) and refuses xi < 0 for asymmetric folds
    where the 1D cubic potential has no fold point.
    """
    if kind not in ("symmetric", "asymmetric"):
        raise ValueError("kind must be 'symmetric' or 'asymmetric'")
    xi = _require_finite_float(xi, "xi")
    coeff = _require_finite_float(coeff, "coeff")
    if coeff <= 0.0:
        raise ValueError("coeff must be strictly positive")
    if kind == "asymmetric" and xi < 0.0:
        raise ValueError("Asymmetric 1D cubic potential has no fold for stiffening xi < 0")
    xi_abs = abs(xi)
    if xi_abs == 0.0:
        return {"w_c": 0.0, "lam_c": 1.0, "residual": 0.0}

    # Initial guess bracketed strictly inside (0, 1) from asymptotic scaling
    if kind == "symmetric":
        lam = max(0.05, min(0.98, 1.0 - 1.5 * (coeff * xi_abs * xi_abs) ** (1.0 / 3.0)))
        w = math.sqrt(max(1e-12, (1.0 - lam) / (3.0 * coeff)))
    else:
        lam = max(0.05, min(0.98, 1.0 - 2.0 * math.sqrt(coeff * xi_abs) + 2.0 * coeff * xi_abs))
        w = max(1e-10, (1.0 - lam) / (2.0 * coeff))

    for _ in range(60):
        if kind == "symmetric":
            f1 = (1.0 - lam) * w - coeff * w * w * w - lam * xi_abs
            f2 = (1.0 - lam) - 3.0 * coeff * w * w
            j11 = (1.0 - lam) - 3.0 * coeff * w * w
            j12 = -(w + xi_abs)
            j21 = -6.0 * coeff * w
            j22 = -1.0
        else:
            f1 = (1.0 - lam) * w - coeff * w * w - lam * xi_abs
            f2 = (1.0 - lam) - 2.0 * coeff * w
            j11 = (1.0 - lam) - 2.0 * coeff * w
            j12 = -(w + xi_abs)
            j21 = -2.0 * coeff
            j22 = -1.0

        det = j11 * j22 - j12 * j21
        if abs(det) < 1e-18:
            raise RuntimeError("Singular Jacobian in 2D Koiter fold Newton solver")
        dw = (f1 * j22 - j12 * f2) / det
        dl = (j11 * f2 - f1 * j21) / det
        w = max(1e-12, w - dw)
        lam = max(1e-12, min(1.0 - 1e-12, lam - dl))
        if max(abs(f1), abs(f2), abs(dw), abs(dl)) < 1e-14:
            break

    if kind == "symmetric":
        res = max(
            abs((1.0 - lam) * w - coeff * w * w * w - lam * xi_abs),
            abs((1.0 - lam) - 3.0 * coeff * w * w),
        )
    else:
        res = max(
            abs((1.0 - lam) * w - coeff * w * w - lam * xi_abs),
            abs((1.0 - lam) - 2.0 * coeff * w),
        )
    if not (math.isfinite(res) and res <= 1e-11):
        raise RuntimeError(f"2D Koiter fold Newton failed to converge: residual={res}")
    return {"w_c": w, "lam_c": lam, "residual": res}


def solve_koiter_fold_closed_form(
    kind: str,
    xi: float,
    coeff: float = 1.0,
) -> float:
    """Closed-form / bracketed-bisection reference for lam_c in (0, 1)."""
    if kind not in ("symmetric", "asymmetric"):
        raise ValueError("kind must be 'symmetric' or 'asymmetric'")
    xi = _require_finite_float(xi, "xi")
    coeff = _require_finite_float(coeff, "coeff")
    if coeff <= 0.0:
        raise ValueError("coeff must be strictly positive")
    if kind == "asymmetric" and xi < 0.0:
        raise ValueError("Asymmetric 1D cubic potential has no fold for xi < 0")
    xi_abs = abs(xi)
    if xi_abs == 0.0:
        return 1.0
    if kind == "asymmetric":
        # (1 - lam)^2 = 4*c3*xi*lam => lam^2 - 2*(1 + 2*c3*xi)*lam + 1 = 0
        b = 1.0 + 2.0 * coeff * xi_abs
        return b - math.sqrt(b * b - 1.0)
    # Symmetric: g(lam) = 4*(1 - lam)^3 - 27*a*(lam*xi)^2 is strictly decreasing on (0, 1)
    lo, hi = 0.0, 1.0
    for _ in range(90):
        mid = 0.5 * (lo + hi)
        val = 4.0 * (1.0 - mid) ** 3 - 27.0 * coeff * (mid * xi_abs) ** 2
        if val > 0.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# 3. Shallow Two-Bar von Mises Truss & Cancellation-Free Finite-Angle Biot Truss (Gate 3)
# ---------------------------------------------------------------------------

def evaluate_shallow_arch_point(u: Fraction | int) -> dict[str, object]:
    """Evaluate exact rational shallow two-bar von Mises truss energy, force, and stiffness at u in Q."""
    fu = _require_fraction(u, "u")
    q = fu * (fu - 1) * (fu - 2)
    dq = 3 * (fu - 1) * (fu - 1) - 1
    energy = (fu * fu * (fu - 2) * (fu - 2)) / 4
    return {
        "u": float(fu),
        "u_exact": f"{fu.numerator}/{fu.denominator}",
        "q": float(q),
        "q_exact": f"{q.numerator}/{q.denominator}",
        "stiffness": float(dq),
        "stiffness_exact": f"{dq.numerator}/{dq.denominator}",
        "energy": float(energy),
        "energy_exact": f"{energy.numerator}/{energy.denominator}",
        "stable": dq > 0,
    }


def evaluate_shallow_arch_snap_summary(
    q_load: Fraction | int = Fraction(2, 5),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate exact shallow-arch snap-through limit, landing jump, and 3/4 energy release.

    At q_load = 2/5 = 0.40: exact q_snap = 2/(3*sqrt(3)) ~ 0.38490 < 0.40, so the arch SNAPS.
    If planted_defect=True, uses naive initial tangent stiffness q_lin(u) = 2*u (predicting
    q_lin(1) = 2.0 > 0.40 and falsely reporting safe stability without snap-through).
    """
    fq = _require_fraction(q_load, "q_load")
    if fq < 0:
        raise ValueError("q_load must be non-negative")
    inv_sqrt3 = 1.0 / math.sqrt(3.0)
    u_star = 1.0 - inv_sqrt3
    u_land = 1.0 + 2.0 * inv_sqrt3
    q_snap = 2.0 / (3.0 * math.sqrt(3.0))
    jump_span = u_land - u_star  # sqrt(3)
    u_energy_star = Fraction(1, 9)
    u_energy_land = Fraction(1, 36)
    work_dead = Fraction(2, 3)
    delta_pi = work_dead + u_energy_star - u_energy_land
    if delta_pi != Fraction(3, 4):
        raise RuntimeError("Shallow arch snap energy identity mismatch")

    # Exact rational square comparison: q_load^2 < 4/27 <=> q_load < 2/(3*sqrt(3))
    exact_stable = (fq * fq) < Fraction(4, 27)
    naive_linear_cap = Fraction(2, 1)  # q_lin(1) = q'(0) * 1 = 2
    reported_stable = (fq < naive_linear_cap) if planted_defect else exact_stable

    return {
        "u_star": u_star,
        "u_land": u_land,
        "q_snap": q_snap,
        "q_snap_sq_exact": "4/27",
        "jump_span": jump_span,
        "u_energy_star_exact": "1/9",
        "u_energy_land_exact": "1/36",
        "work_dead_exact": "2/3",
        "delta_pi": float(delta_pi),
        "delta_pi_exact": f"{delta_pi.numerator}/{delta_pi.denominator}",
        "linear_cap_over_snap": 3.0 * math.sqrt(3.0),
        "q_load": float(fq),
        "exact_stable": exact_stable,
        "reported_stable": reported_stable,
    }


def solve_shallow_arch_quadrature_and_newton() -> dict[str, float]:
    """Independent 1D numerical solver: Newton on q'(u)=0, Newton on landing root,
    4000-step composite midpoint Riemann quadrature of DeltaPi = integral(q_snap - q(u)) du,
    and direct potential evaluation Pi(u_*) - Pi(u_land) (avoiding Simpson-on-cubic triviality).
    """
    # Find u_* in (0, 1) where q'(u) = 3(u-1)^2 - 1 = 0 via Newton
    u_s = 0.35
    for _ in range(30):
        g = 3.0 * (u_s - 1.0) ** 2 - 1.0
        dg = 6.0 * (u_s - 1.0)
        u_s -= g / dg
        if abs(g) < 1e-15:
            break
    q_s = u_s * (u_s - 1.0) * (u_s - 2.0)

    # Find landing root u_land > 2 where q(u) - q_s = 0 via Newton
    u_l = 2.3
    for _ in range(30):
        f = u_l * (u_l - 1.0) * (u_l - 2.0) - q_s
        df = 3.0 * (u_l - 1.0) ** 2 - 1.0
        u_l -= f / df
        if abs(f) < 1e-15:
            break

    # Independent composite midpoint/trapezoidal Riemann sum (not algebraically exact on cubics)
    n_steps = 4000
    h = (u_l - u_s) / n_steps
    area_mid = 0.0
    for i in range(n_steps):
        um = u_s + (i + 0.5) * h
        area_mid += (q_s - um * (um - 1.0) * (um - 2.0)) * h

    # Independent direct potential evaluation Pi(u_*) - Pi(u_land)
    pi_s = 0.25 * (u_s * (u_s - 2.0)) ** 2 - q_s * u_s
    pi_l = 0.25 * (u_l * (u_l - 2.0)) ** 2 - q_s * u_l
    delta_pi_direct = pi_s - pi_l

    return {
        "u_star": u_s,
        "q_snap": q_s,
        "u_land": u_l,
        "delta_pi_midpoint": area_mid,
        "delta_pi_direct": delta_pi_direct,
    }


def finite_angle_truss_load(u: float, theta0: float) -> float:
    """Exact unapproximated finite-angle Biot two-bar truss load normalized by E * A * theta0^3.

    Cancellation-free rationalized form:
      s0 = sqrt(1 + theta0^2),   su = sqrt(1 + theta0^2 * (1 - u)^2),
      q_exact(u; theta0) = 2 * u * (u - 1) * (u - 2) / (su * s0 * (s0 + su)).
    Assumes elastic axial deformation without Euler buckling of the individual bars.
    """
    u = _require_finite_float(u, "u")
    theta0 = _require_finite_float(theta0, "theta0")
    if theta0 <= 0.0:
        raise ValueError("theta0 must be strictly positive")
    s0 = math.hypot(1.0, theta0)
    su = math.hypot(1.0, theta0 * (1.0 - u))
    return (2.0 * u * (u - 1.0) * (u - 2.0)) / (su * s0 * (s0 + su))


def evaluate_finite_angle_truss_peak(theta0: float) -> dict[str, float]:
    """Closed-form and independent golden-section peak of the finite-angle Biot two-bar truss.

    Exact peak occurs at su = s0^(1/3), giving:
      u_star = 1 - sqrt(s0^(2/3) - 1) / theta0,
      q_max  = (2 / theta0^3) * (1 - s0^(-2/3))^(3/2).
    """
    theta0 = _require_finite_float(theta0, "theta0")
    if theta0 <= 0.0:
        raise ValueError("theta0 must be strictly positive")
    s0 = math.hypot(1.0, theta0)
    # Rationalize s0^(2/3) - 1 cleanly for small theta0 using expm1/log1p
    log_s0 = 0.5 * math.log1p(theta0 * theta0)
    term_pos = math.expm1((2.0 / 3.0) * log_s0)  # s0^(2/3) - 1 > 0
    term_neg = -math.expm1(-(2.0 / 3.0) * log_s0)  # 1 - s0^(-2/3) > 0
    u_star_exact = 1.0 - math.sqrt(term_pos) / theta0
    q_max_exact = (2.0 / (theta0 ** 3)) * (term_neg ** 1.5)
    q_at_u = finite_angle_truss_load(u_star_exact, theta0)

    # Independent golden-section search on (0, 1) to verify closed-form peak
    phi = 0.5 * (math.sqrt(5.0) - 1.0)
    a, b = 0.0, 1.0
    c = b - phi * (b - a)
    d = a + phi * (b - a)
    fc = finite_angle_truss_load(c, theta0)
    fd = finite_angle_truss_load(d, theta0)
    for _ in range(95):
        if fc < fd:
            a, c, fc = c, d, fd
            d = a + phi * (b - a)
            fd = finite_angle_truss_load(d, theta0)
        else:
            b, d, fd = d, c, fc
            c = b - phi * (b - a)
            fc = finite_angle_truss_load(c, theta0)
    u_gs = 0.5 * (a + b)
    q_gs = finite_angle_truss_load(u_gs, theta0)

    q_shallow = 2.0 / (3.0 * math.sqrt(3.0))
    rel_shift_pct = 100.0 * (q_max_exact - q_shallow) / q_shallow
    return {
        "theta0": theta0,
        "u_star_exact": u_star_exact,
        "q_max_exact": q_max_exact,
        "q_eval_at_u_star": q_at_u,
        "u_star_golden": u_gs,
        "q_max_golden": q_gs,
        "rel_shift_pct": rel_shift_pct,
    }


# ---------------------------------------------------------------------------
# 4. Pure Lean 4.37.1 Prelude Audit Helper
# ---------------------------------------------------------------------------

def _strip_lean_comments(src: str) -> str:
    out = re.sub(r"/-.*?-/", "", src, flags=re.S)
    return re.sub(r"--.*?$", "", out, flags=re.M)


def _filter_elan_shim_output(text: str) -> str:
    """Drop only standalone elan release-check advisory lines; keep all Lean compiler diagnostics."""
    kept: list[str] = []
    for line in (text or "").splitlines():
        if re.fullmatch(
            r"\s*warning:\s+failed to query latest release,\s+using existing version '[^']+'\s*",
            line,
        ):
            continue
        if line.strip():
            kept.append(line)
    return "\n".join(kept)


def audit_lean_companion(lean_path: Path) -> dict[str, object]:
    """Audit BucklingSnapSieve.lean for zero imports, zero sorry/axiom, >= 14 theorems, and clean compile."""
    if not lean_path.is_file():
        raise FileNotFoundError(f"Missing Lean 4 companion: {lean_path}")
    raw = lean_path.read_text(encoding="utf-8")
    code = _strip_lean_comments(raw)
    if re.search(r"^\s*import\s+", code, flags=re.M):
        raise AssertionError("BucklingSnapSieve.lean must have zero external imports (pure Prelude)")
    if re.search(r"\b(sorry|sorryAx|admit|axiom)\b", code):
        raise AssertionError("Forbidden sorry/sorryAx/admit/axiom found in BucklingSnapSieve.lean")
    theorems = re.findall(r"(?m)^\s*theorem\s+(\w+)", code)
    if len(theorems) < 14:
        raise AssertionError(f"Expected >= 14 public theorems in BucklingSnapSieve.lean, found {len(theorems)}")

    lean_bin = shutil.which("lean")
    compiled = False
    lean_version = "unavailable"
    if lean_bin:
        t0 = time.perf_counter()
        ver = subprocess.run([lean_bin, "--version"], capture_output=True, text=True, encoding="utf-8", timeout=20)
        lean_version = (ver.stdout or ver.stderr).strip().splitlines()[0] if (ver.stdout or ver.stderr) else "unknown"
        with tempfile.TemporaryDirectory() as tmpdir:
            olean_out = Path(tmpdir) / "BucklingSnapSieve.olean"
            res = subprocess.run(
                [lean_bin, "-o", str(olean_out), lean_path.name],
                cwd=str(lean_path.parent),
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=60,
            )
        _LEAN_SECONDS[0] = round(time.perf_counter() - t0, 4)
        stderr_clean = _filter_elan_shim_output(res.stderr)
        stdout_clean = _filter_elan_shim_output(res.stdout)
        if res.returncode != 0:
            raise AssertionError(f"Lean compile failed (rc={res.returncode}): {stdout_clean}\n{stderr_clean}")
        if stderr_clean or stdout_clean:
            raise AssertionError(f"Lean compiler emitted warnings: {stdout_clean}\n{stderr_clean}")
        compiled = True

    return {
        "lean_path": str(lean_path),
        "theorem_count": len(theorems),
        "theorems": theorems,
        "compiled": compiled,
        "lean_version": lean_version,
        "lean_seconds": _LEAN_SECONDS[0],
    }


# ---------------------------------------------------------------------------
# 5. Bilingual Essay Data Dictionary (EN + Mexico City es-MX tu-form)
# ---------------------------------------------------------------------------

ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_buckling_snap.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-23",
    "published": "2026-12-23",
    "instrument": {"kind": "buckling_snap_sieve"},
    "instrument_kind": "buckling_snap_sieve",
    "kicker_en": "Cross-Scale Essay · ES.19 · Movement VII · Buckling, Imperfection Knockdown & Snap-Through Sieves",
    "kicker_es": "Ensayo entre Escalas · ES.19 · Movimiento VII · Pandeo, Imperfecciones y Chasquido Súbito",
    "reading_time_en": "14 min read",
    "reading_time_es": "14 min de lectura",
    "seo": (
        "Buckling, Imperfection Knockdown & Snap-Through",
        "Why doubling length cuts Euler buckling to 1/4, tiny flaws knock down subcritical shells, and shallow arches snap with 3/4 energy release.",
        "Pandeo, Imperfecciones y Chasquido Súbito",
        "Por qué duplicar el largo reduce el pandeo a 1/4, pequeñas fallas abaten cascarones subcríticos y un arco somero salta liberando 3/4 de energía.",
    ),
    "title_en": "Why Slender Things Snap Before They Break: Buckling, Imperfection Knockdown, and Snap-Through Sieves",
    "title_es": "Por Qué Lo Esbelto Salta Antes de Romperse: Pandeo, Imperfecciones y Cribas de Chasquido Súbito",
    "standfirst_en": (
        "Double the length of a slender elastic column and its buckling load does not drop in half—it falls to 1/4. "
        "Add a 1.25% geometric flaw to an asymmetric subcritical shell model and its limit load drops by 20%, sixteen "
        "times steeper than a linear rule predicts. Press a shallow two-bar arch past 42.26% of its height and it "
        "snaps violently across to an inverted equilibrium, releasing exactly 3/4 of a dimensionless energy unit. "
        "Using rational algebra, a 2D fold-system Newton solver, a cancellation-free finite-angle truss model, and 14 "
        "pure Lean 4 Prelude theorems, this essay maps three geometric stability sieves that fail long before material breaks."
    ),
    "standfirst_es": (
        "Duplica el largo de una columna elástica esbelta y su carga de pandeo no cae a la mitad: baja a 1/4. Agrega "
        "una imperfección geométrica de 1.25% en un modelo subcrítico asimétrico y su carga límite cae 20%, dieciséis "
        "veces más rápido que una regla lineal. Empuja un arco somero de dos barras más allá de 42.26% de su altura "
        "y salta de golpe a una forma invertida, liberando exactamente 3/4 de unidad de energía adimensional. Con "
        "álgebra racional, un solucionador de Newton 2D en el pliegue, una armadura exacta de ángulo finito y 14 "
        "teoremas en Lean 4 Prelude, este ensayo traza tres cribas de estabilidad geométrica que ceden antes de que el material se rompa."
    ),
    "card_dek_en": (
        "Euler 16× boundary span, empirical Rankine–Gordon interaction, Koiter 2/3- and 1/2-power knockdowns, and "
        "shallow-arch snap-through (ΔΠ = 3/4) checked by finite-angle truss geometry, 2D Newton, and 14 Lean 4 theorems."
    ),
    "card_dek_es": (
        "Rango 16× de apoyos de Euler, interacción de Rankine–Gordon, abatimientos de Koiter (2/3 y 1/2) y chasquido "
        "de arco somero (ΔΠ = 3/4) verificados con armadura de ángulo finito, Newton 2D y 14 teoremas en Lean 4."
    ),
    "plate_caption_en": (
        "Plate ES.19 (zero-text Okabe–Ito triptych). Left: Euler elastic capacity P_E = 1/(K r_L)² and empirical "
        "Rankine–Gordon curve P_RG across clamped (K = 1/2), pinned (K = 1), and cantilever (K = 2) supports. Right "
        "top: Koiter symmetric (2/3-power) and asymmetric (1/2-power) imperfection knockdowns plunging sharply below "
        "linear 1 − ξ. Right bottom: shallow two-bar truss load q(u) = u(u − 1)(u − 2) snapping from u_* = 1 − 1/√3 "
        "to u_land = 1 + 2/√3 with shaded kinetic energy release ΔΠ = 3/4."
    ),
    "plate_caption_es": (
        "Lámina ES.19 (tríptico Okabe–Ito sin texto). Izquierda: capacidad elástica de Euler P_E = 1/(K r_L)² y curva "
        "empírica de Rankine–Gordon P_RG para apoyos empotrados (K = 1/2), articulados (K = 1) y en voladizo (K = 2). "
        "Derecha arriba: abatimientos de Koiter simétrico (potencia 2/3) y asimétrico (potencia 1/2) cayendo muy por "
        "debajo de la línea 1 − ξ. Derecha abajo: carga del arco somero q(u) = u(u − 1)(u − 2) saltando de u_* = 1 − 1/√3 "
        "a u_land = 1 + 2/√3 con liberación sombreada de energía ΔΠ = 3/4."
    ),
    "predict": {
        "question_en": (
            "Before scrolling: suppose a slender bar's material crush strength P_y and its Euler buckling load P_E are "
            "both equal to 1. Under the empirical Rankine–Gordon interaction rule 1/P_RG = 1/P_y + 1/P_E, what load "
            "does the blended curve predict?"
        ),
        "question_es": (
            "Antes de bajar: supón que la resistencia al aplastamiento P_y de una barra esbelta y su carga de pandeo "
            "de Euler P_E valen ambas 1. Bajo la regla empírica de interacción de Rankine–Gordon 1/P_RG = 1/P_y + 1/P_E, "
            "¿qué carga predice la curva combinada?"
        ),
        "choices": [
            {
                "id": "a",
                "en": "1.0, because both individual limits equal 1 and min(P_y, P_E) = 1.",
                "es": "1.0, porque ambos límites individuales valen 1 y min(P_y, P_E) = 1.",
            },
            {
                "id": "b",
                "en": "0.5 (1/2), because reciprocals add: 1/P_RG = 1/1 + 1/1 = 2, cutting the crossover cap in half.",
                "es": "0.5 (1/2), porque se suman los recíprocos: 1/P_RG = 1/1 + 1/1 = 2, reduciendo el cruce a la mitad.",
            },
            {
                "id": "c",
                "en": "0.75 (3/4), halfway between the elastic branch and material crush.",
                "es": "0.75 (3/4), a medio camino entre la rama elástica y el aplastamiento del material.",
            },
        ],
        "answer": "b",
        "explain_en": (
            "Adding reciprocals gives P_RG = (P_y P_E) / (P_y + P_E). When P_y = P_E = 1, P_RG = 1/2 = 0.50—strictly "
            "half of naive min(P_y, P_E) = 1. Checking crush strength and Euler buckling separately without interaction "
            "overstates this empirical blended cap by a factor of 2 right at the crossover."
        ),
        "explain_es": (
            "Sumar recíprocos da P_RG = (P_y P_E) / (P_y + P_E). Cuando P_y = P_E = 1, P_RG = 1/2 = 0.50, justo la "
            "mitad del mínimo ingenuo min(P_y, P_E) = 1. Revisar aplastamiento y pandeo por separado sin interacción "
            "sobrestima este límite empírico por un factor de 2 justo en el cruce."
        ),
    },
    "sections": [
        {
            "id": "sec-question",
            "short_en": "I · Question",
            "short_es": "I · Pregunta",
            "h2_en": "I. When Geometry Gives Way Before the Material Ever Crushes",
            "h2_es": "I. Cuándo la Geometría Cede Antes de Que el Material Se Aplaste",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Push straight down on a plastic ruler standing on end and it bows sideways while the plastic "
                        "stays completely intact. Nothing tore or melted; instead, bending became cheaper in energy "
                        "than staying compressed in a straight line. Linear strength thinking expects load capacity to "
                        "shrink smoothly with length and gently with small dents. Elastic stability breaks that "
                        "intuition three ways at once: doubling length quarters buckling load, tiny geometric flaws "
                        "slash thin-shell capacity by steep fractional powers, and shallow arches snap violently "
                        "across a dead-load cliff before they ever reach flat."
                    ),
                    "es": (
                        "Empuja hacia abajo una regla de plástico parada sobre la mesa y verás cómo se arquea hacia un "
                        "lado mientras el plástico sigue intacto. Nada se rompió ni se fundió: simplemente doblarse "
                        "costó menos energía que seguir comprimida en línea recta. La intuición lineal espera que la "
                        "capacidad baje poco a poco con el largo y apenas cambie con abolladuras diminutas. La "
                        "estabilidad elástica rompe esa intuición de tres formas a la vez: duplicar el largo reduce la "
                        "carga a la cuarta parte, defectos minúsculos abaten cascarones con potencias fraccionarias "
                        "bruscas y los arcos someros saltan de golpe antes siquiera de quedar planos."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In Plain Words · Explanation, Not a Structural Design Method",
                    "kicker_es": "En Palabras Simples · Explicación, No Método de Diseño Estructural",
                    "paras": [
                        (
                            "In plain words: a slender piece carrying compression lives under two competing budgets. "
                            "One is material strength—how much stress the solid can endure before yielding or crushing. "
                            "The other is geometric stiffness—how strongly its shape resists tipping into a sideways "
                            "or inward fold. Whenever geometry runs out of stiffness first, capacity drops with the "
                            "square of length, becomes hyper-sensitive to tiny dents in curved shells, and can jump "
                            "suddenly from one shape to an inverted one with a burst of released energy.",
                            "En palabras simples: una pieza esbelta en compresión vive bajo dos presupuestos distintos. "
                            "Uno es la resistencia del material, es decir cuánto esfuerzo aguanta antes de fluir o "
                            "aplastarse. El otro es la rigidez geométrica: qué tanto se opone su forma a doblarse hacia "
                            "un lado o hundirse hacia adentro. Cuando la geometría se queda sin rigidez primero, la "
                            "capacidad cae con el cuadrado del largo, se vuelve ultrasensible a abolladuras pequeñas "
                            "en cascarones curvos y puede saltar de golpe a una forma invertida liberando energía.",
                        ),
                        (
                            "Safety and scope boundary: this essay is an idealized mathematical explanation of "
                            "classical elastic stability normal forms, not a structural design method or building-code "
                            "calculation. None of its dimensionless loads, slenderness ratios, Koiter imperfection "
                            "numbers, or two-bar truss curves may be used on any real column, arch, dome, shell, "
                            "bridge, or load-bearing structure.",
                            "Límite de seguridad y alcance: este ensayo es una explicación matemática idealizada de "
                            "formas normales clásicas de estabilidad elástica, no un método de diseño estructural ni "
                            "un cálculo de reglamento. Ninguna de sus cargas adimensionales, razones de esbeltez, "
                            "imperfecciones de Koiter ni curvas de armadura puede usarse en una columna, arco, domo, "
                            "cascarón, puente o estructura real.",
                        ),
                    ],
                },
                {
                    "type": "analogy",
                    "kicker_en": "Everyday Analogy · Standing on an Empty Aluminum Soda Can",
                    "kicker_es": "Analogía Cotidiana · Pararte Sobre Una Lata Vacía de Refresco",
                    "title_en": "One upright can holds your weight—until a single fingertip dimple collapses it",
                    "title_es": "Una lata recta aguanta tu peso hasta que un toque con la yema la colapsa",
                    "paras": [
                        (
                            "Stand an undamaged empty aluminum soda can flat on the floor and balance gently on top: "
                            "its thin circular wall distributes the push evenly and holds far more weight than you "
                            "expect. Now have a friend tap one tiny inward dimple into the side wall with a fingertip "
                            "while you stand there—the whole cylinder crumples in a heartbeat. Flip a curved can bottom "
                            "or plastic snap-dome lid and press its center down: it pushes back at first, then hits a "
                            "tipping point before going flat and snaps inside-out with an audible pop.",
                            "Pon una lata vacía e intacta de refresco sobre el piso y reparte tu peso suavemente "
                            "encima: su pared cilíndrica delgada reparte el empuje y aguanta mucho más de lo que "
                            "imaginas. Ahora pide que alguien toque el costado con la yema del dedo para marcar una "
                            "abolladura diminuta mientras sigues arriba: el cilindro entero se arruga al instante. "
                            "Presiona el fondo curvo de una tapa o domo plástico hacia adentro: al principio resiste, "
                            "luego alcanza un punto límite antes de aplanarse y salta al revés con un chasquido.",
                        ),
                        (
                            "Where the picture stops: real aluminum cans dent into multi-lobe diamond buckles, fold "
                            "plastically with permanent creases, and carry factory residual stresses that single-mode "
                            "elastic potentials omit. The three sieves below isolate strictly idealized elastic "
                            "geometry—classical textbook Euler, empirical Rankine–Gordon, Koiter normal-form, and "
                            "two-bar von Mises truss models.",
                            "Dónde se detiene la analogía: una lata real se abolla en diamantes multilobulares, cede "
                            "plásticamente con pliegues permanentes y trae esfuerzos residuales de fábrica que un "
                            "potencial elástico de un solo modo omite. Las tres cribas siguientes aíslan solo "
                            "geometría elástica idealizada: modelos clásicos de texto de Euler, la regla empírica de "
                            "Rankine–Gordon, formas normales de Koiter y la armadura de dos barras de von Mises.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "sec-euler-rankine",
            "short_en": "II · Slenderness",
            "short_es": "II · Esbeltez",
            "h2_en": "II. Gate 1: Euler Inverse-Square Slenderness, 16× Support Span, and Empirical Rankine–Gordon",
            "h2_es": "II. Compuerta 1: Esbeltez Inversa al Cuadrado de Euler, Rango 16× y Rankine–Gordon Empírico",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "In classical textbook Euler–Bernoulli theory for an ideal prismatic, linear-elastic strut "
                        "(neglecting shear deformation, load eccentricity, and local wall buckling), the elastic "
                        "critical load scales inversely with the square of effective length K L: P_E = π² E I / (K L)². "
                        "Measured relative to a reference pinned–pinned strut (K = 1, r_L = L / L₀ = 1), the "
                        "dimensionless elastic ratio is P_E / P_{E,0} = 1 / (K r_L)². Two rational laws follow at "
                        "once. Doubling length (r_L = 2) cuts P_E to 1/4, not 1/2. And changing only end restraint on "
                        "the very same bar—from clamped–clamped (K = 1/2, P_E = 4) to free cantilever (K = 2, "
                        "P_E = 1/4)—spans an exact factor of 16 (exact rational K values omit the irrational "
                        "clamped–pinned root K ≈ 0.699)."
                    ),
                    "es": (
                        "En la teoría clásica de texto de Euler–Bernoulli para una barra prismática elástica lineal "
                        "ideal (sin deformación por cortante, excentricidad ni pandeo local), la carga crítica "
                        "elástica cae con el cuadrado del largo efectivo K L: P_E = π² E I / (K L)². Frente a una "
                        "barra articulada de referencia (K = 1, r_L = L / L₀ = 1), la razón adimensional es "
                        "P_E / P_{E,0} = 1 / (K r_L)². Dos leyes racionales brotan de inmediato. Duplicar el largo "
                        "(r_L = 2) baja P_E a 1/4, no a 1/2. Y cambiar solo los apoyos de la misma barra —de "
                        "empotrada–empotrada (K = 1/2, P_E = 4) a voladizo libre (K = 2, P_E = 1/4)— recorre un "
                        "factor exacto de 16 (los valores racionales omiten la raíz irracional empotrada–articulada K ≈ 0.699)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 1 · Euler Effective-Length Scaling & Empirical Rankine–Gordon Harmonic Bound",
                    "label_es": "Compuerta 1 · Escala de Largo Efectivo de Euler y Cota Empírica de Rankine–Gordon",
                    "formula": "P_E / P_{E,0} = 1 / (K r_L)²   |   1 / P_RG = 1 / P_y + 1 / P_E   ⟺   P_RG = P_y P_E / (P_y + P_E)",
                    "note_en": (
                        "Rankine–Gordon is an empirical harmonic interpolation blending material squash load P_y and "
                        "elastic Euler load P_E—not a bifurcation theorem. For all P_y, P_E > 0, P_RG stays strictly "
                        "below both P_y and P_E, and at the crossover P_E = P_y it drops to P_RG = (1/2) P_y—half the "
                        "naive min(P_y, P_E) cap. Verified in Lean 4 Theorems 1–4."
                    ),
                    "note_es": (
                        "Rankine–Gordon es una interpolación armónica empírica entre la carga de aplastamiento P_y "
                        "y la carga elástica de Euler P_E, no un teorema de bifurcación. Para todo P_y, P_E > 0, "
                        "P_RG queda estrictamente debajo de P_y y P_E, y en el cruce P_E = P_y baja a P_RG = (1/2) P_y, "
                        "la mitad del tope ingenuo min(P_y, P_E). Verificado en los Teoremas 1–4 de Lean 4."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Normalize squash load P_y = 1 and reference pinned Euler load P_{E,0} = 1. A clamped–clamped "
                        "strut (K = 1/2, r_L = 1) has P_E = 4 and empirical P_RG = 4/5 = 0.8000, compared with naive "
                        "min(1, 4) = 1.0000 (1.25× higher). A pinned–pinned strut (K = 1, r_L = 1) sits right on the "
                        "crossover P_E = 1, giving P_RG = 1/2 = 0.5000—failing an illustrative 0.60 load floor that "
                        "naive min(1, 1) = 1.0000 falsely clears by 2.00× (our Gate 1 planted defect). Doubling length "
                        "(K = 1, r_L = 2) or freeing one end (K = 2, r_L = 1) cuts P_E to 1/4 = 0.2500 and P_RG to "
                        "1/5 = 0.2000; doubling a cantilever (K = 2, r_L = 2) plunges P_E to 1/16 = 0.0625 and P_RG "
                        "to 1/17 ≈ 0.0588."
                    ),
                    "es": (
                        "Normaliza el aplastamiento P_y = 1 y la carga de Euler articulada de referencia P_{E,0} = 1. "
                        "Una barra empotrada–empotrada (K = 1/2, r_L = 1) tiene P_E = 4 y P_RG empírica = 4/5 = 0.8000, "
                        "frente al mínimo ingenuo min(1, 4) = 1.0000 (1.25× mayor). Una barra articulada (K = 1, "
                        "r_L = 1) cae justo en el cruce P_E = 1, dando P_RG = 1/2 = 0.5000 y fallando un piso "
                        "ilustrativo de 0.60 que min(1, 1) = 1.0000 aprueba falsamente por 2.00× (el defecto plantado "
                        "de la Compuerta 1). Duplicar el largo (K = 1, r_L = 2) o liberar un extremo (K = 2, r_L = 1) "
                        "reduce P_E a 1/4 = 0.2500 y P_RG a 1/5 = 0.2000; duplicar un voladizo (K = 2, r_L = 2) "
                        "desploma P_E a 1/16 = 0.0625 y P_RG a 1/17 ≈ 0.0588."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 1 · Dimensionless Euler Capacity & Empirical Rankine–Gordon Bound at P_y = P_{E,0} = 1 (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 1 · Capacidad Adimensional de Euler y Cota Empírica Rankine–Gordon con P_y = P_{E,0} = 1 (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Support K & length r_L", "Exact P_E", "Exact P_RG", "Naive min(1, P_E)", "Naive / P_RG", "Floor P ≥ 0.60"],
                    "headers_es": ["Apoyo K y largo r_L", "P_E exacto", "P_RG exacto", "Ingenuo min(1, P_E)", "Ingenuo / P_RG", "Piso P ≥ 0.60"],
                    "rows": [
                        [("K = 1/2, r_L = 1 (clamped–clamped)", "K = 1/2, r_L = 1 (empotrada)"), ("4/1 (4.0000)", "4/1 (4.0000)"), ("4/5 (0.8000)", "4/5 (0.8000)"), ("1/1 (1.0000)", "1/1 (1.0000)"), ("5/4 (1.25×)", "5/4 (1.25×)"), ("PASS · Yield-limited", "PASA · Límite por fluencia")],
                        [("K = 1, r_L = 1 (pinned–pinned)", "K = 1, r_L = 1 (articulada)"), ("1/1 (1.0000)", "1/1 (1.0000)"), ("1/2 (0.5000)", "1/2 (0.5000)"), ("1/1 (1.0000)", "1/1 (1.0000)"), ("2/1 (2.00×)", "2/1 (2.00×)"), ("FAIL · 2× crossover trap", "FALLA · Trampa 2× en cruce")],
                        [("K = 1, r_L = 2 (doubled length)", "K = 1, r_L = 2 (doble largo)"), ("1/4 (0.2500)", "1/4 (0.2500)"), ("1/5 (0.2000)", "1/5 (0.2000)"), ("1/4 (0.2500)", "1/4 (0.2500)"), ("5/4 (1.25×)", "5/4 (1.25×)"), ("FAIL · Quartered by 2L", "FALLA · Cuarto al duplicar 2L")],
                        [("K = 2, r_L = 1 (free cantilever)", "K = 2, r_L = 1 (voladizo libre)"), ("1/4 (0.2500)", "1/4 (0.2500)"), ("1/5 (0.2000)", "1/5 (0.2000)"), ("1/4 (0.2500)", "1/4 (0.2500)"), ("5/4 (1.25×)", "5/4 (1.25×)"), ("FAIL · 16× below K = 1/2", "FALLA · 16× debajo de K = 1/2")],
                        [("K = 2, r_L = 2 (2L cantilever)", "K = 2, r_L = 2 (voladizo 2L)"), ("1/16 (0.0625)", "1/16 (0.0625)"), ("1/17 (0.0588)", "1/17 (0.0588)"), ("1/16 (0.0625)", "1/16 (0.0625)"), ("17/16 (1.06×)", "17/16 (1.06×)"), ("FAIL · Deep slender regime", "FALLA · Régimen muy esbelto")],
                    ],
                },
            ],
        },
        {
            "id": "sec-koiter",
            "short_en": "III · Imperfections",
            "short_es": "III · Imperfecciones",
            "h2_en": "III. Gate 2: Supercritical vs. Subcritical Pitchforks and Koiter Imperfection Knockdowns",
            "h2_es": "III. Compuerta 2: Tridente Supercrítico vs. Subcrítico y Abatimientos de Koiter",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Not all bifurcations behave like an ideal ruler. In classical single-mode Koiter normal-form "
                        "theory for dimensionless deflection w, load ratio λ = P / P_c, and imperfection amplitude ξ, "
                        "a supercritical pitchfork V_sup(w) = (1/2)(1 − λ)w² + (b/4)w⁴ (b > 0) stiffens after "
                        "buckling: along its buckled branch λ − 1 = b w², curvature V_sup''(w) = 2 b w² > 0 stays "
                        "strictly positive with zero fold knockdown. Flip the quartic sign to subcritical "
                        "V_sym(w) = (1/2)(1 − λ)w² − (a/4)w⁴ − λ ξ w (a > 0), or add a softening cubic term "
                        "V_asym(w) = (1/2)(1 − λ)w² − (c₃/3)w³ − λ ξ w (c₃ > 0, softening direction ξ > 0), and "
                        "equilibrium folds backward before λ = 1 is ever reached."
                    ),
                    "es": (
                        "No toda bifurcación se comporta como una regla ideal. En la teoría clásica de formas "
                        "normales de Koiter de un solo modo para deflexión adimensional w, razón de carga λ = P / P_c "
                        "y amplitud de imperfección ξ, un tridente supercrítico V_sup(w) = (1/2)(1 − λ)w² + (b/4)w⁴ "
                        "(b > 0) se rigidiza tras pandear: sobre la rama pandeada λ − 1 = b w², la curvatura "
                        "V_sup''(w) = 2 b w² > 0 sigue positiva sin abatimiento por pliegue. Cambia el signo cuártico "
                        "a subcrítico V_sym(w) = (1/2)(1 − λ)w² − (a/4)w⁴ − λ ξ w (a > 0), o suma un término cúbico "
                        "V_asym(w) = (1/2)(1 − λ)w² − (c₃/3)w³ − λ ξ w (c₃ > 0, dirección de ablandamiento ξ > 0), "
                        "y el equilibrio se pliega hacia atrás antes de llegar siquiera a λ = 1."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 2 · Symmetric (2/3-Power) & Asymmetric (1/2-Power, ξ > 0) Koiter Fold Laws",
                    "label_es": "Compuerta 2 · Leyes de Pliegue de Koiter Simétrica (Potencia 2/3) y Asimétrica (1/2, ξ > 0)",
                    "formula": "4 (1 − λ_c)³ = 27 a (λ_c ξ)²   |   (1 − λ_c)² = 4 c₃ (λ_c ξ)  (ξ > 0)",
                    "note_en": (
                        "Eliminating fold deflection w_c from V'(w_c) = 0 and V''(w_c) = 0 gives exact rational "
                        "parameterizations for any rational w_c > 0: symmetric λ_c = 1 − 3 a w_c², ξ = 2 a w_c³ / λ_c; "
                        "asymmetric λ_c = 1 − 2 c₃ w_c, ξ = c₃ w_c² / λ_c. In the 1D cubic potential, ξ < 0 stiffens "
                        "with no fold; real 3D bumpy shells still buckle via multi-mode instability (Abbasi et al. 2023). "
                        "Verified in Lean 4 Theorems 5–9."
                    ),
                    "note_es": (
                        "Eliminar la deflexión de pliegue w_c de V'(w_c) = 0 y V''(w_c) = 0 da parametrizaciones "
                        "racionales exactas para todo w_c > 0 racional: simétrica λ_c = 1 − 3 a w_c², ξ = 2 a w_c³ / λ_c; "
                        "asimétrica λ_c = 1 − 2 c₃ w_c, ξ = c₃ w_c² / λ_c. En el potencial cúbico 1D, ξ < 0 se rigidiza "
                        "sin pliegue; los cascarones reales 3D con protuberancias aún pandean por inestabilidad "
                        "multimodal (Abbasi et al. 2023). Verificado en los Teoremas 5–9 de Lean 4."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Because fractional powers (ξ^(2/3) and ξ^(1/2)) have infinite slope at ξ = 0, tiny flaws "
                        "carve out outsized slices of capacity. At a = 1 in the symmetric subcritical model, a flaw "
                        "of ξ = 1/99 ≈ 1.01% drops the limit load to λ_c = 11/12 ≈ 0.9167—an 8.33% loss, 8.25× steeper "
                        "than naive linear 1 − ξ. At ξ = 1/26 ≈ 3.85%, capacity falls to λ_c = 13/16 = 0.8125 (failing "
                        "an illustrative 0.90 floor that naive 1 − ξ ≈ 0.9615 falsely passes—our Gate 2 planted "
                        "defect). At ξ = 1/9 ≈ 11.11%, a full 1/3 of capacity vanishes (λ_c = 2/3). In the asymmetric "
                        "softening model (c₃ = 1, ξ > 0), just ξ = 1/80 = 1.25% slices capacity to λ_c = 4/5 = 0.8000 "
                        "(a 20% drop—16× steeper than linear!), and ξ = 1/8 = 12.50% halves load capacity to λ_c = 1/2. "
                        "Our independent 2D fold-system Newton solver matches every rational witness to within 10⁻¹²."
                    ),
                    "es": (
                        "Como las potencias fraccionarias (ξ^(2/3) y ξ^(1/2)) tienen pendiente infinita en ξ = 0, "
                        "fallas mínimas arrancan tajadas enormes de capacidad. Con a = 1 en el modelo subcrítico "
                        "simétrico, una imperfección ξ = 1/99 ≈ 1.01% baja la carga límite a λ_c = 11/12 ≈ 0.9167: "
                        "una pérdida de 8.33%, 8.25× más abrupta que la regla lineal 1 − ξ. En ξ = 1/26 ≈ 3.85%, la "
                        "capacidad cae a λ_c = 13/16 = 0.8125 (fallando un piso ilustrativo de 0.90 que 1 − ξ ≈ 0.9615 "
                        "aprueba falsamente: defecto plantado de la Compuerta 2). En ξ = 1/9 ≈ 11.11%, desaparece 1/3 "
                        "de la capacidad (λ_c = 2/3). En el modelo asimétrico (c₃ = 1, ξ > 0), apenas ξ = 1/80 = 1.25% "
                        "corta la capacidad a λ_c = 4/5 = 0.8000 (caída de 20%, 16× mayor que la lineal) y "
                        "ξ = 1/8 = 12.50% la reduce a la mitad (λ_c = 1/2). Nuestro solucionador independiente de "
                        "Newton 2D en el pliegue coincide con cada punto racional dentro de 10⁻¹²."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 2 · Exact Rational Koiter Fold Points (a = 1 Symmetric & c₃ = 1 Asymmetric, ξ > 0) vs. 2D Fold Newton (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 2 · Puntos Racionales Exactos de Koiter (a = 1 Simétrico y c₃ = 1 Asimétrico, ξ > 0) vs. Newton 2D (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Mode & fold w_c", "Imperfection ξ", "Exact λ_c", "2D Newton λ_c", "Drop (1 − λ_c) / ξ", "Floor λ_c ≥ 0.90"],
                    "headers_es": ["Modo y pliegue w_c", "Imperfección ξ", "λ_c exacto", "λ_c Newton 2D", "Caída (1 − λ_c) / ξ", "Piso λ_c ≥ 0.90"],
                    "rows": [
                        [("Sym w_c = 1/6", "Sim w_c = 1/6"), ("1/99 (1.01%)", "1/99 (1.01%)"), ("11/12 (0.9167)", "11/12 (0.9167)"), ("0.9167", "0.9167"), ("33/4 (8.25×)", "33/4 (8.25×)"), ("PASS · 8.33% drop", "PASA · Caída 8.33%")],
                        [("Sym w_c = 1/4", "Sim w_c = 1/4"), ("1/26 (3.85%)", "1/26 (3.85%)"), ("13/16 (0.8125)", "13/16 (0.8125)"), ("0.8125", "0.8125"), ("39/8 (4.88×)", "39/8 (4.88×)"), ("FAIL · 18.75% drop", "FALLA · Caída 18.75%")],
                        [("Sym w_c = 1/3", "Sim w_c = 1/3"), ("1/9 (11.11%)", "1/9 (11.11%)"), ("2/3 (0.6667)", "2/3 (0.6667)"), ("0.6667", "0.6667"), ("3/1 (3.00×)", "3/1 (3.00×)"), ("FAIL · 33.33% drop", "FALLA · Caída 33.33%")],
                        [("Sym w_c = 1/2", "Sim w_c = 1/2"), ("1/1 (100%)", "1/1 (100%)"), ("1/4 (0.2500)", "1/4 (0.2500)"), ("0.2500", "0.2500"), ("3/4 (0.75×)", "3/4 (0.75×)"), ("FAIL · 75.00% drop", "FALLA · Caída 75.00%")],
                        [("Asym w_c = 1/10", "Asim w_c = 1/10"), ("1/80 (1.25%)", "1/80 (1.25%)"), ("4/5 (0.8000)", "4/5 (0.8000)"), ("0.8000", "0.8000"), ("16/1 (16.00×)", "16/1 (16.00×)"), ("FAIL · 16× linear slope", "FALLA · 16× regla lineal")],
                        [("Asym w_c = 1/4", "Asim w_c = 1/4"), ("1/8 (12.50%)", "1/8 (12.50%)"), ("1/2 (0.5000)", "1/2 (0.5000)"), ("0.5000", "0.5000"), ("4/1 (4.00×)", "4/1 (4.00×)"), ("FAIL · Half load gone", "FALLA · Mitad perdida")],
                    ],
                },
            ],
        },
        {
            "id": "sec-snap-through",
            "short_en": "IV · Snap-Through",
            "short_es": "IV · Chasquido",
            "h2_en": "IV. Gate 3: Shallow Two-Bar Snap-Through, the 3/4 Energy Release, and Finite-Angle Convergence",
            "h2_es": "IV. Compuerta 3: Chasquido de Arco Somero, Energía 3/4 y Convergencia de Ángulo Finito",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Now compress a shallow symmetric two-bar von Mises truss (half-span L, initial rise h, rise "
                        "slope θ₀ = h / L ≪ 1, assuming elastic axial bars that do not Euler-buckle first) by a "
                        "dimensionless apex drop u = δ / h, so u = 0 is upright, u = 1 is flat, and u = 2 is inverted. "
                        "Under shallow Green–Lagrange axial strain, dimensionless elastic energy is "
                        "U(u) = (1/4) u² (u − 2)² and vertical dead-load equilibrium is the exact cubic "
                        "q(u) = U'(u) = u(u − 1)(u − 2) with tangent stiffness q'(u) = 3(u − 1)² − 1. At u = 1/3, "
                        "q = 10/27 ≈ 0.3704 and stiffness q' = +1/3 > 0 stays positive; by u = 1/2, q = 3/8 = 0.3750 "
                        "already sits past the peak with negative stiffness q' = −1/4 < 0."
                    ),
                    "es": (
                        "Ahora comprime una armadura somera simétrica de dos barras de von Mises (semiluz L, altura "
                        "inicial h, pendiente θ₀ = h / L ≪ 1, suponiendo barras elásticas que no pandean primero por "
                        "Euler) mediante un descenso adimensional u = δ / h, donde u = 0 es el arco intacto, u = 1 es "
                        "plano y u = 2 es invertido. Bajo deformación axial somera de Green–Lagrange, la energía "
                        "elástica adimensional es U(u) = (1/4) u² (u − 2)² y el equilibrio vertical es la cúbica "
                        "q(u) = U'(u) = u(u − 1)(u − 2) con rigidez tangente q'(u) = 3(u − 1)² − 1. En u = 1/3, "
                        "q = 10/27 ≈ 0.3704 y la rigidez q' = +1/3 > 0 sigue positiva; ya en u = 1/2, q = 3/8 = 0.3750 "
                        "rebasó el pico con rigidez negativa q' = −1/4 < 0."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 3 · Shallow-Arch Snap-Through Limit, Exact 3/4 Energy Release & Cancellation-Free Finite-Angle Load",
                    "label_es": "Compuerta 3 · Límite de Chasquido, Liberación Exacta 3/4 y Carga Exacta de Ángulo Finito",
                    "formula": "q(u) = u(u − 1)(u − 2),   q_snap = 2 / (3√3)  (q_snap² = 4/27),   ΔΠ_snap = 2/3 + 1/12 = 3/4   |   q_exact(u; θ₀) = 2 u(u − 1)(u − 2) / [s_u s₀ (s₀ + s_u)]",
                    "note_en": (
                        "Although u_* = 1 − 1/√3 ≈ 0.42265, q_snap = 2/(3√3) ≈ 0.38490, and landing point "
                        "u_land = 1 + 2/√3 ≈ 2.15470 are algebraic irrationals, both q_snap² = 4/27 and the direct "
                        "potential-difference kinetic energy release ΔΠ_snap = q_snap(u_land − u_*) + U(u_*) − U(u_land) "
                        "= 2/3 + (1/9 − 1/36) = 3/4 are exact rationals. Verified non-vacuously in Lean 4 Theorems 10–14 via ℤ[√3]."
                    ),
                    "note_es": (
                        "Aunque u_* = 1 − 1/√3 ≈ 0.42265, q_snap = 2/(3√3) ≈ 0.38490 y el punto de aterrizaje "
                        "u_land = 1 + 2/√3 ≈ 2.15470 son irracionales algebraicos, tanto q_snap² = 4/27 como la "
                        "energía cinética liberada por diferencia directa de potencial "
                        "ΔΠ_snap = q_snap(u_land − u_*) + U(u_*) − U(u_land) = 2/3 + (1/9 − 1/36) = 3/4 son racionales "
                        "exactos. Verificado de forma no vacua en los Teoremas 10–14 de Lean 4 vía ℤ[√3]."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "A naive linear tangent extrapolation from u = 0 (q'(0) = 2) predicts q_lin(1) = 2.0000 at "
                        "flattening—overstating the true snap-through cliff q_snap ≈ 0.3849 by 3√3 ≈ 5.196× (and "
                        "falsely clearing dead load q = 2/5 = 0.4000, our Gate 3 planted defect). To test the shallow "
                        "approximation itself, we solve the exact finite-angle Biot two-bar truss with s₀ = √(1 + θ₀²) "
                        "and s_u = √(1 + θ₀²(1 − u)²) in its cancellation-free rationalized form (avoiding subtraction "
                        "loss as θ₀ → 0). Its exact closed-form peak occurs at s_u = s₀^(1/3), giving "
                        "q_max(θ₀) = (2 / θ₀³)(1 − s₀^(−2/3))^(3/2): at θ₀ = 0.05, 0.10, 0.20, and 0.40, finite-angle "
                        "geometry shifts the peak −0.25%, −0.99%, −3.85%, and −13.90% below shallow 2/(3√3), "
                        "cross-checked to 10⁻¹² by independent golden-section search."
                    ),
                    "es": (
                        "Una extrapolación tangente lineal ingenua desde u = 0 (q'(0) = 2) predice q_lin(1) = 2.0000 "
                        "al aplanarse, sobrestimando el precipicio real q_snap ≈ 0.3849 por 3√3 ≈ 5.196× (y aprobando "
                        "falsamente la carga muerta q = 2/5 = 0.4000, defecto plantado de la Compuerta 3). Para "
                        "poner a prueba la propia aproximación somera, resolvemos la armadura exacta de Biot con "
                        "ángulo finito s₀ = √(1 + θ₀²) y s_u = √(1 + θ₀²(1 − u)²) en forma racionalizada sin "
                        "cancelación (evitando pérdida de dígitos cuando θ₀ → 0). Su pico exacto ocurre en "
                        "s_u = s₀^(1/3), con q_max(θ₀) = (2 / θ₀³)(1 − s₀^(−2/3))^(3/2): en θ₀ = 0.05, 0.10, 0.20 y "
                        "0.40, el ángulo finito desplaza el pico −0.25%, −0.99%, −3.85% y −13.90% debajo de 2/(3√3), "
                        "verificado dentro de 10⁻¹² por búsqueda independiente de sección áurea."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 3 · Finite-Angle Biot Two-Bar Truss Convergence Toward Shallow Snap-Through 2/(3√3) ≈ 0.38490 (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 3 · Convergencia de la Armadura Exacta de Biot al Chasquido Somero 2/(3√3) ≈ 0.38490 (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Initial slope θ₀ = h/L", "Peak drop u_*", "Closed-form q_max", "Golden-section q_max", "Shift vs. shallow"],
                    "headers_es": ["Pendiente inicial θ₀ = h/L", "Descenso pico u_*", "q_max cerrado", "q_max sección áurea", "Desvío vs. somero"],
                    "rows": [
                        [("θ₀ → 0 (shallow limit)", "θ₀ → 0 (límite somero)"), ("0.42265", "0.42265"), ("0.38490", "0.38490"), ("0.38490", "0.38490"), ("0.00%", "0.00%")],
                        [("θ₀ = 0.05 (2.86°)", "θ₀ = 0.05 (2.86°)"), ("0.42289", "0.42289"), ("0.38394", "0.38394"), ("0.38394", "0.38394"), ("−0.25%", "−0.25%")],
                        [("θ₀ = 0.10 (5.71°)", "θ₀ = 0.10 (5.71°)"), ("0.42361", "0.42361"), ("0.38109", "0.38109"), ("0.38109", "0.38109"), ("−0.99%", "−0.99%")],
                        [("θ₀ = 0.20 (11.31°)", "θ₀ = 0.20 (11.31°)"), ("0.42643", "0.42643"), ("0.37006", "0.37006"), ("0.37006", "0.37006"), ("−3.85%", "−3.85%")],
                        [("θ₀ = 0.40 (21.80°)", "θ₀ = 0.40 (21.80°)"), ("0.43699", "0.43699"), ("0.33140", "0.33140"), ("0.33140", "0.33140"), ("−13.90%", "−13.90%")],
                    ],
                },
            ],
        },
        {
            "id": "sec-scales",
            "short_en": "V · Cross-Scale Ledger",
            "short_es": "V · Escalas y Límites",
            "h2_en": "V. Across Scales: Thin Shells, Gridshells, Stone Vaults, and Fluid Lipid Membranes",
            "h2_es": "V. Entre Escalas: Cascarones Delgados, Retículas, Bóvedas de Piedra y Membranas Lipídicas",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Geometric stability boundaries separate how shells, frames, stone vaults, and biological "
                        "membranes carry load across scales. For externally pressurized spherical shells, Hutchinson "
                        "(1967) analyzed imperfection sensitivity, Gerasimidis et al. (2018) examined how to establish "
                        "buckling knockdown factors for imperfection-sensitive shell structures, and Abbasi, Derveni, "
                        "and Reis (2023) compared spherical shells with dimpled versus bumpy defects (noting that real "
                        "3D bumpy shells still buckle at finite pressure, unlike our 1D cubic normal form at ξ < 0). "
                        "In architectural thin-shell concrete and timber structures, Ramm and Mehlhorn (1991) analyzed "
                        "shape finding and ultimate load of reinforced concrete shells, Tang (2015) reviewed historical "
                        "and contemporary concrete shells, Liddell (2015) documented Frei Otto's development of "
                        "gridshells, and Lienhard et al. (2013) reviewed active-bending self-formation."
                    ),
                    "es": (
                        "Las fronteras de estabilidad geométrica separan cómo cargan cascarones, retículas, bóvedas "
                        "de piedra y membranas biológicas entre escalas. En cascarones esféricos bajo presión "
                        "externa, Hutchinson (1967) analizó la sensibilidad a imperfecciones, Gerasimidis et al. "
                        "(2018) examinaron cómo establecer factores de reducción por pandeo en estructuras sensibles "
                        "a imperfecciones y Abbasi, Derveni y Reis (2023) compararon esferas con defectos hundidos "
                        "frente a salientes (señalando que los cascarones 3D reales con salientes aún pandean a "
                        "presión finita, a diferencia de nuestra forma normal cúbica 1D en ξ < 0). En cascarones "
                        "arquitectónicos de concreto y madera, Ramm y Mehlhorn (1991) analizaron búsqueda de forma y "
                        "carga última, Tang (2015) revisó cascarones históricos y contemporáneos, Liddell (2015) "
                        "documentó el desarrollo de retículas por Frei Otto y Lienhard et al. (2013) revisaron la "
                        "flexión activa como proceso de autoformación."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Just as important is noticing where a different physical law takes over. Heyman (1966, 1995) "
                        "framed masonry arches and domes through rigid-block limit analysis and the line of thrust "
                        "inside the stone thickness—a geometric equilibrium problem distinct from slender elastic "
                        "buckling. At the nanoscale, Helfrich (1973) formulated the bending elasticity of fluid lipid "
                        "bilayers, which resist curvature while carrying zero static in-plane shear modulus—unlike "
                        "solid thin shells whose membrane stretching drives Koiter imperfection knockdowns. Across "
                        "every scale, the closed-form sieves in this essay remain idealized educational abstractions, "
                        "never structural design codes, building checks, or clinical guidance."
                    ),
                    "es": (
                        "Igual de importante es reconocer dónde entra otra ley física. Heyman (1966, 1995) formuló "
                        "los arcos y domos de mampostería mediante análisis límite de bloques rígidos y línea de "
                        "empujes dentro del espesor de piedra, un problema de equilibrio geométrico distinto del "
                        "pandeo elástico esbelto. A nanoescala, Helfrich (1973) formuló la elasticidad de curvatura "
                        "de bicapas lipídicas fluidas, que resisten curvatura pero tienen módulo de cortante en el "
                        "plano nulo, a diferencia de cascarones sólidos cuyo estiramiento de membrana impulsa los "
                        "abatimientos de Koiter. En toda escala, las cribas cerradas de este ensayo son abstracciones "
                        "educativas idealizadas, nunca reglamentos de diseño estructural ni guía clínica."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Textbook Normal Forms vs. Cited Literature",
            "label_es": "Nota al Margen 1 · Formas Normales de Texto vs. Literatura Citada",
            "en": (
                "Euler's 1/(K r_L)² law, the empirical Rankine–Gordon harmonic rule, Koiter's 1D pitchfork normal "
                "forms, and the two-bar von Mises truss are classical textbook derivations checked here in Python "
                "and Lean 4; the 10 cited DOIs document shell knockdowns, gridshells, stone vaults, and lipid bilayers."
            ),
            "es": (
                "La ley 1/(K r_L)² de Euler, la regla empírica de Rankine–Gordon, las formas normales 1D de Koiter "
                "y la armadura de dos barras de von Mises son derivaciones clásicas de texto verificadas aquí en "
                "Python y Lean 4; los 10 DOIs citados documentan cascarones, retículas, bóvedas y bicapas lipídicas."
            ),
        },
        {
            "label_en": "Sidenote 2 · Sign Sensitivity of the 1D Asymmetric Potential",
            "label_es": "Nota al Margen 2 · Sensibilidad de Signo del Potencial Asimétrico 1D",
            "en": (
                "The 1/2-power fold law (1 − λ_c)² = 4 c₃ λ_c ξ requires the softening direction ξ > 0. Setting "
                "ξ < 0 in the 1D cubic potential produces a stiffening branch with no fold, whereas real 3D bumpy "
                "spherical shells still buckle at finite pressure via other modes (Abbasi et al. 2023)."
            ),
            "es": (
                "La ley de pliegue de potencia 1/2 (1 − λ_c)² = 4 c₃ λ_c ξ exige la dirección de ablandamiento "
                "ξ > 0. Poner ξ < 0 en el potencial cúbico 1D da una rama rígida sin pliegue, mientras los "
                "cascarones esféricos 3D reales con salientes aún pandean por otros modos (Abbasi et al. 2023)."
            ),
        },
        {
            "label_en": "Sidenote 3 · Algebraic Irrationals With Exact Rational Energy",
            "label_es": "Nota al Margen 3 · Irracionales Algebraicos Con Energía Racional Exacta",
            "en": (
                "In Gate 3, u_* = 1 − 1/√3, q_snap = 2/(3√3), and u_land = 1 + 2/√3 are irrational numbers, not "
                "fractions. Working inside the pure-Prelude ring ℤ[√3] (`ZSqrt3`) at nonzero s = 3, d = √3, "
                "BucklingSnapSieve.lean verifies q_snap² = 4/27 and ΔΠ_snap = 2/3 + 1/12 = 3/4 non-vacuously with "
                "zero real-number imports."
            ),
            "es": (
                "En la Compuerta 3, u_* = 1 − 1/√3, q_snap = 2/(3√3) y u_land = 1 + 2/√3 son números irracionales, "
                "no fracciones. Trabajando en el anillo puro ℤ[√3] (`ZSqrt3`) con s = 3, d = √3 no nulos, "
                "BucklingSnapSieve.lean verifica q_snap² = 4/27 y ΔΠ_snap = 2/3 + 1/12 = 3/4 de forma no vacua sin "
                "importar números reales."
            ),
        },
        {
            "label_en": "Sidenote 4 · Non-Design Safety Boundary (Derived, Not Measured)",
            "label_es": "Nota al Margen 4 · Límite de Seguridad No-Diseño (Derivado, No Medido)",
            "en": (
                "Dimensionless loads (P_y = P_{E,0} = 1, P ≥ 0.60, λ_c ≥ 0.90, q = 0.40), imperfection amplitudes "
                "ξ ∈ [0, 1], and truss slopes θ₀ ∈ [0.05, 0.40] are illustrative model inputs (DERIVED, NOT MEASURED), "
                "assuming no bar Euler buckling, plasticity, or creep—never for real structures."
            ),
            "es": (
                "Las cargas adimensionales (P_y = P_{E,0} = 1, P ≥ 0.60, λ_c ≥ 0.90, q = 0.40), imperfecciones "
                "ξ ∈ [0, 1] y pendientes θ₀ ∈ [0.05, 0.40] son entradas ilustrativas (DERIVADO, NO MEDIDO), "
                "suponiendo barras sin pandeo de Euler, plasticidad ni fluencia lenta: nunca para estructuras reales."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES19-HEYMAN1966",
            "citation": "Heyman, J. — The stone skeleton, International Journal of Solids and Structures 2(2), 249–279",
            "doi": "10.1016/0020-7683(66)90018-7",
            "year": 1966,
            "role_en": "Foundational reference on masonry arch and dome equilibrium via thrust-line limit analysis.",
            "role_es": "Referencia fundacional sobre equilibrio de arcos y domos de mampostería por línea de empujes.",
        },
        {
            "id": "ES19-HUTCHINSON1967",
            "citation": "Hutchinson, J. W. — Imperfection Sensitivity of Externally Pressurized Spherical Shells, Journal of Applied Mechanics 34(1), 49–55",
            "doi": "10.1115/1.3607667",
            "year": 1967,
            "role_en": "Primary analysis of imperfection sensitivity in externally pressurized spherical shells.",
            "role_es": "Análisis primario de sensibilidad a imperfecciones en cascarones esféricos presurizados.",
        },
        {
            "id": "ES19-HELFRICH1973",
            "citation": "Helfrich, W. — Elastic Properties of Lipid Bilayers: Theory and Possible Experiments, Zeitschrift für Naturforschung C 28(11–12), 693–703",
            "doi": "10.1515/znc-1973-11-1209",
            "year": 1973,
            "role_en": "Reference on fluid lipid-bilayer curvature elasticity contrasted with solid thin shells.",
            "role_es": "Referencia sobre elasticidad de curvatura en bicapas lipídicas fluidas frente a cascarones sólidos.",
        },
        {
            "id": "ES19-RAMM1991",
            "citation": "Ramm, E., & Mehlhorn, G. — On shape finding methods and ultimate load analyses of reinforced concrete shells, Engineering Structures 13(2), 178–198",
            "doi": "10.1016/0141-0296(91)90050-m",
            "year": 1991,
            "role_en": "Reference on shape finding and nonlinear ultimate-load analysis of reinforced concrete shells.",
            "role_es": "Referencia sobre búsqueda de forma y análisis no lineal de carga última en cascarones de concreto.",
        },
        {
            "id": "ES19-HEYMAN1995",
            "citation": "Heyman, J. — The Stone Skeleton: Structural Engineering of Masonry Architecture, Cambridge University Press",
            "doi": "10.1017/cbo9781107050310",
            "year": 1995,
            "role_en": "Monograph on geometric stability and limit analysis of masonry structures.",
            "role_es": "Monografía sobre estabilidad geométrica y análisis límite de estructuras de mampostería.",
        },
        {
            "id": "ES19-LIENHARD2013",
            "citation": "Lienhard, J., Alpermann, H., Gengnagel, C., & Knippers, J. — Active Bending, a Review on Structures where Bending is Used as a Self-Formation Process, International Journal of Space Structures 28(3–4), 187–196",
            "doi": "10.1260/0266-3511.28.3-4.187",
            "year": 2013,
            "role_en": "Review of large-deflection elastic bending harnessed for structural self-formation.",
            "role_es": "Revisión de flexión elástica de grandes desplazamientos usada para autoformación estructural.",
        },
        {
            "id": "ES19-LIDDELL2015",
            "citation": "Liddell, I. — Frei Otto and the development of gridshells, Case Studies in Structural Engineering 4, 39–49",
            "doi": "10.1016/j.csse.2015.08.001",
            "year": 2015,
            "role_en": "Historical and structural engineering account of slender timber gridshells.",
            "role_es": "Relato histórico y de ingeniería estructural sobre retículas esbeltas de madera.",
        },
        {
            "id": "ES19-TANG2015",
            "citation": "Tang, G. — An Overview of Historical and Contemporary Concrete Shells, Their Construction and Factors in Their General Disappearance, International Journal of Space Structures 30(1), 1–12",
            "doi": "10.1260/0266-3511.30.1.1",
            "year": 2015,
            "role_en": "Overview of thin-shell concrete construction practice and stability considerations.",
            "role_es": "Panorama de la construcción de cascarones delgados de concreto y su estabilidad.",
        },
        {
            "id": "ES19-GERASIMIDIS2018",
            "citation": "Gerasimidis, S., Virot, E., Hutchinson, J. W., & Rubinstein, S. M. — On Establishing Buckling Knockdowns for Imperfection-Sensitive Shell Structures, Journal of Applied Mechanics 85(9), 091010",
            "doi": "10.1115/1.4040455",
            "year": 2018,
            "role_en": "Reference on experimental and analytical knockdown bounds for imperfection-sensitive shells.",
            "role_es": "Referencia sobre cotas experimentales y analíticas de abatimiento en cascarones sensibles a fallas.",
        },
        {
            "id": "ES19-ABBASI2023",
            "citation": "Abbasi, A., Derveni, F., & Reis, P. M. — Comparing the Buckling Strength of Spherical Shells With Dimpled Versus Bumpy Defects, Journal of Applied Mechanics 90(6), 061007",
            "doi": "10.1115/1.4056801",
            "year": 2023,
            "role_en": "Reference comparing buckling knockdown of dimpled versus bumpy defects in 3D spherical shells.",
            "role_es": "Referencia que compara el abatimiento de pandeo entre defectos hundidos y salientes en esferas 3D.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_buckling_snap.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational Euler, "
        "Rankine–Gordon, Koiter, and shallow-arch kernels, 2D fold-system Newton and cancellation-free finite-angle "
        "Biot truss cross-checks, 14-theorem Lean 4 Prelude companion, and Python verifier were drafted with AI "
        "assistance and checked against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los núcleos "
        "racionales de Euler, Rankine–Gordon, Koiter y arco somero, las comprobaciones con Newton 2D y la armadura "
        "exacta de Biot de ángulo finito, los 14 teoremas en Lean 4 Prelude y el verificador en Python se redactaron "
        "con apoyo de IA y DOIs en caché."
    ),
}
