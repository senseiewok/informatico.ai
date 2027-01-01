#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.10: Haldane-Raghu photonic Chern insulator model.

Checks:
1. Analytical and numerical radial quadrature of the two-valley continuum Dirac Berry
   curvature Omega_-(tau, q) = tau_z * v_D^2 * M_tau / (2 * (v_D^2 * q^2 + M_tau^2)^(3/2))
   with M_K = m_P + m_T (tau_z = +1) and M_K' = m_P - m_T (tau_z = -1), yielding
   C = (sgn(m_P + m_T) - sgn(m_P - m_T)) / 2 in {-1, 0, +1}.
2. Independent discrete Brillouin-zone lattice Chern number via the gauge-invariant
   Fukui-Hatsugai-Suzuki (FHS) U(1) plaquette link product on the 2D Haldane honeycomb
   Bloch Hamiltonian H(k) = d(k) . sigma across an N x N reciprocal grid, confirming
   C = +1 (m_T = 0.55), C = 0 (m_T = 0.15), and C = -1 (m_T = -0.55) at m_P = 0.25.
3. Exact gap-closing boundary handling at |m_T| = |m_P| (where M_K' = 0 closes the bulk
   gap and the Chern number is undefined).
4. Exact reference readouts for the page's illustrative slider model (assumed linear
   bandgap scale factor 47.3 and piecewise-linear forward transmission curves), negative
   input validation, and --planted-defect failure (must fail even under python -O).

Explanatory wave-physics teaching model only; illustrative transmission values are not
electromagnetic FDTD simulations or laboratory measurements.
"""
from __future__ import annotations

import argparse
import cmath
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

# Stated model constants matching src/modules/solvers.mjs ("p10")
M_P_FIXED = 0.25              # Fixed assumed spatial-inversion-breaking mass
DEFAULT_M_T = 0.55            # Default time-reversal-breaking mass
DEFAULT_SIGMA_DEF = 0.30      # Default lattice defect perturbation
M_T_MIN = 0.05
M_T_MAX = 0.90
SIGMA_DEF_MIN = 0.0
SIGMA_DEF_MAX = 0.80
GAP_CLOSING_TOL = 1e-12

# Assumed illustrative slider scaling coefficients (explicitly disclosed in prose)
GAP_PCT_SCALE = 47.3          # Relative bandgap (%) = 47.3 * |m_T - m_P|
TOPO_TRANS_BASE = 99.9        # Illustrative C=+1 transmission intercept (%)
TOPO_TRANS_SLOPE = 0.4        # Illustrative C=+1 transmission slope per sigma_def
TOPO_TRANS_FLOOR = 96.5       # Illustrative C=+1 transmission floor (%)
TRIV_TRANS_BASE = 92.0        # Illustrative C=0 transmission intercept (%)
TRIV_TRANS_SLOPE = 85.0       # Illustrative C=0 transmission slope per sigma_def
TRIV_TRANS_FLOOR = 18.0       # Illustrative C=0 transmission floor (%)


def _js_fixed(val: float, digits: int) -> str:
    """Half-up fixed-decimal formatting matching JS Number.prototype.toFixed."""
    q = Decimal(10) ** (-digits)
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def valley_dirac_masses(m_t: float, m_p: float = M_P_FIXED) -> tuple[float, float]:
    """Return valley Dirac masses (M_K, M_K') = (m_P + m_T, m_P - m_T)."""
    if not math.isfinite(m_t):
        raise ValueError(f"m_t must be finite: {m_t!r}")
    if not math.isfinite(m_p):
        raise ValueError(f"m_p must be finite: {m_p!r}")
    return m_p + m_t, m_p - m_t


def analytical_valley_chern(
    m_t: float,
    m_p: float = M_P_FIXED,
    *,
    planted_defect: bool = False,
) -> int:
    """Exact two-valley Dirac Chern number C = (sgn(M_K) - sgn(M_K')) / 2."""
    m_k, m_kp = valley_dirac_masses(m_t, m_p)
    if abs(m_k) < GAP_CLOSING_TOL or abs(m_kp) < GAP_CLOSING_TOL:
        raise ValueError(
            f"Bulk bandgap closes at |m_t| == m_p ({m_t!r}, {m_p!r}); Chern number is undefined"
        )
    s_k = 1 if m_k > 0.0 else -1
    s_kp = 1 if m_kp > 0.0 else -1
    if planted_defect:
        # Planted defect: adds instead of subtracts valley signs (wrong chirality at K')
        return (s_k + s_kp) // 2
    return (s_k - s_kp) // 2


def numeric_valley_berry_flux(
    m_t: float,
    m_p: float = M_P_FIXED,
    *,
    v_d: float = 1.0,
    n_steps: int = 2000,
    planted_defect: bool = False,
) -> float:
    """Numerically integrate lower-band Berry curvature over R^2 for both valleys.

    Using q = (|M_tau| / v_D) * tan(theta) with theta in [0, pi/2), the integral
    (1 / 2*pi) * int_0^inf Omega_-(tau, q) * 2*pi*q dq transforms cleanly onto
    theta in [0, pi/2) with zero truncation error at infinity.
    """
    if not math.isfinite(v_d) or v_d <= 0.0:
        raise ValueError(f"v_d must be finite and positive: {v_d!r}")
    if n_steps < 20 or n_steps % 2 != 0:
        raise ValueError(f"n_steps must be an even integer >= 20: {n_steps!r}")
    m_k, m_kp = valley_dirac_masses(m_t, m_p)
    if abs(m_k) < GAP_CLOSING_TOL or abs(m_kp) < GAP_CLOSING_TOL:
        raise ValueError(
            f"Bulk bandgap closes at |m_t| == m_p ({m_t!r}, {m_p!r}); Berry flux is singular"
        )

    def _integrate_one_valley(tau_z: float, mass: float) -> float:
        abs_m = abs(mass)
        a = 0.0
        b = 0.5 * math.pi - 1e-12
        h = (b - a) / n_steps

        def integrand(theta: float) -> float:
            tan_t = math.tan(theta)
            sec2_t = 1.0 / (math.cos(theta) ** 2)
            q = (abs_m / v_d) * tan_t
            dq_dtheta = (abs_m / v_d) * sec2_t
            omega = (tau_z * (v_d ** 2) * mass) / (
                2.0 * (((v_d * q) ** 2 + mass * mass) ** 1.5)
            )
            return omega * q * dq_dtheta

        total = integrand(a) + integrand(b)
        for i in range(1, n_steps):
            weight = 4.0 if (i % 2 == 1) else 2.0
            total += weight * integrand(a + i * h)
        return (h / 3.0) * total

    c_k = _integrate_one_valley(+1.0, m_k)
    tau_kp = +1.0 if planted_defect else -1.0
    c_kp = _integrate_one_valley(tau_kp, m_kp)
    return c_k + c_kp


def _haldane_bloch_vector(
    u: float,
    v: float,
    m_t: float,
    m_p: float,
    t1: float = 1.0,
) -> tuple[float, float, float]:
    """2D Haldane honeycomb Bloch vector d(k) in reduced reciprocal coordinates (u, v) in [0, 1)^2.

    With lattice basis e1 = a2 - a3 = (-sqrt(3), 0), e2 = a3 - a1 = (sqrt(3)/2, -3/2),
    and reciprocal coordinates k . e1 = 2*pi*u, k . e2 = 2*pi*v:
      k . b1 = 2*pi*u
      k . b2 = 2*pi*v
      k . b3 = -2*pi*(u + v)
    and relative nearest-neighbor phases (dropping global gauge factor exp(i k.a1)):
      k . (a2 - a1) = -k . b3 = 2*pi*(u + v)
      k . (a3 - a1) =  k . b2 = 2*pi*v
    Using t2 * sin(phi) = m_T / (3*sqrt(3)) sets d_z(K) = m_P + m_T and d_z(K') = m_P - m_T.
    """
    two_pi = 2.0 * math.pi
    p1 = two_pi * u
    p2 = two_pi * v
    p3 = -two_pi * (u + v)
    # H_AB = d_x - i d_y = t_1 (1 + e^{i p2} + e^{i (p1 + p2)})
    dx = t1 * (1.0 + math.cos(p2) + math.cos(p2 + p1))
    dy = -t1 * (math.sin(p2) + math.sin(p2 + p1))
    t2_eff = m_t / (3.0 * math.sqrt(3.0))
    # At K = (1/3, 1/3): sin(2pi/3) + sin(2pi/3) + sin(-4pi/3) = +3*sqrt(3)/2 => dz(K) = m_P + m_T
    # At K' = (2/3, 2/3): sin(4pi/3) + sin(4pi/3) + sin(-8pi/3) = -3*sqrt(3)/2 => dz(K') = m_P - m_T
    dz = m_p + 2.0 * t2_eff * (math.sin(p1) + math.sin(p2) + math.sin(p3))
    return dx, dy, dz


def _lower_bloch_eigenstate(dx: float, dy: float, dz: float) -> tuple[complex, complex]:
    """Normalized lower-band eigenstate |u_-(k)> of H = d . sigma."""
    d_norm = math.sqrt(dx * dx + dy * dy + dz * dz)
    if d_norm < 1e-14:
        raise ValueError("Dirac gap closing encountered on Brillouin-zone grid")
    # For H = [[dz, dx - i dy], [dx + i dy, -dz]], eigenvalue -d_norm satisfies:
    # (dz + d_norm) c0 + (dx - i dy) c1 = 0  and  (dx + i dy) c0 + (-dz + d_norm) c1 = 0.
    if dz >= 0.0:
        c0 = complex(-(dx - 1j * dy))
        c1 = complex(dz + d_norm, 0.0)
    else:
        c0 = complex(d_norm - dz, 0.0)
        c1 = complex(-(dx + 1j * dy))
    norm = math.sqrt(abs(c0) ** 2 + abs(c1) ** 2)
    return c0 / norm, c1 / norm


def fhs_lattice_chern(
    m_t: float,
    m_p: float = M_P_FIXED,
    *,
    grid_n: int = 30,
    planted_defect: bool = False,
) -> float:
    """Gauge-invariant Fukui-Hatsugai-Suzuki (2005) discrete Chern number on an N x N BZ torus."""
    if grid_n < 12:
        raise ValueError(f"grid_n must be >= 12: {grid_n!r}")
    m_k, m_kp = valley_dirac_masses(m_t, m_p)
    if abs(m_k) < GAP_CLOSING_TOL or abs(m_kp) < GAP_CLOSING_TOL:
        raise ValueError(
            f"Bulk bandgap closes at |m_t| == m_p ({m_t!r}, {m_p!r}); lattice Chern undefined"
        )

    eff_mt = 0.0 if planted_defect else m_t
    states: list[list[tuple[complex, complex]]] = []
    # Small irrational offset avoids landing directly on high-symmetry points
    off_u = 0.137 / grid_n
    off_v = 0.291 / grid_n
    for iu in range(grid_n):
        row: list[tuple[complex, complex]] = []
        u = (iu / grid_n) + off_u
        for iv in range(grid_n):
            v = (iv / grid_n) + off_v
            dx, dy, dz = _haldane_bloch_vector(u, v, eff_mt, m_p)
            row.append(_lower_bloch_eigenstate(dx, dy, dz))
        states.append(row)

    def _link(a: tuple[complex, complex], b: tuple[complex, complex]) -> complex:
        ov = a[0].conjugate() * b[0] + a[1].conjugate() * b[1]
        mag = abs(ov)
        if mag < 1e-14:
            raise ValueError("Zero overlap link on Brillouin-zone plaquette")
        return ov / mag

    flux_sum = 0.0
    for iu in range(grid_n):
        iu1 = (iu + 1) % grid_n
        for iv in range(grid_n):
            iv1 = (iv + 1) % grid_n
            u00 = states[iu][iv]
            u10 = states[iu1][iv]
            u11 = states[iu1][iv1]
            u01 = states[iu][iv1]
            plaq = _link(u00, u10) * _link(u10, u11) * _link(u11, u01) * _link(u01, u00)
            flux_sum += cmath.phase(plaq)

    # Each link <u(k)|u(k+dk)> ~ exp(-i A . dk), so the CCW plaquette phase is
    # arg(plaq) = -Omega_{uv} du dv; therefore C = -(1 / 2*pi) * sum arg(plaq).
    return -flux_sum / (2.0 * math.pi)


def _local_berry_density_sign(u0: float, v0: float, m_t: float, m_p: float) -> float:
    """Direct d_hat . (d_u d_hat x d_v d_hat) / 2 Berry curvature density on the Haldane lattice."""
    eps = 1e-5

    def _dhat(u: float, v: float) -> tuple[float, float, float]:
        dx, dy, dz = _haldane_bloch_vector(u, v, m_t, m_p)
        n = math.sqrt(dx * dx + dy * dy + dz * dz)
        return dx / n, dy / n, dz / n

    c = _dhat(u0, v0)
    up = _dhat(u0 + eps, v0)
    um = _dhat(u0 - eps, v0)
    vp = _dhat(u0, v0 + eps)
    vm = _dhat(u0, v0 - eps)
    du = ((up[0] - um[0]) / (2.0 * eps), (up[1] - um[1]) / (2.0 * eps), (up[2] - um[2]) / (2.0 * eps))
    dv = ((vp[0] - vm[0]) / (2.0 * eps), (vp[1] - vm[1]) / (2.0 * eps), (vp[2] - vm[2]) / (2.0 * eps))
    cross = (
        du[1] * dv[2] - du[2] * dv[1],
        du[2] * dv[0] - du[0] * dv[2],
        du[0] * dv[1] - du[1] * dv[0],
    )
    return 0.5 * (c[0] * cross[0] + c[1] * cross[1] + c[2] * cross[2])


def evaluate_p10_model(
    m_t: float = DEFAULT_M_T,
    sigma_def: float = DEFAULT_SIGMA_DEF,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Folio P.10 topological phase, valley masses, and illustrative slider readouts."""
    if not math.isfinite(m_t) or m_t < M_T_MIN or m_t > M_T_MAX:
        raise ValueError(f"m_t must be finite and within [{M_T_MIN}, {M_T_MAX}]: {m_t!r}")
    if not math.isfinite(sigma_def) or sigma_def < SIGMA_DEF_MIN or sigma_def > SIGMA_DEF_MAX:
        raise ValueError(
            f"sigma_def must be finite and within [{SIGMA_DEF_MIN}, {SIGMA_DEF_MAX}]: {sigma_def!r}"
        )

    m_k, m_kp = valley_dirac_masses(m_t, M_P_FIXED)
    gap_closing = abs(m_t - M_P_FIXED) < GAP_CLOSING_TOL
    if gap_closing:
        chern: int | None = None
    else:
        chern = analytical_valley_chern(m_t, M_P_FIXED, planted_defect=planted_defect)

    scale = 10.0 if planted_defect else GAP_PCT_SCALE
    gap_pct = abs(m_t - M_P_FIXED) * scale

    if chern == 1:
        trans_pct = max(TOPO_TRANS_FLOOR, TOPO_TRANS_BASE - TOPO_TRANS_SLOPE * sigma_def)
        ro_c_en = "C = +1 (Topological Phase)"
        ro_c_es = "C = +1 (Fase Topológica)"
        verdict_en = "EDGE MODE EXPECTED (C ≠ 0, MODEL)"
        verdict_es = "MODO DE BORDE ESPERADO (C ≠ 0, MODELO)"
        alert = False
    elif gap_closing:
        trans_pct = max(TRIV_TRANS_FLOOR, TRIV_TRANS_BASE - TRIV_TRANS_SLOPE * sigma_def)
        ro_c_en = "C undefined (Dirac Gap Closing)"
        ro_c_es = "C indefinido (Cierre de Brecha)"
        verdict_en = "GAP CLOSING (Dirac Point, C undefined)"
        verdict_es = "CIERRE DE BRECHA (Punto de Dirac, C indefinido)"
        alert = True
    else:
        trans_pct = max(TRIV_TRANS_FLOOR, TRIV_TRANS_BASE - TRIV_TRANS_SLOPE * sigma_def)
        ro_c_en = "C = 0 (Trivial Phase)"
        ro_c_es = "C = 0 (Fase Trivial)"
        verdict_en = "NO PROTECTED EDGE MODE (C = 0, MODEL)"
        verdict_es = "SIN MODO DE BORDE PROTEGIDO (C = 0, MODELO)"
        alert = True

    ro_gap_en = f"{_js_fixed(gap_pct, 1)}% (|m_T − m_P| model gap)"
    ro_gap_es = f"{_js_fixed(gap_pct, 1)}% (brecha |m_T − m_P|, modelo)"
    ro_tr_en = f"{_js_fixed(trans_pct, 1)}% (illustrative model)"
    ro_tr_es = f"{_js_fixed(trans_pct, 1)}% (modelo ilustrativo)"

    # SVG operating-point dot on chiral dispersion line (x in [420, 585], y in [65, 160])
    t_norm = (m_t - M_T_MIN) / (M_T_MAX - M_T_MIN)
    op_x = 420.0 + t_norm * 165.0
    op_y = 158.0 - t_norm * 92.0

    return {
        "m_t": m_t,
        "m_p": M_P_FIXED,
        "sigma_def": sigma_def,
        "m_k": m_k,
        "m_kp": m_kp,
        "gap_closing": gap_closing,
        "chern": chern,
        "gap_pct": gap_pct,
        "trans_pct": trans_pct,
        "alert": alert,
        "readouts": (ro_c_en, ro_gap_en, ro_tr_en, verdict_en),
        "readouts_es": (ro_c_es, ro_gap_es, ro_tr_es, verdict_es),
        "svg_op_x": float(_js_fixed(op_x, 1)),
        "svg_op_y": float(_js_fixed(op_y, 1)),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Run continuum quadrature, FHS lattice Chern, boundary, and readout checks."""
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 1. Default topological point (m_T = 0.55, sigma_def = 0.30) + exact K/K' Dirac-point check
    d_def = evaluate_p10_model(0.55, 0.30, planted_defect=planted_defect)
    c_quad_pos = numeric_valley_berry_flux(0.55, M_P_FIXED, planted_defect=planted_defect)
    c_fhs_pos = fhs_lattice_chern(0.55, M_P_FIXED, grid_n=30, planted_defect=planted_defect)
    kx, ky, kz = _haldane_bloch_vector(1.0 / 3.0, 1.0 / 3.0, 0.55, M_P_FIXED)
    kpx, kpy, kpz = _haldane_bloch_vector(2.0 / 3.0, 2.0 / 3.0, 0.55, M_P_FIXED)
    om_k = _local_berry_density_sign(1.0 / 3.0, 1.0 / 3.0, 0.55, M_P_FIXED)
    om_kp = _local_berry_density_sign(2.0 / 3.0, 2.0 / 3.0, 0.55, M_P_FIXED)
    dirac_ok = (
        math.hypot(kx, ky) < 1e-12
        and math.hypot(kpx, kpy) < 1e-12
        and abs(kz - 0.80) < 1e-12
        and abs(kpz - (-0.30)) < 1e-12
        and om_k > 0.0
        and om_kp > 0.0
    )
    record(
        "topological_chern_quad_and_fhs",
        d_def["chern"] == 1
        and abs(c_quad_pos - 1.0) < 1e-6
        and abs(c_fhs_pos - 1.0) < 1e-10
        and abs(d_def["m_k"] - 0.80) < 1e-12
        and abs(d_def["m_kp"] - (-0.30)) < 1e-12
        and dirac_ok,
        f"C_analytic={d_def['chern']}, C_quad={c_quad_pos:.8f}, C_FHS={c_fhs_pos:.10f}, "
        f"om_K={om_k:.2f}, om_Kp={om_kp:.2f}",
    )

    # 2. Default illustrative readouts (14.19% -> 14.2%, 99.78% -> 99.8%)
    record(
        "default_slider_readouts",
        abs(d_def["gap_pct"] - 14.19) < 1e-9
        and abs(d_def["trans_pct"] - 99.78) < 1e-9
        and d_def["readouts"][1] == "14.2% (|m_T − m_P| model gap)"
        and d_def["readouts"][2] == "99.8% (illustrative model)"
        and not d_def["alert"],
        f"gap={d_def['gap_pct']:.2f}%, T_fwd={d_def['trans_pct']:.2f}%",
    )

    # 3. Trivial phase (m_T = 0.15, sigma_def = 0.30 and 0.80)
    d_triv = evaluate_p10_model(0.15, 0.30, planted_defect=planted_defect)
    d_triv_hi = evaluate_p10_model(0.15, 0.80, planted_defect=planted_defect)
    c_quad_zero = numeric_valley_berry_flux(0.15, M_P_FIXED, planted_defect=planted_defect)
    c_fhs_zero = fhs_lattice_chern(0.15, M_P_FIXED, grid_n=30, planted_defect=planted_defect)
    record(
        "trivial_phase_quad_fhs_and_disorder",
        d_triv["chern"] == 0
        and abs(c_quad_zero) < 1e-6
        and abs(c_fhs_zero) < 1e-10
        and abs(d_triv["gap_pct"] - 4.73) < 1e-9
        and abs(d_triv["trans_pct"] - 66.5) < 1e-9
        and abs(d_triv_hi["trans_pct"] - 24.0) < 1e-9
        and d_triv["alert"],
        f"C_quad={c_quad_zero:.6f}, C_FHS={c_fhs_zero:.10f}, T(0.30)={d_triv['trans_pct']:.1f}%, T(0.80)={d_triv_hi['trans_pct']:.1f}%",
    )

    # 4. Time-reversal sign inversion (m_T = -0.55 => C = -1)
    c_ana_neg = analytical_valley_chern(-0.55, M_P_FIXED, planted_defect=planted_defect)
    c_quad_neg = numeric_valley_berry_flux(-0.55, M_P_FIXED, planted_defect=planted_defect)
    c_fhs_neg = fhs_lattice_chern(-0.55, M_P_FIXED, grid_n=30, planted_defect=planted_defect)
    record(
        "time_reversal_sign_flip",
        c_ana_neg == -1 and abs(c_quad_neg - (-1.0)) < 1e-6 and abs(c_fhs_neg - (-1.0)) < 1e-10,
        f"m_T=-0.55: C_analytic={c_ana_neg}, C_quad={c_quad_neg:.8f}, C_FHS={c_fhs_neg:.10f}",
    )

    # 5. Gap-closing boundary at m_T = m_P = 0.25
    d_close = evaluate_p10_model(0.25, 0.30, planted_defect=planted_defect)
    record(
        "gap_closing_boundary",
        d_close["gap_closing"]
        and d_close["chern"] is None
        and abs(d_close["gap_pct"]) < 1e-12
        and d_close["alert"],
        f"m_T=0.25: chern={d_close['chern']}, gap={d_close['gap_pct']:.2f}%",
    )

    # 6. High-disorder comparison at sigma_def = 0.80
    d_topo_hi = evaluate_p10_model(0.55, 0.80, planted_defect=planted_defect)
    record(
        "high_disorder_contrast",
        abs(d_topo_hi["trans_pct"] - 99.58) < 1e-9
        and d_topo_hi["readouts"][2] == "99.6% (illustrative model)"
        and d_topo_hi["trans_pct"] > d_triv_hi["trans_pct"] + 70.0,
        f"T_topo(0.80)={d_topo_hi['trans_pct']:.2f}% vs T_triv(0.80)={d_triv_hi['trans_pct']:.1f}%",
    )

    # 7. Negative-input and m_P = 0 boundary guards
    bad_cases = (
        (evaluate_p10_model, (0.0, 0.30), "m_t must be finite and within"),
        (evaluate_p10_model, (float("nan"), 0.30), "m_t must be finite and within"),
        (evaluate_p10_model, (0.55, -0.1), "sigma_def must be finite and within"),
        (analytical_valley_chern, (0.25, 0.25), "Bulk bandgap closes"),
        (numeric_valley_berry_flux, (0.25, 0.25), "Bulk bandgap closes"),
        (fhs_lattice_chern, (0.25, 0.25), "Bulk bandgap closes"),
    )
    rejected = 0
    for fn, args, expected_msg in bad_cases:
        try:
            fn(*args)
        except ValueError as exc:
            if expected_msg in str(exc):
                rejected += 1
    c_zero_mp = analytical_valley_chern(0.55, 0.0, planted_defect=planted_defect)
    record(
        "invalid_input_and_zero_mp_guards",
        rejected == len(bad_cases) and c_zero_mp == 1,
        f"rejected={rejected}/{len(bad_cases)}, C(m_T=0.55, m_P=0.0)={c_zero_mp}",
    )

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "P.10",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_state": d_def,
        "trivial_state": d_triv,
        "gap_closing_state": d_close,
        "fhs_chern_default": round(c_fhs_pos, 10),
        "quad_chern_default": round(c_quad_pos, 8),
        "fhs_chern_neg": round(c_fhs_neg, 10),
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio P.10 Haldane-Raghu photonic Chern insulator model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Run with deliberate valley-sign and bandgap scaling defect.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit JSON output (always enabled; accepted for verifier CLI compatibility).",
    )
    args = parser.parse_args(argv)
    result = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
