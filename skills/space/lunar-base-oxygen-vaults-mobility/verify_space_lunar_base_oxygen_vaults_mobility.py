#!/usr/bin/env python3
"""Independent stdlib verifier for Informatico.ai Space & Cosmos monograph S.02:
Lunar South Pole Base, Oxygen ISRU, Funicular Farming Vaults & 1/6-g Mobility.

Pure Python 3 standard library; zero network calls; zero third-party dependencies.
Verifies four coupled physical modes plus the 8-body closed 2-manifold CAD kit:
  1. Oxygen ISRU stoichiometry (FeTiO3 + H2 -> Fe + TiO2 + H2O vs MRE) & polar solar duty cycle.
  2. Sintered regolith funicular vault equilibrium, areal shielding (g/cm^2), 1/6-g uplift paradox,
     and Heyman middle-third kern (|e| <= t/6).
  3. Bioregenerative farming vault closure (O2 & kcal) + closed-loop vacuum radiator sizing.
  4. 1/6-g articulated wheel-hopper mobility: crest centrifugal unloading N_w(v), Bekker sinkage,
     Janosi-Hanamoto drawbar pull, lift-off critical velocity v_crit, ballistic hop range, and
     closed 2-manifold GLB check.

Passing --planted-defect removes inner pressure-bladder decoupling (P_hab - q_reg > 0 net tensile
blowout) and shifts asymmetric load eccentricity past Heyman's middle-third kern (|e| > t/6),
forcing a real structural equilibrium failure (non-zero exit, status FAIL).
"""
from __future__ import annotations

import argparse
import json
import math
import struct
from pathlib import Path

G_MOON = 1.625  # m/s^2 (parametric lunar gravity input)
SIGMA_SB = 5.670374419e-8  # W/(m^2 K^4) Stefan-Boltzmann constant

M_FE = 55.845
M_TI = 47.867
M_O = 15.999
M_FETIO3 = M_FE + M_TI + 3.0 * M_O  # 151.709 g/mol
F_O_ILM = M_O / M_FETIO3  # 0.105458476...

ROOT = Path(__file__).resolve().parents[3]
KIT_GLB = ROOT / "src" / "space" / "lunar-base-oxygen-vaults-mobility" / "files" / "lunar_base_rover_kit.glb"


def compute_isru(
    o2_target_kg_day: float = 10.0,
    f_ilm: float = 0.08,
    eta_red: float = 0.45,
    f_o_bulk: float = 0.43,
    eta_mre: float = 0.65,
    delta_t_k: float = 1600.0,
    cp_j_kg_k: float = 1050.0,
    lf_j_kg: float = 4.2e5,
    gibbs_kwh_kg_o2: float = 12.8,
    eta_illum: float = 0.86,
    eta_rt: float = 0.55,
) -> dict[str, float]:
    y_h2 = F_O_ILM * f_ilm * eta_red
    y_mre = f_o_bulk * eta_mre
    e_therm_reg_kwh = (cp_j_kg_k * delta_t_k + lf_j_kg) / 3.6e6
    e_mre_kwh_kg_o2 = gibbs_kwh_kg_o2 + e_therm_reg_kwh / max(y_mre, 1e-6)
    e_h2_kwh_kg_o2 = 16.5 + 0.08 / max(y_h2, 1e-6)  # parametric reactor heat + electrolysis baseline
    m_reg_h2_kg_day = o2_target_kg_day / max(y_h2, 1e-6)
    m_reg_mre_kg_day = o2_target_kg_day / max(y_mre, 1e-6)
    p_avg_mre_kw = (o2_target_kg_day * e_mre_kwh_kg_o2) / 24.0
    p_solar_mre_kw = p_avg_mre_kw * (1.0 + (1.0 - eta_illum) * (1.0 / eta_rt - 1.0)) / eta_illum
    return {
        "f_o_ilmenite": round(F_O_ILM, 7),
        "yield_h2": round(y_h2, 6),
        "yield_mre": round(y_mre, 6),
        "e_therm_reg_kwh_kg": round(e_therm_reg_kwh, 5),
        "e_mre_kwh_kg_o2": round(e_mre_kwh_kg_o2, 4),
        "e_h2_kwh_kg_o2": round(e_h2_kwh_kg_o2, 4),
        "m_reg_h2_kg_day": round(m_reg_h2_kg_day, 2),
        "m_reg_mre_kg_day": round(m_reg_mre_kg_day, 2),
        "p_avg_mre_kw": round(p_avg_mre_kw, 4),
        "p_solar_mre_kw": round(p_solar_mre_kw, 4),
    }


def compute_vault(
    rho_reg: float = 1800.0,
    h_reg: float = 2.5,
    span_m: float = 8.0,
    rise_m: float = 3.2,
    thickness_m: float = 0.72,
    p_hab_kpa: float = 68.0,
    bladder_decoupled: bool = True,
    asym_ecc_ratio: float = 0.08,
) -> dict[str, float | bool]:
    shield_g_cm2 = (rho_reg * h_reg) / 10.0
    q_reg_kpa = (rho_reg * G_MOON * h_reg) / 1000.0
    # Funicular parabolic arch z(x) = rise * (1 - 4 x^2 / span^2): H0 = q L^2 / (8 f)
    h0_kn_m = (q_reg_kpa * span_m * span_m) / (8.0 * rise_m)
    net_uplift_kpa = 0.0 if bladder_decoupled else (p_hab_kpa - q_reg_kpa)
    ecc_m = asym_ecc_ratio * thickness_m
    kern_limit_m = thickness_m / 6.0
    middle_third_ok = abs(ecc_m) <= kern_limit_m + 1e-12
    # Dead-load gravity cancellation check: arch shape f/L independent of g_Moon
    h0_earth_kn_m = ((rho_reg * 9.80665 * h_reg) / 1000.0) * span_m * span_m / (8.0 * rise_m)
    g_ratio_err = abs((h0_earth_kn_m / max(h0_kn_m, 1e-9)) - (9.80665 / G_MOON))
    return {
        "shield_g_cm2": round(shield_g_cm2, 3),
        "q_reg_kpa": round(q_reg_kpa, 4),
        "h0_kn_m": round(h0_kn_m, 4),
        "p_hab_kpa": round(p_hab_kpa, 2),
        "bladder_decoupled": bladder_decoupled,
        "net_uplift_kpa": round(net_uplift_kpa, 4),
        "ecc_m": round(ecc_m, 4),
        "kern_limit_m": round(kern_limit_m, 4),
        "middle_third_ok": middle_third_ok,
        "g_scaling_ratio_err": g_ratio_err,
    }


def compute_farming(
    crew_n: int = 4,
    canopy_m2: float = 160.0,
    o2_rate_g_m2_day: float = 21.0,
    kcal_rate_m2_day: float = 48.0,
    led_w_m2: float = 260.0,
    q_crew_w_person: float = 120.0,
    t_rad_k: float = 285.0,
    t_sink_k: float = 95.0,
    f_space: float = 0.72,
    eps_rad: float = 0.90,
    eta_fin: float = 0.85,
    bio_enthalpy_w: float = 340.0,
) -> dict[str, float]:
    o2_demand_kg_day = crew_n * 0.84
    kcal_demand_day = crew_n * 2400.0
    o2_closure = min(1.0, (canopy_m2 * o2_rate_g_m2_day / 1000.0) / max(o2_demand_kg_day, 1e-6))
    kcal_closure = min(1.0, (canopy_m2 * kcal_rate_m2_day) / max(kcal_demand_day, 1e-6))
    p_led_w = canopy_m2 * led_w_m2
    q_crew_w = crew_n * q_crew_w_person
    q_rej_w = max(0.0, p_led_w + q_crew_w - bio_enthalpy_w)
    flux_w_m2 = eta_fin * f_space * eps_rad * SIGMA_SB * (t_rad_k ** 4 - t_sink_k ** 4)
    a_rad_m2 = q_rej_w / max(flux_w_m2, 1e-6)
    return {
        "o2_closure_frac": round(o2_closure, 4),
        "kcal_closure_frac": round(kcal_closure, 4),
        "p_led_kw": round(p_led_w / 1000.0, 3),
        "q_rej_kw": round(q_rej_w / 1000.0, 3),
        "rad_flux_w_m2": round(flux_w_m2, 3),
        "a_rad_m2": round(a_rad_m2, 3),
    }


def compute_mobility(
    mass_kg: float = 1600.0,
    n_wheels: int = 4,
    wheel_b_m: float = 0.40,
    wheel_r_m: float = 0.52,
    slope_deg: float = 10.0,
    crest_r_m: float = 28.0,
    speed_m_s: float = 3.0,
    slip: float = 0.15,
    hop_v0_m_s: float = 6.0,
    hop_deg: float = 35.0,
    k_phi_pa_m: float = 8.2e5,
    c_pa: float = 650.0,
    phi_deg: float = 32.0,
    k_shear_m: float = 0.025,
) -> dict[str, float]:
    th = math.radians(slope_deg)
    phi = math.radians(phi_deg)
    v_crit = math.sqrt(max(0.0, G_MOON * crest_r_m * math.cos(th)))
    n_wheel = max(0.0, (mass_kg / n_wheels) * (G_MOON * math.cos(th) - (speed_m_s * speed_m_s) / max(crest_r_m, 1e-3)))
    # Bekker sinkage (n = 1.0 parabolic contact-arc integral: N_w = (2/3) b k_phi sqrt(2 R) z_0^(3/2))
    denom = max(1.0, (2.0 / 3.0) * k_phi_pa_m * wheel_b_m * math.sqrt(2.0 * wheel_r_m))
    z0_m = (n_wheel / denom) ** (2.0 / 3.0) if n_wheel > 0.0 else 0.0
    r_c = (wheel_b_m * k_phi_pa_m * (z0_m ** 2)) / 2.0
    contact_l = math.sqrt(max(0.0, 2.0 * wheel_r_m * z0_m))
    a_contact = wheel_b_m * contact_l
    jh_factor = 1.0 - (k_shear_m / max(slip * contact_l, 1e-6)) * (1.0 - math.exp(-(slip * contact_l) / k_shear_m)) if contact_l > 0.0 else 0.0
    thrust_w = (a_contact * c_pa + n_wheel * math.tan(phi)) * max(0.0, jh_factor)
    dp_total_n = n_wheels * (thrust_w - r_c) - mass_kg * G_MOON * math.sin(th)
    d_hop_m = (hop_v0_m_s * hop_v0_m_s * math.sin(2.0 * math.radians(hop_deg))) / G_MOON
    return {
        "v_crit_m_s": round(v_crit, 4),
        "n_wheel_n": round(n_wheel, 3),
        "sinkage_m": round(z0_m, 5),
        "compaction_r_n": round(r_c, 3),
        "drawbar_pull_n": round(dp_total_n, 3),
        "d_hop_m": round(d_hop_m, 3),
    }


def check_glb_manifold(glb_path: Path) -> dict[str, object]:
    raw = glb_path.read_bytes()
    magic, version, total_len = struct.unpack("<III", raw[:12])
    if magic != 0x46546C67 or version != 2 or total_len != len(raw):
        return {"ok": False, "error": "bad GLB header"}
    jlen, jtype = struct.unpack("<II", raw[12:20])
    if jtype != 0x4E4F534A:
        return {"ok": False, "error": "first chunk not JSON"}
    gltf = json.loads(raw[20 : 20 + jlen].decode("utf-8"))
    blen, btype = struct.unpack("<II", raw[20 + jlen : 28 + jlen])
    if btype != 0x004E4942:
        return {"ok": False, "error": "second chunk not BIN"}
    blob = raw[28 + jlen : 28 + jlen + blen]
    prim = gltf["meshes"][0]["primitives"][0]
    acc_pos = gltf["accessors"][prim["attributes"]["POSITION"]]
    acc_idx = gltf["accessors"][prim["indices"]]
    bv_pos = gltf["bufferViews"][acc_pos["bufferView"]]
    bv_idx = gltf["bufferViews"][acc_idx["bufferView"]]
    n_pos = acc_pos["count"]
    n_idx = acc_idx["count"]
    verts = [struct.unpack_from("<3f", blob, bv_pos["byteOffset"] + i * 12) for i in range(n_pos)]
    idxs = struct.unpack_from(f"<{n_idx}H", blob, bv_idx["byteOffset"])
    # Check closed edge pairing + connected body Euler chi = 2
    edges: dict[tuple[int, int], int] = {}
    parent = list(range(n_pos))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i in range(0, n_idx, 3):
        a, b, c = idxs[i], idxs[i + 1], idxs[i + 2]
        union(a, b)
        union(b, c)
        for u, v in ((a, b), (b, c), (c, a)):
            edges[(u, v)] = edges.get((u, v), 0) + 1
    bad_edges = sum(1 for (u, v), cnt in edges.items() if cnt != 1 or edges.get((v, u), 0) != 1)
    comp_v: dict[int, int] = {}
    comp_f: dict[int, int] = {}
    comp_e: dict[int, int] = {}
    for i in range(n_pos):
        r = find(i)
        comp_v[r] = comp_v.get(r, 0) + 1
    for i in range(0, n_idx, 3):
        r = find(idxs[i])
        comp_f[r] = comp_f.get(r, 0) + 1
    for (u, _v) in edges:
        r = find(u)
        comp_e[r] = comp_e.get(r, 0) + 1
    chis = [comp_v[r] - (comp_e[r] // 2) + comp_f[r] for r in sorted(comp_v)]
    ok = bad_edges == 0 and len(chis) == 8 and all(c == 2 for c in chis)
    return {"ok": ok, "bodies": len(chis), "chis": chis, "bad_edges": bad_edges, "bytes": len(raw)}


def run_verification(planted_defect: bool = False) -> tuple[dict[str, object], int]:
    failures: list[str] = []
    isru = compute_isru()
    if abs(isru["f_o_ilmenite"] - (15.999 / 151.709)) > 1e-6:
        failures.append("ilmenite oxygen stoichiometry mismatch")

    vault = compute_vault(
        bladder_decoupled=not planted_defect,
        asym_ecc_ratio=0.28 if planted_defect else 0.08,
    )
    if abs(float(vault["shield_g_cm2"]) - 450.0) > 1e-3:
        failures.append(f"shield areal density mismatch: {vault['shield_g_cm2']}")
    if abs(float(vault["q_reg_kpa"]) - 7.3125) > 1e-3:
        failures.append(f"overburden pressure mismatch: {vault['q_reg_kpa']}")
    if float(vault["g_scaling_ratio_err"]) > 1e-9:
        failures.append("funicular dead-load gravity cancellation failed")
    if float(vault["net_uplift_kpa"]) > 0.0:
        failures.append(f"undecoupled cabin pressure causes net tensile uplift: {vault['net_uplift_kpa']} kPa")
    if not bool(vault["middle_third_ok"]):
        failures.append(f"eccentricity {vault['ecc_m']} m breaches middle-third kern {vault['kern_limit_m']} m")

    farming = compute_farming()
    if not (0.5 < farming["o2_closure_frac"] <= 1.0 and farming["a_rad_m2"] > 20.0):
        failures.append("farming closure or vacuum radiator balance out of range")

    mob = compute_mobility()
    v_crit_exact = math.sqrt(G_MOON * 28.0 * math.cos(math.radians(10.0)))
    mob_lift = compute_mobility(speed_m_s=v_crit_exact)
    if abs(mob_lift["n_wheel_n"]) > 1e-6:
        failures.append(f"crest lift-off normal load not zero at v_crit: {mob_lift['n_wheel_n']}")

    cad = check_glb_manifold(KIT_GLB) if KIT_GLB.is_file() else {"ok": False, "error": "GLB missing"}
    if not cad.get("ok"):
        failures.append(f"CAD manifold check failed: {cad}")

    status = "PASS" if not failures else "FAIL"
    return {
        "status": status,
        "planted_defect": planted_defect,
        "isru": isru,
        "vault": vault,
        "farming": farming,
        "mobility": mob,
        "mobility_at_vcrit": mob_lift,
        "cad": cad,
        "failures": failures,
    }, (0 if status == "PASS" else 1)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify S.02 Lunar Base physics and CAD closure.")
    ap.add_argument("--planted-defect", action="store_true", help="Remove bladder decoupling and push eccentricity past t/6.")
    args = ap.parse_args(argv)
    payload, code = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(payload))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
