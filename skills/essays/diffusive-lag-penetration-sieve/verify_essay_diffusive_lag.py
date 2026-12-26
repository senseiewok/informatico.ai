#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standalone deterministic verifier for Cross-Scale Essay ES.15 (diffusive-lag-penetration-sieve).

Pure Python standard library, zero network calls, `-O`-safe fail-closed assertions.
Checks:
  1. Rational 1D parabolic slab scaling t_L = L^2 / (6 D) vs. linear thickness proxy & Fourier series.
  2. Rational two-layer composite laminate time lag, layer-reversal invariance, strict super-additivity,
     and 9:1 stored-inventory asymmetry under unit boundary activity drop (Delta p = 1).
  3. Independent 1D activity-based Crank–Nicolson finite-volume transient PDE cross-check
     (Rannacher startup damping) matching t_L = 6 and M_eq = 9 vs. 1 directly from the PDE.
  4. Steady 1D reaction–diffusion Thiele penetration sieve (1/cosh(phi), tanh(phi)/phi, 4th-order
     Taylor rational upper bound) cross-checked against an independent 2nd-order ghost-point
     Thomas tridiagonal finite-difference solver.
  5. Bilingual EN / es-MX prose & table numeric parity, zero es-MX decimal commas, and offline DOI cache.
  6. Pure Lean 4 Prelude companion DiffusiveLagSieve.lean (>= 11 theorems, 0 imports, 0 sorry/axiom).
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

from folios.essays.e15_diffusive_lag_sieve import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    audit_lean_companion,
    evaluate_parabolic_slab,
    evaluate_thiele_sieve,
    evaluate_two_layer_laminate,
    extract_number_tokens,
    fourier_cumulative_flux,
    solve_laminate_crank_nicolson,
    solve_thiele_thomas_fd,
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

    # 1. Parabolic slab scaling vs. linear proxy + Fourier cumulative flux cross-check
    s_ref = evaluate_parabolic_slab(length=2, diffusivity=1, ref_length=2, t_req=Fraction(1, 4), planted_defect=planted_defect)
    s_half = evaluate_parabolic_slab(length=1, diffusivity=1, ref_length=2, t_req=Fraction(1, 4), planted_defect=planted_defect)
    s_qtr = evaluate_parabolic_slab(length=Fraction(1, 2), diffusivity=1, ref_length=2, t_req=Fraction(1, 4), planted_defect=planted_defect)
    s_dbl = evaluate_parabolic_slab(length=4, diffusivity=1, ref_length=2, t_req=Fraction(1, 4), planted_defect=planted_defect)

    _require(s_ref["t_lag_exact"] == "2/3" and s_ref["lag_pass"] is True, "Reference slab L=2 must yield t_L=2/3 and pass")
    _require(s_half["t_lag_exact"] == "1/6" and s_half["t_linear_exact"] == "1/3", "Half-thickness slab L=1 exact rational mismatch")
    _require(s_half["ratio_lin_to_lag_exact"] == "2/1", "Half-thickness linear/parabolic ratio must be 2/1")
    _require(
        s_half["lag_pass"] is False,
        "slab_half false-passed lag floor: linear thickness proxy reported 1/3 >= 1/4 while parabolic t_L = 1/6 < 1/4",
    )
    _require(s_qtr["t_lag_exact"] == "1/24" and s_qtr["ratio_lin_to_lag_exact"] == "4/1", "Quarter-thickness slab mismatch")
    _require(s_qtr["lag_pass"] is False, "slab_quarter must fail 1/4 lag floor")
    _require(s_dbl["t_lag_exact"] == "8/3" and s_dbl["lag_fraction_of_ref_exact"] == "4/1", "Double-thickness slab must scale 4x")

    q_at_lag = fourier_cumulative_flux(1.0 / 6.0)
    q_at_half = fourier_cumulative_flux(0.5)
    _require(abs(q_at_lag - 0.03904478) < 1e-5, f"Fourier Q(Fo=1/6) unexpected: {q_at_lag}")
    _require(abs(q_at_half - (0.5 - 1.0 / 6.0)) < 2e-3, f"Fourier Q(Fo=1/2) asymptotic deviation too large: {q_at_half}")

    # 2. Two-layer composite laminate: super-additive lag, reversal invariance & 9:1 stored-mass flip
    lam_sb = evaluate_two_layer_laminate(1, 9, 9, 1, planted_defect=planted_defect)
    lam_bs = evaluate_two_layer_laminate(9, 1, 1, 9, planted_defect=planted_defect)

    _require(lam_sb["r_tot_exact"] == "10/1" and lam_bs["r_tot_exact"] == "10/1", "Laminate total resistance must equal 10")
    _require(lam_sb["j_inf_exact"] == "1/10" and lam_bs["j_inf_exact"] == "1/10", "Laminate steady flux must equal 1/10")
    _require(lam_sb["t_naive_sum_exact"] == "3/1" and lam_sb["coupling_excess_exact"] == "3/1", "Naive lag sum and excess must both equal 3")
    _require(lam_sb["t_lag_exact"] == "6/1" and lam_bs["t_lag_exact"] == "6/1", "Composite lag must equal 6 in both orders")
    _require(abs(float(lam_sb["reported_lag"]) - 6.0) < 1e-12, "laminate_sb dropped coupling lag excess")
    _require(lam_sb["m_eq_exact"] == "9/1" and lam_bs["m_eq_exact"] == "1/1", "Stored mass must flip 9 vs. 1 on reversal")
    _require(lam_sb["m_ratio_exact"] == "9/1" and abs(float(lam_sb["reported_m_ratio"]) - 9.0) < 1e-12, "Stored mass 9:1 ratio mismatch")

    # 3. Independent activity-based Crank–Nicolson finite-volume transient PDE cross-check
    pde_sb = solve_laminate_crank_nicolson(1.0, 9.0, 9.0, 1.0, n_per_layer=32, t_end_mult=14.0, dt=0.05)
    pde_bs = solve_laminate_crank_nicolson(9.0, 1.0, 1.0, 9.0, n_per_layer=32, t_end_mult=14.0, dt=0.05)

    _require(abs(pde_sb["t_lag_pde"] - 6.0) < 0.02, f"Crank-Nicolson sponge->barrier t_L drift: {pde_sb['t_lag_pde']}")
    _require(abs(pde_bs["t_lag_pde"] - 6.0) < 0.02, f"Crank-Nicolson barrier->sponge t_L drift: {pde_bs['t_lag_pde']}")
    _require(abs(pde_sb["t_lag_pde"] - pde_bs["t_lag_pde"]) < 1e-3, "Crank-Nicolson reversal invariance failed")
    _require(abs(pde_sb["m_eq_pde"] - 9.0) < 1e-3, f"Crank-Nicolson sponge->barrier M_eq drift: {pde_sb['m_eq_pde']}")
    _require(abs(pde_bs["m_eq_pde"] - 1.0) < 1e-3, f"Crank-Nicolson barrier->sponge M_eq drift: {pde_bs['m_eq_pde']}")
    _require(abs(pde_sb["j_end_pde"] - 0.1) < 1e-4 and abs(pde_bs["j_end_pde"] - 0.1) < 1e-4, "Steady PDE flux drift")

    # 4. Reaction–diffusion Thiele sieve & independent 2nd-order ghost-point Thomas FD solver
    th0 = evaluate_thiele_sieve(0.0, planted_defect=planted_defect)
    th1 = evaluate_thiele_sieve(1.0, planted_defect=planted_defect)
    th2 = evaluate_thiele_sieve(2.0, planted_defect=planted_defect)
    th4 = evaluate_thiele_sieve(4.0, planted_defect=planted_defect)

    _require(th0["f_wall"] == 1.0 and th0["eta"] == 1.0 and th0["f_wall_taylor_upper"] == 1.0, "phi=0 unity mismatch")
    _require(abs(float(th1["f_wall"]) - 1.0 / math.cosh(1.0)) < 1e-12, "phi=1 cosh mismatch")
    _require(abs(float(th2["f_wall"]) - 1.0 / math.cosh(2.0)) < 1e-12, "phi=2 cosh mismatch")
    _require(float(th4["f_wall"]) < float(th4["f_wall_taylor_upper"]) < 0.10, "phi=4 screening bound mismatch")
    _require(th4["reaches_back_wall"] is False, "thiele_phi4 false-passed 0.10 back-wall survival floor")

    fd2 = solve_thiele_thomas_fd(2.0, n_intervals=400)
    fd4 = solve_thiele_thomas_fd(4.0, n_intervals=400)
    _require(abs(fd2["f_wall_fd"] - float(th2["f_wall"])) < 1e-5, f"Thomas FD phi=2 f_wall drift: {fd2['f_wall_fd']}")
    _require(abs(fd4["f_wall_fd"] - float(th4["f_wall"])) < 1e-5, f"Thomas FD phi=4 f_wall drift: {fd4['f_wall_fd']}")
    _require(abs(fd4["eta_fd"] - float(th4["eta"])) < 5e-5, f"Thomas FD phi=4 eta drift: {fd4['eta_fd']}")

    if IN_REPO:
        # 5. Bilingual parity & offline DOI cache
        bilingual = _check_bilingual_parity()
        doi_count = _check_cached_dois()

    # 6. Lean 4 Prelude companion audit
    lean_path = Path(__file__).resolve().parent / "DiffusiveLagSieve.lean"
    lean_audit = audit_lean_companion(lean_path)

    elapsed = round(time.perf_counter() - t0, 4)
    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "kernel_seconds": elapsed,
        "slab_half_lag": s_half["t_lag_exact"],
        "laminate_lag": lam_sb["t_lag_exact"],
        "laminate_m_ratio": lam_sb["m_ratio_exact"],
        "pde_t_lag_sb": round(pde_sb["t_lag_pde"], 5),
        "pde_t_lag_bs": round(pde_bs["t_lag_pde"], 5),
        "pde_m_eq_sb": round(pde_sb["m_eq_pde"], 5),
        "pde_m_eq_bs": round(pde_bs["m_eq_pde"], 5),
        "thiele_phi4_f_wall": round(float(th4["f_wall"]), 6),
        "thiele_phi4_fd": round(fd4["f_wall_fd"], 6),
        "lean_theorems": lean_audit["theorem_count"],
        "lean_compiled": lean_audit["compiled"],
        "lean_version": lean_audit["lean_version"],
    }
    if IN_REPO:
        out.update({
            "bilingual_blocks_checked": bilingual["checked_blocks"],
            "cached_dois": doi_count,
        })
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify Cross-Scale Essay ES.15 (diffusive-lag-penetration-sieve).")
    ap.add_argument("--planted-defect", action="store_true", help="Activate defective linear/zero-reaction proxies (must fail).")
    args = ap.parse_args(argv)
    try:
        report = run_verification(planted_defect=args.planted_defect)
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "error": str(exc)}, indent=2))
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
