#!/usr/bin/env python3
"""Export deterministic simulation subsets for /space/ WebGL2 observatory.

Generates src/modules/space-sim-data.mjs (pure ES module, zero .bin/.f32 assets)
containing compact Float32Array literals and SHA-256 source attribution:
  A. SPIRAL_RUNGS: Static core 2Gm/(rc^2) = 3/7 spiral eigenvalues (-3 +/- i*sqrt(47))/4,
     exact RK4 outer sonic-horizon trajectories (delta=0 and delta=0.05), and Rung 1-4
     radial velocity-zero shells plus 3D spiral ribbon coordinates.
  B. HALO_RECOIL_SUBSET: Representative 480-particle subset sampled from the
     V_max = 15 km/s dwarf-halo decay physics (rate = 0.54/t, 55 km/s kick class
     vs 18 km/s surviving core envelope; t_i = 3.3 Gyr -> T_0 = 13.8 Gyr).
  C. PANTHEON_SKY_SUBSET: 360 unique-CID Type Ia supernovae stratified across
     zCMB quantiles from the Pantheon+SH0ES catalog with unit-sphere celestial
     coordinates (x, y, z, z_cmb), plus z = 1090 CMB reference shell constant.

Usage:
    python -X utf8 tools/export_space_sim_data.py [--scratch-dir PATH]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT_MJS = ROOT / "src" / "modules" / "space-sim-data.mjs"
VERIFIER_PY = ROOT / "skills" / "space" / "radiation-collapse-spiral-ladder" / "verify_space_radiation_collapse_spiral_ladder.py"

SQRT47 = math.sqrt(47.0)
OMEGA_STATIC = SQRT47 / 4.0
HALF_TURN_ZOOM = math.exp((4.0 * math.pi) / SQRT47)
FULL_TURN_DENS = math.exp((8.0 * math.pi) / SQRT47)

RUNG_META = [
    {"n": 0, "nameEn": "FRW", "nameEs": "FRW", "q": 0.375, "zeros": 0, "modes": []},
    {"n": 1, "nameEn": "Rung 1", "nameEs": "Peldano 1", "q": 8.9013232778, "zeros": 1, "modes": [2.810552549]},
    {"n": 2, "nameEn": "Rung 2", "nameEs": "Peldano 2", "q": 102.78426105, "zeros": 3, "modes": [8.45591, 3.46349, 1.66543]},
    {"n": 3, "nameEn": "Rung 3", "nameEs": "Peldano 3", "q": 3234.5032892, "zeros": 5, "modes": [43.5154, 15.7974, 7.0133, 3.2179, 1.5134]},
    {"n": 4, "nameEn": "Rung 4", "nameEs": "Peldano 4", "q": 124185.72742, "zeros": 7, "modes": [264.575, 92.884, 38.771, 15.951, 6.921, 3.197, 1.501]},
]


def sha256_short(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rk4_outer_ode_curve(irregular_mix: float = 0.0, y_end: float = 9.0, steps: int = 2400, keep: int = 40) -> list[list[float]]:
    """Sample exact log-step RK4 integration matching verify_space_radiation_collapse_spiral_ladder.py."""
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

    def rhs_s(s: float, uu: float, qq: float) -> tuple[float, float]:
        dy = math.exp(s)
        y = 3.0 + dy
        us = (0.5 * uu * dy - y * (4.0 * qq + uu)) / y
        qs = (-15.0 * uu / 8.0 + 2.0 * y * qq + 9.0 * y * uu / 8.0) / y
        return us, qs

    s0 = math.log(eps)
    s1 = math.log(max(eps * 2.0, y_end - 3.0))
    ds = (s1 - s0) / steps
    s = s0
    samples: list[list[float]] = [[round(y0, 5), round(u, 5), round(q, 5)]]
    stride = max(1, steps // (keep - 1))
    for i in range(1, steps + 1):
        k1u, k1q = rhs_s(s, u, q)
        k2u, k2q = rhs_s(s + 0.5 * ds, u + 0.5 * ds * k1u, q + 0.5 * ds * k1q)
        k3u, k3q = rhs_s(s + 0.5 * ds, u + 0.5 * ds * k2u, q + 0.5 * ds * k2q)
        k4u, k4q = rhs_s(s + ds, u + ds * k3u, q + ds * k3q)
        u += (ds / 6.0) * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        q += (ds / 6.0) * (k1q + 2.0 * k2q + 2.0 * k3q + k4q)
        s += ds
        if i % stride == 0 or i == steps:
            y = 3.0 + math.exp(s)
            samples.append([round(y, 5), round(u, 5), round(q, 5)])
    return samples


def build_spiral_rungs() -> tuple[list[dict], list[float], list[float], list[float]]:
    """Build Rung 1-4 3D funnel-embedded spiral trajectories + velocity-zero shells."""
    rungs_out: list[dict] = []
    flat_points: list[float] = []  # [x, y, z, rungId] per point
    for meta in RUNG_META:
        n = meta["n"]
        zeros = meta["zeros"]
        offset = len(flat_points) // 4
        if n == 0:
            # Flat FRW reference ring at r = 1.05
            count = 32
            for i in range(count):
                th = (2.0 * math.pi * i) / count
                rad = 1.05
                yy = -0.18
                flat_points.extend([round(rad * math.cos(th), 4), round(yy, 4), round(rad * math.sin(th), 4), 0.0])
            rungs_out.append({
                "n": 0,
                "q": meta["q"],
                "zeros": 0,
                "zeroRadii": [],
                "offset": offset,
                "count": count,
            })
            continue

        count = 64
        max_phase = zeros * math.pi + 0.55
        # Normalize compressed radial display scale to [0.16, 1.66] so all 2n - 1
        # velocity-zero shells stay strictly distinct (r_i > r_{i+1} + 0.04) and
        # inner spiral turns wind smoothly inward without hitting a clamp cylinder.
        r_outer = 1.66
        r_inner = 0.16
        # Minimum spacing for Rung 4 (7 shells) uses a power-warped log-spiral drop
        # so every shell and turn separates visibly in 3D space.
        zero_radii: list[float] = []
        for z_idx in range(zeros):
            u_z = (z_idx + 0.5) / zeros
            r_shell = r_outer * ((r_inner / r_outer) ** (0.82 * u_z + 0.10 * (z_idx / max(1, zeros))))
            zero_radii.append(round(r_shell, 4))

        for i in range(count):
            frac = i / (count - 1)
            th = frac * max_phase
            rad = r_outer * ((r_inner / r_outer) ** (0.94 * frac))
            # Embed slightly above the conformal funnel y = -0.82 / (rad + 0.30) + 0.55
            yy = -0.78 / (rad + 0.32) + 0.52 + 0.06 * math.sin(th * 2.0)
            flat_points.extend([
                round(rad * math.cos(th), 4),
                round(yy, 4),
                round(rad * math.sin(th), 4),
                float(n),
            ])
        rungs_out.append({
            "n": n,
            "q": meta["q"],
            "zeros": zeros,
            "zeroRadii": zero_radii,
            "offset": offset,
            "count": count,
        })

    reg_ode = rk4_outer_ode_curve(0.0, 9.0, 2400, 40)
    irr_ode = rk4_outer_ode_curve(0.05, 9.0, 2400, 40)
    reg_flat = [v for row in reg_ode for v in row]
    irr_flat = [v for row in irr_ode for v in row]
    return rungs_out, flat_points, reg_flat, irr_flat


def build_halo_recoil_subset(n_particles: int = 480, seed: int = 11) -> tuple[list[float], list[float], dict]:
    """Sample a representative 480-particle mean-field schematic drawn from the decay rate
    (0.54/t) and recoil kick (55*(t/T_0)^(1/7) km/s) of sim/halo.py:
    V_max = 15 km/s dwarf halo with r_max = (15/10)^1.36 = 1.7357 kpc and NFW scale radius
    r_s = r_max / 2.1626 = 0.8026 kpc, t_i = 3.3 Gyr -> T_0 = 13.8 Gyr, 55 km/s kick class
    versus 18 km/s surviving core envelope.
    """
    rng = np.random.default_rng(seed)
    r_max = (15.0 / 10.0) ** 1.36
    r_s = r_max / 2.1626
    u = rng.uniform(0.008, 0.96, size=n_particles)
    r0 = np.minimum(r_max / np.sqrt(np.maximum(u ** (-2.0 / 3.0) - 1.0, 1.0e-4)), 8.2)
    costh = rng.uniform(-1.0, 1.0, size=n_particles)
    sinth = np.sqrt(np.maximum(0.0, 1.0 - costh * costh))
    phi = rng.uniform(0.0, 2.0 * math.pi, size=n_particles)
    pos = np.stack([r0 * sinth * np.cos(phi), r0 * sinth * np.sin(phi), r0 * costh], axis=1)

    ti, t0, tr = 3.3, 13.8, 1.0 / 0.54
    t_decay = ti * np.exp(rng.exponential(size=n_particles) * tr)
    kicked = t_decay < t0

    # Baseline isotropic virial speed inside V_max = 15 km/s dwarf potential (~10-18 km/s bound envelope)
    v_dir = rng.normal(size=(n_particles, 3))
    v_dir /= np.linalg.norm(v_dir, axis=1, keepdims=True)
    v_mag = rng.uniform(5.0, 17.8, size=n_particles)
    vel = v_dir * v_mag[:, None]
    kick_kms = np.zeros(n_particles, dtype=np.float64)

    idx = np.nonzero(kicked)[0]
    if len(idx):
        vk = 55.0 * ((t_decay[idx] / t0) ** (1.0 / 7.0))
        k_dir = rng.normal(size=(len(idx), 3))
        k_dir /= np.linalg.norm(k_dir, axis=1, keepdims=True)
        # Advect slightly outward along kick direction for immediate visual readability
        dt_gyr = np.minimum(t0 - t_decay[idx], 3.5)
        v_eff = np.maximum(vk - 18.0, 4.0) * 0.045
        pos[idx] += k_dir * (v_eff * dt_gyr)[:, None]
        vel[idx] = k_dir * vk[:, None]
        kick_kms[idx] = vk

    # Normalize positions into observatory sphere radius ~1.85 units (1 unit ~ 4.2 kpc)
    scale = 1.0 / 4.2
    pos_norm = pos * scale
    radii = np.linalg.norm(pos_norm, axis=1)
    too_far = radii > 1.95
    if np.any(too_far):
        pos_norm[too_far] *= (1.95 / radii[too_far])[:, None]

    # Packed Float32Array: [x, y, z, vx_kms, vy_kms, vz_kms, speed_kms, bound_flag] -> 8 floats/particle
    packed: list[float] = []
    vel_flat: list[float] = []
    n_kicked = int(kicked.sum())
    for i in range(n_particles):
        spd = float(kick_kms[i] if kicked[i] else v_mag[i])
        bound = 0.0 if kicked[i] else 1.0
        packed.extend([
            round(float(pos_norm[i, 0]), 4),
            round(float(pos_norm[i, 1]), 4),
            round(float(pos_norm[i, 2]), 4),
            round(spd, 2),
        ])
        vel_flat.extend([
            round(float(vel[i, 0]), 2),
            round(float(vel[i, 1]), 2),
            round(float(vel[i, 2]), 2),
            bound,
        ])

    meta = {
        "particleCount": n_particles,
        "kickedCount": n_kicked,
        "boundCount": n_particles - n_kicked,
        "kickedFraction": round(n_kicked / n_particles, 4),
        "vMaxKms": 15.0,
        "rMaxKpc": round(r_max, 4),
        "rScaleKpc": round(r_s, 4),
        "ratePerT": 0.54,
        "tStartGyr": ti,
        "tEndGyr": t0,
        "kickTodayKms": 55.0,
        "boundEnvelopeKms": 18.0,
        "seed": seed,
        "unitScaleKpc": 4.2,
    }
    return packed, vel_flat, meta


def build_pantheon_sky_subset(pp_path: Path, n_stars: int = 360) -> tuple[list[float], dict]:
    """Stratified deterministic sample of unique-CID Type Ia supernovae from Pantheon+SH0ES."""
    lines = [ln for ln in pp_path.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
    hdr = lines[0].split()
    i_cid = hdr.index("CID")
    i_ra = hdr.index("RA")
    i_dec = hdr.index("DEC")
    i_zcmb = hdr.index("zCMB")
    i_err = hdr.index("m_b_corr_err_DIAG")

    best: dict[str, tuple[float, float, float, float]] = {}
    zhd_gt_023_rows = 0
    zhd_gt_023_cids: set[str] = set()
    i_zhd = hdr.index("zHD")
    for ln in lines[1:]:
        parts = ln.split()
        if len(parts) <= max(i_cid, i_ra, i_dec, i_zcmb, i_zhd, i_err):
            continue
        cid = parts[i_cid]
        err = float(parts[i_err])
        z_cmb = float(parts[i_zcmb])
        z_hd = float(parts[i_zhd])
        if z_hd > 0.023:
            zhd_gt_023_rows += 1
            zhd_gt_023_cids.add(cid)
        if z_cmb <= 0.001:
            continue
        if cid not in best or err < best[cid][0]:
            best[cid] = (err, float(parts[i_ra]), float(parts[i_dec]), z_cmb)

    # Sort deterministically by (zCMB, RA, DEC) then sample evenly across redshift strata
    ordered = sorted(best.values(), key=lambda row: (row[3], row[1], row[2]))
    total = len(ordered)
    indices = np.linspace(0, total - 1, n_stars, dtype=int)
    packed: list[float] = []
    z_min, z_max = 999.0, 0.0
    for idx in indices:
        _err, ra_deg, dec_deg, z_cmb = ordered[int(idx)]
        ra = math.radians(ra_deg)
        dec = math.radians(dec_deg)
        ux = math.cos(dec) * math.cos(ra)
        uy = math.sin(dec)  # Y-up celestial polar axis
        uz = math.cos(dec) * math.sin(ra)
        packed.extend([round(ux, 4), round(uy, 4), round(uz, 4), round(z_cmb, 5)])
        z_min = min(z_min, z_cmb)
        z_max = max(z_max, z_cmb)

    meta = {
        "subsetCount": n_stars,
        "catalogUniqueCount": total,
        "catalogRowCount": len(lines) - 1,
        "zHdGt023Rows": zhd_gt_023_rows,
        "zHdGt023UniqueCount": len(zhd_gt_023_cids),
        "zCmbMin": round(z_min, 5),
        "zCmbMax": round(z_max, 5),
        "cmbShellZ": 1090.0,
        "catalogName": "Pantheon+SH0ES",
        "sha256": sha256_short(pp_path),
    }
    return packed, meta


def fmt_floats(vals: list[float], per_line: int = 12) -> str:
    lines: list[str] = []
    for i in range(0, len(vals), per_line):
        chunk = vals[i : i + per_line]
        lines.append("  " + ", ".join(f"{v:g}" for v in chunk) + ",")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Export deterministic /space/ WebGL2 simulation subset module.")
    default_scratch = ROOT.parent.parent / "cf-lab" / ".lab-files" / "scratch"
    ap.add_argument("--scratch-dir", type=Path, default=default_scratch, help="Read-only scratch simulation folder.")
    args = ap.parse_args()

    scratch = args.scratch_dir.resolve()
    halo_py = scratch / "council-frontier-2026-12-29" / "sim" / "halo.py"
    pp_dat = scratch / "information-pressure-2026-12-27" / "data" / "sn" / "pp.dat"

    for req in (VERIFIER_PY, halo_py, pp_dat):
        if not req.is_file():
            raise FileNotFoundError(f"Required input file not found: {req.name}")

    rungs_meta, spiral_pts, reg_ode, irr_ode = build_spiral_rungs()
    halo_pos, halo_vel, halo_meta = build_halo_recoil_subset(480, seed=11)
    sn_pts, sn_meta = build_pantheon_sky_subset(pp_dat, 360)

    provenance = {
        "schemaVersion": 1,
        "generatedBy": "tools/export_space_sim_data.py",
        "assets": {
            "spiralVerifier": {
                "file": "skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py",
                "sha256": sha256_short(VERIFIER_PY),
                "coreCompactness": "3/7",
                "halfTurnZoom": round(HALF_TURN_ZOOM, 10),
                "fullTurnDensity": round(FULL_TURN_DENS, 10),
                "omegaStatic": round(OMEGA_STATIC, 10),
            },
            "haloRecoilModel": {
                "sourceLabel": "dwarf-halo-decay mean-field schematic (rate & kick from sim/halo.py)",
                "sha256": sha256_short(halo_py),
                "subsetNote": "Representative 480-particle mean-field schematic drawn from the decay rate (0.54/t) and recoil kick (55(t/T0)^(1/7) km/s) of sim/halo.py.",
                **halo_meta,
            },
            "pantheonSkyCatalog": {
                "sourceLabel": "Pantheon+SH0ES Type Ia supernovae (zCMB-stratified subset)",
                **sn_meta,
            },
        },
    }

    mjs = f"""/**
 * @module space-sim-data
 * Deterministic SHA-256-documented simulation subsets for the /space/ WebGL2 observatory.
 * Generated by tools/export_space_sim_data.py — pure ES module, zero .bin/.f32 assets.
 *
 * Notice on labels:
 * - SPIRAL_RUNGS: static core 2Gm/(rc^2) = 3/7, lambda = (-3 +/- i*sqrt(47))/4,
 *   RK4 sonic-horizon branches, and Rung 1-4 radial shell geometry (Rung 2-4 are
 *   unreviewed computer-assisted numerical estimates).
 * - HALO_RECOIL_SUBSET: representative 480-particle mean-field schematic drawn
 *   from the decay rate (0.54/t) and recoil kick (55*(t/T0)^(1/7) km/s) of
 *   sim/halo.py (V_max = 15 km/s, r_max = 1.7357 kpc, NFW r_s = 0.8026 kpc,
 *   18 km/s surviving core envelope).
 * - PANTHEON_SKY_SUBSET: 360 unique-CID Type Ia supernovae stratified across zCMB
 *   from Pantheon+SH0ES inside a schematic z = 1090 CMB reference shell.
 */

export const SIM_PROVENANCE = {json.dumps(provenance, indent=2)};

export const SPIRAL_RUNGS = {{
  coreCompactness: 3 / 7,
  omegaStatic: {OMEGA_STATIC:.10f},
  halfTurnZoom: {HALF_TURN_ZOOM:.10f},
  fullTurnDensity: {FULL_TURN_DENS:.10f},
  rungs: {json.dumps(rungs_meta, indent=2)},
  // Packed [x, y, z, rungId] per point
  points: new Float32Array([
{fmt_floats(spiral_pts, 12)}
  ]),
  // Packed [y, U, q] along y in [3.001, 9.0] (delta = 0 regular sonic branch)
  outerOdeRegular: new Float32Array([
{fmt_floats(reg_ode, 12)}
  ]),
  // Packed [y, U, q] along y in [3.001, 9.0] (delta = 0.05 irregular Frobenius mode)
  outerOdeIrregular: new Float32Array([
{fmt_floats(irr_ode, 12)}
  ]),
}};

export const HALO_RECOIL_SUBSET = {{
  meta: {json.dumps(halo_meta, indent=2)},
  // Representative 480-particle subset: packed [x, y, z, speedKms]
  positions: new Float32Array([
{fmt_floats(halo_pos, 12)}
  ]),
  // Packed [vxKms, vyKms, vzKms, boundFlag (1=bound <=18 km/s envelope, 0=kicked 55 km/s class)]
  velocities: new Float32Array([
{fmt_floats(halo_vel, 12)}
  ]),
}};

export const PANTHEON_SKY_SUBSET = {{
  meta: {json.dumps(sn_meta, indent=2)},
  cmbShellZ: 1090.0,
  // 360 real Type Ia supernovae on celestial unit sphere (Y-up): packed [x, y, z, zCmb]
  stars: new Float32Array([
{fmt_floats(sn_pts, 12)}
  ]),
}};
"""

    OUT_MJS.write_text(mjs, encoding="utf-8", newline="\n")
    size_kb = OUT_MJS.stat().st_size / 1024.0
    print(f"PASS: wrote {OUT_MJS.relative_to(ROOT).as_posix()} ({size_kb:.1f} KiB)")
    print(f"  SPIRAL_RUNGS points={len(spiral_pts)//4}, regularODE={len(reg_ode)//3}, irregularODE={len(irr_ode)//3}")
    print(f"  HALO_RECOIL_SUBSET particles={halo_meta['particleCount']} (kicked={halo_meta['kickedCount']}, bound={halo_meta['boundCount']})")
    print(f"  PANTHEON_SKY_SUBSET stars={sn_meta['subsetCount']}/{sn_meta['catalogUniqueCount']} zCMB=[{sn_meta['zCmbMin']}, {sn_meta['zCmbMax']}] sha256={sn_meta['sha256'][:16]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
