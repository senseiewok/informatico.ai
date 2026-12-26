#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standalone deterministic verifier for Cross-Scale Essay ES.24 (capillary-wicking-kelvin-hysteresis-sieve).

Pure Python standard library, zero network calls, `-O`-safe fail-closed assertions.
Checks:
  1. Gate 1: Rational Young-Laplace capillary pressure & Jurin rise scaling Delta_P/Delta_P_0 = cos(theta)/rho_r
     (unit baseline, 1/2 -> 2x, 1/4 -> 4x, partial wetting cos=1/2 -> 2x, hydrophobic cos=-1/2 -> -2x barrier)
     and two-bubble soap-film inversion (r_1 = 1 vs r_2 = 2 -> 2/1 pressure ratio).
     Planted defect (gate1): omits 1/r curvature scaling.
  2. Gate 2: Wetting-only (cos > 0) Lucas-Washburn early imbibition L^2/L_0^2 = cos(theta)*rho_r*(t/t_0)
     (quarter-radius 4x pull yet 1/4 squared distance = 1/2 speed and 4x arrival time), underflow-safe
     z-variable gravity inversion tau = z + expm1(-z) cross-checked on tau in {0.10, 0.50, 1.00, 2.188620, 4.00}
     against smooth Simpson quadrature of dtau/du = u/(1-u) and anchored RK4 (u_0 = 0.05) on du/dtau = (1-u)/u,
     plus bracketed transcendental crossover root t_tilde* = 2.188620 (h*/h_0 = 0.95696) and race benchmarks
     up to t_tilde = 200 for rho_w = 1 vs rho_n = 1/4.
     Planted defect (gate2): substitutes naive 1/r pressure-driven speed scaling.
  3. Gate 3: Open-ended smooth-cylinder Cohan hysteresis RH_evap = RH_cond^2 across {9/10, 4/5, 3/5, 1/2},
     exact maximum gap 1/4 at RH_cond = 1/2, and continuum water Kelvin length r_K = 1.0782 nm at 293.15 K.
     Planted defect (gate3): reversible RH_evap = RH_cond (zero hysteresis).
  4. Bilingual EN / es-MX prose & table numeric parity, zero es-MX decimal commas, and 13 cached DOIs.
  5. Pure Lean 4 Prelude companion CapillaryKelvinSieve.lean (>= 16 theorems, 0 imports, 0 sorry/axiom).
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

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e24_capillary_wicking_kelvin_hysteresis_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    audit_lean_companion,
    evaluate_cohan_hysteresis,
    evaluate_two_bubble_inversion,
    evaluate_washburn_zero_gravity,
    evaluate_young_laplace_jurin,
    extract_number_tokens,
    find_wide_narrow_crossover,
    integrate_tau_simpson,
    integrate_u_rk4_anchored,
    solve_washburn_gravity_u,
    washburn_gravity_tau,
    water_kelvin_length_nm,
)

_ES_DECIMAL_COMMA_RE = re.compile(r"\d,\d")


def _require(cond: bool, msg: str) -> None:
    """Fail-closed check that survives `python -O` (never stripped like bare `assert`)."""
    if not cond:
        raise AssertionError(msg)


def _check_bilingual_parity() -> dict[str, int]:
    """Verify EN/es-MX numeric token parity across all essay prose/tables/sidenotes and zero es-MX decimal commas."""
    checked_blocks = 0

    def _pair(en_txt: str, es_txt: str, ctx: str) -> None:
        nonlocal checked_blocks
        en_toks = extract_number_tokens(en_txt)
        es_toks = extract_number_tokens(es_txt)
        _require(en_toks == es_toks, f"Bilingual numeric drift in {ctx}: {en_toks} != {es_toks}")
        _require(_ES_DECIMAL_COMMA_RE.search(es_txt) is None, f"es-MX decimal comma in {ctx}")
        checked_blocks += 1

    _pair(str(ESSAY["standfirst_en"]), str(ESSAY["standfirst_es"]), "standfirst")
    _pair(str(ESSAY["plate_caption_en"]), str(ESSAY["plate_caption_es"]), "plate_caption")
    _pair(str(ESSAY["boundary_en"]), str(ESSAY["boundary_es"]), "boundary")
    _pair(str(ESSAY["ai_line_en"]), str(ESSAY["ai_line_es"]), "ai_line")
    pred = ESSAY["predict"]
    _pair(pred["question_en"], pred["question_es"], "predict.question")
    _pair(pred["explain_en"], pred["explain_es"], "predict.explain")
    for ch in pred["choices"]:
        _pair(ch["en"], ch["es"], f"predict.choice.{ch['id']}")

    for sec in ESSAY["sections"]:
        _pair(sec["h2_en"], sec["h2_es"], f"section.{sec['id']}.h2")
        for blk in sec["blocks"]:
            btype = blk["type"]
            if btype == "p":
                _pair(blk["en"], blk["es"], f"section.{sec['id']}.p")
            elif btype in ("bridge", "analogy"):
                for pe, ps in blk["paras"]:
                    _pair(pe, ps, f"section.{sec['id']}.{btype}")
            elif btype == "equation":
                _pair(blk["note_en"], blk["note_es"], f"section.{sec['id']}.equation")
            elif btype == "table":
                _pair(blk["caption_en"], blk["caption_es"], f"section.{sec['id']}.table.caption")
                _pair(" ".join(blk["headers_en"]), " ".join(blk["headers_es"]), f"section.{sec['id']}.table.headers")
                for row in blk["rows"]:
                    en_row = " ".join(c[0] if isinstance(c, (tuple, list)) else str(c) for c in row)
                    es_row = " ".join(c[1] if isinstance(c, (tuple, list)) else str(c) for c in row)
                    _pair(en_row, es_row, f"section.{sec['id']}.table.row")
    for sn in ESSAY["sidenotes"]:
        _pair(sn["en"], sn["es"], f"sidenote.{sn['label_en']}")
    return {"checked_blocks": checked_blocks}


def _check_cached_dois() -> int:
    cache_path = ROOT / "data" / "folio-citations.cache.json"
    _require(cache_path.is_file(), f"Missing citation cache: {cache_path}")
    cache = json.loads(cache_path.read_text(encoding="utf-8"))
    sources = ESSAY["sources"]
    _require(len(sources) >= 13, f"Expected >= 13 primary sources, got {len(sources)}")
    for src in sources:
        key = f"doi:{src['doi'].lower()}"
        rec = cache.get(key)
        _require(bool(rec and rec.get("found")), f"Source {src['id']} ({key}) missing from offline DOI cache")
        fa = (rec.get("first_author") or "").lower()
        if fa:
            _require(fa in src["citation"].lower(), f"Source {src['id']} citation omits cached first_author {fa!r}")
        if rec.get("year") is not None:
            _require(int(rec["year"]) == int(src["year"]), f"Source {src['id']} year mismatch: {src['year']} != {rec['year']}")
    return len(sources)


def run_verification(
    planted_defect: bool = False,
    require_lean: bool = False,
    defect_gate: str = "all",
) -> dict[str, object]:
    if defect_gate not in ("all", "gate1", "gate2", "gate3"):
        raise ValueError("defect_gate must be one of: all, gate1, gate2, gate3")
    t0 = time.perf_counter()
    d1 = planted_defect and defect_gate in ("all", "gate1")
    d2 = planted_defect and defect_gate in ("all", "gate2")
    d3 = planted_defect and defect_gate in ("all", "gate3")

    # 1. Gate 1: Young-Laplace capillary pressure, Jurin height & two-bubble inversion
    g1_unit = evaluate_young_laplace_jurin(1, 1, planted_defect=d1)
    g1_half = evaluate_young_laplace_jurin(Fraction(1, 2), 1, planted_defect=d1)
    g1_qtr = evaluate_young_laplace_jurin(Fraction(1, 4), 1, planted_defect=d1)
    g1_part = evaluate_young_laplace_jurin(Fraction(1, 4), Fraction(1, 2), planted_defect=d1)
    g1_hyd = evaluate_young_laplace_jurin(Fraction(1, 4), Fraction(-1, 2), planted_defect=d1)
    bub = evaluate_two_bubble_inversion(1, 2)
    _require(g1_unit["pressure_ratio_exact"] == "1/1", "Gate 1 unit baseline mismatch")
    _require(g1_half["pressure_ratio_exact"] == "2/1", "Gate 1 half-radius mismatch")
    _require(g1_qtr["pressure_ratio_exact"] == "4/1", "Gate 1 quarter-radius mismatch")
    _require(g1_part["pressure_ratio_exact"] == "2/1", "Gate 1 partial-wetting mismatch")
    _require(g1_hyd["pressure_ratio_exact"] == "-2/1" and bool(g1_hyd["hydrophobic_barrier"]), "Gate 1 hydrophobic mismatch")
    _require(bub["pressure_ratio_1_over_2_exact"] == "2/1" and bool(bub["small_drains_into_large"]), "Two-bubble inversion mismatch")
    _require(bool(g1_qtr["exceeds_unit_pull"]) and abs(float(g1_qtr["reported_pressure_ratio"]) - 4.0) < 1e-12,
             "gate1_young_laplace failed: 1/r curvature pull dropped")

    # 2. Gate 2: Lucas-Washburn paradox + 3-solver gravity-restrained race & crossover
    w_qtr = evaluate_washburn_zero_gravity(Fraction(1, 4), 1, 1, planted_defect=d2)
    _require(w_qtr["l2_ratio_exact"] == "1/4" and abs(float(w_qtr["l_ratio"]) - 0.5) < 1e-12, "Gate 2 quarter-radius L^2 mismatch")
    _require(w_qtr["arrive_time_exact"] == "4/1" and w_qtr["equilibrium_pull_exact"] == "4/1", "Gate 2 arrival/pull mismatch")
    _require(bool(w_qtr["narrow_slower_than_unit"]) and abs(float(w_qtr["reported_l2_ratio"]) - 0.25) < 1e-12,
             "gate2_washburn_paradox failed: naive 1/r speed defect predicted narrow pore wicks faster")

    # Cross-check z-variable inversion against smooth Simpson dtau/du and anchored RK4
    for tau_chk in (0.10, 0.50, 1.00, 2.18861979, 4.00):
        u_inv = solve_washburn_gravity_u(tau_chk)
        tau_back = washburn_gravity_tau(u_inv)
        tau_simp = integrate_tau_simpson(u_inv, steps=4000)
        u_rk4 = integrate_u_rk4_anchored(tau_chk, u_start=0.05, steps=4000)
        _require(abs(tau_back - tau_chk) < 1e-12, f"Closed-form tau round-trip drift at tau={tau_chk}")
        _require(abs(tau_simp - tau_chk) < 1e-6, f"Smooth Simpson dtau/du drift at tau={tau_chk}")
        _require(abs(u_rk4 - u_inv) < 1e-7, f"Anchored RK4 drift at tau={tau_chk}")

    # Wide (rho=1) vs narrow (rho=1/4) race benchmarks & bracketed crossover
    cross = find_wide_narrow_crossover(0.25)
    _require(abs(cross["t_cross"] - 2.18861979) < 1e-6, f"Crossover t_cross drift: {cross['t_cross']}")
    _require(abs(cross["h_cross"] - 0.95695795) < 1e-6, f"Crossover h_cross drift: {cross['h_cross']}")
    _require(cross["residual"] < 1e-12, f"Crossover residual too large: {cross['residual']}")

    expected_race = (
        (0.10, 0.3832, 0.2195),
        (0.50, 0.6983, 0.4794),
        (1.00, 0.8414, 0.6661),
        (4.00, 0.9932, 1.2527),
        (10.00, 1.0000, 1.8403),
        (50.00, 1.0000, 3.1712),
        (200.00, 1.0000, 3.9343),
    )
    for t_val, hw_exp, hn_exp in expected_race:
        hw = solve_washburn_gravity_u(t_val)
        hn = 4.0 * solve_washburn_gravity_u(t_val / 64.0)
        _require(abs(hw - hw_exp) < 1e-4, f"Wide pore h_w({t_val}) mismatch: {hw} vs {hw_exp}")
        _require(abs(hn - hn_exp) < 1e-4, f"Narrow pore h_n({t_val}) mismatch: {hn} vs {hn_exp}")

    # 3. Gate 3: Kelvin continuum water length & Cohan open-cylinder hysteresis
    rk_nm = water_kelvin_length_nm()
    _require(abs(rk_nm - 1.078238) < 1e-4, f"Water Kelvin length mismatch: {rk_nm}")
    expected_cohan = (
        (Fraction(9, 10), "81/100", "9/100", 5.12),
        (Fraction(4, 5), "16/25", "4/25", 2.42),
        (Fraction(3, 5), "9/25", "6/25", 1.06),
        (Fraction(1, 2), "1/4", "1/4", 0.78),
    )
    for x_val, evap_exp, gap_exp, r_nm_exp in expected_cohan:
        c_res = evaluate_cohan_hysteresis(x_val, planted_defect=d3)
        _require(c_res["rh_evap_exact"] == evap_exp, f"Cohan RH_evap({x_val}) mismatch")
        _require(c_res["gap_exact"] == gap_exp, f"Cohan gap({x_val}) mismatch")
        _require(abs(float(c_res["continuum_r_nm_293k"]) - r_nm_exp) < 0.01, f"Continuum r_nm({x_val}) mismatch")
        _require(bool(c_res["has_hysteresis_gap"]) and abs(float(c_res["reported_gap"]) - float(c_res["gap"])) < 1e-12,
                 "gate3_cohan_hysteresis failed: reversible defect erased squared hysteresis gap")

    # 4. Bilingual parity & cached DOIs
    bilingual = _check_bilingual_parity()
    doi_count = _check_cached_dois()

    # 5. Lean 4 companion
    lean_path = Path(__file__).resolve().parent / "CapillaryKelvinSieve.lean"
    lean_info = audit_lean_companion(lean_path, require_lean=require_lean)

    return {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "gate1_quarter_pull": g1_qtr["pressure_ratio_exact"],
        "gate2_quarter_l2": w_qtr["l2_ratio_exact"],
        "gate2_crossover_t": round(cross["t_cross"], 6),
        "gate2_crossover_h": round(cross["h_cross"], 6),
        "gate3_cohan_80_evap": "16/25",
        "gate3_water_rk_nm": round(rk_nm, 4),
        "cached_dois": doi_count,
        "bilingual_blocks": bilingual["checked_blocks"],
        "lean_theorems": lean_info["public_theorem_count"],
        "lean_compiled": lean_info["compiled"],
        "elapsed_seconds": round(time.perf_counter() - t0, 4),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify Cross-Scale Essay ES.24 (capillary-wicking-kelvin-hysteresis-sieve).")
    ap.add_argument("--planted-defect", action="store_true", help="Inject planted defects and fail closed.")
    ap.add_argument(
        "--defect-gate",
        choices=("all", "gate1", "gate2", "gate3"),
        default="all",
        help="Select which gate receives a planted defect.",
    )
    ap.add_argument("--require-lean", action="store_true", help="Fail if `lean` executable is not available.")
    args = ap.parse_args(argv)
    try:
        report = run_verification(
            planted_defect=args.planted_defect,
            require_lean=args.require_lean,
            defect_gate=args.defect_gate,
        )
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
