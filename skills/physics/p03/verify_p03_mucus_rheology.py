#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.03: de Gennes mesh scaling, Carreau shear-thinning,
Ogston static void fraction, and piecewise subdiffusion closure for airway mucin hydrogels.

Checks:
1. Assumed flexible-chain good-solvent de Gennes mesh scaling xi(w) = 140 * (2 / w)^0.75 nm
   with reference xi_0 = 140.0 nm at w_0 = 2.0 % (monotonic pore shrinkage as solids rise).
2. 4-parameter Carreau (1972) shear-thinning constitutive law (a = 2 special case of
   Carreau-Yasuda, n = 0.30) with illustrative eta_0(w) = 0.01 * exp(0.85 * w) Pa*s,
   eta_inf = 0.001 Pa*s, lambda(w) = 0.05 * w^1.8 s:
   - strict shear-thinning d(eta)/d(gamma_dot) < 0 (analytic and finite difference),
   - strict shear-stress monotonicity d(tau)/d(gamma_dot) > 0,
   - positive viscous dissipation eta * gamma_dot^2 > 0,
   - zero-shear and infinite-shear asymptotes, and high-shear log-log slope -> (n - 1) = -0.70.
3. Piecewise phenomenological subdiffusion closure alpha(d_p, xi) matching sibling
   physics/tools/physics_kernel.py (explicitly carrying a threshold jump 0.60 -> 0.20 at d_p = xi).
4. Ogston (1958) static excluded-volume partition fraction K(r_p, xi) = exp(-pi * (r_p / xi)^2)
   (distinguished from Ogston-Johnson hydrodynamic diffusivity D/D_0 ~ exp(-sqrt(pi) * r_p / xi)),
   independently cross-checked by a deterministic 3D Crofton isotropic infinite-line Poisson
   Monte Carlo simulation with line length density L_v = 1 / xi^2 (zero end-cap or wall bias).
5. --planted-defect flips the de Gennes exponent (+0.75) and Carreau exponent (+(1 - n)/2)
   inside the physics computation, failing monotonicity, asymptotes, and Ogston checks.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from typing import Any

XI_REF_NM = 140.0
W_REF_PCT = 2.0
DE_GENNES_EXP = 0.75
ETA_INF_PA_S = 0.001
CARREAU_N = 0.30
CILIARY_SHEAR_S = 10.0
COUGH_SHEAR_S = 100.0
PLUG_THRESHOLD_PCT = 7.0

DEFAULT_W_PCT = 2.0
DEFAULT_DP_NM = 65.0


def mesh_pore_nm(solids_pct: float, *, planted_defect: bool = False) -> float:
    """Assumed flexible-chain good-solvent scaling xi(w) = 140 * (2 / w)^0.75 nm."""
    if not math.isfinite(solids_pct) or solids_pct <= 0.0 or solids_pct > 25.0:
        raise ValueError(f"solids_pct must be in (0, 25]: {solids_pct!r}")
    exponent = -DE_GENNES_EXP if planted_defect else DE_GENNES_EXP
    return XI_REF_NM * ((W_REF_PCT / solids_pct) ** exponent)


def zero_shear_viscosity_pa_s(solids_pct: float) -> float:
    """Assumed illustrative zero-shear viscosity eta_0(w) = 0.01 * exp(0.85 * w) Pa*s."""
    if not math.isfinite(solids_pct) or solids_pct <= 0.0 or solids_pct > 25.0:
        raise ValueError(f"solids_pct must be in (0, 25]: {solids_pct!r}")
    return 0.01 * math.exp(0.85 * solids_pct)


def relaxation_time_s(solids_pct: float) -> float:
    """Assumed illustrative Carreau relaxation time lambda(w) = 0.05 * w^1.8 s."""
    if not math.isfinite(solids_pct) or solids_pct <= 0.0 or solids_pct > 25.0:
        raise ValueError(f"solids_pct must be in (0, 25]: {solids_pct!r}")
    return 0.05 * (solids_pct ** 1.8)


def carreau_viscosity_pa_s(
    solids_pct: float,
    shear_rate_s: float,
    *,
    planted_defect: bool = False,
) -> float:
    """4-parameter Carreau (1972) shear-thinning viscosity (a = 2, n = 0.30)."""
    if not math.isfinite(shear_rate_s) or shear_rate_s < 0.0:
        raise ValueError(f"shear_rate_s must be non-negative: {shear_rate_s!r}")
    eta_0 = zero_shear_viscosity_pa_s(solids_pct)
    lam = relaxation_time_s(solids_pct)
    x = lam * shear_rate_s
    power = (1.0 - CARREAU_N) / 2.0 if planted_defect else (CARREAU_N - 1.0) / 2.0
    return ETA_INF_PA_S + (eta_0 - ETA_INF_PA_S) * ((1.0 + x * x) ** power)


def carreau_derivatives(
    solids_pct: float,
    shear_rate_s: float,
    *,
    planted_defect: bool = False,
) -> tuple[float, float]:
    """Analytic (d_eta / d_gamma_dot, d_tau / d_gamma_dot) for Carreau law."""
    eta_0 = zero_shear_viscosity_pa_s(solids_pct)
    lam = relaxation_time_s(solids_pct)
    x = lam * shear_rate_s
    power = (1.0 - CARREAU_N) / 2.0 if planted_defect else (CARREAU_N - 1.0) / 2.0
    delta_eta = eta_0 - ETA_INF_PA_S
    base = 1.0 + x * x
    eta = ETA_INF_PA_S + delta_eta * (base ** power)
    d_eta = delta_eta * power * (base ** (power - 1.0)) * (2.0 * lam * lam * shear_rate_s)
    d_tau = eta + shear_rate_s * d_eta
    return d_eta, d_tau


def subdiffusion_alpha(dp_nm: float, xi_nm: float) -> float:
    """Piecewise phenomenological subdiffusion closure matching physics_kernel.py.

    Note: intentionally discontinuous at d_p = xi (0.60 -> 0.20) as a teaching
    steric-caging threshold, not a smooth constitutive fit.
    """
    if not math.isfinite(dp_nm) or dp_nm <= 0.0:
        raise ValueError(f"dp_nm must be positive: {dp_nm!r}")
    if not math.isfinite(xi_nm) or xi_nm <= 0.0:
        raise ValueError(f"xi_nm must be positive: {xi_nm!r}")
    if dp_nm < xi_nm:
        return max(0.10, min(0.95, 1.0 - 0.40 * (dp_nm / xi_nm)))
    return max(0.05, 0.20 * (xi_nm / dp_nm))


def ogston_static_void_fraction(dp_nm: float, xi_nm: float) -> float:
    """Ogston (1958) static excluded-volume partition fraction K = exp(-pi * (r_p / xi)^2)
    for a sphere of radius r_p = d_p / 2 in zero-radius Poisson lines of density L_v = 1 / xi^2.
    """
    if not math.isfinite(dp_nm) or dp_nm <= 0.0:
        raise ValueError(f"dp_nm must be positive: {dp_nm!r}")
    if not math.isfinite(xi_nm) or xi_nm <= 0.0:
        raise ValueError(f"xi_nm must be positive: {xi_nm!r}")
    r_p = 0.5 * dp_nm
    return math.exp(-math.pi * ((r_p / xi_nm) ** 2))


def ogston_johnson_diffusivity_ratio(dp_nm: float, xi_nm: float) -> float:
    """Ogston-Johnson hydrodynamic obstruction scaling D / D_0 = exp(-sqrt(pi) * (r_p / xi))."""
    r_p = 0.5 * dp_nm
    return math.exp(-math.sqrt(math.pi) * (r_p / xi_nm))


def sample_poisson(rng: random.Random, mean: float) -> int:
    """Exact Knuth Poisson sampler for moderate mean."""
    limit = math.exp(-mean)
    k = 0
    prod = 1.0
    while True:
        k += 1
        prod *= rng.random()
        if prod <= limit:
            return k - 1


def monte_carlo_ogston_void_3d(
    dp_nm: float,
    xi_nm: float,
    *,
    trials: int = 12000,
    seed: int = 202603,
) -> float:
    """Independent 3D Crofton isotropic infinite-line Poisson Monte Carlo for K(r_p, xi).

    Constructs infinite isotropic straight lines intersecting a bounding ball of radius
    R = max(2.0 * xi_nm, 1.5 * r_p) with exact line length density L_v = 1 / xi_nm^2.
    By Crofton/Cauchy, the number of lines hitting the bounding ball is Poisson with mean
    mu_ball = pi * R^2 * L_v. Each line is sampled in 3D via a random unit direction u on S^2
    and an offset point p_0 uniformly distributed in area on the orthogonal disk of radius R;
    exact 3D origin-to-line distance is ||p_0 x u||. Returns the empirical void probability
    P(N_inner = 0) that zero lines pass within r_p = d_p / 2 of the origin (zero end-cap or
    boundary bias).
    """
    rng = random.Random(seed)
    r_p = 0.5 * dp_nm
    r_ball = max(2.0 * xi_nm, 1.5 * r_p)
    l_v = 1.0 / (xi_nm * xi_nm)
    mu_ball = math.pi * r_ball * r_ball * l_v
    r_p_sq = r_p * r_p

    void_hits = 0
    for _ in range(trials):
        n_lines = sample_poisson(rng, mu_ball)
        clear = True
        for _ in range(n_lines):
            # Random unit direction u on S^2
            uz = 2.0 * rng.random() - 1.0
            phi_u = 2.0 * math.pi * rng.random()
            sin_t = math.sqrt(max(0.0, 1.0 - uz * uz))
            ux = sin_t * math.cos(phi_u)
            uy = sin_t * math.sin(phi_u)

            # Orthonormal basis (e1, e2) perpendicular to u
            if abs(uz) < 0.9:
                ax, ay, az = 0.0, 0.0, 1.0
            else:
                ax, ay, az = 1.0, 0.0, 0.0
            e1x = ay * uz - az * uy
            e1y = az * ux - ax * uz
            e1z = ax * uy - ay * ux
            e1_norm = math.sqrt(e1x * e1x + e1y * e1y + e1z * e1z)
            e1x /= e1_norm
            e1y /= e1_norm
            e1z /= e1_norm

            e2x = uy * e1z - uz * e1y
            e2y = uz * e1x - ux * e1z
            e2z = ux * e1y - uy * e1x

            # Point p_0 uniform in area on the disk of radius r_ball perpendicular to u
            rho = r_ball * math.sqrt(rng.random())
            ang = 2.0 * math.pi * rng.random()
            c_ang = math.cos(ang)
            s_ang = math.sin(ang)
            px = rho * (c_ang * e1x + s_ang * e2x)
            py = rho * (c_ang * e1y + s_ang * e2y)
            pz = rho * (c_ang * e1z + s_ang * e2z)

            # Exact 3D squared distance from origin to line p_0 + s * u is ||p_0 x u||^2
            cx = py * uz - pz * uy
            cy = pz * ux - px * uz
            cz = px * uy - py * ux
            dist_sq = cx * cx + cy * cy + cz * cz
            if dist_sq <= r_p_sq:
                clear = False
                break
        if clear:
            void_hits += 1
    return void_hits / trials


def evaluate_mucus_rheology(
    solids_pct: float = DEFAULT_W_PCT,
    dp_nm: float = DEFAULT_DP_NM,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate the stated reduced soft-matter mucin model for Folio P.03."""
    xi_nm = mesh_pore_nm(solids_pct, planted_defect=planted_defect)
    alpha = subdiffusion_alpha(dp_nm, xi_nm)
    k_void = ogston_static_void_fraction(dp_nm, xi_nm)
    d_ratio = ogston_johnson_diffusivity_ratio(dp_nm, xi_nm)
    eta_0 = zero_shear_viscosity_pa_s(solids_pct)
    lam_s = relaxation_time_s(solids_pct)
    eta_cilia = carreau_viscosity_pa_s(solids_pct, CILIARY_SHEAR_S, planted_defect=planted_defect)
    eta_cough = carreau_viscosity_pa_s(solids_pct, COUGH_SHEAR_S, planted_defect=planted_defect)
    ratio = dp_nm / xi_nm
    plug_solids = solids_pct >= PLUG_THRESHOLD_PCT
    caged = dp_nm >= xi_nm

    if not caged and not plug_solids:
        regime_en = "MOBILE PENETRATION (d_p < ξ, MODEL)"
        regime_es = "PENETRACIÓN MÓVIL (d_p < ξ, MODELO)"
    elif not caged and plug_solids:
        regime_en = "HIGH-SOLIDS PLUG, SMALL PARTICLE (w ≥ 7%, d_p < ξ, MODEL)"
        regime_es = "TAPÓN DENSO, PARTÍCULA PEQUEÑA (w ≥ 7%, d_p < ξ, MODELO)"
    elif caged and not plug_solids:
        regime_en = "STERIC CAGING (d_p ≥ ξ, MODEL)"
        regime_es = "ATRAPAMIENTO ESTÉRICO (d_p ≥ ξ, MODELO)"
    else:
        regime_en = "MUCUS PLUG ARREST (w ≥ 7%, d_p ≥ ξ, MODEL)"
        regime_es = "DETENCIÓN EN TAPÓN DE MOCO (w ≥ 7%, d_p ≥ ξ, MODELO)"

    ro_xi = f"{xi_nm:.1f} nm (w = {solids_pct:.1f}%, ξ_0 = 140 nm model)"
    ro_alpha = f"{alpha:.3f} (d_p/ξ = {ratio:.3f}, K = {k_void:.3f}, model)"
    ro_eta = f"{eta_0:.3f} Pa·s (η(10 s⁻¹) = {eta_cilia:.3f} Pa·s, model)"

    return {
        "solids_pct": solids_pct,
        "dp_nm": dp_nm,
        "xi_mesh_nm": xi_nm,
        "dp_over_xi": ratio,
        "alpha": alpha,
        "ogston_static_void_k": k_void,
        "ogston_johnson_d_ratio": d_ratio,
        "eta_0_pa_s": eta_0,
        "eta_cilia_10s_pa_s": eta_cilia,
        "eta_cough_100s_pa_s": eta_cough,
        "eta_inf_pa_s": ETA_INF_PA_S,
        "relaxation_time_s": lam_s,
        "plug_solids": plug_solids,
        "sterically_caged": caged,
        "regime": regime_en,
        "regime_es": regime_es,
        "readouts": (ro_xi, ro_alpha, ro_eta, regime_en),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    d_healthy = evaluate_mucus_rheology(2.0, 65.0, planted_defect=planted_defect)
    d_mid = evaluate_mucus_rheology(5.0, 65.0, planted_defect=planted_defect)
    d_plug = evaluate_mucus_rheology(7.0, 65.0, planted_defect=planted_defect)
    d_cf = evaluate_mucus_rheology(8.0, 65.0, planted_defect=planted_defect)
    d_small_hi = evaluate_mucus_rheology(10.0, 20.0, planted_defect=planted_defect)
    d_large_cf = evaluate_mucus_rheology(8.0, 150.0, planted_defect=planted_defect)

    # 1. Exact worked benchmarks (de Gennes scaling + piecewise closure + Ogston void K)
    if abs(d_healthy["xi_mesh_nm"] - 140.0) > 1e-6:
        errs.append("healthy 2% mesh pore size mismatch")
    if abs(d_cf["xi_mesh_nm"] - 49.4974747) > 1e-4:
        errs.append("CF 8% mesh pore size mismatch")
    if abs(d_plug["xi_mesh_nm"] - 54.711296) > 1e-4:
        errs.append("7% plug-threshold mesh pore size mismatch")
    if abs(d_mid["xi_mesh_nm"] - 70.416272) > 1e-4:
        errs.append("5% mesh pore size mismatch")
    if not (d_healthy["xi_mesh_nm"] > d_mid["xi_mesh_nm"] > d_plug["xi_mesh_nm"] > d_cf["xi_mesh_nm"]):
        errs.append("de Gennes mesh shrinkage monotonicity failed")

    if abs(d_healthy["alpha"] - 0.8142857) > 1e-5:
        errs.append("healthy 65 nm subdiffusion alpha mismatch")
    if abs(d_cf["alpha"] - 0.152300) > 1e-5:
        errs.append("CF 8% 65 nm subdiffusion alpha mismatch")
    if abs(d_small_hi["alpha"] - 0.808931) > 1e-4 or d_small_hi["sterically_caged"]:
        errs.append("small-particle high-solids regime check failed at (10%, 20 nm)")

    if abs(d_healthy["ogston_static_void_k"] - 0.844257) > 1e-5:
        errs.append("healthy 65 nm Ogston static void fraction K mismatch")
    if abs(d_cf["ogston_static_void_k"] - 0.258096) > 1e-5:
        errs.append("CF 8% 65 nm Ogston static void fraction K mismatch")
    if abs(d_large_cf["ogston_static_void_k"] - 7.3714e-4) > 1e-6:
        errs.append("CF 8% 150 nm Ogston static void fraction K mismatch")

    # 2. Carreau shear-thinning, stress monotonicity, dissipation, asymptotes, and log-log slope
    if abs(d_healthy["eta_0_pa_s"] - 0.0547395) > 1e-5:
        errs.append("healthy 2% zero-shear viscosity mismatch")
    if abs(d_cf["eta_0_pa_s"] - 8.978473) > 1e-4:
        errs.append("CF 8% zero-shear viscosity mismatch")
    if abs(d_healthy["eta_cilia_10s_pa_s"] - 0.033990) > 1e-4:
        errs.append("healthy 2% ciliary-shear viscosity mismatch")
    if abs(d_cf["eta_cilia_10s_pa_s"] - 1.061818) > 1e-3:
        errs.append("CF 8% ciliary-shear viscosity mismatch")
    if abs(d_cf["eta_cough_100s_pa_s"] - 0.212826) > 1e-3:
        errs.append("CF 8% cough-shear viscosity mismatch")

    for w_val in (1.0, 2.0, 5.0, 8.0, 10.0):
        eta_zero = carreau_viscosity_pa_s(w_val, 0.0, planted_defect=planted_defect)
        if abs(eta_zero - zero_shear_viscosity_pa_s(w_val)) > 1e-12:
            errs.append(f"zero-shear asymptote failed at w={w_val}")
        eta_high = carreau_viscosity_pa_s(w_val, 1e9, planted_defect=planted_defect)
        if abs(eta_high - ETA_INF_PA_S) > 1e-4:
            errs.append(f"high-shear asymptote failed at w={w_val}")

        prev_eta = eta_zero
        for gdot in (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0):
            eta_cur = carreau_viscosity_pa_s(w_val, gdot, planted_defect=planted_defect)
            d_eta, d_tau = carreau_derivatives(w_val, gdot, planted_defect=planted_defect)
            eps = 1e-5 * gdot
            fd_eta = (
                carreau_viscosity_pa_s(w_val, gdot + eps, planted_defect=planted_defect)
                - carreau_viscosity_pa_s(w_val, gdot - eps, planted_defect=planted_defect)
            ) / (2.0 * eps)
            if not (eta_cur < prev_eta and d_eta < 0.0 and fd_eta < 0.0):
                errs.append(f"Carreau shear-thinning failed at w={w_val}, gdot={gdot}")
                break
            if d_tau <= 0.0 or (eta_cur * gdot * gdot) <= 0.0:
                errs.append(f"stress monotonicity or dissipation failed at w={w_val}, gdot={gdot}")
                break
            if abs(d_eta - fd_eta) > 1e-5 * max(1.0, abs(d_eta)):
                errs.append(f"analytic vs finite-difference d_eta mismatch at w={w_val}, gdot={gdot}")
                break
            prev_eta = eta_cur

        # High-shear log-log slope d ln(eta - eta_inf) / d ln(gamma_dot) -> (n - 1) = -0.70
        g1, g2 = 1e4, 2e4
        y1 = carreau_viscosity_pa_s(w_val, g1, planted_defect=planted_defect) - ETA_INF_PA_S
        y2 = carreau_viscosity_pa_s(w_val, g2, planted_defect=planted_defect) - ETA_INF_PA_S
        slope = math.log(y2 / y1) / math.log(g2 / g1)
        if abs(slope - (CARREAU_N - 1.0)) > 1e-3:
            errs.append(f"Carreau high-shear log-log slope mismatch at w={w_val}: {slope:.4f}")

    # 3. Independent 3D Crofton isotropic infinite-line Poisson Monte Carlo cross-check for Ogston K
    mc_trials = 12000
    mc_healthy = monte_carlo_ogston_void_3d(65.0, d_healthy["xi_mesh_nm"], trials=mc_trials, seed=202603)
    mc_cf = monte_carlo_ogston_void_3d(65.0, d_cf["xi_mesh_nm"], trials=mc_trials, seed=202604)

    for label, exact_k, mc_k in (
        ("healthy_2pct_65nm", d_healthy["ogston_static_void_k"], mc_healthy),
        ("cf_8pct_65nm", d_cf["ogston_static_void_k"], mc_cf),
    ):
        se = math.sqrt(max(1e-9, exact_k * (1.0 - exact_k)) / mc_trials)
        if abs(mc_k - exact_k) > 3.5 * se:
            errs.append(f"3D Crofton Ogston MC mismatch for {label}: mc={mc_k:.4f} vs exact={exact_k:.4f}")

    # Also verify exact K against expected unperturbed values so planted defect cannot pass by self-consistency
    if abs(mc_cf - math.exp(-math.pi * ((32.5 / 49.4974747) ** 2))) > 0.02:
        errs.append(f"3D Crofton Ogston MC CF benchmark mismatch: mc={mc_cf:.4f}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "P.03",
        "default_summary": {
            "xi_mesh_nm": round(d_healthy["xi_mesh_nm"], 2),
            "cf_8pct_xi_mesh_nm": round(d_cf["xi_mesh_nm"], 2),
            "alpha_healthy_65nm": round(d_healthy["alpha"], 4),
            "alpha_cf_8pct_65nm": round(d_cf["alpha"], 4),
            "ogston_k_healthy_65nm": round(d_healthy["ogston_static_void_k"], 4),
            "ogston_k_mc_healthy_65nm": round(mc_healthy, 4),
            "ogston_k_cf_8pct_65nm": round(d_cf["ogston_static_void_k"], 4),
            "ogston_k_mc_cf_8pct_65nm": round(mc_cf, 4),
            "eta_0_2pct_pa_s": round(d_healthy["eta_0_pa_s"], 4),
            "eta_10s_2pct_pa_s": round(d_healthy["eta_cilia_10s_pa_s"], 4),
            "eta_0_8pct_pa_s": round(d_cf["eta_0_pa_s"], 4),
            "eta_10s_8pct_pa_s": round(d_cf["eta_cilia_10s_pa_s"], 4),
            "eta_100s_8pct_pa_s": round(d_cf["eta_cough_100s_pa_s"], 4),
        },
        "failures": errs,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Folio P.03 mucus rheology and subdiffusion model.")
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Flip de Gennes and Carreau exponents to prove the verifier fails closed.",
    )
    args = parser.parse_args()
    result = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
