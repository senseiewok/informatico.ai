#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standalone deterministic verifier for Cross-Scale Essay ES.16 (damping-paradox-resonance-sieve).

Pure Python standard library, zero network calls, `-O`-safe fail-closed assertions.
Checks:
  1. Rational 1-DOF Kelvin–Voigt base transmissibility T^2(r, zeta), r = sqrt(2) crossover,
     high-frequency damping sign reversal (r = 3: 34/1609 vs. 37/100, 17.51x power jump), and
     independent RK4 transient quadrature cross-check.
  2. Rational single-port critical coupling A(gamma_i, gamma_r) = 4*gamma_i*gamma_r / (gamma_i + gamma_r)^2,
     overdamped reflection (9, 1) -> A = 9/25, swap symmetry with reflection phase flip (+/- 4/5).
  3. 2-DOF Den Hartog tuned absorber (f = 1 / (1 + mu), mu = 1/10): fixed-point invariance
     H_1^2(r_P) = H_1^2(r_Q) = 21 across damping values, split undamped pole interleaving,
     independent 2x2 complex linear solver, and 4-state RK4 transient cross-check at zeta_2 = 0.20.
  4. Bilingual EN / es-MX prose & table numeric parity, zero es-MX decimal commas, and 10 cached DOIs.
  5. Pure Lean 4 Prelude companion DampingResonanceSieve.lean (>= 12 theorems, 0 imports, 0 sorry/axiom).
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import sys
import time

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no article text to compare with
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e16_damping_paradox_resonance_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    audit_lean_companion,
    evaluate_critical_coupling,
    evaluate_den_hartog_absorber,
    evaluate_transmissibility,
    extract_number_tokens,
    solve_1dof_transmissibility_rk4,
    solve_2dof_absorber_rk4,
    solve_2dof_complex_linear,
)

_ES_DECIMAL_COMMA_RE = re.compile(r"\d,\d")


def _require(cond: bool, msg: str) -> None:
    """Fail-closed check that survives `python -O` (never stripped like bare `assert`)."""
    if not cond:
        raise AssertionError(msg)


def _check_bilingual_parity() -> dict[str, int]:
    """Verify EN/es-MX numeric token parity across sections/tables/sidenotes and zero es-MX decimal commas."""
    checked_blocks = 0
    for sec in ESSAY["sections"]:
        for blk in sec["blocks"]:
            btype = blk["type"]
            if btype == "p":
                en_toks = extract_number_tokens(blk["en"])
                es_toks = extract_number_tokens(blk["es"])
                _require(en_toks == es_toks, f"Bilingual numeric drift in section {sec['id']}: {en_toks} != {es_toks}")
                _require(_ES_DECIMAL_COMMA_RE.search(blk["es"]) is None, f"es-MX decimal comma in {sec['id']}")
                checked_blocks += 1
            elif btype in ("bridge", "analogy"):
                for pe, ps in blk["paras"]:
                    en_toks = extract_number_tokens(pe)
                    es_toks = extract_number_tokens(ps)
                    _require(en_toks == es_toks, f"Bilingual numeric drift in {btype}: {en_toks} != {es_toks}")
                    _require(_ES_DECIMAL_COMMA_RE.search(ps) is None, f"es-MX decimal comma in {btype}")
                    checked_blocks += 1
            elif btype == "equation":
                en_toks = extract_number_tokens(blk["note_en"])
                es_toks = extract_number_tokens(blk["note_es"])
                _require(en_toks == es_toks, f"Bilingual numeric drift in equation note: {en_toks} != {es_toks}")
                _require(_ES_DECIMAL_COMMA_RE.search(blk["note_es"]) is None, "es-MX decimal comma in equation note")
                checked_blocks += 1
            elif btype == "table":
                for row in blk["rows"]:
                    en_row = " ".join(c[0] if isinstance(c, (tuple, list)) else str(c) for c in row)
                    es_row = " ".join(c[1] if isinstance(c, (tuple, list)) else str(c) for c in row)
                    en_toks = extract_number_tokens(en_row)
                    es_toks = extract_number_tokens(es_row)
                    _require(en_toks == es_toks, f"Bilingual table numeric drift: {en_toks} != {es_toks}")
                    _require(_ES_DECIMAL_COMMA_RE.search(es_row) is None, f"es-MX decimal comma in table row: {es_row}")
                    checked_blocks += 1
    for sn in ESSAY["sidenotes"]:
        en_toks = extract_number_tokens(sn["en"])
        es_toks = extract_number_tokens(sn["es"])
        _require(en_toks == es_toks, f"Bilingual sidenote numeric drift: {en_toks} != {es_toks}")
        _require(_ES_DECIMAL_COMMA_RE.search(sn["es"]) is None, f"es-MX decimal comma in sidenote: {sn['label_es']}")
        checked_blocks += 1
    return {"checked_blocks": checked_blocks}


def _check_cached_dois() -> int:
    cache_path = ROOT / "data" / "folio-citations.cache.json"
    _require(cache_path.is_file(), f"Missing citation cache: {cache_path}")
    cache = json.loads(cache_path.read_text(encoding="utf-8"))
    sources = ESSAY["sources"]
    _require(len(sources) >= 10, f"Expected >= 10 primary sources, got {len(sources)}")
    for src in sources:
        key = f"doi:{src['doi'].lower()}"
        rec = cache.get(key)
        _require(bool(rec and rec.get("found")), f"Source {src['id']} ({key}) missing from offline DOI cache")
        fa = (rec.get("first_author") or "").lower()
        if fa:
            _require(fa in src["citation"].lower(), f"Source {src['id']} citation omits cached first_author {fa!r}")
    return len(sources)


def run_verification(planted_defect: bool = False) -> dict[str, object]:
    t0 = time.perf_counter()

    # 1. 1-DOF Kelvin–Voigt base transmissibility crossover & high-frequency penalty
    t_res_light = evaluate_transmissibility(1, Fraction(1, 10), planted_defect=planted_defect)
    t_res_crit = evaluate_transmissibility(1, 1, planted_defect=planted_defect)
    t_r3_light = evaluate_transmissibility(3, Fraction(1, 10), planted_defect=planted_defect)
    t_r3_crit = evaluate_transmissibility(3, 1, planted_defect=planted_defect)

    _require(t_res_light["t_sq_exact"] == "26/1" and t_res_light["below_crossover"] is True, "r=1, zeta=0.1 mismatch")
    _require(t_res_crit["t_sq_exact"] == "5/4" and t_res_crit["below_crossover"] is True, "r=1, zeta=1 mismatch")
    _require(t_r3_light["t_sq_exact"] == "34/1609" and t_r3_light["isolation_pass"] is True, "r=3, zeta=0.1 mismatch")
    _require(t_r3_crit["t_sq_exact"] == "37/100" and t_r3_crit["dt_sq_dzeta_sq_sign"] == 1, "r=3, zeta=1 mismatch")
    _require(
        t_r3_crit["isolation_pass"] is False,
        "kv_r3_crit false-passed isolation ceiling: skyhook proxy reported 1/100 <= 1/4 while Kelvin-Voigt T^2 = 37/100 > 1/4",
    )
    power_ratio = Fraction(37, 100) / Fraction(34, 1609)
    _require(power_ratio == Fraction(59533, 3400) and power_ratio > 17, "r=3 power jump must equal 59533/3400 > 17")

    # Independent RK4 transient ODE cross-check for Gate 1
    rk_r3_light = solve_1dof_transmissibility_rk4(3.0, 0.1)
    rk_r3_crit = solve_1dof_transmissibility_rk4(3.0, 1.0)
    rk_r1_crit = solve_1dof_transmissibility_rk4(1.0, 1.0)
    _require(abs(rk_r3_light["t_amp_rk4"] - float(t_r3_light["t_amp"])) < 2e-4, f"RK4 drift at (3, 0.1): {rk_r3_light}")
    _require(abs(rk_r3_crit["t_amp_rk4"] - float(t_r3_crit["t_amp"])) < 2e-4, f"RK4 drift at (3, 1.0): {rk_r3_crit}")
    _require(abs(rk_r1_crit["t_amp_rk4"] - float(t_res_crit["t_amp"])) < 2e-4, f"RK4 drift at (1, 1.0): {rk_r1_crit}")

    # 2. Single-port critical coupling & overdamped reflection
    cc_match = evaluate_critical_coupling(1, 1, planted_defect=planted_defect)
    cc_over = evaluate_critical_coupling(9, 1, planted_defect=planted_defect)
    cc_under = evaluate_critical_coupling(1, 9, planted_defect=planted_defect)

    _require(cc_match["absorption_exact"] == "1/1" and cc_match["gamma_on_res_exact"] == "0/1", "Matched coupling mismatch")
    _require(cc_over["absorption_exact"] == "9/25" and cc_over["reflectance_exact"] == "16/25", "Overdamped (9,1) mismatch")
    _require(cc_over["gamma_on_res_exact"] == "-4/5" and cc_under["gamma_on_res_exact"] == "4/5", "Reflection phase flip mismatch")
    _require(cc_under["absorption_exact"] == cc_over["absorption_exact"], "Swap symmetry of A failed")
    _require(
        cc_over["absorption_pass"] is False,
        "cc_overdamped false-passed absorption floor: naive proxy reported 9/10 >= 3/4 while A = 9/25 < 3/4",
    )

    # 3. 2-DOF Den Hartog tuned absorber (mu = 1/10, f = 10/11): fixed-point invariance + complex + RK4
    mu = Fraction(1, 10)
    dh_ref = evaluate_den_hartog_absorber(mu, Fraction(10, 11), Fraction(1, 5), planted_defect=planted_defect)
    _require(dh_ref["fp_h1_sq_exact"] == "21/1", "Fixed-point H1^2 must equal 21 for mu=1/10")
    _require(dh_ref["zeta_opt_sq_exact"] == "3/88", "Optimal damping squared must equal 3/88 for mu=1/10")
    _require(
        float(dh_ref["lam_minus"]) < float(dh_ref["r_p_sq"]) < (10.0 / 11.0) < float(dh_ref["r_q_sq"]) < float(dh_ref["lam_plus"]),
        "Pole and fixed-point ordering failed",
    )
    _require(abs(float(dh_ref["reported_h1_sq"]) - float(dh_ref["h1_sq"])) < 1e-12, "Den Hartog planted defect active")

    # Verify fixed-point invariance via independent 2x2 complex linear solver across 5 damping values
    r_p = math.sqrt(float(dh_ref["r_p_sq"]))
    r_q = math.sqrt(float(dh_ref["r_q_sq"]))
    for z2 in (0.02, 0.10, 0.184637, 0.20, 2.0):
        cp = solve_2dof_complex_linear(0.1, r_p, z2)
        cq = solve_2dof_complex_linear(0.1, r_q, z2)
        _require(abs(cp["h1_sq_complex"] - 21.0) < 1e-9, f"Fixed point P drifted at zeta2={z2}: {cp}")
        _require(abs(cq["h1_sq_complex"] - 21.0) < 1e-9, f"Fixed point Q drifted at zeta2={z2}: {cq}")

    # Verify printed Table 2 values within tight tolerances (2026-11-22 Rule 4)
    z_opt = math.sqrt(3.0 / 88.0)
    r_lock = math.sqrt(10.0 / 11.0)
    c_opt_lock = solve_2dof_complex_linear(0.1, r_lock, z_opt)
    c_low_lock = solve_2dof_complex_linear(0.1, r_lock, 0.02)
    c_lock_peak = solve_2dof_complex_linear(0.1, r_lock, 2.0)
    c_mid_lock = solve_2dof_complex_linear(0.1, r_lock, 0.20)
    c_low_peak = max(
        solve_2dof_complex_linear(0.1, 0.5 + i / 2000.0, 0.02)["h1_amp_complex"]
        for i in range(2001)
    )
    c_opt_peak = max(
        solve_2dof_complex_linear(0.1, 0.5 + i / 2000.0, z_opt)["h1_amp_complex"]
        for i in range(2001)
    )
    _require(abs(c_low_lock["h1_amp_complex"] - 1.0844) < 5e-4, f"Table 2 z=0.02 r_lock drift: {c_low_lock}")
    _require(abs(c_low_peak - 28.04) < 0.05, f"Table 2 z=0.02 peak drift: {c_low_peak}")
    _require(abs(c_opt_lock["h1_amp_complex"] - 4.0000) < 1e-6, f"Table 2 z_opt r_lock drift: {c_opt_lock}")
    _require(abs(c_opt_peak - 4.5902) < 1e-3, f"Table 2 z_opt peak drift: {c_opt_peak}")
    _require(abs(c_mid_lock["h1_amp_complex"] - 4.3128) < 5e-4, f"Table 2 z=0.20 r_lock drift: {c_mid_lock}")
    _require(abs(c_lock_peak["h1_amp_complex"] - 41.9643) < 5e-4, f"Table 2 z=2.0 r_lock drift: {c_lock_peak}")
    _require(abs(c_mid_lock["h1_amp_complex"] - float(dh_ref["h1_amp"])) < 1e-10, "2x2 complex vs rational mismatch")

    # Independent 4-state RK4 transient cross-check at zeta2 = 0.20, r = r_P and r = sqrt(10/11)
    rk_2dof_p = solve_2dof_absorber_rk4(0.1, r_p, 0.20)
    rk_2dof_mid = solve_2dof_absorber_rk4(0.1, math.sqrt(10.0 / 11.0), 0.20)
    _require(abs(rk_2dof_p["h1_amp_rk4"] - math.sqrt(21.0)) < 5e-3, f"2-DOF RK4 drift at r_P: {rk_2dof_p}")
    _require(abs(rk_2dof_mid["h1_amp_rk4"] - c_mid_lock["h1_amp_complex"]) < 5e-3, f"2-DOF RK4 drift at r_lock: {rk_2dof_mid}")

    if IN_REPO:
        # 4. Bilingual parity & offline DOI cache
        parity = _check_bilingual_parity()
        doi_count = _check_cached_dois()

    # 5. Pure Lean 4 Prelude companion audit
    lean_path = Path(__file__).resolve().parent / "DampingResonanceSieve.lean"
    lean_audit = audit_lean_companion(lean_path)
    _require(int(lean_audit["theorem_count"]) >= 12, f"Expected >= 12 Lean theorems, got {lean_audit['theorem_count']}")

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "gate1_r3_light_t_sq": t_r3_light["t_sq_exact"],
        "gate1_r3_crit_t_sq": t_r3_crit["t_sq_exact"],
        "gate1_power_ratio": f"{power_ratio.numerator}/{power_ratio.denominator}",
        "gate1_rk4_r3_crit_amp": round(rk_r3_crit["t_amp_rk4"], 6),
        "gate2_overdamped_a": cc_over["absorption_exact"],
        "gate2_gamma_flip": [cc_over["gamma_on_res_exact"], cc_under["gamma_on_res_exact"]],
        "gate3_fp_h1_sq": dh_ref["fp_h1_sq_exact"],
        "gate3_rk4_r_p_amp": round(rk_2dof_p["h1_amp_rk4"], 6),
        "lean_theorems": lean_audit["theorem_count"],
        "lean_compiled": lean_audit["compiled"],
        "lean_version": lean_audit["lean_version"],
        "elapsed_seconds": round(time.perf_counter() - t0, 4),
    }
    if IN_REPO:
        out.update({
            "bilingual_blocks_checked": parity["checked_blocks"],
            "cached_dois": doi_count,
        })
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic verifier for Informatico.ai Cross-Scale Essay ES.16.")
    parser.add_argument("--planted-defect", action="store_true", help="Activate planted-defect mode (must exit 1).")
    args = parser.parse_args(argv)
    try:
        report = run_verification(planted_defect=args.planted_defect)
    except AssertionError as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
