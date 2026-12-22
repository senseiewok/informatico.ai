# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.17 · Impedance Mismatch, Quarter-Wave Matching & Periodic Bragg Bandgap Sieves.

Pure-Python stdlib rational (fractions.Fraction) 1D lossless normal-incidence linear wave kernels:
  1. Single-interface impedance mismatch (effort convention: Gamma = (Z2 - Z1)/(Z2 + Z1),
     R = Gamma^2, T = 4*Z1*Z2/(Z1 + Z2)^2, R + T = 1, reciprocity, scale invariance);
  2. Quarter-wave impedance transformer vs. arithmetic-mean trap vs. half-wave invisibility
     (exact polynomial comparison Zm^2*(Z1 + Z2)^2 - (Zm^2 + Z1*Z2)^2 = (Zm^2 - Z1^2)*(Z2^2 - Zm^2));
  3. Periodic N-bilayer equal-phase Bragg stack (Floquet half-trace tau(delta), stop-band edge
     cos^2(delta) < ((ZA - ZB)/(ZA + ZB))^2 = R_single(ZA, ZB), exact Bragg-center transmission
     T_N(pi/2) = 4*(ZA*ZB)^(2N)/(ZA^(2N) + ZB^(2N))^2 in symmetric ambient Z0, and comparison
     against the incoherent Stokes / Redheffer pile-of-plates model);
paired with three independent numerical cross-checks (2x2 complex transfer-matrix product,
Chebyshev U_{N-1}(tau) unimodular closed form with U_{-1}=0, U_0=1, and independent 2(K+1)x2(K+1)
complex Gaussian-elimination 1D boundary-value continuity solver), a 13-theorem pure Lean 4
Prelude companion, and bilingual (EN / es-MX tu-form) monograph data for Informatico.ai ES.17
(/essays/impedance-quarter-wave-bragg-sieve/).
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

CODE = "ES.17"
SLUG = "impedance-quarter-wave-bragg-sieve"
PLATE_SLUG = "essay17"

_SUB_SUP_DIGITS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻₀₁₂₃₄₅₆₇₈₉", "0123456789-0123456789")
_NUM_RE = re.compile(r"(?<![A-Za-z])[-−]?\d+(?:,\d{3})*(?:\.\d+)?(?:[eE][-−+]?\d+)?")

_LEAN_SECONDS = [0.0]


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
# 1. Rational Single-Interface Impedance Mismatch Kernel (Gate 1)
# ---------------------------------------------------------------------------

def evaluate_single_interface(
    z1: Fraction | int,
    z2: Fraction | int,
) -> dict[str, object]:
    """Evaluate exact rational normal-incidence reflectance R and transmittance T at Z1 -> Z2.

    Uses the effort-variable convention (pressure p, voltage V, shear stress sigma, or E-field
    with Z = sqrt(mu/eps)), where Gamma = (Z2 - Z1) / (Z2 + Z1). In non-magnetic optics where
    refractive index n scales as 1/Z, the sign of Gamma flips while R = Gamma^2 and T = 1 - R
    stay identical.
    """
    fz1 = Fraction(z1)
    fz2 = Fraction(z2)
    if fz1 <= 0 or fz2 <= 0:
        raise ValueError("Characteristic impedances z1 and z2 must be strictly positive")

    gamma = (fz2 - fz1) / (fz2 + fz1)
    refl = gamma * gamma
    trans = (4 * fz1 * fz2) / ((fz1 + fz2) * (fz1 + fz2))
    if refl + trans != 1:
        raise RuntimeError("Single-interface energy conservation identity mismatch")

    return {
        "z1": float(fz1),
        "z2": float(fz2),
        "ratio": float(fz2 / fz1),
        "gamma": float(gamma),
        "gamma_exact": f"{gamma.numerator}/{gamma.denominator}",
        "reflectance": float(refl),
        "reflectance_exact": f"{refl.numerator}/{refl.denominator}",
        "transmittance": float(trans),
        "transmittance_exact": f"{trans.numerator}/{trans.denominator}",
    }


# ---------------------------------------------------------------------------
# 2. Rational Lossless Slab & Quarter-Wave Transformer Kernel (Gate 2)
# ---------------------------------------------------------------------------

def evaluate_quarter_wave_slab(
    z1: Fraction | int,
    zm: Fraction | int,
    z2: Fraction | int,
    cos2: Fraction | int = Fraction(0, 1),
    t_floor: Fraction | int = Fraction(9, 10),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate exact rational power transmittance through a lossless slab (Z1 | Zm | Z2).

    Parameters:
      cos2: exact rational cos^2(delta) in [0, 1] (0 for quarter-wave delta = pi/2,
            1 for half-wave delta = pi).
      t_floor: illustrative transmittance pass floor (default 9/10).
      planted_defect: if True, substitutes the naive arithmetic mean (Z1 + Z2)/2 for the
            quarter-wave matching condition and misreports it as zero-reflection matched.
    """
    fz1 = Fraction(z1)
    fzm = Fraction(zm)
    fz2 = Fraction(z2)
    fc2 = Fraction(cos2)
    ffloor = Fraction(t_floor)
    if fz1 <= 0 or fzm <= 0 or fz2 <= 0:
        raise ValueError("Impedances z1, zm, z2 must be strictly positive")
    if fc2 < 0 or fc2 > 1:
        raise ValueError("cos2 must lie in [0, 1]")
    if ffloor <= 0 or ffloor > 1:
        raise ValueError("t_floor must lie in (0, 1]")

    fs2 = 1 - fc2
    zm_sq = fzm * fzm
    r_num = (fz2 - fz1) * (fz2 - fz1) * zm_sq * fc2 + (zm_sq - fz1 * fz2) * (zm_sq - fz1 * fz2) * fs2
    t_num = 4 * fz1 * fz2 * zm_sq
    den = (fz1 + fz2) * (fz1 + fz2) * zm_sq * fc2 + (zm_sq + fz1 * fz2) * (zm_sq + fz1 * fz2) * fs2
    if r_num + t_num != den:
        raise RuntimeError("Lossless slab energy conservation identity mismatch")

    refl = r_num / den
    trans = t_num / den

    bare_refl = ((fz2 - fz1) * (fz2 - fz1)) / ((fz1 + fz2) * (fz1 + fz2))
    bare_trans = 1 - bare_refl
    poly_margin = zm_sq * ((fz1 + fz2) * (fz1 + fz2)) - (zm_sq + fz1 * fz2) * (zm_sq + fz1 * fz2)
    expected_margin = (zm_sq - fz1 * fz1) * (fz2 * fz2 - zm_sq)
    if poly_margin != expected_margin:
        raise RuntimeError("Quarter-wave polynomial comparison identity mismatch")

    # Naive arithmetic-mean defect: treats zm = (z1 + z2)/2 as matched (T = 1) at quarter-wave
    is_arith_mean = (2 * fzm == fz1 + fz2) and (fc2 == 0)
    if planted_defect and is_arith_mean:
        reported_trans = Fraction(1, 1)
        trans_pass = True
    else:
        reported_trans = trans
        trans_pass = trans >= ffloor

    return {
        "z1": float(fz1),
        "zm": float(fzm),
        "z2": float(fz2),
        "cos2_exact": f"{fc2.numerator}/{fc2.denominator}",
        "reflectance": float(refl),
        "reflectance_exact": f"{refl.numerator}/{refl.denominator}",
        "transmittance": float(trans),
        "transmittance_exact": f"{trans.numerator}/{trans.denominator}",
        "bare_reflectance": float(bare_refl),
        "bare_reflectance_exact": f"{bare_refl.numerator}/{bare_refl.denominator}",
        "bare_transmittance": float(bare_trans),
        "bare_transmittance_exact": f"{bare_trans.numerator}/{bare_trans.denominator}",
        "beats_bare": trans > bare_trans,
        "worse_than_bare": trans < bare_trans,
        "exact_match": refl == 0,
        "reported_transmittance": float(reported_trans),
        "trans_pass": trans_pass,
    }


# ---------------------------------------------------------------------------
# 3. Rational Periodic N-Bilayer Bragg Stack & Incoherent Stokes Model (Gate 3)
# ---------------------------------------------------------------------------

def evaluate_stokes_incoherent_stack(
    za: Fraction | int,
    zb: Fraction | int,
    n_bilayers: int,
    z0: Fraction | int | None = None,
) -> dict[str, object]:
    """Exact incoherent multiple-reflection (Stokes / Redheffer) transmittance for (ZA, ZB)^N in Z0.

    Counts all 2N+1 interfaces explicitly: Z0|ZA, (2N-1) internal ZA|ZB interfaces, and ZB|Z0,
    using the exact additive incoherent resistance identity:
        (1 - T_incoh) / T_incoh = R_{0A}/(1 - R_{0A}) + (2N - 1)*R_{AB}/(1 - R_{AB}) + R_{B0}/(1 - R_{B0}).
    When Z0 = ZA, R_{0A} = 0 and R_{B0} = R_{AB}, leaving exactly 2N active interfaces of reflectance
    R_single = ((ZB - ZA)/(ZB + ZA))^2 and collapsing to T_Stokes = (1 - R_single) / (1 + (2N - 1)*R_single).
    """
    fza = Fraction(za)
    fzb = Fraction(zb)
    fz0 = fza if z0 is None else Fraction(z0)
    if fza <= 0 or fzb <= 0 or fz0 <= 0:
        raise ValueError("Impedances za, zb, z0 must be strictly positive")
    if isinstance(n_bilayers, bool) or not isinstance(n_bilayers, int) or n_bilayers < 1:
        raise ValueError("n_bilayers must be a positive integer")

    def _r_ratio(u: Fraction, v: Fraction) -> Fraction:
        r = ((v - u) * (v - u)) / ((u + v) * (u + v))
        return r / (1 - r)

    res_total = _r_ratio(fz0, fza) + (2 * n_bilayers - 1) * _r_ratio(fza, fzb) + _r_ratio(fzb, fz0)
    t_incoh = Fraction(1, 1) / (1 + res_total)
    r_incoh = 1 - t_incoh
    r_single = ((fzb - fza) * (fzb - fza)) / ((fza + fzb) * (fza + fzb))
    active_interfaces = (
        (0 if fz0 == fza else 1)
        + (0 if fza == fzb else (2 * n_bilayers - 1))
        + (0 if fz0 == fzb else 1)
    )

    return {
        "n_bilayers": n_bilayers,
        "z0": float(fz0),
        "active_interfaces": active_interfaces,
        "r_single_exact": f"{r_single.numerator}/{r_single.denominator}",
        "t_stokes": float(t_incoh),
        "t_stokes_exact": f"{t_incoh.numerator}/{t_incoh.denominator}",
        "r_stokes": float(r_incoh),
        "r_stokes_exact": f"{r_incoh.numerator}/{r_incoh.denominator}",
    }


def evaluate_bragg_stack_center(
    za: Fraction | int,
    zb: Fraction | int,
    n_bilayers: int,
    z0: Fraction | int | None = None,
    t_ceiling: Fraction | int = Fraction(1, 20),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate exact rational Bragg-center (delta = pi/2) transmission for N bilayers (ZA, ZB)^N.

    In ANY symmetric ambient Z_left = Z_right = Z0 > 0, the unit cell at delta = pi/2 is diagonal:
        M_cell(pi/2) = diag(-ZA/ZB, -ZB/ZA),  M_cell^N = (-1)^N diag((ZA/ZB)^N, (ZB/ZA)^N),
    so Z0 cancels identically from T_N(pi/2) = 4*(ZA*ZB)^(2N) / (ZA^(2N) + ZB^(2N))^2.
    For the Stokes incoherent baseline, defaults to Z0 = ZA so exactly 2N active interfaces appear.
    If planted_defect=True, replaces coherent T_N with the incoherent Stokes transmittance.
    """
    fza = Fraction(za)
    fzb = Fraction(zb)
    fz0 = fza if z0 is None else Fraction(z0)
    fceil = Fraction(t_ceiling)
    if fza <= 0 or fzb <= 0 or fz0 <= 0:
        raise ValueError("Impedances za, zb, z0 must be strictly positive")
    if isinstance(n_bilayers, bool) or not isinstance(n_bilayers, int) or n_bilayers < 1:
        raise ValueError("n_bilayers must be a positive integer")
    if fceil <= 0 or fceil > 1:
        raise ValueError("t_ceiling must lie in (0, 1]")

    p_a = fza ** (2 * n_bilayers)
    p_b = fzb ** (2 * n_bilayers)
    t_coh = (4 * p_a * p_b) / ((p_a + p_b) * (p_a + p_b))
    r_coh = ((p_b - p_a) * (p_b - p_a)) / ((p_a + p_b) * (p_a + p_b))
    if r_coh + t_coh != 1:
        raise RuntimeError("Bragg-center energy conservation identity mismatch")

    r_single = ((fzb - fza) * (fzb - fza)) / ((fza + fzb) * (fza + fzb))
    t_single = 1 - r_single
    tau_center = 1 - ((fza + fzb) * (fza + fzb)) / (2 * fza * fzb)
    stokes = evaluate_stokes_incoherent_stack(fza, fzb, n_bilayers, z0=fz0)
    t_stokes = Fraction(stokes["t_stokes_exact"])
    stokes_over_coh = t_stokes / t_coh

    if planted_defect:
        reported_t = t_stokes
        stopband_pass = t_stokes <= fceil
    else:
        reported_t = t_coh
        stopband_pass = t_coh <= fceil

    edge_half_width_rad = math.asin(abs(float(fzb - fza)) / float(fza + fzb))

    return {
        "za": float(fza),
        "zb": float(fzb),
        "z0": float(fz0),
        "n_bilayers": n_bilayers,
        "r_single_exact": f"{r_single.numerator}/{r_single.denominator}",
        "t_single_exact": f"{t_single.numerator}/{t_single.denominator}",
        "tau_center": float(tau_center),
        "tau_center_exact": f"{tau_center.numerator}/{tau_center.denominator}",
        "edge_cos2_exact": f"{r_single.numerator}/{r_single.denominator}",
        "edge_half_width_rad": edge_half_width_rad,
        "edge_half_width_over_pi": edge_half_width_rad / math.pi,
        "t_coherent": float(t_coh),
        "t_coherent_exact": f"{t_coh.numerator}/{t_coh.denominator}",
        "r_coherent": float(r_coh),
        "r_coherent_exact": f"{r_coh.numerator}/{r_coh.denominator}",
        "t_stokes": float(t_stokes),
        "t_stokes_exact": stokes["t_stokes_exact"],
        "stokes_active_interfaces": stokes["active_interfaces"],
        "stokes_over_coherent": float(stokes_over_coh),
        "stokes_over_coherent_exact": f"{stokes_over_coh.numerator}/{stokes_over_coh.denominator}",
        "reported_t": float(reported_t),
        "stopband_pass": stopband_pass,
    }


# ---------------------------------------------------------------------------
# 4. Three Independent Complex Wave Solvers (Transfer Matrix, Chebyshev, 1D BVP)
# ---------------------------------------------------------------------------

def _mat2_mul(
    a: tuple[complex, complex, complex, complex],
    b: tuple[complex, complex, complex, complex],
) -> tuple[complex, complex, complex, complex]:
    return (
        a[0] * b[0] + a[1] * b[2],
        a[0] * b[1] + a[1] * b[3],
        a[2] * b[0] + a[3] * b[2],
        a[2] * b[1] + a[3] * b[3],
    )


def _layer_matrix(z: float, delta: float) -> tuple[complex, complex, complex, complex]:
    c = math.cos(delta)
    s = math.sin(delta)
    return (complex(c, 0.0), complex(0.0, z * s), complex(0.0, s / z), complex(c, 0.0))


def _scattering_from_matrix(
    m: tuple[complex, complex, complex, complex],
    z_left: float,
    z_right: float,
) -> dict[str, object]:
    m00, m01, m10, m11 = m
    denom = m00 + m01 / z_right + m10 * z_left + m11 * (z_left / z_right)
    num_r = m00 + m01 / z_right - m10 * z_left - m11 * (z_left / z_right)
    gamma = num_r / denom
    t_amp = 2.0 / denom
    refl = abs(gamma) ** 2
    trans = (z_left / z_right) * (abs(t_amp) ** 2)
    det_m = m00 * m11 - m01 * m10
    return {
        "gamma": gamma,
        "t_amp": t_amp,
        "reflectance": refl,
        "transmittance": trans,
        "energy_sum": refl + trans,
        "det_m": det_m,
    }


def solve_transfer_matrix_stack(
    za: float,
    zb: float,
    n_bilayers: int,
    delta: float,
    z_left: float,
    z_right: float,
) -> dict[str, object]:
    """Direct 2x2 complex transfer-matrix product M_cell(delta)^N for arbitrary Z_left, Z_right."""
    for name, val in (("za", za), ("zb", zb), ("z_left", z_left), ("z_right", z_right)):
        if not math.isfinite(float(val)) or float(val) <= 0.0:
            raise ValueError(f"{name} must be finite and strictly positive")
    if not math.isfinite(float(delta)):
        raise ValueError("delta must be finite")
    if isinstance(n_bilayers, bool) or not isinstance(n_bilayers, int) or n_bilayers < 1:
        raise ValueError("n_bilayers must be a positive integer")

    m_cell = _mat2_mul(_layer_matrix(float(za), float(delta)), _layer_matrix(float(zb), float(delta)))
    m_tot: tuple[complex, complex, complex, complex] = (1.0 + 0j, 0.0 + 0j, 0.0 + 0j, 1.0 + 0j)
    for _ in range(n_bilayers):
        m_tot = _mat2_mul(m_tot, m_cell)
    out = _scattering_from_matrix(m_tot, float(z_left), float(z_right))
    out["tau"] = 0.5 * (m_cell[0] + m_cell[3]).real
    return out


def chebyshev_u(order: int, x: float) -> float:
    """Chebyshev polynomial of the second kind U_n(x) with explicit base cases U_{-1}=0, U_0=1."""
    if order < -1:
        raise ValueError("Chebyshev U order must be >= -1")
    if order == -1:
        return 0.0
    if order == 0:
        return 1.0
    u_prev = 0.0
    u_curr = 1.0
    for _ in range(order):
        u_next = 2.0 * x * u_curr - u_prev
        u_prev, u_curr = u_curr, u_next
    return u_curr


def solve_chebyshev_bragg_stack(
    za: float,
    zb: float,
    n_bilayers: int,
    delta: float,
    z_left: float,
    z_right: float,
) -> dict[str, object]:
    """Closed-form Cayley-Hamilton / Chebyshev evaluation M_cell^N = U_{N-1}(tau)*M_cell - U_{N-2}(tau)*I."""
    for name, val in (("za", za), ("zb", zb), ("z_left", z_left), ("z_right", z_right)):
        if not math.isfinite(float(val)) or float(val) <= 0.0:
            raise ValueError(f"{name} must be finite and strictly positive")
    if not math.isfinite(float(delta)):
        raise ValueError("delta must be finite")
    if isinstance(n_bilayers, bool) or not isinstance(n_bilayers, int) or n_bilayers < 1:
        raise ValueError("n_bilayers must be a positive integer")

    m_cell = _mat2_mul(_layer_matrix(float(za), float(delta)), _layer_matrix(float(zb), float(delta)))
    tau = 0.5 * (m_cell[0] + m_cell[3]).real
    u_n1 = chebyshev_u(n_bilayers - 1, tau)
    u_n2 = chebyshev_u(n_bilayers - 2, tau)
    m_tot = (
        u_n1 * m_cell[0] - u_n2,
        u_n1 * m_cell[1],
        u_n1 * m_cell[2],
        u_n1 * m_cell[3] - u_n2,
    )
    out = _scattering_from_matrix(m_tot, float(z_left), float(z_right))
    out["tau"] = tau
    return out


def _solve_complex_linear_system(a_in: list[list[complex]], b_in: list[complex]) -> list[complex]:
    """Pure-stdlib Gaussian elimination with partial pivoting over complex numbers."""
    n = len(b_in)
    a = [row[:] for row in a_in]
    b = b_in[:]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[piv][col]) < 1e-14:
            raise ValueError("Singular 1D wave boundary-value linear system")
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            b[col], b[piv] = b[piv], b[col]
        diag = a[col][col]
        for row in range(col + 1, n):
            fac = a[row][col] / diag
            if fac == 0:
                continue
            for k in range(col, n):
                a[row][k] -= fac * a[col][k]
            b[row] -= fac * b[col]
    x = [0.0 + 0j] * n
    for row in range(n - 1, -1, -1):
        acc = b[row]
        for k in range(row + 1, n):
            acc -= a[row][k] * x[k]
        x[row] = acc / a[row][row]
    return x


def solve_1d_bvp_continuity(
    impedances: list[float],
    phases: list[float],
    z_left: float,
    z_right: float,
) -> dict[str, object]:
    """Independent 1D Helmholtz boundary-value solver via interface effort/flow continuity.

    Solves the 2(K+1) x 2(K+1) complex linear system directly for forward/backward wave amplitudes
    (Gamma, f_1, b_1, ..., f_K, b_K, t_amp) under e^{+i*omega*t} / e^{-/+ i*k*x} waves with zero
    use of 2x2 transfer matrices, matching both complex phase and power against transfer matrices.
    """
    k_layers = len(impedances)
    if k_layers < 1 or len(phases) != k_layers:
        raise ValueError("impedances and phases must be non-empty lists of equal length")
    if not math.isfinite(float(z_left)) or float(z_left) <= 0.0:
        raise ValueError("z_left must be finite and strictly positive")
    if not math.isfinite(float(z_right)) or float(z_right) <= 0.0:
        raise ValueError("z_right must be finite and strictly positive")
    for z, ph in zip(impedances, phases):
        if not math.isfinite(float(z)) or float(z) <= 0.0 or not math.isfinite(float(ph)):
            raise ValueError("All layer impedances must be positive and phases finite")

    n_eq = 2 * (k_layers + 1)
    mat: list[list[complex]] = [[0.0 + 0j] * n_eq for _ in range(n_eq)]
    rhs: list[complex] = [0.0 + 0j] * n_eq
    zl = float(z_left)
    zr = float(z_right)

    # Unknown layout: [0]=Gamma, [2*j-1]=f_j, [2*j]=b_j for j=1..K, [2*K+1]=t_amp
    # Interface 0: Z_left | Z_1
    z1 = float(impedances[0])
    mat[0][0] = -1.0 + 0j
    mat[0][1] = 1.0 + 0j
    mat[0][2] = 1.0 + 0j
    rhs[0] = 1.0 + 0j

    mat[1][0] = complex(1.0 / zl, 0.0)
    mat[1][1] = complex(1.0 / z1, 0.0)
    mat[1][2] = complex(-1.0 / z1, 0.0)
    rhs[1] = complex(1.0 / zl, 0.0)

    # Internal interfaces j = 1 .. K-1: Z_j | Z_{j+1}
    for j in range(1, k_layers):
        row_p = 2 * j
        row_v = 2 * j + 1
        zj = float(impedances[j - 1])
        zn = float(impedances[j])
        dj = float(phases[j - 1])
        em = complex(math.cos(dj), -math.sin(dj))
        ep = complex(math.cos(dj), math.sin(dj))
        col_fj, col_bj = 2 * j - 1, 2 * j
        col_fn, col_bn = 2 * j + 1, 2 * j + 2

        mat[row_p][col_fj] = em
        mat[row_p][col_bj] = ep
        mat[row_p][col_fn] = -1.0 + 0j
        mat[row_p][col_bn] = -1.0 + 0j

        mat[row_v][col_fj] = em / zj
        mat[row_v][col_bj] = -ep / zj
        mat[row_v][col_fn] = complex(-1.0 / zn, 0.0)
        mat[row_v][col_bn] = complex(1.0 / zn, 0.0)

    # Exit interface K: Z_K | Z_right
    row_p = 2 * k_layers
    row_v = 2 * k_layers + 1
    zk = float(impedances[k_layers - 1])
    dk = float(phases[k_layers - 1])
    em = complex(math.cos(dk), -math.sin(dk))
    ep = complex(math.cos(dk), math.sin(dk))
    col_fk, col_bk = 2 * k_layers - 1, 2 * k_layers
    col_t = 2 * k_layers + 1

    mat[row_p][col_fk] = em
    mat[row_p][col_bk] = ep
    mat[row_p][col_t] = -1.0 + 0j

    mat[row_v][col_fk] = em / zk
    mat[row_v][col_bk] = -ep / zk
    mat[row_v][col_t] = complex(-1.0 / zr, 0.0)

    sol = _solve_complex_linear_system(mat, rhs)
    gamma = sol[0]
    t_amp = sol[col_t]
    refl = abs(gamma) ** 2
    trans = (zl / zr) * (abs(t_amp) ** 2)
    return {
        "gamma": gamma,
        "t_amp": t_amp,
        "reflectance": refl,
        "transmittance": trans,
        "energy_sum": refl + trans,
        "n_unknowns": n_eq,
    }


# ---------------------------------------------------------------------------
# 5. Pure Lean 4 Prelude Audit Harness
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
    """Audit ImpedanceBraggSieve.lean for zero imports, zero sorry/axiom, >= 13 theorems, and clean compile."""
    if not lean_path.is_file():
        raise FileNotFoundError(f"Missing Lean 4 companion: {lean_path}")
    raw = lean_path.read_text(encoding="utf-8")
    code = _strip_lean_comments(raw)
    if re.search(r"^\s*import\s+", code, flags=re.M):
        raise AssertionError("ImpedanceBraggSieve.lean must have zero external imports (pure Prelude)")
    if re.search(r"\b(sorry|sorryAx|admit|axiom)\b", code):
        raise AssertionError("Forbidden sorry/sorryAx/admit/axiom found in ImpedanceBraggSieve.lean")
    theorems = re.findall(r"\btheorem\s+(\w+)", code)
    if len(theorems) < 13:
        raise AssertionError(f"Expected >= 13 theorems in ImpedanceBraggSieve.lean, found {len(theorems)}")

    lean_bin = shutil.which("lean")
    compiled = False
    lean_version = "unavailable"
    if lean_bin:
        t0 = time.perf_counter()
        ver = subprocess.run([lean_bin, "--version"], capture_output=True, text=True, encoding="utf-8", timeout=20)
        lean_version = (ver.stdout or ver.stderr).strip().splitlines()[0] if (ver.stdout or ver.stderr) else "unknown"
        with tempfile.TemporaryDirectory() as tmpdir:
            olean_out = Path(tmpdir) / "ImpedanceBraggSieve.olean"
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
# 6. Bilingual Essay Data Dictionary (EN + Mexico City es-MX tu-form)
# ---------------------------------------------------------------------------

ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_impedance_bragg.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-22",
    "published": "2026-12-22",
    "instrument": {"kind": "impedance_bragg_sieve"},
    "instrument_kind": "impedance_bragg_sieve",
    "kicker_en": "Cross-Scale Essay · ES.17 · Movement VI · Impedance Matching & Periodic Bragg Sieves",
    "kicker_es": "Ensayo entre Escalas · ES.17 · Movimiento VI · Impedancia y Cribas de Bragg",
    "reading_time_en": "14 min read",
    "reading_time_es": "14 min de lectura",
    "seo": (
        "Impedance Mismatch, Quarter-Wave & Bragg Sieves",
        "Why adding a quarter-wave layer erases wave reflection at the geometric mean while periodic transparent bilayers open a Bragg stop band.",
        "Impedancia, Cuarto de Onda y Cribas de Bragg",
        "Por qué una capa de cuarto de onda anula la reflexión en la media geométrica mientras bicapas transparentes abren una banda prohibida de Bragg.",
    ),
    "title_en": "Adding a Layer Can Erase Reflection—or Turn Clear Glass Into a Mirror: Quarter-Wave Matching and Bragg Bandgap Sieves",
    "title_es": "Agregar Una Capa Puede Borrar el Reflejo o Volver Espejo al Vidrio Claro: Cuarto de Onda y Cribas de Bragg",
    "standfirst_en": (
        "Put one lossless slab of impedance 3 between media of impedance 1 and 9 at quarter-wave thickness and "
        "reflected power drops from 64% to 0%, boosting transmission from 36% to 100%. Now stack four transparent "
        "quarter-wave bilayers whose single boundary reflects only 11.11%, and reflection climbs to 98.45%—more than "
        "32 times darker in transmission than an incoherent ray sum predicts. Using rational algebra, transfer "
        "matrices, Chebyshev polynomials, an independent 1D boundary-value solver, and 13 Lean 4 Prelude theorems, "
        "this essay maps how wave phase flips boundaries from mirrors into open doors and back."
    ),
    "standfirst_es": (
        "Coloca una lámina sin pérdidas de impedancia 3 entre medios de impedancia 1 y 9 con espesor de cuarto de "
        "onda y la potencia reflejada cae de 64% a 0%, subiendo la transmisión de 36% a 100%. Ahora apila cuatro "
        "bicapas transparentes de cuarto de onda cuya frontera simple refleja solo 11.11%, y la reflexión sube a "
        "98.45%, más de 32 veces menos transmisión de lo que predice una suma incoherente de rayos. Con álgebra "
        "racional, matrices de transferencia, polinomios de Chebyshev, un solucionador 1D independiente y 13 teoremas "
        "en Lean 4 Prelude, este ensayo traza cómo la fase voltea fronteras de espejos a puertas abiertas y de vuelta."
    ),
    "card_dek_en": (
        "Single-interface reciprocity, quarter-wave geometric-mean matching vs. the arithmetic-mean trap, and "
        "periodic Bragg stop bands verified by Chebyshev matrices, 1D BVP Gaussian elimination, and 13 Lean 4 theorems."
    ),
    "card_dek_es": (
        "Reciprocidad de frontera simple, ajuste geométrico de cuarto de onda frente a la media aritmética y bandas "
        "prohibidas de Bragg verificados con Chebyshev, un sistema 1D independiente y 13 teoremas en Lean 4."
    ),
    "plate_caption_en": (
        "Plate ES.17 (zero-text Okabe–Ito triptych). Left: lossless slab transmittance T(δ) between Z₁ = 1 and Z₂ = 9 "
        "showing geometric-mean Z_m = 3 reaching T = 1 at δ = π/2, arithmetic-mean Z_m = 5 capping at 225/289 ≈ 0.7785, "
        "over-stiff Z_m = 10 dropping below bare T₀ = 0.36, and all curves reuniting at half-wave δ = π. Right top: "
        "Floquet half-trace τ(δ) dipping below −1 across the stop band cos²δ < R_single. Right bottom: N = 1, 2, 4 "
        "Bragg bilayer spectra plunging to T₄ = 1024/66049 ≈ 0.0155 at δ = π/2 while incoherent Stokes stays at 0.50."
    ),
    "plate_caption_es": (
        "Lámina ES.17 (tríptico Okabe–Ito sin texto). Izquierda: transmisión T(δ) de una lámina entre Z₁ = 1 y Z₂ = 9, "
        "con media geométrica Z_m = 3 llegando a T = 1 en δ = π/2, media aritmética Z_m = 5 en 225/289 ≈ 0.7785, "
        "Z_m = 10 por debajo de T₀ = 0.36 y todas las curvas reuniéndose en media onda δ = π. Derecha arriba: semitraza "
        "de Floquet τ(δ) bajando de −1 en la banda cos²δ < R_single. Derecha abajo: espectros Bragg N = 1, 2, 4 cayendo "
        "a T₄ = 1024/66049 ≈ 0.0155 en δ = π/2 mientras el modelo incoherente de Stokes queda en 0.50."
    ),
    "predict": {
        "question_en": (
            "Before scrolling: a wave travels from medium Z₁ = 1 into medium Z₂ = 9, where a bare boundary reflects "
            "64% and transmits 36%. You add a lossless quarter-wave layer right between them. Which choice of layer "
            "impedance Z_m pushes transmission all the way to 100%?"
        ),
        "question_es": (
            "Antes de bajar: una onda viaja de un medio Z₁ = 1 a otro Z₂ = 9, donde la frontera desnuda refleja 64% y "
            "transmite 36%. Agregas una capa sin pérdidas de cuarto de onda entre ambos. ¿Qué impedancia Z_m de esa "
            "capa lleva la transmisión hasta 100%?"
        ),
        "choices": [
            {
                "id": "a",
                "en": "The arithmetic midpoint Z_m = 5, halfway between 1 and 9.",
                "es": "El punto medio aritmético Z_m = 5, justo a la mitad entre 1 y 9.",
            },
            {
                "id": "b",
                "en": "The geometric mean Z_m = 3, where Z_m² = Z₁ Z₂ = 9 makes both reflections equal in size and opposite in phase.",
                "es": "La media geométrica Z_m = 3, donde Z_m² = Z₁ Z₂ = 9 iguala ambas reflexiones en tamaño con fase opuesta.",
            },
            {
                "id": "c",
                "en": "No single layer can raise transmission above 36% because every extra boundary adds another reflection.",
                "es": "Ninguna capa puede subir la transmisión arriba de 36% porque cada frontera extra suma otro reflejo.",
            },
        ],
        "answer": "b",
        "explain_en": (
            "At quarter-wave phase (δ = π/2), R_λ/4 = [(Z_m² − Z₁ Z₂) / (Z_m² + Z₁ Z₂)]². Setting Z_m = √(1 × 9) = 3 "
            "gives equal impedance ratios 3/1 = 9/3 = 3 at both faces, so the two reflected waves cancel completely "
            "(R = 0, T = 1). The arithmetic midpoint Z_m = 5 still reflects 64/289 ≈ 22.15% (T ≈ 77.85%)."
        ),
        "explain_es": (
            "En fase de cuarto de onda (δ = π/2), R_λ/4 = [(Z_m² − Z₁ Z₂) / (Z_m² + Z₁ Z₂)]². Fijar Z_m = √(1 × 9) = 3 "
            "iguala las razones 3/1 = 9/3 = 3 en ambas caras, de modo que las dos ondas reflejadas se cancelan "
            "(R = 0, T = 1). La media aritmética Z_m = 5 todavía refleja 64/289 ≈ 22.15% (T ≈ 77.85%)."
        ),
    },
    "sections": [
        {
            "id": "sec-question",
            "short_en": "I · Question",
            "short_es": "I · Pregunta",
            "h2_en": "I. When One Extra Boundary Opens a Wall—and Four Clear Layers Close It Shut",
            "h2_es": "I. Cuándo Una Frontera Extra Abre un Muro y Cuatro Capas Claras Lo Cierran",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Adding a pane of material in the path of a wave sounds like adding one more obstacle. "
                        "In ray-counting intuition, each boundary bounces away a slice of energy, so piling up more "
                        "boundaries should only dim transmission smoothly. Linear wave physics breaks that intuition "
                        "in both directions at once: one tuned quarter-wave coating can turn a 64% reflector into a "
                        "100% open window, while four stacked bilayers whose individual face reflects only 11.11% "
                        "lock together to reflect 98.45% of incoming power."
                    ),
                    "es": (
                        "Poner una lámina de material en el camino de una onda suena a sumar otro obstáculo. En la "
                        "intuición de conteo de rayos, cada frontera rebota una fracción de energía, así que apilar "
                        "más fronteras solo debería atenuar el paso de forma gradual. La física lineal de ondas rompe "
                        "esa intuición en ambos sentidos a la vez: un recubrimiento de cuarto de onda convierte un "
                        "reflector de 64% en una ventana abierta al 100%, mientras cuatro bicapas cuya cara simple "
                        "refleja apenas 11.11% se suman en fase para reflejar 98.45% de la potencia entrante."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In Plain Words · Explanation, Not a Design Method",
                    "kicker_es": "En Palabras Simples · Explicación, No Método de Diseño",
                    "paras": [
                        (
                            "Every medium resists wave motion with its own characteristic impedance Z, the ratio of "
                            "pushing effort (such as acoustic pressure or electric field) to resulting flow. When a "
                            "wave hits a sudden jump in Z, part of it bounces back. Put a second boundary a quarter "
                            "wavelength behind the first and the second echo makes a half-wavelength round trip, "
                            "returning upside down to cancel the first echo—or, in a repeating stack of alternating "
                            "high-and-low layers, all echoes return in step and reinforce into a mirror.",
                            "Cada medio resiste el paso de una onda con su propia impedancia característica Z, la "
                            "razón entre el esfuerzo que empuja (como presión acústica o campo eléctrico) y el flujo "
                            "resultante. Cuando una onda choca con un salto brusco de Z, una parte rebota. Coloca una "
                            "segunda frontera a un cuarto de longitud de onda detrás de la primera y el segundo eco "
                            "recorre media onda de ida y vuelta, regresando invertido para cancelar el primero; en "
                            "cambio, en una pila alternada de capas altas y bajas, los ecos regresan en fase y se "
                            "refuerzan como espejo.",
                        ),
                        (
                            "Scope boundary: this essay is an idealized one-dimensional, lossless, normal-incidence "
                            "mathematical explanation, not an optical, acoustic, ultrasonic, RF, seismic, or clinical "
                            "design method. None of its dimensionless impedances (Z₁, Z_m, Z₂, Z_A, Z_B), phase "
                            "angles δ, or layer counts N may be used to size, qualify, or inspect real glass, "
                            "transducers, cavities, foundations, or instruments.",
                            "Límite de alcance: este ensayo es una explicación matemática idealizada en una dimensión, "
                            "sin pérdidas y a incidencia normal, no un método de diseño óptico, acústico, ultrasónico, "
                            "de radiofrecuencia, sísmico ni clínico. Ninguna de sus impedancias adimensionales "
                            "(Z₁, Z_m, Z₂, Z_A, Z_B), fases δ ni conteos N puede usarse para dimensionar, calificar ni "
                            "inspeccionar vidrio, transductores, cavidades, cimentaciones ni instrumentos reales.",
                        ),
                    ],
                },
                {
                    "type": "analogy",
                    "kicker_en": "Everyday Analogy · Two Tied Ropes and a Plucked Stepping-Stone",
                    "kicker_es": "Analogía Cotidiana · Dos Cuerdas Atadas y un Puente Intermedio",
                    "title_en": "Why a middle rope cancels a bounce—only at the right length and weight",
                    "title_es": "Por qué una cuerda intermedia cancela el rebote solo con largo y peso justos",
                    "paras": [
                        (
                            "Imagine snapping a ripple down a light clothesline tied straight to a heavy mooring rope. "
                            "At the knot, most of the ripple snaps back toward your hand because the heavy rope barely "
                            "budges. Splice a medium-weight rope between them whose length holds exactly one quarter "
                            "of the ripple's wavelength: the wave splits into two smaller echoes that arrive back half "
                            "a cycle apart and cancel each other out. Double the ripple's frequency so the middle "
                            "section holds a full half wavelength, and the two echoes line up in phase again—the "
                            "middle rope disappears and the bounce returns in full.",
                            "Imagina mandar un pulso por una cuerda ligera atada directo a un cabo grueso. En el nudo, "
                            "casi todo el pulso rebota hacia tu mano porque el cabo pesado apenas se mueve. Empalma "
                            "entre ambas una cuerda intermedia cuyo largo mide justo un cuarto de la longitud de onda "
                            "del pulso: la onda produce dos ecos menores que regresan medio ciclo desfasados y se "
                            "cancelan entre sí. Si duplicas la frecuencia para que ese tramo mida media onda entera, "
                            "los ecos vuelven a alinearse, el tramo intermedio deja de ayudar y el rebote regresa completo.",
                        ),
                        (
                            "Where the picture stops: real ropes sag, stretch nonlinearly, and lose heat to air drag, "
                            "while real multilayer coatings and earth strata face oblique angles, polarization or "
                            "P-to-SV mode conversion, dispersion, and material absorption. The three sieves below "
                            "govern strictly lossless, dispersionless, normal-incidence 1D linear waves.",
                            "Dónde se detiene la analogía: una cuerda real cuelga, se estira de forma no lineal y "
                            "disipa energía en el aire, mientras los recubrimientos y estratos reales enfrentan "
                            "ángulos oblicuos, polarización o conversión modal P-SV, dispersión y absorción. Las tres "
                            "cribas siguientes rigen solo ondas lineales 1D sin pérdidas, sin dispersión y a incidencia normal.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "sec-interface",
            "short_en": "II · Single Interface",
            "short_es": "II · Frontera Simple",
            "h2_en": "II. Gate 1: Single-Interface Impedance Mismatch, Reciprocity, and Scale Invariance",
            "h2_es": "II. Compuerta 1: Desajuste de Frontera Simple, Reciprocidad e Invarianza de Escala",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Consider a harmonic 1D wave crossing at normal incidence from a lossless medium of positive "
                        "characteristic impedance Z₁ into a medium of positive impedance Z₂. Using the effort-variable "
                        "convention (acoustic pressure p, transmission-line voltage V, shear stress σ, or electric "
                        "field E with Z = √(μ/ε)), continuity of effort and flow yields the amplitude reflection "
                        "coefficient Γ = (Z₂ − Z₁) / (Z₂ + Z₁). In non-magnetic optics written in refractive index "
                        "n ∝ 1/Z, the sign of Γ flips while power reflectance R = Γ² and transmittance T stay identical."
                    ),
                    "es": (
                        "Considera una onda armónica 1D que cruza a incidencia normal de un medio sin pérdidas de "
                        "impedancia positiva Z₁ a otro de impedancia positiva Z₂. Bajo la convención de variable de "
                        "esfuerzo (presión acústica p, voltaje V, esfuerzo cortante σ o campo eléctrico E con "
                        "Z = √(μ/ε)), la continuidad de esfuerzo y flujo da el coeficiente de reflexión en amplitud "
                        "Γ = (Z₂ − Z₁) / (Z₂ + Z₁). En óptica no magnética escrita con índice n ∝ 1/Z, el signo de "
                        "Γ se invierte mientras la reflectancia R = Γ² y la transmitancia T permanecen idénticas."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 1 · Single-Interface Power Reflectance, Transmittance & Reciprocity",
                    "label_es": "Compuerta 1 · Reflectancia, Transmitancia y Reciprocidad de Frontera Simple",
                    "formula": "R(Z₁, Z₂) = [(Z₂ − Z₁) / (Z₂ + Z₁)]²   |   T(Z₁, Z₂) = 4 Z₁ Z₂ / (Z₁ + Z₂)²   |   R + T = 1",
                    "note_en": (
                        "Only the ratio ρ = Z₂ / Z₁ matters: scaling both impedances by any λ > 0 leaves R and T "
                        "unchanged. Swapping Z₁ ↔ Z₂ preserves R and T identically (reciprocity) while flipping Γ "
                        "to −Γ (a π phase shift on the soft-to-stiff vs. stiff-to-soft bounce). Verified in Lean 4 "
                        "Theorems 2–5."
                    ),
                    "note_es": (
                        "Solo importa la razón ρ = Z₂ / Z₁: escalar ambas impedancias por cualquier λ > 0 deja "
                        "intactos R y T. Intercambiar Z₁ ↔ Z₂ conserva R y T por igual (reciprocidad) pero invierte "
                        "Γ en −Γ (un giro de fase π entre salto blando-duro y duro-blando). Verificado en los "
                        "Teoremas 2–5 de Lean 4."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Two rational benchmarks anchor the scale of impedance walls. At a modest contrast Z₂ / Z₁ = 2 "
                        "(Z₁ = 1, Z₂ = 2), a single boundary bounces back only R_single = (1/3)² = 1/9 ≈ 11.11% and "
                        "transmits 8/9 ≈ 88.89%. At Z₂ / Z₁ = 9 (Z₁ = 1, Z₂ = 9), reflection climbs to R₀ = (8/10)² = "
                        "16/25 = 64% (T₀ = 9/25 = 36%). Push the contrast to Z₂ / Z₁ = 100 and R jumps to "
                        "9801/10201 ≈ 96.08%, leaving T = 400/10201 ≈ 3.92% transmitted—nearly an opaque mirror "
                        "even when both media are completely lossless."
                    ),
                    "es": (
                        "Dos casos racionales anclan la escala de los muros de impedancia. Con un contraste modesto "
                        "Z₂ / Z₁ = 2 (Z₁ = 1, Z₂ = 2), una sola frontera rebota apenas R_single = (1/3)² = 1/9 ≈ 11.11% "
                        "y transmite 8/9 ≈ 88.89%. En Z₂ / Z₁ = 9 (Z₁ = 1, Z₂ = 9), la reflexión sube a "
                        "R₀ = (8/10)² = 16/25 = 64% (T₀ = 9/25 = 36%). Si llevas el contraste a Z₂ / Z₁ = 100, R "
                        "salta a 9801/10201 ≈ 96.08% y deja pasar solo T = 400/10201 ≈ 3.92%, casi un espejo opaco "
                        "aun cuando ambos medios no tienen pérdidas."
                    ),
                },
            ],
        },
        {
            "id": "sec-quarterwave",
            "short_en": "III · Quarter-Wave",
            "short_es": "III · Cuarto de Onda",
            "h2_en": "III. Gate 2: Quarter-Wave Matching, the Arithmetic-Mean Trap, and Half-Wave Invisibility",
            "h2_es": "III. Compuerta 2: Ajuste de Cuarto de Onda, la Trampa Aritmética y la Invisibilidad de Media Onda",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Insert a single lossless slab of impedance Z_m > 0 and phase thickness δ = k_m d between Z₁ "
                        "and Z₂. Under e^{+iωt} time dependence, propagating effort and flow across the slab multiplies "
                        "by the unimodular 2×2 transfer matrix M_m(δ) with diagonal entries cos δ and off-diagonal "
                        "entries i Z_m sin δ and (i / Z_m) sin δ (det M_m = 1). Solving boundary continuity yields "
                        "the exact lossless slab transmittance for every phase δ."
                    ),
                    "es": (
                        "Inserta una sola lámina sin pérdidas de impedancia Z_m > 0 y espesor de fase δ = k_m d entre "
                        "Z₁ y Z₂. Con dependencia temporal e^{+iωt}, propagar esfuerzo y flujo por la lámina multiplica "
                        "por la matriz unimodular 2×2 M_m(δ) con cos δ en la diagonal y i Z_m sin δ e (i / Z_m) sin δ "
                        "fuera de ella (det M_m = 1). Resolver la continuidad en las fronteras da la transmitancia "
                        "exacta de la lámina para cualquier fase δ."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 2 · Lossless Slab Transmittance & Quarter-Wave Improvement Polynomial Identity",
                    "label_es": "Compuerta 2 · Transmitancia de Lámina e Identidad Polinomial de Cuarto de Onda",
                    "formula": "T_slab(δ) = 4 Z₁ Z₂ / [(Z₁ + Z₂)² cos²δ + (Z_m + Z₁ Z₂ / Z_m)² sin²δ]   |   Z_m² (Z₁ + Z₂)² − (Z_m² + Z₁ Z₂)² = (Z_m² − Z₁²)(Z₂² − Z_m²)",
                    "note_en": (
                        "At quarter-wave δ = π/2 (cos δ = 0), R_λ/4 = [(Z_m² − Z₁ Z₂) / (Z_m² + Z₁ Z₂)]² vanishes if "
                        "and only if Z_m = √(Z₁ Z₂). By the polynomial identity on the right, for 0 < Z₁ < Z₂ a "
                        "quarter-wave layer beats the bare interface if and only if Z₁ < Z_m < Z₂; outside that open "
                        "interval it makes reflection worse. At half-wave δ = π (sin δ = 0), T_slab = T₀ for every "
                        "Z_m. Verified in Lean 4 Theorems 6–10."
                    ),
                    "note_es": (
                        "En cuarto de onda δ = π/2 (cos δ = 0), R_λ/4 = [(Z_m² − Z₁ Z₂) / (Z_m² + Z₁ Z₂)]² se anula "
                        "si y solo si Z_m = √(Z₁ Z₂). Por la identidad polinomial de la derecha, para 0 < Z₁ < Z₂ una "
                        "capa de cuarto de onda mejora la frontera desnuda si y solo si Z₁ < Z_m < Z₂; fuera de ese "
                        "intervalo empeora la reflexión. En media onda δ = π (sin δ = 0), T_slab = T₀ para todo Z_m. "
                        "Verificado en los Teoremas 6–10 de Lean 4."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Between Z₁ = 1 and Z₂ = 9 (bare R₀ = 16/25 = 64%, T₀ = 9/25 = 36%), the geometric mean "
                        "Z_m = 3 splits the contrast into two equal jumps of factor 3, erasing reflection completely "
                        "(R_λ/4 = 0, T_λ/4 = 1). Choosing the naive arithmetic midpoint Z_m = 5 instead leaves "
                        "R_λ/4 = (16/34)² = 64/289 ≈ 22.15% reflected (T_λ/4 = 225/289 ≈ 77.85%), failing an "
                        "illustrative 0.90 transmittance floor—our Gate 2 planted defect. Worse still, picking an "
                        "over-stiff coating Z_m = 10 (> Z₂) drives reflectance to 8281/11881 ≈ 69.70% (worse than "
                        "the bare 64% wall), and an under-soft layer Z_m = 0.5 (< Z₁) pushes reflectance to "
                        "1225/1369 ≈ 89.48%. At twice the frequency (δ = π), even the matched Z_m = 3 slab vanishes "
                        "from the algebra (M_m(π) = −I) and transmission snaps straight back to 36%."
                    ),
                    "es": (
                        "Entre Z₁ = 1 y Z₂ = 9 (desnuda R₀ = 16/25 = 64%, T₀ = 9/25 = 36%), la media geométrica "
                        "Z_m = 3 reparte el salto en dos razones iguales de factor 3 y borra la reflexión por "
                        "completo (R_λ/4 = 0, T_λ/4 = 1). Elegir la media aritmética Z_m = 5 deja todavía "
                        "R_λ/4 = (16/34)² = 64/289 ≈ 22.15% reflejado (T_λ/4 = 225/289 ≈ 77.85%), fallando un piso "
                        "ilustrativo de 0.90 (el defecto plantado de la Compuerta 2). Peor aún, un recubrimiento "
                        "más rígido Z_m = 10 (> Z₂) sube la reflectancia a 8281/11881 ≈ 69.70% (peor que el 64% "
                        "desnudo), y uno más blando Z_m = 0.5 (< Z₁) la sube a 1225/1369 ≈ 89.48%. Al doble de "
                        "frecuencia (δ = π), hasta la capa ajustada Z_m = 3 desaparece del álgebra (M_m(π) = −I) y "
                        "la transmisión regresa de golpe a 36%."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 1 · Lossless Slab Between Z₁ = 1 and Z₂ = 9 (Bare R₀ = 16/25 = 64%, T₀ = 9/25 = 36%) (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 1 · Lámina Sin Pérdidas Entre Z₁ = 1 y Z₂ = 9 (Desnuda R₀ = 16/25 = 64%, T₀ = 9/25 = 36%) (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Layer Z_m & phase δ", "Rational R", "Rational T", "1D BVP T", "Vs. bare 0.36", "Regime (T ≥ 0.90)"],
                    "headers_es": ["Capa Z_m y fase δ", "R racional", "T racional", "T BVP 1D", "Vs. desnuda 0.36", "Régimen (T ≥ 0.90)"],
                    "rows": [
                        [("Z_m = 3, δ = π/2 (geom. mean)", "Z_m = 3, δ = π/2 (media geom.)"), ("0/1", "0/1"), ("1/1 (1.0000)", "1/1 (1.0000)"), ("1.0000", "1.0000"), ("+0.6400", "+0.6400"), ("PASS · Zero reflection", "PASA · Reflexión nula")],
                        [("Z_m = 5, δ = π/2 (arith. mean)", "Z_m = 5, δ = π/2 (media aritm.)"), ("64/289", "64/289"), ("225/289 (0.7785)", "225/289 (0.7785)"), ("0.7785", "0.7785"), ("+0.4185", "+0.4185"), ("FAIL · 22.15% reflected", "FALLA · 22.15% reflejado")],
                        [("Z_m = 10, δ = π/2 (Z_m > Z₂)", "Z_m = 10, δ = π/2 (Z_m > Z₂)"), ("8281/11881", "8281/11881"), ("3600/11881 (0.3030)", "3600/11881 (0.3030)"), ("0.3030", "0.3030"), ("−0.0570", "−0.0570"), ("FAIL · Worse than bare", "FALLA · Peor que desnuda")],
                        [("Z_m = 0.5, δ = π/2 (Z_m < Z₁)", "Z_m = 0.5, δ = π/2 (Z_m < Z₁)"), ("1225/1369", "1225/1369"), ("144/1369 (0.1052)", "144/1369 (0.1052)"), ("0.1052", "0.1052"), ("−0.2548", "−0.2548"), ("FAIL · Worse than bare", "FALLA · Peor que desnuda")],
                        [("Z_m = 3, δ = π (half-wave)", "Z_m = 3, δ = π (media onda)"), ("16/25", "16/25"), ("9/25 (0.3600)", "9/25 (0.3600)"), ("0.3600", "0.3600"), ("0.0000", "0.0000"), ("FAIL · Layer invisible", "FALLA · Capa invisible")],
                    ],
                },
            ],
        },
        {
            "id": "sec-bragg",
            "short_en": "IV · Bragg Bandgap",
            "short_es": "IV · Banda de Bragg",
            "h2_en": "IV. Gate 3: Periodic Bragg Bilayers, the Stop-Band Edge Identity, and the 32.25× Coherent Gap",
            "h2_es": "IV. Compuerta 3: Bicapas Periódicas de Bragg, Identidad de Borde y Brecha Coherente de 32.25×",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Now reverse the trick. Stack N alternating equal-phase bilayers of impedances Z_A and Z_B "
                        "(δ_A = δ_B = δ) inside a symmetric ambient medium Z_L = Z_R = Z₀. One unit cell has "
                        "unimodular transfer matrix M_cell(δ) = M_A(δ) M_B(δ) with det M_cell = 1 and Floquet "
                        "half-trace τ(δ) = (1/2) Tr(M_cell) = 1 − [(Z_A + Z_B)² / (2 Z_A Z_B)] sin²δ. Because "
                        "(Z_A + Z_B)² ≥ 4 Z_A Z_B, τ(δ) never exceeds +1 for equal-phase bilayers, so odd-order "
                        "stop bands open wherever τ(δ) < −1—and the band-edge condition links Gate 3 straight back "
                        "to Gate 1's single-interface reflectance."
                    ),
                    "es": (
                        "Ahora invierte el truco. Apila N bicapas alternadas de igual fase con impedancias Z_A y Z_B "
                        "(δ_A = δ_B = δ) dentro de un medio ambiente simétrico Z_L = Z_R = Z₀. Una celda unitaria "
                        "tiene matriz unimodular M_cell(δ) = M_A(δ) M_B(δ) con det M_cell = 1 y semitraza de Floquet "
                        "τ(δ) = (1/2) Tr(M_cell) = 1 − [(Z_A + Z_B)² / (2 Z_A Z_B)] sin²δ. Como (Z_A + Z_B)² ≥ "
                        "4 Z_A Z_B, τ(δ) nunca supera +1 en bicapas de igual fase, así que las bandas prohibidas "
                        "impares se abren cuando τ(δ) < −1, y la condición de borde enlaza la Compuerta 3 directo "
                        "con la reflectancia simple de la Compuerta 1."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 3 · Bragg Stop-Band Edge Identity & Symmetric-Ambient N-Bilayer Center Transmission",
                    "label_es": "Compuerta 3 · Identidad de Borde de Bragg y Transmisión Central de N Bicapas",
                    "formula": "τ(δ) < −1   ⟺   cos²δ < [(Z_A − Z_B) / (Z_A + Z_B)]² = R_single(Z_A, Z_B)   |   T_N(π/2) = 4 (Z_A Z_B)^(2N) / (Z_A^(2N) + Z_B^(2N))²",
                    "note_en": (
                        "At δ = π/2, M_cell = diag(−Z_A/Z_B, −Z_B/Z_A) is diagonal, so in symmetric ambient "
                        "Z_L = Z_R = Z₀ the ambient impedance cancels identically from T_N(π/2) while off-center "
                        "phases δ ≠ π/2 still depend on Z₀ through off-diagonal terms. By Cayley–Hamilton, "
                        "M_cell^N = U_{N−1}(τ) M_cell − U_{N−2}(τ) I (U_{−1} = 0, U_0 = 1). Verified in Lean 4 "
                        "Theorems 11–13."
                    ),
                    "note_es": (
                        "En δ = π/2, M_cell = diag(−Z_A/Z_B, −Z_B/Z_A) es diagonal, así que en ambiente simétrico "
                        "Z_L = Z_R = Z₀ la impedancia externa se cancela por completo en T_N(π/2), mientras fases "
                        "fuera del centro δ ≠ π/2 sí dependen de Z₀ por los términos fuera de la diagonal. Por "
                        "Cayley–Hamilton, M_cell^N = U_{N−1}(τ) M_cell − U_{N−2}(τ) I (U_{−1} = 0, U_0 = 1). "
                        "Verificado en los Teoremas 11–13 de Lean 4."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Test this formula on weakly contrasting transparent layers Z_A = 1, Z_B = 2 embedded in "
                        "Z₀ = Z_A = 1. A single A|B boundary reflects only R_single = 1/9 ≈ 11.11% (cos²δ < 1/9, "
                        "stop-band half-width arcsin(1/3) ≈ 0.1082 π). Because Z₀ = Z_A eliminates the entry step, "
                        "an N-bilayer stack has exactly 2N active interfaces of reflectance 1/9. In the incoherent "
                        "Stokes pile-of-plates model, resistances add linearly: (1 − T_Stokes) / T_Stokes = "
                        "2N · R_single / (1 − R_single) = 2N / 8, giving T_Stokes = 4 / (4 + N). At N = 4 bilayers "
                        "(8 active interfaces), incoherent Stokes predicts T_Stokes = 1/2 = 50%, whereas coherent "
                        "Bragg interference collapses transmission to T₄ = 1024/66049 ≈ 1.55% (R₄ = 65025/66049 ≈ "
                        "98.45%)—a 66049/2048 ≈ 32.25× overestimate by the incoherent proxy. Yet at δ = π (half-wave), "
                        "the very same 4-bilayer mirror turns 100% transparent (M_cell(π) = I, T₄ = 1) while "
                        "incoherent Stokes stays stuck at 50%. Both our Chebyshev matrix solver and our independent "
                        "18×18 complex 1D boundary-value solver match all coherent entries to within 10⁻¹²."
                    ),
                    "es": (
                        "Prueba esta fórmula en capas transparentes de bajo contraste Z_A = 1, Z_B = 2 dentro de "
                        "Z₀ = Z_A = 1. Una sola frontera A|B refleja apenas R_single = 1/9 ≈ 11.11% (cos²δ < 1/9, "
                        "semiancho de banda arcsin(1/3) ≈ 0.1082 π). Como Z₀ = Z_A elimina el salto de entrada, una "
                        "pila de N bicapas tiene exactamente 2N fronteras activas de reflectancia 1/9. En el modelo "
                        "incoherente de pila de placas de Stokes, las resistencias se suman linealmente: "
                        "(1 − T_Stokes) / T_Stokes = 2N · R_single / (1 − R_single) = 2N / 8, dando "
                        "T_Stokes = 4 / (4 + N). Con N = 4 bicapas (8 fronteras activas), Stokes incoherente predice "
                        "T_Stokes = 1/2 = 50%, mientras la interferencia coherente de Bragg desploma la transmisión "
                        "a T₄ = 1024/66049 ≈ 1.55% (R₄ = 65025/66049 ≈ 98.45%), una sobrestimación de "
                        "66049/2048 ≈ 32.25× del proxy incoherente. Sin embargo, en δ = π (media onda), ese mismo "
                        "espejo de 4 bicapas se vuelve 100% transparente (M_cell(π) = I, T₄ = 1) mientras Stokes "
                        "sigue fijo en 50%. Tanto el solucionador de Chebyshev como el sistema complejo 1D "
                        "independiente de 18×18 coinciden con cada valor coherente dentro de 10⁻¹²."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 2 · Periodic Bragg Stack (Z_A = 1, Z_B = 2, Z₀ = 1, R_single = 1/9) Coherent vs. Incoherent Stokes (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 2 · Pila de Bragg (Z_A = 1, Z_B = 2, Z₀ = 1, R_single = 1/9) Coherente vs. Stokes Incoherente (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Bilayers N (2N faces)", "Coherent T_N(π/2)", "Coherent R_N(π/2)", "1D BVP T_N(π/2)", "Stokes T_incoh", "Stokes / Coherent"],
                    "headers_es": ["Bicapas N (2N caras)", "T_N(π/2) coherente", "R_N(π/2) coherente", "T_N(π/2) BVP 1D", "T_incoh Stokes", "Stokes / Coherente"],
                    "rows": [
                        [("N = 1 (2 faces)", "N = 1 (2 caras)"), ("16/25 (0.6400)", "16/25 (0.6400)"), ("9/25 (36.00%)", "9/25 (36.00%)"), ("0.6400", "0.6400"), ("4/5 (0.8000)", "4/5 (0.8000)"), ("1.25×", "1.25×")],
                        [("N = 2 (4 faces)", "N = 2 (4 caras)"), ("64/289 (0.2215)", "64/289 (0.2215)"), ("225/289 (77.85%)", "225/289 (77.85%)"), ("0.2215", "0.2215"), ("2/3 (0.6667)", "2/3 (0.6667)"), ("3.01×", "3.01×")],
                        [("N = 4 (8 faces)", "N = 4 (8 caras)"), ("1024/66049 (0.0155)", "1024/66049 (0.0155)"), ("65025/66049 (98.45%)", "65025/66049 (98.45%)"), ("0.0155", "0.0155"), ("1/2 (0.5000)", "1/2 (0.5000)"), ("32.25×", "32.25×")],
                        [("N = 6 (12 faces)", "N = 6 (12 caras)"), ("16384/16785409 (0.000976)", "16384/16785409 (0.000976)"), ("99.9024%", "99.9024%"), ("0.000976", "0.000976"), ("2/5 (0.4000)", "2/5 (0.4000)"), ("409.80×", "409.80×")],
                        [("N = 4 at δ = π (pass)", "N = 4 en δ = π (paso)"), ("1/1 (1.0000)", "1/1 (1.0000)"), ("0/1 (0.00%)", "0/1 (0.00%)"), ("1.0000", "1.0000"), ("1/2 (0.5000)", "1/2 (0.5000)"), ("0.50×", "0.50×")],
                    ],
                },
            ],
        },
        {
            "id": "sec-scales",
            "short_en": "V · Cross-Scale Ledger",
            "short_es": "V · Escalas y Límites",
            "h2_en": "V. Across Scales: Coatings, Fiber Bragg Bridges, Photonic Crystals, Acoustics & Seismic Waves",
            "h2_es": "V. Entre Escalas: Recubrimientos, Sensores Bragg en Puentes, Fotónica, Acústica y Ondas Sísmicas",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Wave reflection, impedance contrast, and coherent phase interference recur across optical, "
                        "structural, acoustic, and geophysical wave platforms. In radiative and optical engineering, "
                        "selectively emitting SiO thin films (Granqvist & Hjortsberg 1981) and alternating multilayer "
                        "photonic stacks (Raman et al. 2014) shape reflection and thermal emission across distinct "
                        "wavelength bands, while surface reflectance models (Cook & Torrance 1982) and biological "
                        "optical reflection structures in Saharan silver ants (Shi et al. 2015) rely on interface "
                        "reflection across comparable wavelength scales. In civil structural health monitoring, fiber "
                        "Bragg grating sensors on the Tsing Ma bridge (Chan et al. 2006) track strain through shifts "
                        "in a periodic Bragg reflection band."
                    ),
                    "es": (
                        "La reflexión de ondas, el contraste de impedancia y la interferencia coherente de fase "
                        "reaparecen en plataformas ópticas, estructurales, acústicas y geofísicas. En ingeniería "
                        "óptica y radiativa, las películas delgadas de SiO de emisión selectiva (Granqvist y "
                        "Hjortsberg 1981) y las pilas fotónicas multicapa alternadas (Raman et al. 2014) moldean la "
                        "reflexión y la emisión térmica en distintas bandas de longitud de onda, mientras los modelos "
                        "de reflectancia superficial (Cook y Torrance 1982) y las estructuras de reflexión óptica en "
                        "hormigas plateadas del Sahara (Shi et al. 2015) operan sobre reflexión en interfaces a "
                        "escalas comparables. En monitoreo estructural civil, los sensores de rejilla de Bragg en "
                        "fibra del puente Tsing Ma (Chan et al. 2006) miden deformación mediante corrimientos de "
                        "una banda periódica de Bragg."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Across periodic photonic crystals, Floquet–Bloch bandgaps underlie directional waveguide "
                        "proposals and backscattering-immune topological electromagnetic states (Haldane & Raghu "
                        "2008; Wang et al. 2009). In acoustics and ultrasonics, effective impedance contrast and "
                        "periodic or resonant architectures govern sound absorption and ultrasonic metamaterial "
                        "response (Fang et al. 2006; Yang & Sheng 2017), while in geophysics coda-wave "
                        "interferometry (Snieder 2006) exploits coherent phase sensitivity across multiply scattered "
                        "wave paths. Throughout all of these domains, the idealized 1D sieves in this essay remain "
                        "educational abstractions—never engineering codes, laboratory calibrations, or clinical "
                        "specifications—that isolate why coherent phase interference defeats ray-counting averages."
                    ),
                    "es": (
                        "En cristales fotónicos periódicos, las bandas prohibidas de Floquet–Bloch sustentan guías "
                        "de onda direccionales y estados electromagnéticos topológicos inmunes a la retrodispersión "
                        "(Haldane y Raghu 2008; Wang et al. 2009). En acústica y ultrasonido, el contraste efectivo "
                        "de impedancia y las arquitecturas periódicas o resonantes rigen la absorción sonora y los metamateriales "
                        "ultrasónicos (Fang et al. 2006; Yang y Sheng 2017), mientras en geofísica la interferometría "
                        "de ondas de coda (Snieder 2006) aprovecha la sensibilidad de fase coherente en trayectorias "
                        "múltiples. En todos estos ámbitos, las cribas ideales 1D de este ensayo son abstracciones "
                        "educativas —nunca códigos de diseño, calibraciones ni especificaciones clínicas— que aíslan "
                        "por qué la interferencia coherente de fase derrota los promedios de conteo de rayos."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Effort Convention vs. Optical Refractive Index",
            "label_es": "Nota al Margen 1 · Convención de Esfuerzo vs. Índice Óptico",
            "en": (
                "With effort reflection Γ = (Z₂ − Z₁)/(Z₂ + Z₁), entering a stiffer medium (Z₂ > Z₁) gives Γ > 0. "
                "In non-magnetic optics where Z = Z_vac / n, Γ_E = (n₁ − n₂)/(n₁ + n₂) flips sign while R = Γ² "
                "and T = 1 − R remain identical."
            ),
            "es": (
                "Con reflexión de esfuerzo Γ = (Z₂ − Z₁)/(Z₂ + Z₁), entrar a un medio más rígido (Z₂ > Z₁) da "
                "Γ > 0. En óptica no magnética donde Z = Z_vac / n, Γ_E = (n₁ − n₂)/(n₁ + n₂) cambia de signo "
                "pero R = Γ² y T = 1 − R siguen idénticos."
            ),
        },
        {
            "label_en": "Sidenote 2 · Symmetric Ambient Cancellation & Off-Center Dependence",
            "label_es": "Nota al Margen 2 · Cancelación en Ambiente Simétrico y Dependencia Fuera del Centro",
            "en": (
                "In Gate 3, Z₀ cancels from T_N(π/2) and T_N(π) = 1 holds specifically when Z_L = Z_R = Z₀. "
                "Away from δ = π/2 or when Z_L ≠ Z_R, off-diagonal transfer-matrix terms couple to both ambient "
                "impedances; our verifier cross-checks both symmetric and asymmetric cases."
            ),
            "es": (
                "En la Compuerta 3, Z₀ se cancela en T_N(π/2) y T_N(π) = 1 vale específicamente cuando Z_L = Z_R = Z₀. "
                "Fuera de δ = π/2 o cuando Z_L ≠ Z_R, los términos fuera de la diagonal se acoplan a ambas "
                "impedancias externas; nuestro verificador comprueba ambos casos."
            ),
        },
        {
            "label_en": "Sidenote 3 · Counting Active Interfaces in the Stokes Baseline",
            "label_es": "Nota al Margen 3 · Conteo de Fronteras Activas en Stokes",
            "en": (
                "An N-bilayer stack (Z_A, Z_B)^N in general Z₀ has 2N + 1 interfaces (Z₀|A, 2N − 1 internal A|B, "
                "and B|Z₀). Pinning Z₀ = Z_A sets R_{0A} = 0, leaving 2N identical interfaces of reflectance "
                "R_single = 1/9 and exact T_Stokes = (1 − R_single) / (1 + (2N − 1) R_single)."
            ),
            "es": (
                "Una pila de N bicapas (Z_A, Z_B)^N en un medio Z₀ general tiene 2N + 1 fronteras (Z₀|A, 2N − 1 "
                "internas A|B y B|Z₀). Fijar Z₀ = Z_A hace R_{0A} = 0, dejando 2N fronteras iguales de "
                "reflectancia R_single = 1/9 y T_Stokes = (1 − R_single) / (1 + (2N − 1) R_single)."
            ),
        },
        {
            "label_en": "Sidenote 4 · Non-Design Boundary & Illustrative Inputs (Derived, Not Measured)",
            "label_es": "Nota al Margen 4 · Límite No-Diseño y Entradas Ilustrativas (Derivado, No Medido)",
            "en": (
                "Dimensionless impedances (Z₁ = 1, Z₂ = 9, Z_m ∈ [0.5, 10], Z_A = 1, Z_B ∈ {2, 3, 4}), "
                "phase δ ∈ [0, π], bilayer counts N ∈ [1, 8], and thresholds (T ≥ 0.90, T_N ≤ 0.05) are "
                "illustrative model inputs (DERIVED, NOT MEASURED), not optical, acoustic, seismic, or clinical rules."
            ),
            "es": (
                "Las impedancias adimensionales (Z₁ = 1, Z₂ = 9, Z_m ∈ [0.5, 10], Z_A = 1, Z_B ∈ {2, 3, 4}), "
                "la fase δ ∈ [0, π], el conteo N ∈ [1, 8] y los umbrales (T ≥ 0.90, T_N ≤ 0.05) son entradas "
                "ilustrativas (DERIVADO, NO MEDIDO), no normas ópticas, acústicas, sísmicas ni clínicas."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES17-GRANQVIST1981",
            "citation": "Granqvist, C. G., & Hjortsberg, A. — Radiative cooling to low temperatures: General considerations and application to selectively emitting SiO films, Journal of Applied Physics 52(6), 4205–4220",
            "doi": "10.1063/1.329270",
            "year": 1981,
            "role_en": "Reference on selectively emitting optical thin films and spectral reflectance.",
            "role_es": "Referencia sobre películas delgadas ópticas de emisión selectiva y reflectancia espectral.",
        },
        {
            "id": "ES17-COOK1982",
            "citation": "Cook, R. L., & Torrance, K. E. — A Reflectance Model for Computer Graphics, ACM Transactions on Graphics 1(1), 7–24",
            "doi": "10.1145/357290.357293",
            "year": 1982,
            "role_en": "Reference on physically based Fresnel surface reflectance modeling.",
            "role_es": "Referencia sobre modelado físico de reflectancia superficial de Fresnel.",
        },
        {
            "id": "ES17-CHAN2006",
            "citation": "Chan, T. H. T., Yu, L., Tam, H. Y., Ni, Y. Q., Liu, S. Y., Chung, W. H., & Cheng, L. K. — Fiber Bragg grating sensors for structural health monitoring of Tsing Ma bridge: Background and experimental observation, Engineering Structures 28(5), 648–659",
            "doi": "10.1016/j.engstruct.2005.09.018",
            "year": 2006,
            "role_en": "Reference on periodic fiber Bragg grating optical reflection sensors in civil bridge monitoring.",
            "role_es": "Referencia sobre sensores de rejilla de Bragg en fibra óptica para monitoreo de puentes.",
        },
        {
            "id": "ES17-FANG2006",
            "citation": "Fang, N., Xi, D., Xu, J., Ambati, M., Srituravanich, W., Sun, C., & Zhang, X. — Ultrasonic metamaterials with negative modulus, Nature Materials 5(6), 452–456",
            "doi": "10.1038/nmat1644",
            "year": 2006,
            "role_en": "Reference on ultrasonic wave metamaterials with engineered effective acoustic response.",
            "role_es": "Referencia sobre metamateriales ultrasónicos con respuesta acústica efectiva diseñada.",
        },
        {
            "id": "ES17-SNIEDER2006",
            "citation": "Snieder, R. — The Theory of Coda Wave Interferometry, Pure and Applied Geophysics 163(2–3), 455–473",
            "doi": "10.1007/s00024-005-0026-6",
            "year": 2006,
            "role_en": "Reference on coherent phase sensitivity in multiply scattered geophysical waves.",
            "role_es": "Referencia sobre sensibilidad coherente de fase en ondas geofísicas con dispersión múltiple.",
        },
        {
            "id": "ES17-HALDANE2008",
            "citation": "Haldane, F. D. M., & Raghu, S. — Possible Realization of Directional Optical Waveguides in Photonic Crystals with Broken Time-Reversal Symmetry, Physical Review Letters 100(1), 013904",
            "doi": "10.1103/physrevlett.100.013904",
            "year": 2008,
            "role_en": "Reference on photonic crystal bandgaps and directional optical waveguides.",
            "role_es": "Referencia sobre bandas prohibidas en cristales fotónicos y guías de onda direccionales.",
        },
        {
            "id": "ES17-WANG2009",
            "citation": "Wang, Z., Chong, Y., Joannopoulos, J. D., & Soljačić, M. — Observation of unidirectional backscattering-immune topological electromagnetic states, Nature 461(7265), 772–775",
            "doi": "10.1038/nature08293",
            "year": 2009,
            "role_en": "Reference on experimental electromagnetic bandgap states resistant to back-reflection.",
            "role_es": "Referencia sobre observación experimental de estados electromagnéticos inmunes a retrodispersión.",
        },
        {
            "id": "ES17-RAMAN2014",
            "citation": "Raman, A. P., Anoma, M. A., Zhu, L., Rephaeli, E., & Fan, S. — Passive radiative cooling below ambient air temperature under direct sunlight, Nature 515(7528), 540–544",
            "doi": "10.1038/nature13883",
            "year": 2014,
            "role_en": "Reference on multilayer photonic stacks tailoring optical reflectance and infrared emission.",
            "role_es": "Referencia sobre pilas fotónicas multicapa que ajustan reflectancia óptica y emisión infrarroja.",
        },
        {
            "id": "ES17-SHI2015",
            "citation": "Shi, N. N., Tsai, C.-C., Camino, F., Bernard, G. D., Yu, N., & Wehner, R. — Keeping cool: Enhanced optical reflection and radiative heat dissipation in Saharan silver ants, Science 349(6245), 298–301",
            "doi": "10.1126/science.aab3564",
            "year": 2015,
            "role_en": "Reference on biological optical reflection structures across visible and infrared wavelengths.",
            "role_es": "Referencia sobre estructuras biológicas de reflexión óptica en el visible e infrarrojo.",
        },
        {
            "id": "ES17-YANG2017",
            "citation": "Yang, M., & Sheng, P. — Sound Absorption Structures: From Porous Media to Acoustic Metamaterials, Annual Review of Materials Research 47, 83–114",
            "doi": "10.1146/annurev-matsci-070616-124032",
            "year": 2017,
            "role_en": "Review of acoustic impedance matching and structured wave-control architectures.",
            "role_es": "Revisión sobre ajuste de impedancia acústica y arquitecturas estructuradas de control de ondas.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_impedance_bragg.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational "
        "impedance, quarter-wave and Bragg kernels, Chebyshev matrix and independent 1D BVP Gaussian-elimination "
        "cross-checks, 13-theorem Lean 4 Prelude companion, and Python verifier were drafted with AI assistance "
        "and checked against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los núcleos "
        "racionales de impedancia, cuarto de onda y Bragg, las comprobaciones con Chebyshev y el sistema 1D "
        "independiente, los 13 teoremas en Lean 4 Prelude y el verificador en Python se redactaron con apoyo de IA "
        "y DOIs en caché."
    ),
}
