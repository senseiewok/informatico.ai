#!/usr/bin/env python3
"""Runnable Frontier Space & Physics Simulation Lab (Pure Python 3.10+ stdlib).

Zero third-party packages, zero network calls, zero file writes unless
--export-ply or --export-svg is passed. Runs all modes in under ~2 seconds.

3-Way Breadcrumb Loop (Film <-> Simulation <-> Monographs):
  Film Stage : https://informatico.ai/space/#space-film
  Sim Lab    : https://informatico.ai/space/#space-sim-lab
  S.01       : https://informatico.ai/space/radiation-collapse-spiral-ladder/
  S.02       : https://informatico.ai/space/lunar-base-oxygen-vaults-mobility/
  S.03       : https://informatico.ai/space/relativistic-starflight-starbow-metric-shells/
  Repo Source: https://github.com/senseiewok/informatico.ai/blob/main/simulations/space_frontier_sim.py

Modes & Film Shot Aliases ("What Survives the Fire"):
  --shot 1 / --mode halo    : 3D spherical-shell symplectic leapfrog N-body
                              dwarf-galaxy halo (V_max = 15 km/s, r_max = 1.7357
                              kpc, r_s = 0.8026 kpc), control vs 55 km/s recoil
                              kicks (rate ~ 0.54/t, t = 3.3 -> 13.8 Gyr).
  --shot 2 / --mode neutron : Toy two-regime Tolman-Oppenheimer-Volkoff (TOV)
                              neutron-star solver + proton charge-radius crowding
                              check (r_p = 0.841 fm vs 2*n_0 spacing) contrasting
                              soft 2*n_0 lab pressure (~7-13.5 MeV/fm^3,
                              Danielewicz et al. 2002 Fig. 3 read by eye) with a
                              stiff high-density branch (~12.4 km, >= 2.01 M_sun).
  --shot 3                  : Scale-breaking Skyrmion knot (Derrick E2/E4 virial
                              minimum) contrasted against rulerless radiation
                              (p = rho/3, T^mu_mu = 0).
  --shot 4 / --mode spiral  : S.01 relativistic radiation critical collapse
                              (2Gm/(rc^2) = 3/7, eigenvalues (-3 +/- i*sqrt(47))/4,
                              x6.2526 / x39.0947 zoom, twin-stiffness partner
                              1/(1+k) + 1/(1+k') = 11/9, Pfaff vs RK4 across y=3,
                              ASCII spiral, and unreviewed ~1.14 t_P* note).
  --mode lunar              : S.02 720-hour Shackleton rim synodic-month cycle
                              (86% sun / 14% eclipse battery SoC, MRE vs 10.546%
                              ilmenite H2 O2 yield, decoupled funicular vault
                              Heyman |e| <= t/6, farming O2/radiator balance, and
                              1/6-g rover Bekker n=1 2/3 sinkage + crest hop).
  --mode starbow            : S.03 near-light sky at v = 0.994 c (gamma = 9.1424,
                              a star at 90 deg is seen at 6.28 deg, light from
                              straight ahead shifts by gamma (1 + beta) = 18.230),
                              rocket mass ratios, and light traced through a
                              warp bubble on paper. McKinley & Doherty 1979
                              looked for a rainbow "starbow": it does not appear.

--falsify is the same switch as --planted-defect: it plants one error in every
selected mode, and the run must end with status FAIL and exit code 1.

Educational physics and engineering simulation — not flight, structural,
pressure-vessel, radiation-protection, or life-support design guidance.
"""
from __future__ import annotations

import argparse
import cmath
from decimal import Decimal, getcontext
import json
import math
from pathlib import Path
import random
import time
from xml.sax.saxutils import escape as xml_escape

# Canonical 3-way breadcrumb URLs
URL_SPACE_HUB = "https://informatico.ai/space/"
URL_FILM_STAGE = "https://informatico.ai/space/#space-film"
URL_SIM_LAB = "https://informatico.ai/space/#space-sim-lab"
URL_S01 = "https://informatico.ai/space/radiation-collapse-spiral-ladder/"
URL_S02 = "https://informatico.ai/space/lunar-base-oxygen-vaults-mobility/"
URL_S03 = "https://informatico.ai/space/relativistic-starflight-starbow-metric-shells/"
URL_REPO_SIM = "https://github.com/senseiewok/informatico.ai/blob/main/simulations/space_frontier_sim.py"

# --- Shared physical constants (units noted per block) ---
# Halo units: kpc, km/s, Gyr, M_sun
G_ASTRO = 4.30091e-6
KMS_TO_KPC_GYR = 1.02271
T0_GYR = 13.8
TR_TOWER = 3.5 * (2.0 * math.log(2.0) - 10201.0 / 11900.0)  # rate ~ 1/(TR*t) = 0.5401/t

# Nuclear / TOV units: geometric-converted MeV/fm^3, km, M_sun
MEV_FM3_TO_KM2 = 1.32379e-6  # (G / c^4) * (MeV/fm^3) in km^-2
MSUN_KM = 1.476625  # G * M_sun / c^2 in km
N0_FM3 = 0.16  # representative nuclear saturation density (fm^-3)
R_PROTON_FM = 0.841  # CODATA 2018/2022 proton charge radius (fm; 0.8414 fm)

# Lunar units: SI (m, kg, s, K, W, Pa)
G_MOON = 1.625
SIGMA_SB = 5.670374419e-8
M_FETIO3 = 55.845 + 47.867 + 3.0 * 15.999  # 151.709 g/mol
F_O_ILM = 15.999 / M_FETIO3  # 0.1054585 reducible O mass fraction


# ---------------------------------------------------------------------------
# Mode: spiral (Shot 4 / S.01) & Shot 3 (Skyrmion Derrick scale-breaking)
# ---------------------------------------------------------------------------

def _decimal_pi(prec: int = 64) -> Decimal:
    getcontext().prec = prec + 12

    def atan_inv(n: int) -> Decimal:
        inv = Decimal(1) / Decimal(n)
        inv2 = inv * inv
        total = inv
        term = inv
        k = 1
        while True:
            term = -term * inv2
            delta = term / (2 * k + 1)
            if delta == 0:
                break
            total += delta
            k += 1
        return total

    pi_val = 4 * (4 * atan_inv(5) - atan_inv(239))
    getcontext().prec = prec
    return +pi_val


def _eig2(m: list[list[float]]) -> list[complex]:
    tr = m[0][0] + m[1][1]
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    root = cmath.sqrt(tr * tr - 4.0 * det)
    return sorted([(tr + root) / 2.0, (tr - root) / 2.0], key=lambda z: z.imag)


def spiral_discriminant(k: float) -> float:
    return math.sqrt(7.0 + 42.0 * k - k * k)


def zoom_factor(k: float) -> float:
    return math.exp(4.0 * math.pi * (1.0 + k) / spiral_discriminant(k))


def density_factor(k: float) -> float:
    return math.exp(8.0 * math.pi * (1.0 - k) / spiral_discriminant(k))


def twin_stiffness(k: float) -> float:
    """Return partner k' obeying 1/(1+k) + 1/(1+k') = 11/9 so zoom_factor(k') == zoom_factor(k)."""
    u_prime = 11.0 / 9.0 - 1.0 / (1.0 + k)
    return (1.0 / u_prime) - 1.0


def _pfaff_2f1(a: complex, b: complex, c: complex, z: float, terms: int = 160) -> tuple[complex, complex]:
    w = z / (z - 1.0)
    dw_dz = -1.0 / ((z - 1.0) ** 2)
    b_prime = c - b
    g_sum = 1.0 + 0.0j
    gp_sum = 0.0 + 0.0j
    coeff = 1.0 + 0.0j
    for n in range(1, terms + 1):
        coeff *= (a + n - 1) * (b_prime + n - 1) / ((c + n - 1) * n)
        wn = w ** n
        g_sum += coeff * wn
        gp_sum += coeff * n * (wn / w)
    pref = (1.0 - z) ** (-a)
    dpref_dz = a * ((1.0 - z) ** (-a - 1.0))
    return pref * g_sum, dpref_dz * g_sum + pref * gp_sum * dw_dz


def _pfaff_n3_tangent() -> float:
    s47 = math.sqrt(47.0)
    h_val, hp_val = _pfaff_2f1(complex(1.25, s47 / 4.0), complex(1.25, -s47 / 4.0), 2.0, -2.0)
    h_re, hp_re = h_val.real, hp_val.real
    y, z = 9.0, -2.0
    u = 2.0 * y * z * h_re
    du_dz = 6.0 * ((1.0 - 2.0 * z) * h_re + z * (1.0 - z) * hp_re)
    q = (-u - ((3.0 - y) / y) * ((1.0 - z) * du_dz + 0.5 * u)) / 4.0
    return u / (3.0 * q)


def _rk4_sonic_outer(irregular_mix: float = 0.0, steps: int = 8000) -> dict[str, object]:
    eps = 1.0e-3
    y0 = 3.0 + eps
    z0 = 1.0 - y0 / 3.0
    h_reg = 1.0
    hp_reg = 0.0
    term = 1.0
    for n in range(1, 8):
        num = (n - 1) ** 2 + 2.5 * (n - 1) + 4.5
        term *= num * z0 / (n * (n + 1))
        h_reg += term
        hp_reg += (n / z0) * term
    u = 2.0 * y0 * z0 * h_reg
    du_dz = 6.0 * ((1.0 - 2.0 * z0) * h_reg + z0 * (1.0 - z0) * hp_reg)
    q = (-u - ((3.0 - y0) / y0) * ((1.0 - z0) * du_dz + 0.5 * u)) / 4.0
    if irregular_mix != 0.0:
        lnz = math.log(abs(z0))
        z_hirr = 1.0 + 3.0 * z0 * lnz * h_reg
        dz_hirr = 3.0 * ((lnz + 1.0) * h_reg + z0 * lnz * hp_reg)
        u_irr = 2.0 * y0 * z_hirr
        du_irr_dz = 6.0 * (-z_hirr + (1.0 - z0) * dz_hirr)
        q_irr = (-u_irr - ((3.0 - y0) / y0) * ((1.0 - z0) * du_irr_dz + 0.5 * u_irr)) / 4.0
        u += irregular_mix * u_irr
        q += irregular_mix * q_irr
    start_ratio = u / q

    def rhs_s(s: float, uu: float, qq: float) -> tuple[float, float]:
        dy = math.exp(s)
        y = 3.0 + dy
        return (0.5 * uu * dy - y * (4.0 * qq + uu)) / y, (-1.875 * uu + 2.0 * y * qq + 1.125 * y * uu) / y

    s0, s1 = math.log(eps), math.log(6.0)
    ds = (s1 - s0) / steps
    s = s0
    for _ in range(steps):
        k1u, k1q = rhs_s(s, u, q)
        k2u, k2q = rhs_s(s + 0.5 * ds, u + 0.5 * ds * k1u, q + 0.5 * ds * k1q)
        k3u, k3q = rhs_s(s + 0.5 * ds, u + 0.5 * ds * k2u, q + 0.5 * ds * k2q)
        k4u, k4q = rhs_s(s + ds, u + ds * k3u, q + ds * k3q)
        u += (ds / 6.0) * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        q += (ds / 6.0) * (k1q + 2.0 * k2q + 2.0 * k3q + k4q)
        s += ds
    return {"tangent": u / (3.0 * q), "u": u, "q": q, "start_u_over_q": start_ratio}


def _spiral_points(n_pts: int = 360, turns: float = 2.6) -> list[tuple[float, float, float]]:
    w_freq = math.sqrt(47.0) / 4.0
    t_max = turns * (2.0 * math.pi / w_freq)
    pts: list[tuple[float, float, float]] = []
    for i in range(n_pts):
        t = (i / max(1, n_pts - 1)) * t_max
        env = math.exp(-0.75 * (t * 0.24))
        pts.append((env * math.cos(w_freq * t), env * math.sin(w_freq * t), t))
    return pts


def ascii_spiral(width: int = 58, height: int = 19) -> str:
    grid = [[" " for _ in range(width)] for _ in range(height)]
    cx, cy = width // 2, height // 2
    for x in range(width):
        grid[cy][x] = "-"
    for y in range(height):
        grid[y][cx] = "|"
    grid[cy][cx] = "+"
    pts = _spiral_points(n_pts=420, turns=2.5)
    ramp = ".:-=+*#@"
    for i, (px, py, _t) in enumerate(pts):
        gx = int(round(cx + px * (width * 0.44)))
        gy = int(round(cy - py * (height * 0.44)))
        if 0 <= gx < width and 0 <= gy < height:
            ch = ramp[min(len(ramp) - 1, int((1.0 - i / len(pts)) * len(ramp)))]
            grid[gy][gx] = ch
    top = "+" + "-" * width + "+"
    return "\n".join([top, *["|" + "".join(row) + "|" for row in grid], top])


def check_skyrmion_derrick(planted_defect: bool = False) -> tuple[dict[str, object], list[str]]:
    """Shot 3: Derrick scaling E(L) = L * E2 + E4 / L (stabilizes at E2 = E4) vs rulerless radiation."""
    failures: list[str] = []
    e2_unit = 1.0
    e4_unit = 0.0 if planted_defect else 1.0
    lam_star = math.sqrt(e4_unit / e2_unit) if e4_unit > 0.0 else 0.0
    # Radiation stress-energy trace T^mu_mu = rho - 3p = 0 at k = 1/3 (scale-invariant / rulerless)
    rad_trace = 1.0 - 3.0 * (1.0 / 3.0)
    if lam_star <= 0.0:
        failures.append("skyrmion Derrick stabilization lost (E4 = 0, knot collapses to zero radius)")
    else:
        e_star = lam_star * e2_unit + e4_unit / lam_star
        e_lo = (lam_star * 0.9) * e2_unit + e4_unit / (lam_star * 0.9)
        e_hi = (lam_star * 1.1) * e2_unit + e4_unit / (lam_star * 1.1)
        if not (e_star < e_lo and e_star < e_hi):
            failures.append("skyrmion radius failed local energy minimum")
        virial = (lam_star * e2_unit) / (e4_unit / lam_star)
        if abs(virial - 1.0) > 1.0e-12:
            failures.append(f"skyrmion virial E2/E4 = {virial} != 1")
    return {
        "derrick_lambda_star": round(lam_star, 6),
        "derrick_min_energy_units": round(2.0 * math.sqrt(e2_unit * e4_unit), 6),
        "radiation_trace_k_third": round(rad_trace, 12),
        "breadcrumb": URL_S01,
    }, failures


def run_spiral(planted_defect: bool = False, shot3_only: bool = False) -> tuple[dict[str, object], list[str], list[tuple[float, float, float]]]:
    failures: list[str] = []
    pi_d = _decimal_pi(64)
    s47_d = Decimal(47).sqrt()
    half_turn = float((Decimal(4) * pi_d / s47_d).exp())
    full_turn = float((Decimal(8) * pi_d / s47_d).exp())

    k_rad = 1.0 / 3.0
    compactness = 4.0 * k_rad / (1.0 + 6.0 * k_rad + k_rad * k_rad)
    if abs(compactness - 3.0 / 7.0) > 1.0e-14:
        failures.append(f"static core compactness {compactness} != 3/7")

    e_tov = _eig2([[-1.0, 1.0], [-3.0, -0.5]])
    e_ode = _eig2([[0.5, 4.0], [-1.125, -2.0]])
    e_ref = sorted([complex(-0.75, -math.sqrt(47.0) / 4.0), complex(-0.75, math.sqrt(47.0) / 4.0)], key=lambda z: z.imag)
    for label, eigs in (("TOV", e_tov), ("ODE_inf", e_ode)):
        for got, want in zip(eigs, e_ref):
            if abs(got - want) > 1.0e-13:
                failures.append(f"{label} eigenvalue mismatch: {got} vs {want}")

    twin_sub = twin_stiffness(0.5)
    twin_sub_err = abs(zoom_factor(0.5) - zoom_factor(twin_sub))
    twin_rad = twin_stiffness(k_rad)
    twin_rad_err = abs(zoom_factor(k_rad) - zoom_factor(twin_rad))
    k_check = 0.60 if planted_defect else 7.0 / 11.0
    z_check = zoom_factor(k_check)
    if not (z_check < zoom_factor(k_check - 1.0e-4) and z_check < zoom_factor(k_check + 1.0e-4)):
        failures.append(f"zoom minimum failed at k={k_check:.6f}")
    if twin_sub_err > 1.0e-12 or twin_rad_err > 1.0e-12:
        failures.append(f"twin stiffness zoom mismatch: {twin_sub_err:.3e}, {twin_rad_err:.3e}")

    irr = 0.05 if planted_defect else 0.0
    pfaff_tan = _pfaff_n3_tangent()
    rk4 = _rk4_sonic_outer(irregular_mix=irr, steps=8000)
    rk4_tan = float(rk4["tangent"])
    residual = abs(rk4_tan - pfaff_tan)
    if residual > 1.0e-10:
        failures.append(f"sonic-horizon RK4 vs Pfaff residual {residual:.3e} exceeds 1e-10")

    sky_res, sky_fail = check_skyrmion_derrick(planted_defect=planted_defect)
    failures.extend(sky_fail)

    res: dict[str, object] = {
        "shot": "3 (Skyrmion vs radiation)" if shot3_only else "4 (sqrt(47) spiral & Planck-trace note)",
        "compactness_2Gm_over_r": round(compactness, 12),
        "eigenvalue_re": -0.75,
        "eigenvalue_im": round(math.sqrt(47.0) / 4.0, 12),
        "half_turn_zoom": round(half_turn, 8),
        "full_turn_zoom": round(full_turn, 8),
        "k_min_checked": round(k_check, 8),
        "zoom_min": round(z_check, 8),
        "twin_k_05_partner": round(twin_sub, 8),
        "twin_k_05_zoom_diff": twin_sub_err,
        "twin_k_rad_partner": round(twin_rad, 8),
        "twin_k_rad_zoom_diff": twin_rad_err,
        "sonic_start_u_over_q": round(float(rk4["start_u_over_q"]), 6),
        "pfaff_n3_tangent": round(pfaff_tan, 12),
        "rk4_n3_tangent": round(rk4_tan, 12),
        "sonic_residual": residual,
        "skyrmion_scale_break": sky_res,
        "planck_trace_est_note": "~1.14 t_P* (unreviewed leading-order estimate; not peer-reviewed)",
        "breadcrumbs": {"article": URL_S01, "film": URL_FILM_STAGE},
    }
    return res, failures, _spiral_points(n_pts=480, turns=3.0)


# ---------------------------------------------------------------------------
# Mode: halo (Shot 1) — 3D Spherical-Shell Symplectic Leapfrog Dwarf Halo
# ---------------------------------------------------------------------------

def _build_nfw_profile(vmax: float = 15.0, rmax: float | None = None, n_grid: int = 360) -> dict[str, object]:
    if rmax is None:
        rmax = (vmax / 10.0) ** 1.36  # 1.7357 kpc at V_max = 15 km/s
    rs = rmax / 2.1626
    lmin, lmax = math.log(1.0e-3), math.log(150.0)
    dl = (lmax - lmin) / (n_grid - 1)
    r = [math.exp(lmin + i * dl) for i in range(n_grid)]
    rho_raw = [(1.0 / ((ri / rs) * (1.0 + ri / rs) ** 2)) * math.exp(-((ri / (10.0 * rs)) ** 2)) for ri in r]
    m_raw = [0.0] * n_grid
    m_raw[0] = 4.0 * math.pi * rho_raw[0] * (r[0] ** 3) * 0.5
    for i in range(1, n_grid):
        m_raw[i] = m_raw[i - 1] + 0.5 * (rho_raw[i] * r[i] ** 3 + rho_raw[i - 1] * r[i - 1] ** 3) * 4.0 * math.pi * dl
    scale = (vmax * vmax) / max(G_ASTRO * m_raw[i] / r[i] for i in range(n_grid))
    rho = [v * scale for v in rho_raw]
    m_enc = [v * scale for v in m_raw]
    eps = 0.04
    acc = [G_ASTRO * m_enc[i] * r[i] / ((r[i] * r[i] + eps * eps) ** 1.5) for i in range(n_grid)]
    psi = [0.0] * n_grid
    psi[-1] = G_ASTRO * m_enc[-1] / r[-1]
    for i in range(n_grid - 2, -1, -1):
        psi[i] = psi[i + 1] + 0.5 * (acc[i] * r[i] + acc[i + 1] * r[i + 1]) * dl
    sig2 = [0.0] * n_grid
    integ = 0.0
    for i in range(n_grid - 2, -1, -1):
        integ += 0.5 * (rho[i] * acc[i] * r[i] + rho[i + 1] * acc[i + 1] * r[i + 1]) * dl
        sig2[i] = max(0.0, integ / max(rho[i], 1.0e-30))
    return {"r": r, "m": m_enc, "psi": psi, "sig2": sig2, "m_tot": m_enc[-1], "vmax": vmax, "rmax": rmax, "rs": rs, "eps": eps}


def _interp_mono(xs: list[float], ys: list[float], val: float) -> float:
    if val <= xs[0]:
        return ys[0]
    if val >= xs[-1]:
        return ys[-1]
    lo, hi = 0, len(xs) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if xs[mid] <= val:
            lo = mid
        else:
            hi = mid
    return ys[lo] + ((val - xs[lo]) / max(xs[hi] - xs[lo], 1.0e-30)) * (ys[hi] - ys[lo])


def _sample_halo_particles(prof: dict[str, object], n_part: int, seed: int) -> tuple[list[float], list[float], list[float], list[float], list[float], list[float], float]:
    rng = random.Random(seed)
    r_grid: list[float] = prof["r"]  # type: ignore[assignment]
    m_grid: list[float] = prof["m"]  # type: ignore[assignment]
    psi_grid: list[float] = prof["psi"]  # type: ignore[assignment]
    sig2_grid: list[float] = prof["sig2"]  # type: ignore[assignment]
    m_tot = float(prof["m_tot"])
    mp = m_tot / n_part
    xs, ys, zs = [0.0] * n_part, [0.0] * n_part, [0.0] * n_part
    vxs, vys, vzs = [0.0] * n_part, [0.0] * n_part, [0.0] * n_part
    for i in range(n_part):
        rad = _interp_mono(m_grid, r_grid, ((i + rng.random()) / n_part) * m_tot)
        cth = 2.0 * rng.random() - 1.0
        sth = math.sqrt(max(0.0, 1.0 - cth * cth))
        ph = 2.0 * math.pi * rng.random()
        xs[i], ys[i], zs[i] = rad * sth * math.cos(ph), rad * sth * math.sin(ph), rad * cth
        sig = math.sqrt(max(0.01, _interp_mono(r_grid, sig2_grid, rad)))
        v_esc = math.sqrt(max(0.0, 2.0 * _interp_mono(r_grid, psi_grid, rad)))
        for _ in range(12):
            vx, vy, vz = rng.gauss(0.0, sig), rng.gauss(0.0, sig), rng.gauss(0.0, sig)
            if vx * vx + vy * vy + vz * vz < 0.90 * v_esc * v_esc:
                vxs[i], vys[i], vzs[i] = vx, vy, vz
                break
        else:
            s_cap = 0.72 * v_esc
            vc = 2.0 * rng.random() - 1.0
            vs = math.sqrt(max(0.0, 1.0 - vc * vc))
            vp = 2.0 * math.pi * rng.random()
            vxs[i], vys[i], vzs[i] = s_cap * vs * math.cos(vp), s_cap * vs * math.sin(vp), s_cap * vc
    return xs, ys, zs, vxs, vys, vzs, mp


def _halo_radial_bins(xs: list[float], ys: list[float], zs: list[float], mp: float, lmin: float, dl: float, n_bins: int) -> list[float]:
    counts = [0.0] * (n_bins + 1)
    inv_dl = 1.0 / dl
    for i in range(len(xs)):
        r = math.sqrt(xs[i] * xs[i] + ys[i] * ys[i] + zs[i] * zs[i])
        j = int((math.log(r + 1.0e-30) - lmin) * inv_dl)
        counts[0 if j < 0 else (n_bins if j > n_bins else j)] += mp
    cum = [0.0] * (n_bins + 1)
    run = 0.0
    for j in range(n_bins + 1):
        cum[j] = run
        run += counts[j]
    return cum


def _halo_measure(xs: list[float], ys: list[float], zs: list[float], vxs: list[float], vys: list[float], vzs: list[float], mp: float, eps: float) -> tuple[float, float, list[bool]]:
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i] * xs[i] + ys[i] * ys[i] + zs[i] * zs[i])
    r_sort = [math.sqrt(xs[i] * xs[i] + ys[i] * ys[i] + zs[i] * zs[i]) for i in order]
    eps2 = eps * eps
    m_cum = [(idx + 1) * mp for idx in range(n)]
    vmax = max(math.sqrt(G_ASTRO * m_cum[idx] / max(r_sort[idx], 1.0e-6)) for idx in range(max(12, n // 50), n))
    pot = [0.0] * n
    pot[-1] = -G_ASTRO * m_cum[-1] / math.sqrt(r_sort[-1] * r_sort[-1] + eps2)
    for idx in range(n - 2, -1, -1):
        dr = r_sort[idx + 1] - r_sort[idx]
        a0 = G_ASTRO * m_cum[idx] * r_sort[idx] / ((r_sort[idx] * r_sort[idx] + eps2) ** 1.5)
        a1 = G_ASTRO * m_cum[idx + 1] * r_sort[idx + 1] / ((r_sort[idx + 1] * r_sort[idx + 1] + eps2) ** 1.5)
        pot[idx] = pot[idx + 1] - 0.5 * (a0 + a1) * dr
    bflags = [False] * n
    nb = 0
    for idx, p_i in enumerate(order):
        if 0.5 * (vxs[p_i] ** 2 + vys[p_i] ** 2 + vzs[p_i] ** 2) + pot[idx] < 0.0:
            bflags[p_i] = True
            nb += 1
    return vmax, nb / max(1, n), bflags


def _integrate_halo(init_state: tuple[list[float], list[float], list[float], list[float], list[float], list[float], float], v0_kick: float, eps: float, seed: int, ti: float = 3.3, t1: float = T0_GYR, dt: float = 0.15, gravity_sign: float = -1.0) -> dict[str, object]:
    xs, ys, zs = init_state[0][:], init_state[1][:], init_state[2][:]
    vxs, vys, vzs = init_state[3][:], init_state[4][:], init_state[5][:]
    mp = init_state[6]
    n = len(xs)
    rng = random.Random(seed + 17)
    n_bins = 128
    lmin, lmax = math.log(1.0e-3), math.log(400.0)
    dl = (lmax - lmin) / n_bins
    inv_dl, eps2 = 1.0 / dl, eps * eps
    sqrt, log, exp = math.sqrt, math.log, math.exp
    nxt = [ti * exp(rng.expovariate(1.0) * TR_TOWER) for _ in range(n)] if v0_kick > 0.0 else [1.0e30] * n
    vmax0, bf0, _ = _halo_measure(xs, ys, zs, vxs, vys, vzs, mp, eps)
    ns = max(1, int(math.ceil((t1 - ti) / dt)))
    dt_use = (t1 - ti) / ns
    dk = dt_use * KMS_TO_KPC_GYR
    half_dk = 0.5 * dk
    report_every = max(1, ns // 5)
    epochs: list[dict[str, float]] = [{"t_gyr": round(ti, 2), "bound_frac": round(bf0, 4), "vmax_ratio": 1.0, "kicks_per_p": 0.0}]
    for i in range(n):
        xs[i] += vxs[i] * half_dk
        ys[i] += vys[i] * half_dk
        zs[i] += vzs[i] * half_dk
    t, n_kicks, g_signed = ti, 0, gravity_sign * G_ASTRO
    for step in range(1, ns + 1):
        cum = _halo_radial_bins(xs, ys, zs, mp, lmin, dl, n_bins)
        dstep = dk if step < ns else half_dk
        for i in range(n):
            xi, yi, zi = xs[i], ys[i], zs[i]
            r2 = xi * xi + yi * yi + zi * zi
            r = sqrt(r2)
            idx_f = (log(r + 1.0e-30) - lmin) * inv_dl
            if idx_f <= 0.0:
                m_enc = cum[0] * exp(3.0 * min(idx_f, 0.0) * dl)
            elif idx_f >= n_bins:
                m_enc = cum[n_bins]
            else:
                j = int(idx_f)
                m_enc = cum[j] + (idx_f - j) * (cum[j + 1] - cum[j])
            a_fac = g_signed * m_enc / ((r2 + eps2) * sqrt(r2 + eps2)) * dk
            vxs[i] += a_fac * xi
            vys[i] += a_fac * yi
            vzs[i] += a_fac * zi
            xs[i], ys[i], zs[i] = xi + vxs[i] * dstep, yi + vys[i] * dstep, zi + vzs[i] * dstep
        t += dt_use
        if v0_kick > 0.0:
            for i in range(n):
                while nxt[i] < t:
                    vk = v0_kick * ((nxt[i] / T0_GYR) ** (1.0 / 7.0))
                    cth = 2.0 * rng.random() - 1.0
                    sth = sqrt(max(0.0, 1.0 - cth * cth))
                    ph = 2.0 * math.pi * rng.random()
                    vxs[i] += vk * sth * math.cos(ph)
                    vys[i] += vk * sth * math.sin(ph)
                    vzs[i] += vk * cth
                    n_kicks += 1
                    nxt[i] *= exp(rng.expovariate(1.0) * TR_TOWER)
        if step % report_every == 0 or step == ns:
            tx = [xs[i] - vxs[i] * half_dk for i in range(n)] if step < ns else xs
            ty = [ys[i] - vys[i] * half_dk for i in range(n)] if step < ns else ys
            tz = [zs[i] - vzs[i] * half_dk for i in range(n)] if step < ns else zs
            vm, bf, _ = _halo_measure(tx, ty, tz, vxs, vys, vzs, mp, eps)
            epochs.append({"t_gyr": round(t, 2), "bound_frac": round(bf, 4), "vmax_ratio": round(vm / max(vmax0, 1.0e-6), 4), "kicks_per_p": round(n_kicks / n, 3)})
    vm_f, bf_f, bflags = _halo_measure(xs, ys, zs, vxs, vys, vzs, mp, eps)
    return {
        "vmax0": round(vmax0, 3),
        "vmax_final": round(vm_f, 3),
        "vmax_ratio": round(vm_f / max(vmax0, 1.0e-6), 4),
        "bound_frac_final": round(bf_f, 4),
        "kicks_per_particle": round(n_kicks / n, 3),
        "epochs": epochs,
        "xyz": list(zip(xs, ys, zs)),
        "bound_flags": bflags,
    }


def run_halo(n_particles: int = 2400, seed: int = 2027, v0_kick: float = 55.0, planted_defect: bool = False) -> tuple[dict[str, object], list[str], list[tuple[float, float, float, int, int, int]]]:
    failures: list[str] = []
    prof = _build_nfw_profile(vmax=15.0)
    init = _sample_halo_particles(prof, n_part=n_particles, seed=seed)
    g_sign = +1.0 if planted_defect else -1.0
    ctrl = _integrate_halo(init, v0_kick=0.0, eps=float(prof["eps"]), seed=seed, gravity_sign=g_sign)
    kick = _integrate_halo(init, v0_kick=v0_kick, eps=float(prof["eps"]), seed=seed, gravity_sign=g_sign)
    ctrl_bf, kick_bf = float(ctrl["bound_frac_final"]), float(kick["bound_frac_final"])
    if ctrl_bf < 0.85:
        failures.append(f"control halo failed binding stability: bound_frac={ctrl_bf:.4f} (< 0.85)")
    if not planted_defect and kick_bf >= ctrl_bf - 0.15:
        failures.append(f"55 km/s recoil failed to deplete halo relative to control: {kick_bf:.4f} vs {ctrl_bf:.4f}")
    cloud = [
        (x, y, z, 64, 212, 245) if is_b else (x, y, z, 242, 118, 72)
        for (x, y, z), is_b in zip(kick["xyz"], kick["bound_flags"])  # type: ignore[arg-type]
    ]
    return {
        "shot": "1 (1,309 Pantheon+ SNe context & 3D dwarf-halo recoil)",
        "note": "Lightweight stdlib spherical-shell mean-field model (not a 300k-particle run).",
        "particles": n_particles,
        "seed": seed,
        "vmax_input_km_s": 15.0,
        "r_max_kpc": round(float(prof["rmax"]), 4),
        "r_scale_kpc": round(float(prof["rs"]), 4),
        "decay_rate_coeff": round(1.0 / TR_TOWER, 4),
        "kick_v0_km_s": v0_kick,
        "control": {"vmax_final_km_s": ctrl["vmax_final"], "vmax_ratio": ctrl["vmax_ratio"], "bound_frac_final": ctrl_bf, "epochs": ctrl["epochs"]},
        "recoil": {"vmax_final_km_s": kick["vmax_final"], "vmax_ratio": kick["vmax_ratio"], "bound_frac_final": kick_bf, "kicks_per_particle": kick["kicks_per_particle"], "epochs": kick["epochs"]},
        "breadcrumbs": {"film": URL_FILM_STAGE, "sim_lab": URL_SIM_LAB},
    }, failures, cloud


# ---------------------------------------------------------------------------
# Mode: neutron (Shot 2) — Toy Two-Regime TOV Neutron Star & 0.841 fm Crowd
# ---------------------------------------------------------------------------

def _solve_tov_star(p_center_mev: float, p_func, rho_func, dr_km: float = 0.02, r_max_km: float = 24.0) -> tuple[float, float, float]:
    """Simple RK4 TOV star integrator in km geometric units (G = c = 1)."""
    r = 1.0e-4
    p = p_center_mev * MEV_FM3_TO_KM2
    rho0 = rho_func(p_center_mev) * MEV_FM3_TO_KM2
    m = (4.0 / 3.0) * math.pi * (r ** 3) * rho0
    max_cs2 = 0.0

    def rhs(rr: float, mm: float, pp: float) -> tuple[float, float]:
        if pp <= 0.0:
            return 0.0, 0.0
        p_mev = pp / MEV_FM3_TO_KM2
        rho = rho_func(p_mev) * MEV_FM3_TO_KM2
        denom = rr * (rr - 2.0 * mm)
        if denom <= 1.0e-12:
            return 0.0, 0.0
        dp_dr = -(rho + pp) * (mm + 4.0 * math.pi * (rr ** 3) * pp) / denom
        dm_dr = 4.0 * math.pi * rr * rr * rho
        return dm_dr, dp_dr

    while r < r_max_km and p > 1.0e-12:
        p_mev = p / MEV_FM3_TO_KM2
        dp_step = max(1.0e-4, 0.01 * p_mev)
        drho = rho_func(p_mev + dp_step) - rho_func(p_mev)
        if drho > 0.0:
            max_cs2 = max(max_cs2, dp_step / drho)
        k1m, k1p = rhs(r, m, p)
        k2m, k2p = rhs(r + 0.5 * dr_km, m + 0.5 * dr_km * k1m, p + 0.5 * dr_km * k1p)
        k3m, k3p = rhs(r + 0.5 * dr_km, m + 0.5 * dr_km * k2m, p + 0.5 * dr_km * k2p)
        k4m, k4p = rhs(r + dr_km, m + dr_km * k3m, p + dr_km * k3p)
        m += (dr_km / 6.0) * (k1m + 2.0 * k2m + 2.0 * k3m + k4m)
        p += (dr_km / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)
        r += dr_km
    return m / MSUN_KM, r, max_cs2


def run_neutron(planted_defect: bool = False) -> tuple[dict[str, object], list[str], list[tuple[float, float, float, int, int, int]]]:
    """Toy teaching TOV tension: soft 2*n0 ceiling (<= 13.5 MeV/fm^3) vs >= 2.01 M_sun pulsar."""
    failures: list[str] = []
    # Proton charge-radius geometric spacing comparison (CODATA 2018/2022: 0.841 fm)
    spacing_n0 = N0_FM3 ** (-1.0 / 3.0)
    spacing_2n0 = (2.0 * N0_FM3) ** (-1.0 / 3.0)
    two_rp = 2.0 * R_PROTON_FM

    # Illustrative polytrope P = K * rho^Gamma (soft: K_s calibrated near ~13.5 MeV/fm^3 at 2*n0 ~ 310 MeV/fm^3)
    rho_2n0 = 310.0  # MeV/fm^3 rough 2*n0 energy density
    p_lab_band = (7.0, 13.5)  # Danielewicz, Lacey & Lynch 2002 Fig. 3 read by eye

    def make_polytrope_eos(p_at_2n0: float, gamma: float):
        k_lo = p_at_2n0 / (rho_2n0 ** gamma)
        return (lambda rho: k_lo * (rho ** gamma)), (lambda p_mev: (p_mev / k_lo) ** (1.0 / gamma) if p_mev > 0.0 else 0.0)

    def make_causal_eos(p_at_2n0: float, cs2_hi: float):
        """Soft Gamma=2 polytrope below 2*n0, causal constant-sound-speed P = P0 + cs2*(rho - rho0) above."""
        k_lo = p_at_2n0 / (rho_2n0 ** 2.0)

        def rho_of_p(p_mev: float) -> float:
            if p_mev <= 0.0:
                return 0.0
            if p_mev <= p_at_2n0:
                return (p_mev / k_lo) ** 0.5
            return rho_2n0 + (p_mev - p_at_2n0) / cs2_hi

        return (lambda rho: k_lo * rho * rho if rho <= rho_2n0 else p_at_2n0 + cs2_hi * (rho - rho_2n0)), rho_of_p

    # 1. Soft toy branch anchored at 13.5 MeV/fm^3 at 2*n0 (Gamma = 2.0)
    pf_s, rf_s = make_polytrope_eos(13.5, 2.0)
    soft_pts = [_solve_tov_star(pc, pf_s, rf_s, dr_km=0.05) for pc in (40.0, 80.0, 140.0, 220.0, 320.0, 440.0)]
    soft_max_m, soft_r_km, soft_cs2 = max(soft_pts, key=lambda x: x[0])

    # 2. Causal stiffened branch (soft 13.5 MeV/fm^3 at 2*n0, linear c_s^2 = 0.72 above 2*n0)
    cs2_hi = 1.35 if planted_defect else 0.72
    pf_st, rf_st = make_causal_eos(13.5, cs2_hi)
    stiff_pts = [_solve_tov_star(pc, pf_st, rf_st, dr_km=0.05) for pc in (80.0, 180.0, 320.0, 480.0, 680.0, 920.0)]
    stiff_max_m, stiff_r_km, stiff_cs2 = max(stiff_pts, key=lambda x: x[0])

    if stiff_cs2 > 1.0:
        failures.append(f"superluminal sound speed in stiffened toy EOS: c_s^2/c^2 = {stiff_cs2:.3f} (> 1.0)")
    if stiff_max_m < 2.0:
        failures.append(f"stiffened toy TOV branch failed 2.0 M_sun pulsar mark: {stiff_max_m:.3f} M_sun")
    if spacing_2n0 >= two_rp:
        failures.append("expected 2*n0 spacing to fall below 2*r_p geometric overlap")

    # 3D sphere shell point cloud scaled to stiff_r_km
    cloud: list[tuple[float, float, float, int, int, int]] = []
    for i in range(600):
        z = 1.0 - 2.0 * (i + 0.5) / 600.0
        rxy = math.sqrt(max(0.0, 1.0 - z * z))
        ph = i * 2.399963229728653  # golden angle
        cloud.append((stiff_r_km * rxy * math.cos(ph), stiff_r_km * rxy * math.sin(ph), stiff_r_km * z, 96, 178, 250))

    return {
        "shot": "2 (12 km-scale TOV neutron star & CODATA 0.841 fm nucleon crowding)",
        "note": "Toy soft-polytrope + causal linear EOS teaching model (not a peer-reviewed nuclear EOS). Danielewicz 2002 7-13.5 MeV/fm^3 band read by eye from Fig. 3.",
        "proton_radius_fm": R_PROTON_FM,
        "spacing_n0_fm": round(spacing_n0, 4),
        "spacing_2n0_fm": round(spacing_2n0, 4),
        "two_rp_overlap_fm": round(two_rp, 4),
        "lab_2n0_pressure_band_mev_fm3": list(p_lab_band),
        "soft_branch": {"gamma": 2.0, "m_max_msun": round(soft_max_m, 3), "radius_km": round(soft_r_km, 2), "max_cs2": round(soft_cs2, 3)},
        "stiffened_branch": {"cs2_hi": cs2_hi, "m_max_msun": round(stiff_max_m, 3), "radius_km": round(stiff_r_km, 2), "max_cs2": round(stiff_cs2, 3)},
        "breadcrumbs": {"film": URL_FILM_STAGE, "sim_lab": URL_SIM_LAB},
    }, failures, cloud


# ---------------------------------------------------------------------------
# Mode: lunar (S.02) — 720-Hour Shackleton Rim Synodic Month Simulation
# ---------------------------------------------------------------------------

def run_lunar(planted_defect: bool = False) -> tuple[dict[str, object], list[str], list[tuple[float, float, float, int, int, int]], dict[str, object]]:
    failures: list[str] = []
    hours = 720
    sunlit = [True] * hours
    eclipses = [(120, 152), (310, 344), (540, 575)]  # 32 + 34 + 35 = 101 eclipse hours (86.0% sunlit)
    for a, b in eclipses:
        for h in range(a, b):
            sunlit[h] = False
    sun_frac = sum(sunlit) / hours

    o2_target_day, f_ilm, eta_red, f_o_bulk, eta_mre, eta_rt = 10.0, 0.08, 0.45, 0.43, 0.65, 0.55
    y_h2 = F_O_ILM * f_ilm * eta_red
    y_mre = f_o_bulk * eta_mre
    e_therm_reg_kwh = (1050.0 * 1600.0 + 4.2e5) / 3.6e6
    e_mre_kwh_kg = 12.8 + e_therm_reg_kwh / y_mre
    p_avg_kw = (o2_target_day * e_mre_kwh_kg) / 24.0
    p_array_kw = p_avg_kw * (1.0 + (1.0 - sun_frac) * (1.0 / eta_rt - 1.0)) / sun_frac

    # Reserve factor 0.65 absorbs clustered eclipses 1 (32h) and 2 (34h) separated by 158h sunlit
    sqrt_rt = math.sqrt(eta_rt)
    cap_kwh = (35.0 * p_avg_kw / sqrt_rt) / 0.65
    soc_kwh = cap_kwh
    min_soc_frac = 1.0
    o2_mre_cum = 0.0
    soc_series: list[float] = []
    for is_sun in sunlit:
        soc_kwh = min(cap_kwh, soc_kwh + (p_array_kw - p_avg_kw) * sqrt_rt) if is_sun else (soc_kwh - p_avg_kw / sqrt_rt)
        frac = soc_kwh / cap_kwh
        soc_series.append(frac)
        min_soc_frac = min(min_soc_frac, frac)
        o2_mre_cum += o2_target_day / 24.0
    if min_soc_frac < 0.0:
        failures.append(f"polar battery depleted during eclipse: min_soc={min_soc_frac:.3f}")

    rho_reg, h_reg, t_m, p_hab_kpa = 1800.0, 2.5, 0.72, 68.0
    shield_g_cm2 = (rho_reg * h_reg) / 10.0
    q_reg_kpa = (rho_reg * G_MOON * h_reg) / 1000.0
    net_uplift_kpa = 0.0 if not planted_defect else (p_hab_kpa - q_reg_kpa)
    ecc_m = (0.28 if planted_defect else 0.08) * t_m
    kern_m = t_m / 6.0
    middle_third_ok = abs(ecc_m) <= kern_m + 1.0e-12
    if net_uplift_kpa > 0.0:
        failures.append(f"undecoupled cabin pressure creates net uplift: +{net_uplift_kpa:.4f} kPa")
    if not middle_third_ok:
        failures.append(f"vault eccentricity {ecc_m:.4f} m breaches middle-third kern {kern_m:.4f} m")

    crew_n, canopy_m2 = 4, 160.0
    o2_closure = min(1.0, (canopy_m2 * 21.0 / 1000.0) / (crew_n * 0.84))
    q_rej_w = canopy_m2 * 260.0 + crew_n * 120.0 - 340.0
    rad_flux = 0.85 * 0.72 * 0.90 * SIGMA_SB * (285.0 ** 4 - 95.0 ** 4)
    a_rad_m2 = q_rej_w / rad_flux

    mass_kg, n_w, b_m, r_m, slope_deg, r_crest, v_ms, k_phi = 1600.0, 4, 0.40, 0.52, 10.0, 28.0, 3.0, 8.2e5
    th = math.radians(slope_deg)
    v_crit = math.sqrt(G_MOON * r_crest * math.cos(th))
    n_wheel = max(0.0, (mass_kg / n_w) * (G_MOON * math.cos(th) - (v_ms * v_ms) / r_crest))
    denom = max(1.0, (2.0 / 3.0) * k_phi * b_m * math.sqrt(2.0 * r_m))
    z0_m = (n_wheel / denom) ** (2.0 / 3.0) if n_wheel > 0.0 else 0.0
    d_hop_m = (6.0 * 6.0 * math.sin(math.radians(70.0))) / G_MOON

    cloud: list[tuple[float, float, float, int, int, int]] = []
    for i in range(420):
        ang = (i / 420.0) * 2.0 * math.pi
        rr = 14.0 + 0.6 * math.sin(ang * 5.0)
        cloud.append((rr * math.cos(ang), rr * math.sin(ang), 1.4 * math.cos(ang), 145, 152, 164))
    for i in range(180):
        u = -1.0 + 2.0 * (i / 179.0)
        cloud.append((4.0 * u, 0.0, 3.2 * (1.0 - u * u), 240, 186, 92))

    bar = "".join("#" if sum(sunlit[i * 15 : (i + 1) * 15]) >= 8 else "." for i in range(48))
    return {
        "monograph": "S.02",
        "hours": hours,
        "sunlit_hours": sum(sunlit),
        "eclipse_hours": hours - sum(sunlit),
        "sun_frac": round(sun_frac, 4),
        "timeline_48": bar,
        "f_o_ilmenite": round(F_O_ILM, 7),
        "m_reg_mre_kg_day": round(o2_target_day / y_mre, 2),
        "m_reg_h2_kg_day": round(o2_target_day / y_h2, 2),
        "o2_mre_total_kg": round(o2_mre_cum, 2),
        "p_solar_mre_kw": round(p_array_kw, 4),
        "battery_cap_kwh": round(cap_kwh, 2),
        "min_soc_frac": round(min_soc_frac, 4),
        "shield_g_cm2": round(shield_g_cm2, 2),
        "q_reg_kpa": round(q_reg_kpa, 4),
        "net_uplift_kpa": round(net_uplift_kpa, 4),
        "ecc_m": round(ecc_m, 4),
        "kern_limit_m": round(kern_m, 4),
        "middle_third_ok": middle_third_ok,
        "farming_o2_closure": round(o2_closure, 4),
        "radiator_area_m2": round(a_rad_m2, 3),
        "v_crit_m_s": round(v_crit, 4),
        "sinkage_mm": round(z0_m * 1000.0, 3),
        "hop_range_m": round(d_hop_m, 3),
        "breadcrumbs": {"article": URL_S02, "sim_lab": URL_SIM_LAB},
    }, failures, cloud, {"soc_series": soc_series, "eclipses": eclipses, "v_default": v_ms, "n_wheel_default": n_wheel, "v_crit": v_crit, "mass_kg": mass_kg, "n_w": n_w, "slope_deg": slope_deg, "r_crest": r_crest}


# ---------------------------------------------------------------------------
# Exporters: ASCII PLY (XYZRGB) & Standalone 2-Panel SVG (CSP-safe)
# ---------------------------------------------------------------------------
# Mode: starbow (S.03) — the sky at 0.994 c, rocket mass ratios, paper bubble
# ---------------------------------------------------------------------------
# Angles are measured from straight ahead. "star" angle: as seen by someone at
# rest among the stars. "ship" angle: as seen from the ship.

BETA_S03 = 0.994
H_OVER_K_550NM = 26160.0  # h c / (k_B * 550 nm) in kelvin
C_KM_S = 299792.458


def _ship_cos(cos_star: float, beta: float, drop_denominator: bool = False) -> float:
    return (cos_star + beta) / (1.0 if drop_denominator else 1.0 + beta * cos_star)


def _doppler_from_star(cos_star: float, beta: float) -> float:
    return (1.0 + beta * cos_star) / math.sqrt(1.0 - beta * beta)


def _doppler_from_ship(cos_ship: float, beta: float) -> float:
    return math.sqrt(1.0 - beta * beta) / (1.0 - beta * cos_ship)


def visible_gain(temp_k: float, delta: float) -> float:
    """How much brighter a star looks at 550 nm. A black body stays one, at delta * T; its image shrinks by delta^2."""
    return (math.exp(H_OVER_K_550NM / temp_k) - 1.0) / (math.exp(H_OVER_K_550NM / (delta * temp_k)) - 1.0) / (delta * delta)


def rocket_log10_mass_ratio(beta: float, exhaust_over_c: float) -> float:
    """log10(start mass / end mass) for a rocket starting at rest (exact in special relativity)."""
    return math.atanh(beta) / exhaust_over_c / math.log(10.0)


def trace_bubble_ray(deg_seen: float, v: float, sigma: float = 8.0) -> tuple[float, float]:
    """Trace light from the center of a warp bubble of radius 1 back out to the stars (RK4 on Hamilton's equations).

    H = |p| - v (1 - f(r)) p_x in the bubble's own coordinates. Returns the star's angle and seen energy / sent energy."""
    den = 2.0 * math.tanh(sigma)

    def rate(u: tuple[float, ...]) -> tuple[float, ...]:
        x, y, px, py = u
        r = math.hypot(x, y)
        p = math.hypot(px, py)
        a, b = math.tanh(sigma * (r + 1.0)), math.tanh(sigma * (r - 1.0))
        slope = sigma * (b * b - a * a) / den
        k = v * px * slope / r if r > 1.0e-12 else 0.0
        return (px / p - v * (1.0 - (a - b) / den), py / p, -k * x, -k * y)

    th = math.radians(deg_seen)
    u: tuple[float, ...] = (0.0, 0.0, -math.cos(th), -math.sin(th))
    h = -0.02 / sigma
    for _ in range(200000):
        if math.hypot(u[0], u[1]) > 1.0 + 20.0 / sigma:
            break
        k1 = rate(u)
        k2 = rate(tuple(q + 0.5 * h * w for q, w in zip(u, k1)))
        k3 = rate(tuple(q + 0.5 * h * w for q, w in zip(u, k2)))
        k4 = rate(tuple(q + h * w for q, w in zip(u, k3)))
        u = tuple(q + h / 6.0 * (a + 2.0 * b + 2.0 * c + d) for q, a, b, c, d in zip(u, k1, k2, k3, k4))
    return math.degrees(math.atan2(-u[3], -u[2])), 1.0 / math.hypot(u[2], u[3])


def run_starbow(planted_defect: bool = False) -> tuple[dict[str, object], list[str], list[tuple[float, float, float, int, int, int]]]:
    failures: list[str] = []
    beta = BETA_S03
    gamma = 1.0 / math.sqrt(1.0 - beta * beta)
    fwd = _doppler_from_star(1.0, beta)
    back = _doppler_from_star(-1.0, beta)
    cone_deg = math.degrees(math.acos(_ship_cos(0.0, beta, planted_defect)))
    for name, got, want, tol in (("gamma", gamma, 9.1424, 5.0e-5), ("cone", cone_deg, 6.28, 5.0e-3), ("forward shift", fwd, 18.230, 5.0e-4)):
        if abs(got - want) > tol:
            failures.append(f"{name} = {got:.5f}, expected {want}")

    # 1. The angle formula against a plain Lorentz boost of the light's energy and momentum.
    # Dropping 1 + beta cos(theta) leaves a star at 90 degrees unmoved by the error, so other angles are needed to catch it.
    worst = 0.0
    for i in range(1, 36):
        c = math.cos(math.radians(5.0 * i))
        s = math.sqrt(1.0 - c * c)
        energy, along = gamma * (1.0 + beta * c), gamma * (c + beta)
        cs = _ship_cos(c, beta, planted_defect)
        worst = max(worst, abs(cs - along / energy), abs(math.hypot(along, s) / energy - 1.0))
    if worst > 1.0e-12:
        failures.append(f"star angles disagree with a Lorentz boost by up to {worst:.3f}")

    # 2. The color shift written with either angle must be one number.
    worst_d = 0.0
    for i in range(1, 36):
        c = math.cos(math.radians(5.0 * i))
        ship = _ship_cos(c, beta, planted_defect)
        worst_d = max(worst_d, abs(_doppler_from_ship(ship, beta) / _doppler_from_star(c, beta) - 1.0))
    if worst_d > 1.0e-12:
        failures.append(f"color shift differs between the two angle forms by up to {worst_d:.3f}")

    # 3. Whole-sky budget: the mean of delta^4 over the ship's sky is gamma^2 (1 + beta^2 / 3).
    n = 4000
    total = 0.0
    for i in range(n):  # midpoint rule in star angle, where the integrand is smooth: d(ship area) = d(star area) / delta^2
        c = -1.0 + 2.0 * (i + 0.5) / n
        total += _doppler_from_star(c, beta) ** 2 / n
    budget = gamma * gamma * (1.0 + beta * beta / 3.0)
    if abs(total / budget - 1.0) > 1.0e-6:
        failures.append(f"sky energy budget {total:.4f} vs {budget:.4f}")

    # 4. What an eye sees at 550 nm, by star temperature.
    gains = {str(t): {"ahead": round(visible_gain(t, fwd), 3), "peak": round(max(visible_gain(t, 1.0 + 0.01 * j) for j in range(1724)), 2),
                      "half_shift": round(visible_gain(t, 0.5), 4)} for t in (3000, 5800, 9500)}

    # 5. A warp bubble on paper at the same speed: ray tracing against 1 + v cos(star angle).
    bubble = []
    for seen in (30.0, 90.0, 150.0):
        star, ratio = trace_bubble_ray(seen, beta)
        bubble.append({"seen_deg": seen, "star_deg": round(star, 2), "energy_ratio": round(ratio, 4)})
        law = 1.0 + beta * math.cos(math.radians(star))
        if abs(ratio - law) > 1.0e-6:
            failures.append(f"bubble ray at {seen} deg: energy ratio {ratio:.6f} vs {law:.6f}")
        # A wall four times thinner must at least halve the shift. Traced from sigma 8 to 128 the shift keeps falling
        # toward zero: in step with the wall for stars ahead, more slowly near the back (5.4, 2.1, 0.6 deg at 150 deg).
        sharp, _ = trace_bubble_ray(seen, beta, 32.0)
        if abs(sharp - seen) > 0.5 * abs(star - seen) + 1.0e-6:
            failures.append(f"bubble star at {seen} deg: the shift does not fade with a thinner wall")
        bubble[-1]["star_deg_thin_wall"] = round(sharp, 2)

    # 6. Rockets. Exhaust speeds as fractions of c; only the first is flown hardware.
    rockets = []
    for name, ve in (("chemical, 450 s (flown)", 450.0 * 9.80665 / 1000.0 / C_KM_S), ("fission fragments, 3% c (ideal)", 0.03), ("fusion, 8% c (ideal)", 0.08), ("light itself (ideal)", 1.0)):
        rockets.append({"engine": name, "log10_ratio_0.1c": round(rocket_log10_mass_ratio(0.1, ve), 6), "log10_ratio_0.994c": round(rocket_log10_mass_ratio(beta, ve), 6)})
    moon_ratio = math.exp(5.9 / (450.0 * 9.80665 / 1000.0))
    photon_ratio = 10.0 ** rocket_log10_mass_ratio(beta, 1.0)
    if abs(photon_ratio - fwd) > 1.0e-9:
        failures.append(f"light rocket mass ratio {photon_ratio:.4f} is not the forward color shift {fwd:.4f}")

    # The ship's sky as a globe of points for --export-ply: blue where light is raised, red where it is lowered.
    cloud: list[tuple[float, float, float, int, int, int]] = []
    for i in range(1200):
        c = 1.0 - 2.0 * (i + 0.5) / 1200
        az = i * 2.399963
        cs = max(-1.0, min(1.0, _ship_cos(c, beta, planted_defect)))
        sn = math.sqrt(1.0 - cs * cs)
        lift = max(-1.0, min(1.0, math.log(_doppler_from_star(c, beta)) / math.log(fwd)))
        rgb = (int(235 - 130 * lift), int(225 - 40 * lift), 250) if lift > 0 else (int(235 + 150 * lift), int(225 + 205 * lift), int(250 + 240 * lift))
        cloud.append((sn * math.cos(az), sn * math.sin(az), cs, *rgb))

    return {
        "monograph": "S.03",
        "note": "No rainbow: McKinley & Doherty 1979 (10.1119/1.11834) report that a starbow does not appear.",
        "beta": beta,
        "gamma": round(gamma, 4),
        "cone_90deg_star_deg": round(cone_deg, 3),
        "delta_forward": round(fwd, 3),
        "delta_backward": round(back, 4),
        "delta_star_at_90deg": round(_doppler_from_star(0.0, beta), 4),
        "sky_energy_gain": round(total, 2),
        "visible_gain_550nm": gains,
        "bubble": bubble,
        "moon_trip_mass_ratio": round(moon_ratio, 2),
        "rockets": rockets,
        "light_rocket_mass_ratio": round(photon_ratio, 3),
        "one_kg_kinetic_twh": round((gamma - 1.0) * 8.987551787e16 / 3.6e15, 1),
        "light_sail_mw_per_newton": round(C_KM_S * 1000.0 / 2.0 / 1.0e6, 1),
        "beam_weakening": round(((1.0 + beta) / (1.0 - beta)), 1),  # power on a receding mirror falls by the shift squared
    }, failures, cloud


# ---------------------------------------------------------------------------

def write_ply(path: Path, points: list[tuple[float, float, float, int, int, int]], breadcrumb_url: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "ply",
        "format ascii 1.0",
        f"comment Breadcrumb: {breadcrumb_url}",
        f"comment Source: {URL_REPO_SIM}",
        f"element vertex {len(points)}",
        "property float x",
        "property float y",
        "property float z",
        "property uchar red",
        "property uchar green",
        "property uchar blue",
        "end_header",
    ]
    for x, y, z, r, g, b in points:
        lines.append(f"{x:.5f} {y:.5f} {z:.5f} {int(r)} {int(g)} {int(b)}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def write_svg(
    path: Path,
    spiral_pts: list[tuple[float, float, float]],
    halo_data: dict[str, object] | None,
    lunar_data: dict[str, object] | None,
    neutron_data: dict[str, object] | None,
    lunar_plot: dict[str, object] | None = None,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    w, h = 960, 434

    if lunar_data is not None and halo_data is None and lunar_plot is not None:
        # Dedicated 2-panel S.02 Lunar Synodic Month & 1/6-g Mobility SVG
        soc_series: list[float] = lunar_plot["soc_series"]  # type: ignore[assignment]
        eclipses: list[tuple[int, int]] = lunar_plot["eclipses"]  # type: ignore[assignment]
        px1, py1, pw1, ph1 = 64.0, 74.0, 368.0, 234.0
        min_soc = float(lunar_data["min_soc_frac"])
        y_lo = min(-0.05, min_soc - 0.08)
        y_hi = 1.05
        sx = lambda hr: px1 + (hr / 719.0) * pw1
        sy = lambda fv: py1 + ph1 - ((fv - y_lo) / (y_hi - y_lo)) * ph1
        shade = "".join(
            f'<rect x="{sx(a):.1f}" y="{py1:.1f}" width="{max(1.0, sx(b) - sx(a)):.1f}" height="{ph1:.1f}" fill="#f27648" fill-opacity="0.18"/>'
            for a, b in eclipses
        )
        soc_d = " ".join(f"{'M' if i == 0 else 'L'}{sx(i * 2):.1f},{sy(soc_series[i * 2]):.1f}" for i in range(len(soc_series) // 2))
        soc_d += f" L{sx(719):.1f},{sy(soc_series[-1]):.1f}"
        y_zero = sy(0.0)
        y_min = sy(min_soc)
        h_min_idx = soc_series.index(min(soc_series))

        rx, ry, rw, rh = 528.0, 74.0, 384.0, 234.0
        mass_kg = float(lunar_plot["mass_kg"])
        n_w = float(lunar_plot["n_w"])
        th = math.radians(float(lunar_plot["slope_deg"]))
        r_crest = float(lunar_plot["r_crest"])
        v_crit = float(lunar_plot["v_crit"])
        v_def = float(lunar_plot["v_default"])
        nw_def = float(lunar_plot["n_wheel_default"])
        v_max = 8.0
        n_max = 700.0
        vx = lambda vv: rx + (vv / v_max) * rw
        vy = lambda nn: ry + rh - max(0.0, min(1.0, nn / n_max)) * rh
        nw_d = " ".join(
            f"{'M' if i == 0 else 'L'}{vx((i / 80) * v_max):.1f},{vy(max(0.0, (mass_kg / n_w) * (G_MOON * math.cos(th) - (((i / 80) * v_max) ** 2) / r_crest))):.1f}"
            for i in range(81)
        )
        kern_ok = "OK" if lunar_data["middle_third_ok"] else "FAIL"
        summary_line = (
            f"Lunar 720h Shackleton: {lunar_data['sunlit_hours']}h sun / {lunar_data['eclipse_hours']}h eclipse · "
            f"MRE {lunar_data['m_reg_mre_kg_day']} vs H2 {lunar_data['m_reg_h2_kg_day']} kg/d · "
            f"Sigma {lunar_data['shield_g_cm2']} g/cm^2 · sinkage {lunar_data['sinkage_mm']} mm"
        )
        crumb_line = f"Breadcrumbs: {URL_S02}  ·  {URL_SIM_LAB}  ·  {URL_REPO_SIM}"
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="720-hour Shackleton Lunar Synodic Month and 1/6-g mobility summary chart">
  <rect x="0" y="0" width="{w}" height="{h}" fill="#0b101b"/>
  <rect x="24" y="24" width="432" height="332" fill="#111827" stroke="#2c3a54" stroke-width="1.2"/>
  <rect x="480" y="24" width="456" height="332" fill="#111827" stroke="#2c3a54" stroke-width="1.2"/>
  <text x="44" y="52" fill="#cbd5e1" font-family="monospace" font-size="13" font-weight="700">1. 720-HOUR SHACKLETON SOLAR &amp; BATTERY SoC</text>
  {shade}
  <line x1="{px1:.0f}" y1="{y_zero:.1f}" x2="{px1 + pw1:.0f}" y2="{y_zero:.1f}" stroke="#f2be5c" stroke-width="1.1" stroke-dasharray="5 4"/>
  <line x1="{px1:.0f}" y1="{py1 + ph1:.0f}" x2="{px1 + pw1:.0f}" y2="{py1 + ph1:.0f}" stroke="#475569" stroke-width="1.4"/>
  <line x1="{px1:.0f}" y1="{py1:.0f}" x2="{px1:.0f}" y2="{py1 + ph1:.0f}" stroke="#475569" stroke-width="1.4"/>
  <path d="{soc_d}" fill="none" stroke="#64d4f5" stroke-width="2.3"/>
  <circle cx="{sx(h_min_idx):.1f}" cy="{y_min:.1f}" r="4.5" fill="#f27648"/>
  <text x="{px1 - 8:.0f}" y="{sy(1.0) + 4:.1f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">100%</text>
  <text x="{px1 - 8:.0f}" y="{y_zero + 4:.1f}" text-anchor="end" fill="#f2be5c" font-family="monospace" font-size="10">0%</text>
  <text x="{px1:.0f}" y="{py1 + ph1 + 16:.0f}" fill="#94a3b8" font-family="monospace" font-size="10">0h</text>
  <text x="{px1 + pw1 * 0.5:.0f}" y="{py1 + ph1 + 16:.0f}" text-anchor="middle" fill="#94a3b8" font-family="monospace" font-size="10">360h</text>
  <text x="{px1 + pw1:.0f}" y="{py1 + ph1 + 16:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">720h</text>
  <text x="44" y="340" fill="#94a3b8" font-family="monospace" font-size="11">86.0% sun · 3 eclipses (shaded) · min SoC {min_soc * 100:.1f}%</text>

  <text x="500" y="52" fill="#cbd5e1" font-family="monospace" font-size="13" font-weight="700">2. 1/6-g TRACTION N_w(v) &amp; VAULT KERN (S.02)</text>
  <line x1="{rx:.0f}" y1="{ry + rh:.0f}" x2="{rx + rw:.0f}" y2="{ry + rh:.0f}" stroke="#475569" stroke-width="1.4"/>
  <line x1="{rx:.0f}" y1="{ry:.0f}" x2="{rx:.0f}" y2="{ry + rh:.0f}" stroke="#475569" stroke-width="1.4"/>
  <line x1="{vx(v_crit):.1f}" y1="{ry:.0f}" x2="{vx(v_crit):.1f}" y2="{ry + rh:.0f}" stroke="#f27648" stroke-width="1.6" stroke-dasharray="5 4"/>
  <path d="{nw_d}" fill="none" stroke="#63e6be" stroke-width="2.5"/>
  <circle cx="{vx(v_def):.1f}" cy="{vy(nw_def):.1f}" r="4.5" fill="#f2be5c"/>
  <text x="{rx - 8:.0f}" y="{ry + 12:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">700N</text>
  <text x="{rx - 8:.0f}" y="{ry + rh:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">0N</text>
  <text x="{rx:.0f}" y="{ry + rh + 16:.0f}" fill="#94a3b8" font-family="monospace" font-size="10">0 m/s</text>
  <text x="{vx(v_crit):.1f}" y="{ry + 16:.0f}" text-anchor="end" fill="#f27648" font-family="monospace" font-size="10">v_crit {v_crit:.2f} </text>
  <text x="{rx + rw:.0f}" y="{ry + rh + 16:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">8 m/s</text>
  <text x="500" y="340" fill="#94a3b8" font-family="monospace" font-size="11">Vault |e|={lunar_data['ecc_m']}/{lunar_data['kern_limit_m']}m ({kern_ok}) · hop {lunar_data['hop_range_m']} m</text>

  <text x="24" y="388" fill="#cbd5e1" font-family="monospace" font-size="11">{xml_escape(summary_line)}</text>
  <text x="24" y="410" fill="#64d4f5" font-family="monospace" font-size="10.2">{xml_escape(crumb_line)}</text>
</svg>
"""
        path.write_text(svg, encoding="utf-8", newline="\n")
        return

    lcx, lcy, lrad = 240.0, 200.0, 132.0
    sp_d = " ".join(f"{'M' if i == 0 else 'L'}{lcx + px * lrad:.1f},{lcy - py * lrad:.1f}" for i, (px, py, _t) in enumerate(spiral_pts))
    rx, ry, rw, rh = 528.0, 74.0, 384.0, 238.0
    halo_svg = []
    if halo_data is not None:
        ctrl_ep: list[dict[str, float]] = halo_data["control"]["epochs"]  # type: ignore[index]
        kick_ep: list[dict[str, float]] = halo_data["recoil"]["epochs"]  # type: ignore[index]

        def map_ep(ep: list[dict[str, float]], field: str) -> str:
            return " ".join(
                f"{'M' if i == 0 else 'L'}{rx + ((e['t_gyr'] - 3.3) / (13.8 - 3.3)) * rw:.1f},{ry + rh - max(0.0, min(1.05, e[field])) * (rh / 1.05):.1f}"
                for i, e in enumerate(ep)
            )

        halo_svg.append(f'<path d="{map_ep(ctrl_ep, "bound_frac")}" fill="none" stroke="#64d4f5" stroke-width="2.4"/>')
        halo_svg.append(f'<path d="{map_ep(kick_ep, "bound_frac")}" fill="none" stroke="#f27648" stroke-width="2.6"/>')
        halo_svg.append(f'<path d="{map_ep(kick_ep, "vmax_ratio")}" fill="none" stroke="#f2be5c" stroke-width="1.8" stroke-dasharray="6 4"/>')
        halo_note = f"Control bound: {ctrl_ep[-1]['bound_frac']:.2f} | 55 km/s bound: {kick_ep[-1]['bound_frac']:.2f} | Vmax/V0: {kick_ep[-1]['vmax_ratio']:.2f}"
    else:
        halo_note = "Run with --mode halo (--shot 1) or --mode all to plot dwarf-halo curves."

    parts = []
    if lunar_data is not None:
        parts.append(f"Lunar 720h: {lunar_data['sunlit_hours']}h sun, MRE {lunar_data['m_reg_mre_kg_day']} kg/d, sinkage {lunar_data['sinkage_mm']} mm, v_crit {lunar_data['v_crit_m_s']} m/s")
    if neutron_data is not None:
        sb = neutron_data["soft_branch"]  # type: ignore[index]
        st = neutron_data["stiffened_branch"]  # type: ignore[index]
        parts.append(f"TOV toy: soft {sb['m_max_msun']} vs stiff {st['m_max_msun']} M_sun ({st['radius_km']} km)")
    summary_line = "  |  ".join(parts) if parts else "Pure Python 3.10+ stdlib frontier simulation export"
    crumb_line = f"Breadcrumbs: {URL_SIM_LAB}  ·  {URL_S01}  ·  {URL_S02}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="Frontier Space Simulation two-panel summary chart">
  <rect x="0" y="0" width="{w}" height="{h}" fill="#0b101b"/>
  <rect x="24" y="24" width="432" height="332" fill="#111827" stroke="#2c3a54" stroke-width="1.2"/>
  <rect x="480" y="24" width="456" height="332" fill="#111827" stroke="#2c3a54" stroke-width="1.2"/>
  <text x="44" y="52" fill="#cbd5e1" font-family="monospace" font-size="13" font-weight="700">1. SQRT(47) RADIATION COLLAPSE SPIRAL (SHOT 4 / S.01)</text>
  <line x1="64" y1="{lcy:.0f}" x2="416" y2="{lcy:.0f}" stroke="#27344b" stroke-width="1"/>
  <line x1="{lcx:.0f}" y1="74" x2="{lcx:.0f}" y2="326" stroke="#27344b" stroke-width="1"/>
  <path d="{sp_d}" fill="none" stroke="#64d4f5" stroke-width="2.1"/>
  <circle cx="{lcx:.0f}" cy="{lcy:.0f}" r="4" fill="#f27648"/>
  <text x="44" y="340" fill="#94a3b8" font-family="monospace" font-size="11">half-turn x6.2526 · full-turn x39.0947 · 2Gm/(rc^2) = 3/7</text>

  <text x="500" y="52" fill="#cbd5e1" font-family="monospace" font-size="13" font-weight="700">2. DWARF-HALO RECOIL (SHOT 1 · Vmax = 15 km/s)</text>
  <line x1="{rx:.0f}" y1="{ry + rh:.0f}" x2="{rx + rw:.0f}" y2="{ry + rh:.0f}" stroke="#475569" stroke-width="1.4"/>
  <line x1="{rx:.0f}" y1="{ry:.0f}" x2="{rx:.0f}" y2="{ry + rh:.0f}" stroke="#475569" stroke-width="1.4"/>
  <text x="{rx - 8:.0f}" y="{ry + 14:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">1.0</text>
  <text x="{rx - 8:.0f}" y="{ry + rh * 0.52:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">0.5</text>
  <text x="{rx - 8:.0f}" y="{ry + rh:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">0.0</text>
  <text x="{rx:.0f}" y="{ry + rh + 16:.0f}" fill="#94a3b8" font-family="monospace" font-size="10">3.3 Gyr</text>
  <text x="{rx + rw:.0f}" y="{ry + rh + 16:.0f}" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="10">13.8 Gyr</text>
  {"".join(halo_svg)}
  <text x="500" y="340" fill="#94a3b8" font-family="monospace" font-size="11">{xml_escape(halo_note)}</text>

  <text x="24" y="388" fill="#cbd5e1" font-family="monospace" font-size="11">{xml_escape(summary_line)}</text>
  <text x="24" y="410" fill="#64d4f5" font-family="monospace" font-size="10.2">{xml_escape(crumb_line)}</text>
</svg>
"""
    path.write_text(svg, encoding="utf-8", newline="\n")


def _print_human(payload: dict[str, object]) -> None:
    print(f"=== Frontier Space & Physics Simulation Lab [{payload['status']}] ({payload['elapsed_s']:.3f}s) ===")
    if "halo" in payload:
        hd = payload["halo"]
        assert isinstance(hd, dict)
        print(f"\n[Shot 1 / --mode halo] 3D Dwarf-Halo Recoil ({hd['particles']} particles, seed={hd['seed']})")
        print(f"    {hd['note']}")
        print(f"    NFW V_max={hd['vmax_input_km_s']} km/s, r_max={hd['r_max_kpc']} kpc, r_s={hd['r_scale_kpc']} kpc, kick={hd['kick_v0_km_s']}*(t/13.8)^(1/7) km/s")
        print("    t (Gyr) | ctrl M_b | kick M_b | Vmax/V0 | kicks/p | bound bar (55 km/s)")
        for ce, ke in zip(hd["control"]["epochs"], hd["recoil"]["epochs"]):  # type: ignore[index]
            nb = int(round(ke["bound_frac"] * 24))
            print(f"     {ke['t_gyr']:5.2f}  |  {ce['bound_frac']:6.3f}  |  {ke['bound_frac']:6.3f}  |  {ke['vmax_ratio']:5.3f}  |  {ke['kicks_per_p']:5.3f}  | [{'#' * nb + '.' * (24 - nb)}]")
        print(f"    Breadcrumb -> {URL_FILM_STAGE}")
    if "neutron" in payload:
        nd = payload["neutron"]
        assert isinstance(nd, dict)
        sb, st = nd["soft_branch"], nd["stiffened_branch"]  # type: ignore[index]
        print(f"\n[Shot 2 / --mode neutron] TOV Neutron Star & {nd['proton_radius_fm']} fm Nucleon Crowding")
        print(f"    {nd['note']}")
        print(f"    Spacing: n0 -> {nd['spacing_n0_fm']} fm, 2*n0 -> {nd['spacing_2n0_fm']} fm vs 2*r_p = {nd['two_rp_overlap_fm']} fm (geometric overlap)")
        print(f"    Soft (Gamma={sb['gamma']} @ 13.5 MeV/fm^3): M_max={sb['m_max_msun']} M_sun, R={sb['radius_km']} km, max c_s^2={sb['max_cs2']}")
        print(f"    Stiffened (c_s^2={st['cs2_hi']}):       M_max={st['m_max_msun']} M_sun, R={st['radius_km']} km, max c_s^2={st['max_cs2']}")
        print(f"    Breadcrumb -> {URL_FILM_STAGE}")
    if "spiral" in payload:
        sp = payload["spiral"]
        sky = sp["skyrmion_scale_break"]  # type: ignore[index]
        assert isinstance(sp, dict)
        print(f"\n[Shot {sp['shot']} / --mode spiral] Radiation Collapse & sqrt(47) Ladder")
        print(f"    2Gm/(rc^2) = {sp['compactness_2Gm_over_r']} (3/7)  |  lambda = {sp['eigenvalue_re']} +/- i*{sp['eigenvalue_im']}")
        print(f"    half-turn x{sp['half_turn_zoom']}  |  full-turn x{sp['full_turn_zoom']}  |  min zoom k={sp['k_min_checked']} -> {sp['zoom_min']}")
        print(f"    twin stiffness: k=0.5 <-> {sp['twin_k_05_partner']} (diff {sp['twin_k_05_zoom_diff']:.2e}), k=1/3 <-> {sp['twin_k_rad_partner']} (diff {sp['twin_k_rad_zoom_diff']:.2e})")
        print(f"    sonic y=3 -> N=3: RK4={sp['rk4_n3_tangent']} vs Pfaff={sp['pfaff_n3_tangent']} (residual {sp['sonic_residual']:.2e}, start U/q={sp['sonic_start_u_over_q']})")
        print(f"    Shot 3 Skyrmion Derrick: lambda*={sky['derrick_lambda_star']}, E_min={sky['derrick_min_energy_units']} | radiation trace T^mu_mu={sky['radiation_trace_k_third']}")
        print(f"    Horizon note: {sp['planck_trace_est_note']}")
        print(ascii_spiral())
        print(f"    Breadcrumb -> {URL_S01}  |  Film: {URL_FILM_STAGE}")
    if "lunar" in payload:
        lu = payload["lunar"]
        assert isinstance(lu, dict)
        print("\n[S.02 / --mode lunar] 720-Hour Shackleton Rim Synodic Month")
        print(f"    Sun/eclipse ({lu['sunlit_hours']}h / {lu['eclipse_hours']}h, {lu['sun_frac']*100:.1f}%): [{lu['timeline_48']}]")
        print(f"    O2 ISRU: FeTiO3 O={lu['f_o_ilmenite']*100:.3f} wt%  |  MRE {lu['m_reg_mre_kg_day']} vs H2 {lu['m_reg_h2_kg_day']} kg reg/d  |  solar {lu['p_solar_mre_kw']} kW  |  min SoC {lu['min_soc_frac']*100:.1f}%")
        print(f"    Vault: Sigma={lu['shield_g_cm2']} g/cm^2, q_reg={lu['q_reg_kpa']} kPa, net_uplift={lu['net_uplift_kpa']} kPa, |e|={lu['ecc_m']} / {lu['kern_limit_m']} m (ok={lu['middle_third_ok']})")
        print(f"    Farming & 1/6-g rover: O2 closure {lu['farming_o2_closure']*100:.0f}%, radiator {lu['radiator_area_m2']} m^2, sinkage {lu['sinkage_mm']} mm, v_crit {lu['v_crit_m_s']} m/s, hop {lu['hop_range_m']} m")
        print(f"    Breadcrumb -> {URL_S02}")
    if "starbow" in payload:
        sb = payload["starbow"]
        assert isinstance(sb, dict)
        print(f"\n[S.03 / --mode starbow] The Sky at {sb['beta']} c")
        print(f"    gamma = {sb['gamma']}  |  a star at 90 deg is seen at {sb['cone_90deg_star_deg']} deg  |  color shift: ahead x{sb['delta_forward']}, behind x{sb['delta_backward']}")
        print(f"    {sb['note']}")
        for t, g in sb["visible_gain_550nm"].items():
            print(f"    {t} K star at 550 nm: straight ahead x{g['ahead']}, brightest anywhere x{g['peak']}, where light drops by half x{g['half_shift']}")
        for b in sb["bubble"]:
            print(f"    paper bubble, same speed: seen at {b['seen_deg']} deg, star at {b['star_deg']} deg (wall 4x thinner: {b['star_deg_thin_wall']}), light energy x{b['energy_ratio']}")
        print(f"    rockets: low Earth orbit to the Moon's surface (5.9 km/s, one way), chemical start/end mass {sb['moon_trip_mass_ratio']}")
        for r in sb["rockets"]:
            print(f"      {r['engine']}: 0.1 c needs 10^{r['log10_ratio_0.1c']}, {sb['beta']} c needs 10^{r['log10_ratio_0.994c']}")
        print(f"    1 kg at {sb['beta']} c carries {sb['one_kg_kinetic_twh']} TWh  |  a perfect light sail takes {sb['light_sail_mw_per_newton']} MW per newton")
        print(f"    Breadcrumb -> {URL_S03}")
    print(f"\nBreadcrumbs: {URL_SIM_LAB}  |  Source: {URL_REPO_SIM}")
    if payload["failures"]:
        print("\nFailures:")
        for msg in payload["failures"]:  # type: ignore[union-attr]
            print(f"  [FAIL] {msg}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Runnable Frontier Space & Physics Simulation Lab (stdlib only).")
    ap.add_argument("--mode", choices=("all", "spiral", "halo", "neutron", "lunar", "starbow"), default="all", help="Which simulation to run.")
    ap.add_argument("--shot", choices=("1", "2", "3", "4"), default=None, help="Film shot alias ('What Survives the Fire'): 1=halo, 2=neutron, 3=Skyrmion/spiral, 4=spiral.")
    ap.add_argument("--particles", type=int, default=2400, help="Number of 3D halo particles (default 2400).")
    ap.add_argument("--seed", type=int, default=2027, help="RNG seed for deterministic runs.")
    ap.add_argument("--export-ply", type=Path, default=None, help="Export ASCII XYZRGB .ply point cloud.")
    ap.add_argument("--export-svg", type=Path, default=None, help="Export standalone 2-panel .svg chart.")
    ap.add_argument("--json", action="store_true", help="Print machine-readable JSON output.")
    ap.add_argument("--planted-defect", "--falsify", dest="planted_defect", action="store_true", help="Inject physical defects across selected modes (must exit 1).")
    args = ap.parse_args(argv)

    if args.particles < 64 or args.particles > 50000:
        ap.error("--particles must be between 64 and 50000")

    mode = args.mode
    shot3_only = False
    if args.shot == "1":
        mode = "halo"
    elif args.shot == "2":
        mode = "neutron"
    elif args.shot == "3":
        mode = "spiral"
        shot3_only = True
    elif args.shot == "4":
        mode = "spiral"

    t0 = time.perf_counter()
    failures: list[str] = []
    payload: dict[str, object] = {
        "mode": mode,
        "shot": args.shot,
        "planted_defect": args.planted_defect,
        "breadcrumbs": {
            "space_hub": URL_SPACE_HUB,
            "film_stage": URL_FILM_STAGE,
            "sim_lab": URL_SIM_LAB,
            "s01": URL_S01,
            "s02": URL_S02,
            "s03": URL_S03,
            "source": URL_REPO_SIM,
        },
    }
    spiral_pts = _spiral_points(n_pts=480, turns=3.0)
    halo_cloud: list[tuple[float, float, float, int, int, int]] = []
    neutron_cloud: list[tuple[float, float, float, int, int, int]] = []
    lunar_cloud: list[tuple[float, float, float, int, int, int]] = []
    lunar_plot: dict[str, object] | None = None
    starbow_cloud: list[tuple[float, float, float, int, int, int]] = []

    if mode in ("all", "halo"):
        hd_res, hd_fail, halo_cloud = run_halo(n_particles=args.particles, seed=args.seed, planted_defect=args.planted_defect)
        payload["halo"] = hd_res
        failures.extend(f"halo: {f}" for f in hd_fail)
    if mode in ("all", "neutron"):
        nd_res, nd_fail, neutron_cloud = run_neutron(planted_defect=args.planted_defect)
        payload["neutron"] = nd_res
        failures.extend(f"neutron: {f}" for f in nd_fail)
    if mode in ("all", "spiral"):
        sp_res, sp_fail, spiral_pts = run_spiral(planted_defect=args.planted_defect, shot3_only=shot3_only)
        payload["spiral"] = sp_res
        failures.extend(f"spiral: {f}" for f in sp_fail)
    if mode in ("all", "lunar"):
        lu_res, lu_fail, lunar_cloud, lunar_plot = run_lunar(planted_defect=args.planted_defect)
        payload["lunar"] = lu_res
        failures.extend(f"lunar: {f}" for f in lu_fail)

    if mode in ("all", "starbow"):
        st_res, st_fail, starbow_cloud = run_starbow(planted_defect=args.planted_defect)
        payload["starbow"] = st_res
        failures.extend(f"starbow: {f}" for f in st_fail)

    payload["elapsed_s"] = round(time.perf_counter() - t0, 4)
    payload["status"] = "PASS" if not failures else "FAIL"
    payload["failures"] = failures

    if args.export_ply is not None:
        if mode == "spiral":
            write_ply(args.export_ply, [(px * 3.0, py * 3.0, -t * 0.25, 100, 210, 245) for px, py, t in spiral_pts], URL_S01)
        elif mode == "neutron":
            write_ply(args.export_ply, neutron_cloud, URL_FILM_STAGE)
        elif mode == "lunar":
            write_ply(args.export_ply, lunar_cloud, URL_S02)
        elif mode == "starbow":
            write_ply(args.export_ply, starbow_cloud, URL_S03)
        else:
            write_ply(args.export_ply, halo_cloud, URL_FILM_STAGE)
        payload["exported_ply"] = str(args.export_ply)

    if args.export_svg is not None:
        write_svg(
            args.export_svg,
            spiral_pts,
            payload.get("halo"),  # type: ignore[arg-type]
            payload.get("lunar"),  # type: ignore[arg-type]
            payload.get("neutron"),  # type: ignore[arg-type]
            lunar_plot=lunar_plot,
        )
        payload["exported_svg"] = str(args.export_svg)

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        _print_human(payload)
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
