#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standalone deterministic verifier for Cross-Scale Essay ES.19 (buckling-imperfection-snap-through-sieve).

Pure Python standard library, zero network calls, `-O`-safe fail-closed assertions.
Checks:
  1. Gate 1: Rational Euler inverse-square slenderness, exact 16x boundary span (K=1/2 vs K=2),
     and empirical Rankine-Gordon harmonic bound P_RG = P_y*P_E/(P_y+P_E) with 2x crossover trap.
  2. Gate 2: Exact rational Koiter symmetric (2/3-power) and asymmetric (1/2-power, softening xi > 0)
     imperfection knockdowns, cross-checked to < 1e-12 against an independent 2D fold-system Newton
     solver {V'=0, V''=0} and bracketed closed-form/bisection solver, plus xi < 0 guard.
  3. Gate 3: Shallow two-bar von Mises truss cubic equilibrium q(u) = u(u-1)(u-2), stiffness sign
     flip (u=1/3 vs u=1/2), exact algebraic limit u_* = 1 - 1/sqrt(3), q_snap = 2/(3*sqrt(3)),
     landing u_land = 1 + 2/sqrt(3), direct potential energy release DeltaPi = 2/3 + 1/12 = 3/4,
     independent midpoint quadrature check, and unapproximated cancellation-free finite-angle Biot
     truss convergence across theta_0 in {1e-5, 0.05, 0.10, 0.20, 0.40} verified by golden-section search.
  4. Bilingual EN / es-MX prose & table numeric parity, zero es-MX decimal commas, and 10 cached DOIs.
  5. Pure Lean 4 Prelude companion BucklingSnapSieve.lean (>= 14 theorems, 0 imports, 0 sorry/axiom).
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

from folios.essays.e19_buckling_imperfection_snap_through_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    audit_lean_companion,
    evaluate_euler_rankine_column,
    evaluate_finite_angle_truss_peak,
    evaluate_koiter_asymmetric_param,
    evaluate_koiter_symmetric_param,
    evaluate_shallow_arch_point,
    evaluate_shallow_arch_snap_summary,
    extract_number_tokens,
    finite_angle_truss_load,
    solve_koiter_fold_2d_newton,
    solve_koiter_fold_closed_form,
    solve_shallow_arch_quadrature_and_newton,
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

    _pair(ESSAY["standfirst_en"], ESSAY["standfirst_es"], "standfirst")
    _pair(ESSAY["plate_caption_en"], ESSAY["plate_caption_es"], "plate_caption")
    _pair(ESSAY["ai_line_en"], ESSAY["ai_line_es"], "ai_line")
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
    _require(len(sources) >= 10, f"Expected >= 10 primary sources, got {len(sources)}")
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

    # 1. Gate 1: Euler inverse-square slenderness, 16x boundary span & empirical Rankine-Gordon
    g1_clamped = evaluate_euler_rankine_column(Fraction(1, 2), 1, planted_defect=d1)
    g1_pinned = evaluate_euler_rankine_column(1, 1, planted_defect=d1)
    g1_doubled = evaluate_euler_rankine_column(1, 2, planted_defect=d1)
    g1_cant = evaluate_euler_rankine_column(2, 1, planted_defect=d1)
    g1_cant2 = evaluate_euler_rankine_column(2, 2, planted_defect=d1)

    _require(g1_clamped["p_euler_exact"] == "4/1" and g1_clamped["p_rg_exact"] == "4/5", "Clamped K=1/2 mismatch")
    _require(g1_pinned["p_euler_exact"] == "1/1" and g1_pinned["p_rg_exact"] == "1/2", "Pinned K=1 crossover mismatch")
    _require(
        g1_pinned["floor_pass"] is False,
        "gate1_pinned_crossover false-passed P >= 0.60 floor: naive min(1,1)=1.0 passed while P_RG=1/2=0.50",
    )
    _require(g1_doubled["p_euler_exact"] == "1/4" and g1_doubled["p_rg_exact"] == "1/5", "Doubled 2L mismatch")
    _require(g1_cant["p_euler_exact"] == "1/4" and g1_cant["p_rg_exact"] == "1/5", "Cantilever K=2 mismatch")
    _require(g1_cant2["p_euler_exact"] == "1/16" and g1_cant2["p_rg_exact"] == "1/17", "Doubled cantilever mismatch")
    _require(abs(float(g1_clamped["p_euler"]) / float(g1_cant["p_euler"]) - 16.0) < 1e-12, "16x boundary span failed")

    # 2. Gate 2: Koiter symmetric (2/3-power) and asymmetric (1/2-power, xi > 0) knockdowns + 2D Newton parity
    sym_1_6 = evaluate_koiter_symmetric_param(Fraction(1, 6), 1, planted_defect=d2)
    sym_1_4 = evaluate_koiter_symmetric_param(Fraction(1, 4), 1, planted_defect=d2)
    sym_1_3 = evaluate_koiter_symmetric_param(Fraction(1, 3), 1, planted_defect=d2)
    sym_1_2 = evaluate_koiter_symmetric_param(Fraction(1, 2), 1, planted_defect=d2)
    asym_1_10 = evaluate_koiter_asymmetric_param(Fraction(1, 10), 1, planted_defect=d2)
    asym_1_4 = evaluate_koiter_asymmetric_param(Fraction(1, 4), 1, planted_defect=d2)

    _require(sym_1_6["lam_c_exact"] == "11/12" and sym_1_6["xi_exact"] == "1/99", "Sym w=1/6 mismatch")
    _require(sym_1_4["lam_c_exact"] == "13/16" and sym_1_4["xi_exact"] == "1/26", "Sym w=1/4 mismatch")
    _require(
        sym_1_4["floor_pass"] is False,
        "gate2_koiter_sym_1_4 false-passed lam >= 0.90 floor: naive linear 1-xi~0.9615 passed while lam_c=13/16=0.8125",
    )
    _require(sym_1_3["lam_c_exact"] == "2/3" and sym_1_3["xi_exact"] == "1/9", "Sym w=1/3 mismatch")
    _require(sym_1_2["lam_c_exact"] == "1/4" and sym_1_2["xi_exact"] == "1/1", "Sym w=1/2 mismatch")
    _require(asym_1_10["lam_c_exact"] == "4/5" and asym_1_10["xi_exact"] == "1/80", "Asym w=1/10 mismatch")
    _require(asym_1_10["loss_over_linear_exact"] == "16/1", "Asym 16x linear ratio mismatch")
    _require(asym_1_4["lam_c_exact"] == "1/2" and asym_1_4["xi_exact"] == "1/8", "Asym w=1/4 mismatch")

    # Cross-check all 6 Table 2 rows against independent 2D fold Newton AND bracketed closed-form/bisection (< 1e-12)
    koiter_cases = [
        ("symmetric", 1.0 / 99.0, 11.0 / 12.0, 1.0 / 6.0),
        ("symmetric", 1.0 / 26.0, 13.0 / 16.0, 1.0 / 4.0),
        ("symmetric", 1.0 / 9.0, 2.0 / 3.0, 1.0 / 3.0),
        ("symmetric", 1.0, 1.0 / 4.0, 1.0 / 2.0),
        ("asymmetric", 1.0 / 80.0, 4.0 / 5.0, 1.0 / 10.0),
        ("asymmetric", 1.0 / 8.0, 1.0 / 2.0, 1.0 / 4.0),
    ]
    for kind, xi_v, lam_exp, wc_exp in koiter_cases:
        n2d = solve_koiter_fold_2d_newton(kind, xi_v, 1.0)
        cf = solve_koiter_fold_closed_form(kind, xi_v, 1.0)
        _require(abs(n2d["lam_c"] - lam_exp) < 1e-12, f"2D Newton lam_c drift for {kind} xi={xi_v}: {n2d}")
        _require(abs(n2d["w_c"] - wc_exp) < 1e-12, f"2D Newton w_c drift for {kind} xi={xi_v}: {n2d}")
        _require(abs(cf - lam_exp) < 1e-12, f"Closed-form/bisection lam_c drift for {kind} xi={xi_v}: {cf}")

    # 3. Gate 3: Shallow two-bar von Mises truss + quadrature + cancellation-free finite-angle Biot truss
    pt_third = evaluate_shallow_arch_point(Fraction(1, 3))
    pt_half = evaluate_shallow_arch_point(Fraction(1, 2))
    pt_flat = evaluate_shallow_arch_point(1)
    _require(pt_third["q_exact"] == "10/27" and pt_third["stiffness_exact"] == "1/3" and pt_third["stable"] is True, "u=1/3 mismatch")
    _require(pt_half["q_exact"] == "3/8" and pt_half["stiffness_exact"] == "-1/4" and pt_half["stable"] is False, "u=1/2 mismatch")
    _require(pt_flat["q_exact"] == "0/1" and pt_flat["energy_exact"] == "1/4", "u=1 barrier mismatch")

    snap = evaluate_shallow_arch_snap_summary(Fraction(2, 5), planted_defect=d3)
    _require(snap["delta_pi_exact"] == "3/4" and snap["q_snap_sq_exact"] == "4/27", "Shallow snap exact mismatch")
    _require(
        snap["reported_stable"] is False,
        "gate3_snap_q040 false-passed stability: naive linear q_lin(1)=2.0 cleared q=0.40 while q_snap~0.3849",
    )

    num_arch = solve_shallow_arch_quadrature_and_newton()
    _require(abs(num_arch["u_star"] - float(snap["u_star"])) < 1e-12, "Newton u_* drift")
    _require(abs(num_arch["q_snap"] - float(snap["q_snap"])) < 1e-12, "Newton q_snap drift")
    _require(abs(num_arch["u_land"] - float(snap["u_land"])) < 1e-12, "Newton u_land drift")
    _require(abs(num_arch["delta_pi_direct"] - 0.75) < 1e-12, "Direct potential DeltaPi drift")
    _require(abs(num_arch["delta_pi_midpoint"] - 0.75) < 1e-6, "Midpoint Riemann DeltaPi drift")

    # Cancellation-free finite-angle Biot truss convergence & printed Table 3 values
    tiny = evaluate_finite_angle_truss_peak(1e-5)
    _require(abs(tiny["q_max_exact"] - float(snap["q_snap"])) < 1e-10, f"Small-theta0 convergence failed: {tiny}")
    _require(abs(finite_angle_truss_load(0.5, 1e-5) - 0.375) < 1e-10, "Cancellation-free evaluation at theta0=1e-5 failed")

    table3_expected = [
        (0.05, 0.42289, 0.38394, -0.25),
        (0.10, 0.42361, 0.38109, -0.99),
        (0.20, 0.42643, 0.37006, -3.85),
        (0.40, 0.43699, 0.33140, -13.90),
    ]
    for th, u_exp, q_exp, pct_exp in table3_expected:
        pk = evaluate_finite_angle_truss_peak(th)
        _require(abs(pk["q_max_exact"] - pk["q_max_golden"]) < 1e-12, f"Closed-form vs golden-section q_max drift at theta0={th}")
        _require(abs(pk["q_max_exact"] - pk["q_eval_at_u_star"]) < 1e-12, f"Peak self-consistency drift at theta0={th}")
        _require(abs(pk["u_star_exact"] - u_exp) < 1e-5, f"Table 3 u_* mismatch at theta0={th}: {pk['u_star_exact']}")
        _require(abs(pk["q_max_exact"] - q_exp) < 1e-5, f"Table 3 q_max mismatch at theta0={th}: {pk['q_max_exact']}")
        _require(abs(pk["rel_shift_pct"] - pct_exp) < 0.01, f"Table 3 shift % mismatch at theta0={th}: {pk['rel_shift_pct']}")

    # Exercise all 3 planted-defect branches cleanly in non-defect runs so none can go stale
    if not planted_defect:
        _require(evaluate_euler_rankine_column(1, 1, planted_defect=True)["floor_pass"] is True, "Gate 1 defect branch inactive")
        _require(evaluate_koiter_symmetric_param(Fraction(1, 4), 1, planted_defect=True)["floor_pass"] is True, "Gate 2 defect branch inactive")
        _require(evaluate_shallow_arch_snap_summary(Fraction(2, 5), planted_defect=True)["reported_stable"] is True, "Gate 3 defect branch inactive")

    if IN_REPO:
        # 4. Bilingual parity & offline DOI cache
        parity = _check_bilingual_parity()
        doi_count = _check_cached_dois()

    # 5. Pure Lean 4 Prelude companion audit
    lean_path = Path(__file__).resolve().parent / "BucklingSnapSieve.lean"
    lean_audit = audit_lean_companion(lean_path)
    _require(int(lean_audit["theorem_count"]) == 14, f"Expected 14 public Lean theorems, got {lean_audit['theorem_count']}")
    if require_lean:
        _require(bool(lean_audit["compiled"]), "Lean 4 compiler required (--require-lean) but unavailable")

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "gate1_clamped_pe": g1_clamped["p_euler_exact"],
        "gate1_pinned_prg": g1_pinned["p_rg_exact"],
        "gate1_cantilever_pe": g1_cant["p_euler_exact"],
        "gate2_sym_1_4_lam": sym_1_4["lam_c_exact"],
        "gate2_asym_1_10_lam": asym_1_10["lam_c_exact"],
        "gate3_q_snap_sq": snap["q_snap_sq_exact"],
        "gate3_delta_pi": snap["delta_pi_exact"],
        "finite_angle_cases_verified": len(table3_expected) + 1,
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
    parser = argparse.ArgumentParser(description="Deterministic verifier for Informatico.ai Cross-Scale Essay ES.19.")
    parser.add_argument("--planted-defect", action="store_true", help="Activate planted-defect mode (must exit 1).")
    parser.add_argument(
        "--defect-gate",
        choices=("all", "gate1", "gate2", "gate3"),
        default="all",
        help="Target gate when --planted-defect is active (default: all).",
    )
    parser.add_argument("--require-lean", action="store_true", help="Fail closed if the Lean 4 compiler is absent.")
    args = parser.parse_args(argv)
    try:
        report = run_verification(
            planted_defect=args.planted_defect,
            require_lean=args.require_lean,
            defect_gate=args.defect_gate,
        )
    except AssertionError as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
