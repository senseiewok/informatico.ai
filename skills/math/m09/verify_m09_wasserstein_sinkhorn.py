#!/usr/bin/env python3
"""Offline stdlib verifier for Folio M.09: Bures-Wasserstein McCann geodesic & log-domain Sinkhorn scaling.

Checks:
1. 1D Gaussian Bures-Wasserstein metric & McCann displacement interpolation for
   N(m_0, sigma_0^2) = N(-1.05, 0.83^2) -> N(m_1, sigma_1^2) = N(1.05, 1.47^2):
   W_2^2 = (m_0 - m_1)^2 + (sigma_0 - sigma_1)^2 = 4.8196, m_t = (1-t)m_0 + t m_1,
   sigma_t = (1-t)sigma_0 + t sigma_1, and sub-arc identity W_2^2(mu_0, mu_t) = t^2 W_2^2.
2. Independent 4th-order central finite-difference residuals for the Benamou-Brenier
   Hopf-Lax Hamilton-Jacobi equation d_t psi + 0.5*(d_x psi)^2 = 0 and continuity equation
   d_t rho + d_x(rho d_x psi) = 0, composite midpoint kinetic-action quadrature, and the
   Brenier Monge-Ampere Jacobian identity Phi''(x) * rho_1(T(x)) = rho_0(x).
3. Euclidean linear mixture contrast: 0.5*mu_0 + 0.5*mu_1 has inflated spread
   sigma_mix = sqrt(2.5274) ~= 1.5898 > sigma_0.5 = 1.15 and remains unimodal for this pair
   (|m_1 - m_0| = 2.10 < sigma_0 + sigma_1 = 2.30), becoming bimodal only at wider separation.
4. Closed-form 1D cumulative-quantile Kantorovich linear-program optimum (C_LP = 1/30) vs. 50-step
   log-domain Sinkhorn scaling on x = (0, 1/3, 2/3, 1) across epsilon in [0.01, 0.50] at
   tol = 1e-12, checking marginal conservation, monotone positive O(epsilon) bias, and
   --planted-defect failure through real PDE and Sinkhorn computations.
"""
from __future__ import annotations

import argparse
import json
import math
from typing import Any, Sequence

DEFAULT_M0 = -1.05
DEFAULT_S0 = 0.83
DEFAULT_M1 = 1.05
DEFAULT_S1 = 1.47
DEFAULT_T_GEO = 0.50
DEFAULT_EPS_REG = 0.05

DEFAULT_MU0: tuple[float, ...] = (0.15, 0.35, 0.35, 0.15)
DEFAULT_MU1: tuple[float, ...] = (0.10, 0.25, 0.40, 0.25)
DEFAULT_GRID: tuple[float, ...] = (0.0, 1.0 / 3.0, 2.0 / 3.0, 1.0)


def _require_real(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {val!r}")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be finite, got {val!r}")
    return fval


def round_half_up(val: float, dec: int) -> str:
    factor = 10.0 ** dec
    abs_scaled = math.floor(abs(val) * factor + 0.5 + 1.0e-12) / factor
    signed = -abs_scaled if (val < 0.0 and abs_scaled > 0.0) else abs_scaled
    return f"{signed:.{dec}f}"


def _logsumexp(vals: Sequence[float]) -> float:
    m = max(vals)
    return m + math.log(sum(math.exp(v - m) for v in vals))


def gaussian_pdf(x: float, mean: float, std: float) -> float:
    if std <= 0.0:
        raise ValueError(f"std must be strictly positive, got {std}")
    z = (x - mean) / std
    return math.exp(-0.5 * z * z) / (std * math.sqrt(2.0 * math.pi))


def evaluate_bures_wasserstein_1d(
    m0: float = DEFAULT_M0,
    s0: float = DEFAULT_S0,
    m1: float = DEFAULT_M1,
    s1: float = DEFAULT_S1,
    t_eval: float = DEFAULT_T_GEO,
    *,
    planted_defect: bool = False,
) -> dict[str, float]:
    m0_f = _require_real(m0, "m0")
    s0_f = _require_real(s0, "s0")
    m1_f = _require_real(m1, "m1")
    s1_f = _require_real(s1, "s1")
    t_f = _require_real(t_eval, "t_eval")
    if s0_f <= 0.0 or s1_f <= 0.0:
        raise ValueError(f"standard deviations must be strictly positive, got s0={s0_f}, s1={s1_f}")
    if not (0.0 <= t_f <= 1.0):
        raise ValueError(f"t_eval must lie in [0, 1], got {t_f}")

    dm = m1_f - m0_f
    ds = s1_f - s0_f
    w2_sq_total = dm * dm + ds * ds
    m_t = (1.0 - t_f) * m0_f + t_f * m1_f
    # Planted defect freezes spread at s0 instead of interpolating covariance linearly
    s_t = s0_f if planted_defect else ((1.0 - t_f) * s0_f + t_f * s1_f)
    w2_sq_0t = (m_t - m0_f) ** 2 + (s_t - s0_f) ** 2

    var_mix = (1.0 - t_f) * (s0_f * s0_f) + t_f * (s1_f * s1_f) + t_f * (1.0 - t_f) * (dm * dm)
    s_mix = math.sqrt(var_mix)
    return {
        "w2_sq_total": w2_sq_total,
        "w2_total": math.sqrt(w2_sq_total),
        "w2_sq_0t": w2_sq_0t,
        "m_t": m_t,
        "s_t": s_t,
        "var_mix_t": var_mix,
        "s_mix_t": s_mix,
    }


def hopf_lax_psi(
    t: float,
    x: float,
    m0: float = DEFAULT_M0,
    s0: float = DEFAULT_S0,
    m1: float = DEFAULT_M1,
    s1: float = DEFAULT_S1,
    *,
    planted_defect: bool = False,
) -> float:
    """Closed-form centered Benamou-Brenier Hamilton-Jacobi potential psi(t, x)."""
    dm = m1 - m0
    ds = s1 - s0
    m_t = (1.0 - t) * m0 + t * m1
    s_t = (1.0 - t) * s0 + t * s1
    # Planted defect omits the spatially homogeneous Hopf-Lax gauge +0.5 * dm^2 * t
    gauge = 0.0 if planted_defect else (0.5 * dm * dm * t)
    return 0.5 * (ds / s_t) * ((x - m_t) ** 2) + dm * (x - m_t) + gauge


def _fd4(fn, z: float, h: float) -> float:
    return (-fn(z + 2.0 * h) + 8.0 * fn(z + h) - 8.0 * fn(z - h) + fn(z - 2.0 * h)) / (12.0 * h)


def hjb_pde_residual_fd(
    t: float,
    x: float,
    *,
    planted_defect: bool = False,
    ht: float = 1.0e-3,
    hx: float = 1.0e-3,
) -> float:
    t_f = _require_real(t, "t")
    x_f = _require_real(x, "x")
    if not (0.0 <= t_f <= 1.0):
        raise ValueError(f"t must lie in [0, 1], got {t_f}")
    dt_psi = _fd4(lambda tau: hopf_lax_psi(tau, x_f, planted_defect=planted_defect), t_f, ht)
    dx_psi = _fd4(lambda xi: hopf_lax_psi(t_f, xi, planted_defect=planted_defect), x_f, hx)
    return abs(dt_psi + 0.5 * dx_psi * dx_psi)


def continuity_pde_residual_fd(
    t: float,
    x: float,
    *,
    planted_defect: bool = False,
    ht: float = 1.0e-3,
    hx: float = 1.0e-3,
) -> float:
    t_f = _require_real(t, "t")
    x_f = _require_real(x, "x")
    if not (0.0 <= t_f <= 1.0):
        raise ValueError(f"t must lie in [0, 1], got {t_f}")

    def rho_at(tau: float, xi: float) -> float:
        m_tau = (1.0 - tau) * DEFAULT_M0 + tau * DEFAULT_M1
        s_tau = DEFAULT_S0 if planted_defect else ((1.0 - tau) * DEFAULT_S0 + tau * DEFAULT_S1)
        return gaussian_pdf(xi, m_tau, s_tau)

    def flux_at(xi: float) -> float:
        v_x = _fd4(lambda z: hopf_lax_psi(t_f, z, planted_defect=planted_defect), xi, hx)
        return rho_at(t_f, xi) * v_x

    dt_rho = _fd4(lambda tau: rho_at(tau, x_f), t_f, ht)
    dx_flux = _fd4(flux_at, x_f, hx)
    return abs(dt_rho + dx_flux)


def kinetic_action_quadrature(*, planted_defect: bool = False, nt: int = 40, nx: int = 360) -> float:
    """Midpoint quadrature of int_0^1 int_{-9}^{9} rho(t, x) |d_x psi(t, x)|^2 dx dt."""
    x_min, x_max = -9.0, 9.0
    dt = 1.0 / nt
    dx = (x_max - x_min) / nx
    total = 0.0
    for it in range(nt):
        t = (it + 0.5) * dt
        bw = evaluate_bures_wasserstein_1d(t_eval=t, planted_defect=planted_defect)
        ds = 0.0 if planted_defect else (DEFAULT_S1 - DEFAULT_S0)
        dm = DEFAULT_M1 - DEFAULT_M0
        for ix in range(nx):
            x = x_min + (ix + 0.5) * dx
            rho = gaussian_pdf(x, bw["m_t"], bw["s_t"])
            v = dm + (ds / bw["s_t"]) * (x - bw["m_t"])
            total += rho * (v * v) * dx * dt
    return total


def monge_ampere_residual(
    x: float,
    m0: float = DEFAULT_M0,
    s0: float = DEFAULT_S0,
    m1: float = DEFAULT_M1,
    s1: float = DEFAULT_S1,
) -> float:
    jac = s1 / s0
    tx = m1 + jac * (x - m0)
    return abs(jac * gaussian_pdf(tx, m1, s1) - gaussian_pdf(x, m0, s0))


def count_local_modes(fn, x_min: float = -4.0, x_max: float = 4.0, n_pts: int = 1600) -> int:
    dx = (x_max - x_min) / n_pts
    ys = [fn(x_min + i * dx) for i in range(n_pts + 1)]
    return sum(1 for i in range(1, n_pts) if ys[i] > ys[i - 1] and ys[i] > ys[i + 1])


def _validate_discrete_inputs(
    mu0: Sequence[float],
    mu1: Sequence[float],
    grid: Sequence[float],
) -> tuple[list[float], list[float], list[float]]:
    p0 = [_require_real(v, "mu0[i]") for v in mu0]
    p1 = [_require_real(v, "mu1[j]") for v in mu1]
    gx = [_require_real(v, "grid[i]") for v in grid]
    if len(p0) < 2 or len(p0) != len(p1) or len(p0) != len(gx):
        raise ValueError("mu0, mu1, and grid must share length >= 2")
    if any(v <= 0.0 for v in p0) or any(v <= 0.0 for v in p1):
        raise ValueError("marginal weights must be strictly positive")
    s0_sum = sum(p0)
    s1_sum = sum(p1)
    if abs(s0_sum - 1.0) > 1.0e-9 or abs(s1_sum - 1.0) > 1.0e-9:
        raise ValueError(f"marginals must sum to 1.0, got {s0_sum} and {s1_sum}")
    if any(gx[i + 1] <= gx[i] for i in range(len(gx) - 1)):
        raise ValueError("grid coordinates must be strictly increasing")
    return [v / s0_sum for v in p0], [v / s1_sum for v in p1], gx


def monotone_1d_kantorovich_lp(
    mu0: Sequence[float] = DEFAULT_MU0,
    mu1: Sequence[float] = DEFAULT_MU1,
    grid: Sequence[float] = DEFAULT_GRID,
) -> dict[str, Any]:
    """Unregularized 1D quadratic-cost Kantorovich optimum via monotone quantile coupling."""
    p0, p1, gx = _validate_discrete_inputs(mu0, mu1, grid)
    n = len(p0)
    pi = [[0.0] * n for _ in range(n)]
    rem0 = list(p0)
    rem1 = list(p1)
    i = 0
    j = 0
    while i < n and j < n:
        take = min(rem0[i], rem1[j])
        pi[i][j] += take
        rem0[i] -= take
        rem1[j] -= take
        if rem0[i] <= 1.0e-15 and i < n - 1:
            i += 1
        elif rem1[j] <= 1.0e-15 and j < n - 1:
            j += 1
        else:
            i += 1
            j += 1
    cost = sum(pi[a][b] * ((gx[a] - gx[b]) ** 2) for a in range(n) for b in range(n))
    return {"optimal_cost": cost, "coupling": pi}


def evaluate_log_domain_sinkhorn(
    epsilon: float = DEFAULT_EPS_REG,
    mu0: Sequence[float] = DEFAULT_MU0,
    mu1: Sequence[float] = DEFAULT_MU1,
    grid: Sequence[float] = DEFAULT_GRID,
    *,
    tol: float = 1.0e-12,
    max_iters: int = 300,
    planted_defect: bool = False,
) -> dict[str, Any]:
    eps = _require_real(epsilon, "epsilon")
    if eps <= 0.0:
        raise ValueError(f"epsilon must be > 0, got {eps}")
    p0, p1, gx = _validate_discrete_inputs(mu0, mu1, grid)
    n = len(p0)
    cost = [[(gx[i] - gx[j]) ** 2 for j in range(n)] for i in range(n)]
    log_mu0 = [math.log(p) for p in p0]
    log_mu1 = [math.log(p) for p in p1]

    f = [0.0] * n
    g = [0.0] * n
    iters_used = 0
    marginal_err = float("inf")
    pi = [[0.0] * n for _ in range(n)]
    eff_limit = 1 if planted_defect else max_iters
    eff_scale = 2.5 * eps if planted_defect else eps

    for it in range(1, eff_limit + 1):
        for i in range(n):
            f[i] = eps * log_mu0[i] - eps * _logsumexp([(g[j] - cost[i][j]) / eff_scale for j in range(n)])
        for j in range(n):
            g[j] = eps * log_mu1[j] - eps * _logsumexp([(f[i] - cost[i][j]) / eff_scale for i in range(n)])
        pi = [[math.exp((f[i] + g[j] - cost[i][j]) / eps) for j in range(n)] for i in range(n)]
        row_err = sum(abs(sum(pi[i]) - p0[i]) for i in range(n))
        col_err = sum(abs(sum(pi[i][j] for i in range(n)) - p1[j]) for j in range(n))
        marginal_err = max(row_err, col_err)
        iters_used = it
        if marginal_err < tol:
            break

    lp = monotone_1d_kantorovich_lp(p0, p1, gx)["optimal_cost"]
    transport_cost = sum(pi[i][j] * cost[i][j] for i in range(n) for j in range(n))
    kl = sum(
        pi[i][j] * math.log(pi[i][j] / (p0[i] * p1[j]))
        for i in range(n)
        for j in range(n)
        if pi[i][j] > 0.0
    )
    return {
        "epsilon": eps,
        "iterations": iters_used,
        "marginal_error": marginal_err,
        "transport_cost": transport_cost,
        "lp_cost": lp,
        "entropic_bias": transport_cost - lp,
        "kl_divergence": kl,
        "converged": marginal_err < tol,
    }


def evaluate_m09_state(
    t_geo: float = DEFAULT_T_GEO,
    eps_reg: float = DEFAULT_EPS_REG,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    t_f = _require_real(t_geo, "t_geo")
    eps_f = _require_real(eps_reg, "eps_reg")
    if not (0.0 <= t_f <= 1.0):
        raise ValueError(f"t_geo must lie in [0, 1], got {t_f}")
    if not (0.01 <= eps_f <= 0.50):
        raise ValueError(f"eps_reg must lie in [0.01, 0.50], got {eps_f}")

    # Quantize to 0.01 step resolution matching solvers.mjs slider grid
    t_str = round_half_up(t_f, 2)
    eps_str = round_half_up(eps_f, 2)
    t_q = float(t_str)
    eps_q = float(eps_str)

    bw = evaluate_bures_wasserstein_1d(t_eval=t_q, planted_defect=planted_defect)
    sk = evaluate_log_domain_sinkhorn(epsilon=eps_q, planted_defect=planted_defect)

    w2_full_str = round_half_up(bw["w2_sq_total"], 2)
    w2_0t_str = round_half_up(bw["w2_sq_0t"], 2)
    mt_str = round_half_up(bw["m_t"], 2)
    st_str = round_half_up(bw["s_t"], 2)
    smix_str = round_half_up(bw["s_mix_t"], 2)
    cost_str = round_half_up(sk["transport_cost"], 4)
    bias_val = max(0.0, sk["entropic_bias"]) if not planted_defect else sk["entropic_bias"]
    bias_str = round_half_up(bias_val, 4)

    if eps_q <= 0.02:
        reg_en = "LOW-BLUR COUPLING (bias < 10⁻⁴, 1D Gaussian & 4-bin model)"
        reg_es = "ACOPLAMIENTO DE BAJO DESENFOQUE (sesgo < 10⁻⁴, modelo 1D y 4 nodos)"
    elif eps_q <= 0.15:
        reg_en = "MODERATE ENTROPIC SMOOTHING (O(ε) bias, 1D Gaussian & 4-bin model)"
        reg_es = "SUAVIZADO ENTRÓPICO MODERADO (sesgo O(ε), modelo 1D y 4 nodos)"
    else:
        reg_en = "DIFFUSE ENTROPIC SPREAD (high O(ε) blur, 1D Gaussian & 4-bin model)"
        reg_es = "DIFUSIÓN ENTRÓPICA AMPLIA (alto sesgo O(ε), modelo 1D y 4 nodos)"

    r0_en = f"W_2²(0→{t_str}) = {w2_0t_str} (full W_2² = {w2_full_str}, model)"
    r1_en = f"m_{t_str} = {mt_str} · σ_{t_str} = {st_str} (mixture σ = {smix_str}, model)"
    r2_en = f"{sk['iterations']} steps at ε = {eps_str} (⟨C,π_ε⟩ = {cost_str}, bias +{bias_str}, model)"

    r0_es = f"W_2²(0→{t_str}) = {w2_0t_str} (total W_2² = {w2_full_str}, modelo)"
    r1_es = f"m_{t_str} = {mt_str} · σ_{t_str} = {st_str} (mezcla σ = {smix_str}, modelo)"
    r2_es = f"{sk['iterations']} pasos en ε = {eps_str} (⟨C,π_ε⟩ = {cost_str}, sesgo +{bias_str}, modelo)"

    return {
        "t_geo": t_q,
        "eps_reg": eps_q,
        "w2_sq_total": bw["w2_sq_total"],
        "w2_sq_0t": bw["w2_sq_0t"],
        "m_t": bw["m_t"],
        "s_t": bw["s_t"],
        "s_mix_t": bw["s_mix_t"],
        "sinkhorn_iterations": sk["iterations"],
        "sinkhorn_transport_cost": sk["transport_cost"],
        "sinkhorn_lp_cost": sk["lp_cost"],
        "sinkhorn_bias": sk["entropic_bias"],
        "sinkhorn_marginal_error": sk["marginal_error"],
        "regime": reg_en,
        "regime_es": reg_es,
        "readouts": (r0_en, r1_en, r2_en, reg_en),
        "readouts_es": (r0_es, r1_es, r2_es, reg_es),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    st0 = evaluate_m09_state(DEFAULT_T_GEO, DEFAULT_EPS_REG, planted_defect=planted_defect)
    if abs(st0["w2_sq_total"] - 4.8196) > 1.0e-12:
        errs.append(f"W_2^2 mismatch: {st0['w2_sq_total']}")
    if abs(st0["w2_sq_0t"] - 0.25 * 4.8196) > 1.0e-12:
        errs.append(f"sub-arc W_2^2(0->0.5) constant-speed mismatch: {st0['w2_sq_0t']}")
    if abs(st0["m_t"] - 0.0) > 1.0e-12 or abs(st0["s_t"] - 1.15) > 1.0e-12:
        errs.append(f"midpoint (m_0.5, s_0.5) mismatch: ({st0['m_t']}, {st0['s_t']})")
    if abs(st0["s_mix_t"] ** 2 - 2.5274) > 1.0e-12:
        errs.append(f"midpoint Euclidean mixture variance mismatch: {st0['s_mix_t'] ** 2}")

    # PDE residuals (Hopf-Lax HJB + continuity, including boundary t in {0.0, 1.0}) & action quadrature
    max_hjb = 0.0
    max_cont = 0.0
    for t_pt in (0.0, 0.20, 0.50, 0.80, 1.0):
        for x_pt in (-2.0, -0.7, 0.0, 0.9, 2.2):
            max_hjb = max(max_hjb, hjb_pde_residual_fd(t_pt, x_pt, planted_defect=planted_defect))
            max_cont = max(max_cont, continuity_pde_residual_fd(t_pt, x_pt, planted_defect=planted_defect))
    if max_hjb > 1.0e-9:
        errs.append(f"Hamilton-Jacobi PDE residual too large: {max_hjb:.3e}")
    if max_cont > 1.0e-8:
        errs.append(f"continuity PDE residual too large: {max_cont:.3e}")

    action_q = kinetic_action_quadrature(planted_defect=planted_defect)
    if abs(action_q - 4.8196) > 1.0e-5:
        errs.append(f"Benamou-Brenier kinetic action quadrature mismatch: {action_q:.6f} vs 4.8196")

    max_ma = max(monge_ampere_residual(x_pt) for x_pt in (-2.5, -1.05, 0.0, 1.3))
    if max_ma > 1.0e-12:
        errs.append(f"Monge-Ampere Jacobian residual too large: {max_ma:.3e}")

    # Unimodality check for default pair vs bimodality for wider-separated Gaussians
    mix_default = lambda x: 0.5 * gaussian_pdf(x, DEFAULT_M0, DEFAULT_S0) + 0.5 * gaussian_pdf(x, DEFAULT_M1, DEFAULT_S1)
    mix_wide = lambda x: 0.5 * gaussian_pdf(x, -2.2, 0.7) + 0.5 * gaussian_pdf(x, 2.2, 0.7)
    if count_local_modes(mix_default) != 1 or count_local_modes(mix_wide) != 2:
        errs.append("Euclidean mixture modality characterization failed")

    # 50-step Sinkhorn sweep across epsilon in [0.01, 0.50] + regime-label bias consistency
    prev_cost = 1.0 / 30.0
    prev_iters = 10_000
    st_001: dict[str, Any] | None = None
    st_050: dict[str, Any] | None = None
    for k in range(1, 51):
        eps = round(k * 0.01, 2)
        st_k = evaluate_m09_state(0.50, eps, planted_defect=planted_defect)
        if k == 1:
            st_001 = st_k
        elif k == 50:
            st_050 = st_k
        if st_k["sinkhorn_marginal_error"] >= 1.0e-12:
            errs.append(f"Sinkhorn failed convergence at eps={eps:.2f}: err={st_k['sinkhorn_marginal_error']:.2e}")
            break
        if st_k["sinkhorn_bias"] <= 0.0:
            errs.append(f"non-positive Sinkhorn entropic bias at eps={eps:.2f}: {st_k['sinkhorn_bias']:.3e}")
            break
        if ("bias < 10⁻⁴" in st_k["regime"]) != (st_k["sinkhorn_bias"] < 1.0e-4):
            errs.append(f"regime threshold label contradicts bias at eps={eps:.2f}: {st_k['sinkhorn_bias']:.3e}")
            break
        if st_k["sinkhorn_transport_cost"] <= prev_cost:
            errs.append(f"non-monotone Sinkhorn cost at eps={eps:.2f}")
            break
        if st_k["sinkhorn_iterations"] > prev_iters:
            errs.append(f"non-monotone Sinkhorn iteration count at eps={eps:.2f}")
            break
        prev_cost = st_k["sinkhorn_transport_cost"]
        prev_iters = st_k["sinkhorn_iterations"]

    if abs(st0["sinkhorn_lp_cost"] - 1.0 / 30.0) > 1.0e-12:
        errs.append(f"expected exact 4-bin LP cost 1/30, got {st0['sinkhorn_lp_cost']}")
    if st0["sinkhorn_iterations"] != 96:
        errs.append(f"expected 96 Sinkhorn steps at default eps=0.05, got {st0['sinkhorn_iterations']}")
    if round_half_up(st0["sinkhorn_transport_cost"], 4) != "0.0362":
        errs.append(f"expected default Sinkhorn cost 0.0362, got {st0['sinkhorn_transport_cost']:.6f}")
    if round_half_up(st0["sinkhorn_bias"], 4) != "0.0029":
        errs.append(f"expected default Sinkhorn bias +0.0029, got {st0['sinkhorn_bias']:.6f}")
    if st_001 is not None and st_001["sinkhorn_iterations"] != 145:
        errs.append(f"expected 145 Sinkhorn steps at eps=0.01, got {st_001['sinkhorn_iterations']}")
    if st_050 is not None:
        if st_050["sinkhorn_iterations"] != 13:
            errs.append(f"expected 13 Sinkhorn steps at eps=0.50, got {st_050['sinkhorn_iterations']}")
        if round_half_up(st_050["sinkhorn_bias"], 4) != "0.1021":
            errs.append(f"expected +0.1021 Sinkhorn bias at eps=0.50, got {st_050['sinkhorn_bias']:.6f}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "M.09",
        "default_summary": {
            "w2_sq_total": round(st0["w2_sq_total"], 4),
            "w2_sq_midpoint": round(st0["w2_sq_0t"], 4),
            "m_midpoint": round(st0["m_t"], 4),
            "sigma_midpoint": round(st0["s_t"], 4),
            "sigma_mixture_midpoint": round(st0["s_mix_t"], 4),
            "max_hjb_residual": max_hjb,
            "max_continuity_residual": max_cont,
            "kinetic_action_quadrature": round(action_q, 6),
            "sinkhorn_lp_cost": round(st0["sinkhorn_lp_cost"], 6),
            "sinkhorn_default_iters": st0["sinkhorn_iterations"],
            "sinkhorn_default_cost": round(st0["sinkhorn_transport_cost"], 6),
            "sinkhorn_default_bias": round(st0["sinkhorn_bias"], 6),
        },
        "failures": errs,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--planted-defect", action="count", default=0)
    rep = run_verification(planted_defect=bool(ap.parse_args(argv).planted_defect))
    print(json.dumps(rep, ensure_ascii=False))
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
