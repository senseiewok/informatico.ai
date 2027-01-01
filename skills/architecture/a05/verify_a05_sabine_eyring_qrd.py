#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.05: Sabine-Eyring reverberation & Schroeder QRD phase gratings.

Checks:
1. Sabine vs. Eyring (1930, DOI 10.1121/1.1915175) diffuse-field reverberation in the assumed
   room (V = 2,400 m^3, S = 1,075 m^2, alpha_bar = 0.44 -> Eyring 0.619921 s [0.62 s], Sabine
   0.816913 s [0.82 s]), strict logarithmic inequality T_60,Eyring < T_60,Sabine across the slider
   domain [0.12, 0.72], and asymptotic convergence T_60,Eyring / T_60,Sabine -> 1 as alpha_bar -> 0+.
2. Independent discrete mean-free-path ray-packet bounce cascade E_{k+1} = (1 - alpha_bar) E_k
   without closed-form Eyring formula: interpolated 60 dB collision count k_60 matches
   -6 ln(10) / ln(1 - alpha_bar) to < 1e-12, and flight time k_60 * (4 V / [c_metric S]) under
   the metric constant 0.161 = 24 ln(10) / c_metric matches T_60,Eyring (< 8e-4 relative vs c = 343 m/s).
3. Schroeder (1979, DOI 10.1121/1.382601) quadratic-residue diffuser (QRD) 1D Schroeder QRD spatial
   DFT across integer harmonics m = 1..N-1 and spatial orders q = 0..N-1,
   R_hat_q(m; N) = sum_{n=0}^{N-1} exp(-2 pi i [m (n^2 mod N) + q n] / N), for odd modulus N >= 3
   across all 10 odd slider stops N in {5,7,9,11,13,15,17,19,21,23}:
   - Parseval conservation sum_q |R_hat_q(m; N)|^2 == N^2 for every harmonic m;
   - For odd N >= 3 (so gcd(2, N) == 1), harmonic m has flat spatial orders |R_hat_q(m; N)| == sqrt(N)
     across q = 0..N-1 iff gcd(m, N) == 1; hence fundamental m = 1 is flat for every odd N;
   - Full-band flatness across all harmonics m = 1..N-1 holds iff N is an odd prime, separating the
     7 prime stops (0 extinguished spatial orders) from composite odd stops 9, 15, 21 (12, 64, 120
     extinguished spatial orders where g = gcd(m, N) > 1 does not divide q).
4. Layer 1 clap-playground preset parity (alpha_bar in {0.18, 0.44, 0.64} -> T_60 {1.81, 0.62, 0.35} s,
   clamped linear STI surrogate {0.48, 0.74, 0.80}), Layer 2 Deep Lab EN/ES-MX readout, negative-zero
   C_50 formatting, & SVG x_end parity, and -O-safe --planted-defect failure traveling through core calculations.
"""
from __future__ import annotations

import argparse
import cmath
from decimal import Decimal, ROUND_HALF_UP
import json
import math
from typing import Any

ROOM_VOLUME_M3 = 2400.0
ROOM_AREA_M2 = 1075.0
SABINE_METRIC_K = 0.161
C_SOUND_M_S = 343.0

ALPHA_MIN = 0.12
ALPHA_MAX = 0.72
DEFAULT_ALPHA = 0.44

P_MIN = 5
P_MAX = 23
DEFAULT_P = 13

PLAYGROUND_PRESETS: tuple[tuple[str, float, str, str], ...] = (
    ("concrete", 0.18, "1.81", "0.48"),
    ("wood", 0.44, "0.62", "0.74"),
    ("velvet", 0.64, "0.35", "0.80"),
)


def _require_finite_real(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return out


def _require_positive(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _require_open_unit_interval(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if not (0.0 < out < 1.0):
        raise ValueError(f"{name} must lie strictly inside (0, 1), got {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero rounding."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def is_odd_prime(n: int) -> bool:
    return (
        isinstance(n, int)
        and not isinstance(n, bool)
        and n >= 3
        and n % 2 == 1
        and all(n % k != 0 for k in range(3, math.isqrt(n) + 1, 2))
    )


def evaluate_sabine_eyring(
    volume_m3: float = ROOM_VOLUME_M3,
    area_m2: float = ROOM_AREA_M2,
    alpha_bar: float = DEFAULT_ALPHA,
    *,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Compute Sabine and Eyring reverberation decay times for a diffuse enclosure."""
    vol = _require_positive(volume_m3, "volume_m3")
    area = _require_positive(area_m2, "area_m2")
    alpha = _require_open_unit_interval(alpha_bar, "alpha_bar")

    t60_sabine = (SABINE_METRIC_K * vol) / (area * alpha)
    # Planted defect: linearizing -ln(1 - alpha) -> alpha collapses Eyring onto Sabine.
    eyring_abs_exp = alpha if planted_defect else -math.log(1.0 - alpha)
    t60_eyring = (SABINE_METRIC_K * vol) / (area * eyring_abs_exp)
    return {
        "t60_sabine_unrounded_s": t60_sabine,
        "t60_sabine_2dp_s": float(_js_to_fixed(t60_sabine, 2)),
        "t60_eyring_unrounded_s": t60_eyring,
        "t60_eyring_2dp_s": float(_js_to_fixed(t60_eyring, 2)),
        "sabine_minus_eyring_s": t60_sabine - t60_eyring,
    }


def simulate_eyring_discrete_bounces(
    volume_m3: float = ROOM_VOLUME_M3,
    area_m2: float = ROOM_AREA_M2,
    alpha_bar: float = DEFAULT_ALPHA,
    max_bounces: int = 100000,
) -> dict[str, float]:
    """Independent discrete ray-packet wall-reflection cascade E_{k+1} = (1 - alpha_bar) * E_k."""
    vol = _require_positive(volume_m3, "volume_m3")
    area = _require_positive(area_m2, "area_m2")
    alpha = _require_open_unit_interval(alpha_bar, "alpha_bar")
    if isinstance(max_bounces, bool) or not isinstance(max_bounces, int) or max_bounces < 10:
        raise ValueError(f"max_bounces must be an integer >= 10, got {max_bounces!r}")

    refl = 1.0 - alpha
    target = 1e-6
    energy = 1.0
    k = 0
    while k < max_bounces and energy * refl > target:
        energy *= refl
        k += 1
    e_next = energy * refl
    if e_next > target:
        raise ValueError("max_bounces insufficient to reach -60 dB decay")
    frac = (math.log(target) - math.log(energy)) / (math.log(e_next) - math.log(energy))
    k60 = float(k) + frac

    c_metric = (24.0 * math.log(10.0)) / SABINE_METRIC_K
    mfp_m = (4.0 * vol) / area
    t60_metric = k60 * (mfp_m / c_metric)
    t60_c343 = k60 * (mfp_m / C_SOUND_M_S)
    return {
        "k60_bounces": k60,
        "mfp_m": mfp_m,
        "c_metric_m_s": c_metric,
        "t60_metric_s": t60_metric,
        "t60_c343_s": t60_c343,
    }


def evaluate_schroeder_qrd_band(
    modulus_n: int = DEFAULT_P,
    f0_hz: float = 500.0,
    c_m_s: float = C_SOUND_M_S,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate 1D Schroeder QRD spatial DFT across integer harmonics m = 1..N-1 and spatial orders q = 0..N-1.

    Note: tests 1D phase-grating Fourier flatness and cyclic autocorrelation at integer harmonics m * f_0
    (ignoring evanescent modes, viscous well-wall losses, and finite-panel diffraction), for odd integer N >= 3.
    """
    if isinstance(modulus_n, bool) or not isinstance(modulus_n, int):
        raise ValueError(f"modulus_n must be an odd integer >= 3, got {modulus_n!r}")
    if modulus_n < 3 or modulus_n % 2 == 0:
        raise ValueError(f"modulus_n={modulus_n} must be an odd integer >= 3")
    f0 = _require_positive(f0_hz, "f0_hz")
    c_snd = _require_positive(c_m_s, "c_m_s")

    wavelength_m = c_snd / f0
    # Planted defect: linear step ramp (n mod N) instead of quadratic residues (n^2 mod N)
    # concentrates all energy into a single steered lobe rather than a flat sqrt(N) spectrum.
    residues = [(n % modulus_n) if planted_defect else ((n * n) % modulus_n) for n in range(modulus_n)]
    depths_m = [(r * wavelength_m) / (2.0 * modulus_n) for r in residues]
    target_mag = math.sqrt(float(modulus_n))

    m1_max_err = 0.0
    band_max_err = 0.0
    parseval_max_err = 0.0
    ac_band_max = 0.0
    zero_energy_lobes = 0
    non_flat_harmonics: list[int] = []

    for m in range(1, modulus_n):
        seq = [cmath.exp(-2j * math.pi * m * r / modulus_n) for r in residues]
        mags = []
        for q in range(modulus_n):
            val = sum(seq[n] * cmath.exp(-2j * math.pi * q * n / modulus_n) for n in range(modulus_n))
            mags.append(abs(val))
        p_err = abs(sum(x * x for x in mags) - float(modulus_n * modulus_n))
        if p_err > parseval_max_err:
            parseval_max_err = p_err

        h_err = max(abs(x - target_mag) for x in mags)
        if m == 1:
            m1_max_err = h_err
        if h_err > band_max_err:
            band_max_err = h_err
        if h_err > 1e-7:
            non_flat_harmonics.append(m)
        zero_energy_lobes += sum(1 for x in mags if x < 1e-7)

        for tau in range(1, modulus_n):
            c_tau = abs(sum(seq[n] * seq[(n + tau) % modulus_n].conjugate() for n in range(modulus_n)))
            if c_tau > ac_band_max:
                ac_band_max = c_tau

    return {
        "modulus_n": modulus_n,
        "is_prime": is_odd_prime(modulus_n),
        "residues": residues,
        "depths_m": depths_m,
        "max_depth_m": max(depths_m),
        "target_dft_mag": target_mag,
        "m1_max_dft_error": m1_max_err,
        "band_max_dft_error": band_max_err,
        "band_max_offpeak_autocorr": ac_band_max,
        "parseval_max_error": parseval_max_err,
        "zero_energy_lobes": zero_energy_lobes,
        "non_flat_harmonics": non_flat_harmonics,
    }


def evaluate_schroeder_qrd_wells(
    prime_p: int = DEFAULT_P,
    f0_hz: float = 500.0,
    c_m_s: float = C_SOUND_M_S,
) -> dict[str, Any]:
    """Strict prime-only QRD wrapper rejecting composite moduli with a named ValueError."""
    if isinstance(prime_p, bool) or not isinstance(prime_p, int) or not is_odd_prime(prime_p):
        raise ValueError(f"prime_p={prime_p!r} must be an odd prime >= 3 for wideband flat QRD spectrum")
    band = evaluate_schroeder_qrd_band(prime_p, f0_hz=f0_hz, c_m_s=c_m_s)
    return {
        "residues": band["residues"],
        "depths_m": band["depths_m"],
        "max_depth_m": band["max_depth_m"],
        "dft_nontrivial_mag": band["target_dft_mag"],
        "max_dft_mag_error": band["band_max_dft_error"],
    }


def validate_a05_slider_domain(alpha_bar: Any, p_qrd: Any) -> tuple[float, int]:
    """Validate Folio A.05 slider bounds: alpha_bar in [0.12, 0.72], odd integer p_qrd in [5, 23]."""
    alpha = _require_finite_real(alpha_bar, "alpha_bar")
    if alpha < ALPHA_MIN - 1e-12 or alpha > ALPHA_MAX + 1e-12:
        raise ValueError(f"alpha_bar must lie in [{ALPHA_MIN}, {ALPHA_MAX}], got {alpha}")
    if isinstance(p_qrd, bool) or not isinstance(p_qrd, int):
        raise ValueError(f"p_qrd must be an odd integer in [{P_MIN}, {P_MAX}], got {p_qrd!r}")
    if p_qrd < P_MIN or p_qrd > P_MAX or p_qrd % 2 == 0:
        raise ValueError(f"p_qrd={p_qrd} must be an odd integer stop in [{P_MIN}, {P_MAX}]")
    return alpha, p_qrd


def evaluate_a05_state(
    alpha_bar: float = DEFAULT_ALPHA,
    p_qrd: int = DEFAULT_P,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Folio A.05 deterministic readouts (EN + ES-MX) and Plate A SVG coordinates."""
    alpha, p_eff = validate_a05_slider_domain(alpha_bar, p_qrd)
    se = evaluate_sabine_eyring(ROOM_VOLUME_M3, ROOM_AREA_M2, alpha, planted_defect=planted_defect)
    t60 = se["t60_eyring_unrounded_s"]
    # Monotonic linear T_60 surrogates (unmeasured teaching model; ignores noise and over-dead attenuation).
    sti = min(0.88, max(0.42, 0.74 - 0.22 * (t60 - 0.62)))
    c50_val = 4.8 - 6.5 * (t60 - 0.62)

    t60_str = _js_to_fixed(t60, 2)
    sti_str = _js_to_fixed(sti, 2)
    raw_c50 = _js_to_fixed(c50_val, 1)
    c50_str = "0.0" if float(raw_c50) == 0.0 else raw_c50
    meets_sti = float(sti_str) >= 0.68
    c50_prefix = "+" if float(c50_str) >= 0.0 else ""

    t_ref0 = (SABINE_METRIC_K * ROOM_VOLUME_M3) / (-ROOM_AREA_M2 * math.log(1.0 - DEFAULT_ALPHA))
    if t60 <= t_ref0:
        dx = 305.0 * (t60 / t_ref0)
    elif t60 <= 1.85:
        dx = 305.0 + 195.0 * ((t60 - t_ref0) / (1.85 - t_ref0))
    else:
        dx = 500.0 + 56.0 * min(1.0, (t60 - 1.85) / (2.82 - 1.85))
    x_end = 60 + min(556, max(90, math.floor(dx + 0.5)))

    r0_en = f"{t60_str} s (vs 1.85 s illustrative untreated)"
    r1_en = f"{sti_str} ({'folio target ≥ 0.68' if meets_sti else 'below folio target 0.68'})"
    r2_both = f"{c50_prefix}{c50_str} dB"
    r3_en = "FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)"

    r0_es = f"{t60_str} s (vs 1.85 s sin tratar, ilustrativo)"
    r1_es = f"{sti_str} ({'meta del folio ≥ 0.68' if meets_sti else 'bajo meta del folio 0.68'})"
    r3_es = "TEXTO FIJO · ESTIMACIONES ILUSTRATIVAS DEL MODELO (NO MEDIDAS)"

    return {
        "alpha_bar": alpha,
        "p_qrd": p_eff,
        "p_is_prime": is_odd_prime(p_eff),
        "t60_eyring_s": t60,
        "t60_sabine_s": se["t60_sabine_unrounded_s"],
        "sti_surrogate": sti,
        "c50_surrogate_db": c50_val,
        "t60_str": t60_str,
        "sti_str": sti_str,
        "c50_str": r2_both,
        "meets_sti": meets_sti,
        "x_end": x_end,
        "eyring_d": f"M 60 36 L {x_end} 182",
        "eyring_label_en": f"Eyring: {t60_str} s · STI {sti_str} (illus.)",
        "eyring_label_es": f"Eyring: {t60_str} s · STI {sti_str} (ilustr.)",
        "readouts": (r0_en, r1_en, r2_both, r3_en),
        "readouts_es": (r0_es, r1_es, r2_both, r3_es),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    d0 = evaluate_a05_state(DEFAULT_ALPHA, DEFAULT_P, planted_defect=planted_defect)
    d32 = evaluate_a05_state(0.32, DEFAULT_P, planted_defect=planted_defect)
    d34 = evaluate_a05_state(0.34, DEFAULT_P, planted_defect=planted_defect)
    dz = evaluate_a05_state(0.2322, DEFAULT_P, planted_defect=planted_defect)

    # 1. Canonical Eyring vs. Sabine benchmark, EN/ES-MX readouts, SVG x_end, & threshold step checks
    if abs(d0["t60_eyring_s"] - 0.6199214) > 1e-5:
        errs.append(f"default Eyring T_60 mismatch at alpha=0.44: got {d0['t60_eyring_s']:.6f}")
    if abs(d0["t60_sabine_s"] - 0.8169133) > 1e-5:
        errs.append(f"default Sabine T_60 mismatch at alpha=0.44: got {d0['t60_sabine_s']:.6f}")
    exp_r_en = (
        "0.62 s (vs 1.85 s illustrative untreated)",
        "0.74 (folio target ≥ 0.68)",
        "+4.8 dB",
        "FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)",
    )
    exp_r_es = (
        "0.62 s (vs 1.85 s sin tratar, ilustrativo)",
        "0.74 (meta del folio ≥ 0.68)",
        "+4.8 dB",
        "TEXTO FIJO · ESTIMACIONES ILUSTRATIVAS DEL MODELO (NO MEDIDAS)",
    )
    if d0["readouts"] != exp_r_en or d0["readouts_es"] != exp_r_es:
        errs.append(f"default EN/ES-MX readouts drifted: en={d0['readouts']!r} es={d0['readouts_es']!r}")
    if (
        d0["x_end"] != 365
        or d0["eyring_d"] != "M 60 36 L 365 182"
        or d0["eyring_label_en"] != "Eyring: 0.62 s · STI 0.74 (illus.)"
        or d0["eyring_label_es"] != "Eyring: 0.62 s · STI 0.74 (ilustr.)"
    ):
        errs.append(f"default SVG geometry/label drifted: x_end={d0['x_end']} d={d0['eyring_d']!r}")
    if dz["c50_str"] != "+0.0 dB":
        errs.append(f"negative-zero C_50 normalization failed at alpha=0.2322: got {dz['c50_str']!r}")
    if d32["t60_str"] != "0.93" or d32["sti_str"] != "0.67" or d32["meets_sti"]:
        errs.append(f"alpha=0.32 threshold check failed: t60={d32['t60_str']} sti={d32['sti_str']} meets_sti={d32['meets_sti']}")
    if d34["t60_str"] != "0.87" or d34["sti_str"] != "0.69" or not d34["meets_sti"]:
        errs.append(f"alpha=0.34 threshold check failed: t60={d34['t60_str']} sti={d34['sti_str']} meets_sti={d34['meets_sti']}")

    # Strict Sabine > Eyring log inequality, x_end monotonicity & 1.85 s crossing across slider domain + low-alpha limit
    prev_x_end: int | None = None
    for idx in range(31):
        a_val = round(ALPHA_MIN + idx * 0.02, 2)
        se_row = evaluate_sabine_eyring(ROOM_VOLUME_M3, ROOM_AREA_M2, a_val, planted_defect=planted_defect)
        st_row = evaluate_a05_state(a_val, DEFAULT_P, planted_defect=planted_defect)
        if not (se_row["t60_eyring_unrounded_s"] < se_row["t60_sabine_unrounded_s"] - 1e-4):
            errs.append(f"Eyring < Sabine failed at alpha={a_val:.2f}")
            break
        if ((st_row["x_end"] < 560) != (st_row["t60_eyring_s"] < 1.85)) or (
            (st_row["x_end"] > 560) != (st_row["t60_eyring_s"] > 1.85)
        ):
            errs.append(f"SVG x_end vs 1.85 s reference crossing mismatch at alpha={a_val:.2f}")
            break
        if prev_x_end is not None and not (st_row["x_end"] < prev_x_end):
            errs.append(f"SVG x_end failed strict decrease at alpha={a_val:.2f}: {st_row['x_end']} vs {prev_x_end}")
            break
        prev_x_end = int(st_row["x_end"])
    se_tiny = evaluate_sabine_eyring(ROOM_VOLUME_M3, ROOM_AREA_M2, 1e-4, planted_defect=planted_defect)
    if abs(se_tiny["t60_eyring_unrounded_s"] / se_tiny["t60_sabine_unrounded_s"] - 1.0) > 6e-5:
        errs.append("Eyring/Sabine asymptotic ratio failed as alpha_bar -> 0+")

    # 2. Independent discrete ray-packet mean-free-path energy bounce cascade
    for a_val in (0.18, 0.32, 0.44, 0.64):
        se_row = evaluate_sabine_eyring(ROOM_VOLUME_M3, ROOM_AREA_M2, a_val, planted_defect=planted_defect)
        mfp_row = simulate_eyring_discrete_bounces(ROOM_VOLUME_M3, ROOM_AREA_M2, a_val)
        expected_k60 = (-6.0 * math.log(10.0)) / math.log(1.0 - a_val)
        if abs(mfp_row["k60_bounces"] - expected_k60) > 1e-12:
            errs.append(f"discrete bounce count k60 mismatch at alpha={a_val}")
        if abs(mfp_row["t60_metric_s"] - se_row["t60_eyring_unrounded_s"]) > 1e-12:
            errs.append(
                f"discrete ray-bounce T_60 mismatch at alpha={a_val}: "
                f"cascade={mfp_row['t60_metric_s']:.6f} vs eyring={se_row['t60_eyring_unrounded_s']:.6f}"
            )
        rel_c343 = abs(mfp_row["t60_c343_s"] - se_row["t60_eyring_unrounded_s"]) / max(
            1e-12, se_row["t60_eyring_unrounded_s"]
        )
        if rel_c343 > 8e-4:
            errs.append(f"c=343 m/s vs 0.161 metric constant relative gap exceeded 8e-4 at alpha={a_val}")

    # 3. 2D Schroeder QRD harmonic-spatial DFT Gauss-sum criterion across odd stops 5..23
    expected_composite_zeros = {9: 12, 15: 64, 21: 120}
    composite_zero_summary: dict[str, int] = {}
    for mod_n in range(P_MIN, P_MAX + 1, 2):
        qrd = evaluate_schroeder_qrd_band(mod_n, planted_defect=planted_defect)
        if qrd["parseval_max_error"] > 1e-11:
            errs.append(f"Parseval conservation failed at N={mod_n}: err={qrd['parseval_max_error']:.2e}")
        # At fundamental m=1 on its own, gcd(2*1, N) == 1 holds for EVERY odd N (prime or composite).
        if qrd["m1_max_dft_error"] > 1e-12:
            errs.append(f"m=1 spatial DFT flatness failed at odd N={mod_n}: err={qrd['m1_max_dft_error']:.4f}")
        expected_non_flat = [m for m in range(1, mod_n) if math.gcd(m, mod_n) > 1]
        if qrd["non_flat_harmonics"] != expected_non_flat:
            errs.append(
                f"QRD non-flat harmonic set mismatch at N={mod_n}: "
                f"got {qrd['non_flat_harmonics']} vs gcd>1 {expected_non_flat}"
            )
        if is_odd_prime(mod_n):
            if qrd["band_max_dft_error"] > 1e-12 or qrd["band_max_offpeak_autocorr"] > 1e-11 or qrd["zero_energy_lobes"] != 0:
                errs.append(f"prime QRD wideband flatness failed at p={mod_n}")
        else:
            composite_zero_summary[str(mod_n)] = int(qrd["zero_energy_lobes"])
            if qrd["zero_energy_lobes"] != expected_composite_zeros[mod_n] or qrd["band_max_dft_error"] < 1.0:
                errs.append(
                    f"composite odd QRD stop N={mod_n} failed expected lobe extinction: "
                    f"zeros={qrd['zero_energy_lobes']} expected={expected_composite_zeros[mod_n]}"
                )

    # 4. Layer 1 Clap Playground <-> Layer 2 Deep Lab preset numerical parity
    preset_summary: dict[str, dict[str, str]] = {}
    for preset_id, alpha_p, exp_t60, exp_sti in PLAYGROUND_PRESETS:
        st_p = evaluate_a05_state(alpha_p, DEFAULT_P, planted_defect=planted_defect)
        preset_summary[preset_id] = {"alpha": _js_to_fixed(alpha_p, 2), "t60_s": st_p["t60_str"], "sti": st_p["sti_str"]}
        if st_p["t60_str"] != exp_t60 or st_p["sti_str"] != exp_sti:
            errs.append(
                f"playground preset {preset_id} (alpha={alpha_p}) mismatch: "
                f"got ({st_p['t60_str']}, {st_p['sti_str']}) vs ({exp_t60}, {exp_sti})"
            )

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.05",
        "model_scope": "explanatory_room_acoustics_and_1d_phase_grating_model_not_for_design",
        "surrogate_limitation": "linear_sti_surrogate_is_monotonic_in_t60_and_omits_noise_and_overdead_attenuation",
        "default_summary": {
            "volume_m3": ROOM_VOLUME_M3,
            "area_m2": ROOM_AREA_M2,
            "alpha_bar": DEFAULT_ALPHA,
            "p_qrd": DEFAULT_P,
            "t60_eyring_s": round(d0["t60_eyring_s"], 6),
            "t60_sabine_s": round(d0["t60_sabine_s"], 6),
            "sti_surrogate": round(d0["sti_surrogate"], 4),
            "c50_surrogate_db": round(d0["c50_surrogate_db"], 4),
            "composite_extinguished_spatial_orders": composite_zero_summary,
            "playground_presets": preset_summary,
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
