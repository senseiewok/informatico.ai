#!/usr/bin/env python3
"""Independent Method B cross-check for Folio A.18:
Polar Angular Ray-Quadrature & Bounce-by-Bounce Segment Ray Tracing.

Shares ZERO imports and ZERO Hottel crossed-string formulas with verify_a18_courtyard_canyon.py.
Instead of closed-form crossed-string distances or dense matrix inversion, this solver:
  1. Integrates 2D Lambertian cosine emission (0.5 * cos(phi) dphi) by midpoint angular quadrature
     across N_ang polar ray directions from N_sub sub-points per panel using explicit parametric
     ray-segment intersections against x = 0, z = 0, x = W, and z = H;
  2. Traces individual collimated solar rays entering the sky opening (x_s, H) at angle beta_perp
     bounce-by-bounce off specular/diffuse walls and matte floor;
  3. Propagates diffuse shortwave scattering via explicit Neumann multi-bounce iteration
     J^(k+1) = S_0 + rho * F_ray * J^(k) rather than Gaussian elimination;
  4. Solves daytime and nocturnal surface temperatures via damped Stefan-Boltzmann relaxation.

Usage:
  python skills/architecture/a18/check_a18_independent_ray_radiosity.py
  python skills/architecture/a18/check_a18_independent_ray_radiosity.py --planted-defect
"""
from __future__ import annotations

import json
import math
import sys

SIGMA_SB = 5.670374419e-8
H_WALL = 12.0
I_BEAM = 880.0
I_DIFF = 110.0
EPS_LW = 0.92


def ray_trace_segment(
    ox: float, oz: float, dx: float, dz: float, w_m: float, h_m: float, skip_face: str = ""
) -> tuple[str, float]:
    """Intersect ray (ox, oz) + t * (dx, dz) (t > 0) with canyon boundary [0, W] x [0, H]."""
    best_t = float("inf")
    hit_face = ""
    hit_coord = 0.0

    if skip_face != "L" and dx < -1e-14:
        t = -ox / dx
        zh = oz + t * dz
        if t > 1e-11 and -1e-11 <= zh <= h_m + 1e-11 and t < best_t:
            best_t, hit_face, hit_coord = t, "L", min(h_m, max(0.0, zh))
    if skip_face != "R" and dx > 1e-14:
        t = (w_m - ox) / dx
        zh = oz + t * dz
        if t > 1e-11 and -1e-11 <= zh <= h_m + 1e-11 and t < best_t:
            best_t, hit_face, hit_coord = t, "R", min(h_m, max(0.0, zh))
    if skip_face != "F" and dz < -1e-14:
        t = -oz / dz
        xh = ox + t * dx
        if t > 1e-11 and -1e-11 <= xh <= w_m + 1e-11 and t < best_t:
            best_t, hit_face, hit_coord = t, "F", min(w_m, max(0.0, xh))
    if skip_face != "S" and dz > 1e-14:
        t = (h_m - oz) / dz
        xh = ox + t * dx
        if t > 1e-11 and -1e-9 <= xh <= w_m + 1e-9 and t < best_t:
            best_t, hit_face, hit_coord = t, "S", min(w_m, max(0.0, xh))
    return hit_face, hit_coord


def _panel_index(face: str, coord: float, w_m: float, h_m: float, m_panels: int) -> int:
    if face == "L":
        k = min(m_panels - 1, max(0, int((h_m - coord) / (h_m / m_panels))))
        return k
    if face == "F":
        k = min(m_panels - 1, max(0, int(coord / (w_m / m_panels))))
        return m_panels + k
    k = min(m_panels - 1, max(0, int(coord / (h_m / m_panels))))
    return 2 * m_panels + k


def solve_canyon_by_ray_quadrature(
    w_m: float = 8.0,
    beta_deg: float = 60.0,
    profile: str = "courtyard",
    *,
    m_panels: int = 24,
    n_sub: int = 6,
    n_ang: int = 180,
    n_solar_rays: int = 1600,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Solve canyon shortwave, daytime T_mrt, and nocturnal floor purge purely by ray quadrature."""
    if profile == "courtyard":
        w_spec, w_diff, w_abs, w_u = 0.00, 0.50, 0.50, 5.5
        f_diff, f_abs, f_u = 0.28, 0.72, 6.5
    elif profile == "glass_avenue":
        w_spec, w_diff, w_abs, w_u = 0.42, 0.06, 0.30, 1.8
        f_diff, f_abs, f_u = 0.08, 0.92, 3.8
    else:
        raise ValueError(f"Unknown profile {profile!r}")

    n = 3 * m_panels
    dz = H_WALL / m_panels
    dx_f = w_m / m_panels
    lengths = [dz] * m_panels + [dx_f] * m_panels + [dz] * m_panels
    faces = ["L"] * m_panels + ["F"] * m_panels + ["R"] * m_panels

    # 1. Angular Lambertian quadrature view factors (no Hottel strings).
    vf = [[0.0] * n for _ in range(n)]
    vf_sky = [0.0] * n
    dphi = math.pi / n_ang

    for i in range(n):
        face = faces[i]
        if face == "L":
            nx, nz = 1.0, 0.0
            z_top = H_WALL - i * dz
            p1x, p1z, p2x, p2z = 0.0, z_top, 0.0, z_top - dz
        elif face == "F":
            nx, nz = 0.0, 1.0
            x_left = (i - m_panels) * dx_f
            p1x, p1z, p2x, p2z = x_left, 0.0, x_left + dx_f, 0.0
        else:
            nx, nz = -1.0, 0.0
            z_bot = (i - 2 * m_panels) * dz
            p1x, p1z, p2x, p2z = w_m, z_bot, w_m, z_bot + dz
        tx, tz = -nz, nx

        for s_idx in range(n_sub):
            u = (s_idx + 0.5) / n_sub
            ox = p1x + u * (p2x - p1x)
            oz = p1z + u * (p2z - p1z)
            for a_idx in range(n_ang):
                phi = -0.5 * math.pi + (a_idx + 0.5) * dphi
                # Planted defect: forgets cosine Lambertian weighting (uses uniform 1/pi instead of 0.5*cos(phi))
                weight = ((1.0 / math.pi) if planted_defect else (0.5 * math.cos(phi))) * dphi / n_sub
                rx = math.cos(phi) * nx + math.sin(phi) * tx
                rz = math.cos(phi) * nz + math.sin(phi) * tz
                h_face, h_coord = ray_trace_segment(ox, oz, rx, rz, w_m, H_WALL, skip_face=face)
                if h_face == "S":
                    vf_sky[i] += weight
                elif h_face:
                    j = _panel_index(h_face, h_coord, w_m, H_WALL, m_panels)
                    vf[i][j] += weight

    # 2. Explicit discrete solar ray bundle entering sky aperture (x_s, H_WALL) at direction (cos b, -sin b).
    beta = math.radians(beta_deg)
    dx_ray = math.cos(beta)
    dz_ray = -math.sin(beta)
    power_per_ray = (w_m * I_BEAM * math.sin(beta)) / n_solar_rays
    e_col_power = [0.0] * n

    for r_idx in range(n_solar_rays):
        ox = w_m * ((r_idx + 0.5) / n_solar_rays)
        oz = H_WALL
        rx, rz = dx_ray, dz_ray
        p_cur = power_per_ray
        skip = "S"
        for _bounce in range(12):
            h_face, h_coord = ray_trace_segment(ox, oz, rx, rz, w_m, H_WALL, skip_face=skip)
            if not h_face or h_face == "S":
                break
            j = _panel_index(h_face, h_coord, w_m, H_WALL, m_panels)
            e_col_power[j] += p_cur
            if h_face in ("L", "R") and w_spec > 0.0:
                p_cur *= w_spec
                ox = 0.0 if h_face == "L" else w_m
                oz = h_coord
                rx = -rx
                skip = h_face
            else:
                break

    e_col = [e_col_power[i] / lengths[i] for i in range(n)]

    # 3. Neumann multi-bounce diffuse shortwave propagation (zero Gaussian elimination).
    j_sw = [0.0] * n
    for _b in range(70):
        j_next = [0.0] * n
        for i in range(n):
            is_w = faces[i] != "F"
            rd = w_diff if is_w else f_diff
            rh = rd + (w_spec if is_w else 0.0)
            g_in = I_DIFF * vf_sky[i] + sum(vf[i][j] * j_sw[j] for j in range(n))
            j_next[i] = rd * e_col[i] + rh * g_in
        if max(abs(j_next[i] - j_sw[i]) for i in range(n)) < 1e-11:
            j_sw = j_next
            break
        j_sw = j_next

    q_sw_abs = [
        (w_abs if faces[i] != "F" else f_abs)
        * (e_col[i] + I_DIFF * vf_sky[i] + sum(vf[i][j] * j_sw[j] for j in range(n)))
        for i in range(n)
    ]

    # 4. Daytime & nocturnal nonlinear Stefan-Boltzmann relaxation.
    t_air_k = 34.0 + 273.15
    t_core_k = 27.0 + 273.15
    j_sky_day = 0.78 * SIGMA_SB * (t_air_k ** 4)
    t_k = [t_air_k + 4.0] * n
    j_lw = [SIGMA_SB * (t_air_k ** 4)] * n
    for _it in range(50):
        j_next = [0.0] * n
        for i in range(n):
            u_sub = w_u if faces[i] != "F" else f_u
            g_lw = vf_sky[i] * j_sky_day + sum(vf[i][j] * j_lw[j] for j in range(n))
            ti = t_k[i]
            fv = q_sw_abs[i] + EPS_LW * (g_lw - SIGMA_SB * (ti ** 4)) - 10.5 * (ti - t_air_k) - u_sub * (ti - t_core_k)
            df = -4.0 * EPS_LW * SIGMA_SB * (ti ** 3) - 10.5 - u_sub
            tn = ti - fv / df
            t_k[i] = tn
            j_next[i] = EPS_LW * SIGMA_SB * (tn ** 4) + (1.0 - EPS_LW) * g_lw
        j_lw = j_next

    # 5. Pedestrian T_mrt by 360-ray polar sampling from 8 walkway points (no atan2 subtended formula!).
    r_p, h_p, z_p = 0.14, 1.70, 1.10
    fp_beam = (2.0 * r_p * h_p * math.cos(beta) + math.pi * r_p * r_p * math.sin(beta)) / (
        2.0 * math.pi * r_p * h_p + math.pi * r_p * r_p
    )
    n_ped_rays = 360
    tmrt_sum = 0.0
    for q in range(8):
        xp = (0.35 + 0.30 * ((q + 0.5) / 8.0)) * w_m
        sw_diff_p = 0.0
        lw_p = 0.0
        for k_ray in range(n_ped_rays):
            ang = 2.0 * math.pi * ((k_ray + 0.5) / n_ped_rays)
            hf, hc = ray_trace_segment(xp, z_p, math.cos(ang), math.sin(ang), w_m, H_WALL)
            if hf == "S":
                sw_diff_p += I_DIFF / n_ped_rays
                lw_p += j_sky_day / n_ped_rays
            elif hf:
                idx = _panel_index(hf, hc, w_m, H_WALL, m_panels)
                sw_diff_p += j_sw[idx] / n_ped_rays
                lw_p += j_lw[idx] / n_ped_rays

        # Trace reverse collimated rays from pedestrian backward along (-cos b, +sin b) and (+cos b, +sin b)
        sw_col_p = 0.0
        hf0, _ = ray_trace_segment(xp, z_p, -math.cos(beta), math.sin(beta), w_m, H_WALL)
        if hf0 == "S":
            sw_col_p += fp_beam * I_BEAM
        if w_spec > 0.0:
            for sgn in (+1.0, -1.0):
                ox_b, oz_b = xp, z_p
                rx_b, rz_b = sgn * math.cos(beta), math.sin(beta)
                atten = 1.0
                skip_b = ""
                for _b in range(10):
                    hfb, hcb = ray_trace_segment(ox_b, oz_b, rx_b, rz_b, w_m, H_WALL, skip_face=skip_b)
                    if hfb == "S" and rx_b < 0.0 and atten < 0.999:
                        sw_col_p += fp_beam * I_BEAM * atten
                        break
                    if hfb in ("L", "R"):
                        atten *= w_spec
                        ox_b = 0.0 if hfb == "L" else w_m
                        oz_b = hcb
                        rx_b = -rx_b
                        skip_b = hfb
                    else:
                        break

        s_rad = 0.62 * (sw_col_p + sw_diff_p) + 0.97 * lw_p
        tmrt_sum += ((s_rad / (0.97 * SIGMA_SB)) ** 0.25) - 273.15
    tmrt_c = tmrt_sum / 8.0

    # 6. Nocturnal floor purge
    t_air_nk = 23.0 + 273.15
    t_core_nk = 29.5 + 273.15
    j_sky_night = 0.72 * SIGMA_SB * (t_air_nk ** 4)
    tn_k = [0.5 * (t_air_nk + t_core_nk)] * n
    j_n = [SIGMA_SB * (tn_k[0] ** 4)] * n
    for _it in range(50):
        jn_next = [0.0] * n
        for i in range(n):
            u_sub = w_u if faces[i] != "F" else f_u
            g_n = vf_sky[i] * j_sky_night + sum(vf[i][j] * j_n[j] for j in range(n))
            ti = tn_k[i]
            fv = EPS_LW * (g_n - SIGMA_SB * (ti ** 4)) - 5.5 * (ti - t_air_nk) - u_sub * (ti - t_core_nk)
            df = -4.0 * EPS_LW * SIGMA_SB * (ti ** 3) - 5.5 - u_sub
            tn = ti - fv / df
            tn_k[i] = tn
            jn_next[i] = EPS_LW * SIGMA_SB * (tn ** 4) + (1.0 - EPS_LW) * g_n
        j_n = jn_next

    floor_slice = range(m_panels, 2 * m_panels)
    t_floor_day_c = sum(t_k[i] - 273.15 for i in floor_slice) / m_panels
    q_night = (
        sum(
            lengths[i]
            * EPS_LW
            * (SIGMA_SB * (tn_k[i] ** 4) - (vf_sky[i] * j_sky_night + sum(vf[i][j] * j_n[j] for j in range(n))))
            for i in floor_slice
        )
        / w_m
    )
    svf_floor_quad = sum(vf_sky[i] for i in floor_slice) / m_panels

    return {
        "svf_floor_quad": svf_floor_quad,
        "tmrt_c": tmrt_c,
        "t_floor_day_c": t_floor_day_c,
        "q_floor_night_w_m2": q_night,
    }


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    planted = "--planted-defect" in args
    if any(a not in ("--planted-defect",) for a in args):
        print(json.dumps({"status": "FAIL", "error": f"Unknown args: {args!r}"}))
        return 1

    court = solve_canyon_by_ray_quadrature(8.0, 60.0, "courtyard", planted_defect=planted)
    glass = solve_canyon_by_ray_quadrature(8.0, 60.0, "glass_avenue", planted_defect=planted)

    failures: list[str] = []
    exact_svf = math.sqrt(1.0 + (12.0 / 8.0) ** 2) - (12.0 / 8.0)
    if abs(court["svf_floor_quad"] - exact_svf) > 0.002:
        failures.append(f"Ray-quadrature floor SVF {court['svf_floor_quad']:.5f} drifted from {exact_svf:.5f}")
    if abs(court["tmrt_c"] - 47.49) > 0.12:
        failures.append(f"Ray-quadrature courtyard T_mrt {court['tmrt_c']:.3f} C outside expected 47.49 +/- 0.12 C")
    if abs(glass["tmrt_c"] - 50.81) > 0.12:
        failures.append(f"Ray-quadrature glass T_mrt {glass['tmrt_c']:.3f} C outside expected 50.81 +/- 0.12 C")
    if abs(court["q_floor_night_w_m2"] - 34.77) > 0.15:
        failures.append(
            f"Ray-quadrature nocturnal floor purge {court['q_floor_night_w_m2']:.3f} W/m^2 outside 34.77 +/- 0.15"
        )

    payload = {
        "status": "FAIL" if failures else "PASS",
        "method": "Method B (Polar Angular Quadrature & Bounce-by-Bounce Ray Tracing)",
        "planted_defect": planted,
        "courtyard_8m_60deg": {k: round(v, 5) for k, v in court.items()},
        "glass_8m_60deg": {k: round(v, 5) for k, v in glass.items()},
        "failures": failures,
    }
    print(json.dumps(payload, indent=2))
    return 0 if payload["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
