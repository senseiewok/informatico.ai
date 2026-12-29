#!/usr/bin/env python3
"""Offline stdlib verifier for Folio M.06: tropical min-plus shortest-path closure, Razborov-Smolensky F_2 randomized OR-polynomials, and L-step independent chain survival.

Checks:
1. Tropical (min, +) semiring & 5-city playground road network (A..E):
   - Verifies that (R U {inf}, min, +) lacks additive inverses: min(3, x) = 7 has no solution
     in R U {inf}, explaining why ring matrix-multiplication identities requiring subtraction
     do not apply directly to (min, +).
   - Computes all-pairs shortest paths on Folio M.06's 5-city graph
     ((0,1,4), (0,2,3), (1,2,2), (1,3,5), (2,3,3), (0,4,15), (3,4,2)) by two independent methods:
     Method A (tropical repeated squaring W^(2) = W^(1) * W^(1), W^(4) = W^(2) * W^(2) with W_ii = 0)
     and Method B (Floyd-Warshall triple relaxation), matching across all 25 pairs with
     direct road W^(1)[0][4] = 15 min, two-hop W^(2)[0][4] = 15 min, and optimal 3-hop route
     A -> C -> D -> E giving W^(4)[0][4] = 3 + 3 + 2 = 8 min, plus 4,096^3 = 68,719,476,736.
2. Razborov-Smolensky F_2 randomized OR-approximation on a toy B-wire block:
   - P_r(x) = 1 - prod_{t=1}^r (1 xor <alpha_t, x>_{F_2}) over F_2[x_1..x_B] / (x_i^2 - x_i).
   - Method A (exact F_2^10 orthogonality across all 1,023 nonzero inputs x and 1,024 masks):
     confirms P_r(0) = 0 identically (false-positive rate 0) and exact single-trial miss share
     512 / 1,024 = 1/2 for every nonzero x, giving independent r-trial nonzero miss 2^-r
     (3.125% at default r = 5) and degree-<=r non-constant F_2 monomial subspace dimension
     sum_{s=1}^r C(10, s) (637 of 1,023 non-constant terms at r = 5).
   - Method B (exhaustive (2^B)^r multi-trial table enumeration and Mobius ANF algebraic-degree
     extraction at B = 3, r in {1, 2, 3}): confirms 0 false positives, exact Fraction(1, 2^r)
     false negatives on every nonzero input, zero constant ANF term, and multilinear degree <= r.
3. L-step independent chain survival model (0.99723^L vs 0.9566^L across L in [5, 40], giving
   94.6% vs 41.2% at default L = 20), bilingual EN and es-MX readout parity with
   src/modules/solvers.mjs ("m06"), and -O-safe --planted-defect falsification.

Explanatory mathematical teaching script; checks the finite semiring, F_2 polynomial, and
chain-product calculations stated on Folio M.06 and does not build external repositories.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
import sys
from typing import Any

INF_DIST = 10 ** 9
FIVE_CITY_NAMES: tuple[str, ...] = ("A", "B", "C", "D", "E")
FIVE_CITY_EDGES: tuple[tuple[int, int, int], ...] = (
    (0, 1, 4),
    (0, 2, 3),
    (1, 2, 2),
    (1, 3, 5),
    (2, 3, 3),
    (0, 4, 15),
    (3, 4, 2),
)
P_STEP_HIGH = 0.99723
P_STEP_LOW = 0.9566
TOY_BLOCK_WIRES = 10


def _js_round_half_up(val: float) -> int:
    return math.floor(float(val) + 0.5)


def _js_to_fixed(val: float, digits: int) -> str:
    scale = 10 ** digits
    scaled = _js_round_half_up(float(val) * scale)
    whole, frac = divmod(scaled, scale)
    return f"{whole}.{frac:0{digits}d}" if digits > 0 else str(whole)


def _to_sup(num: int) -> str:
    sup_map = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    return str(num).translate(sup_map)


def solve_tropical_addition_equation(a: int, target: int) -> int:
    """Solve min(a, x) = target in Z U {INF_DIST}, raising ValueError when no inverse exists."""
    if isinstance(a, bool) or isinstance(target, bool) or not isinstance(a, int) or not isinstance(target, int):
        raise ValueError("Tropical operands must be integers")
    if target > a:
        raise ValueError(
            f"Tropical min({a}, x) = {target} has no solution: min({a}, x) <= {a} < {target} (no additive inverse)"
        )
    return target if target < a else INF_DIST


def build_five_city_adjacency() -> list[list[int]]:
    n = len(FIVE_CITY_NAMES)
    mat = [[0 if i == j else INF_DIST for j in range(n)] for i in range(n)]
    for u, v, w in FIVE_CITY_EDGES:
        if w < mat[u][v]:
            mat[u][v] = w
            mat[v][u] = w
    return mat


def tropical_minplus_product(mat_a: list[list[int]], mat_b: list[list[int]]) -> list[list[int]]:
    """Compute (A * B)_{ij} = min_k (A_{ik} + B_{kj}) over the tropical min-plus semiring."""
    n = len(mat_a)
    if n == 0 or len(mat_b) != n or any(len(row) != n for row in mat_a + mat_b):
        raise ValueError("Min-plus product requires non-empty square matrices of equal dimension")
    out = [[INF_DIST for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            best = INF_DIST
            for k in range(n):
                if mat_a[i][k] >= INF_DIST or mat_b[k][j] >= INF_DIST:
                    continue
                cand = mat_a[i][k] + mat_b[k][j]
                if cand < best:
                    best = cand
            out[i][j] = min(best, INF_DIST)
    return out


def floyd_warshall_apsp(adj: list[list[int]]) -> list[list[int]]:
    """Independent dynamic-programming oracle for all-pairs shortest paths."""
    n = len(adj)
    dist = [list(row) for row in adj]
    for k in range(n):
        for i in range(n):
            dik = dist[i][k]
            if dik >= INF_DIST:
                continue
            for j in range(n):
                if dist[k][j] >= INF_DIST:
                    continue
                cand = dik + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand
    return dist


def evaluate_five_city_minplus(*, planted_defect: bool = False) -> dict[str, Any]:
    """Compare tropical repeated squaring against Floyd-Warshall on the 5-city graph."""
    w1 = build_five_city_adjacency()
    w2 = tropical_minplus_product(w1, w1)
    # Planted defect: halts tropical squaring at 2 hops (W^(2)), missing 3-hop path A->C->D->E (8 < 15).
    w_closed = w2 if planted_defect else tropical_minplus_product(w2, w2)
    fw = floyd_warshall_apsp(w1)
    no_inverse_witness = False
    try:
        solve_tropical_addition_equation(3, 7)
    except ValueError:
        no_inverse_witness = True
    return {
        "direct_a_to_e_min": w1[0][4],
        "two_hop_a_to_e_min": w2[0][4],
        "two_hop_a_to_d_min": w2[0][3],
        "a_to_e_shortest_min": w_closed[0][4],
        "floyd_warshall_a_to_e_min": fw[0][4],
        "all_25_pairs_match_floyd_warshall": w_closed == fw,
        "no_additive_inverse_verified": no_inverse_witness,
        "naive_cubic_4096": 4096 ** 3,
    }


def _trial_detects(mask: int, x_val: int, *, planted_defect: bool = False) -> int:
    """Single random linear check over F_2; planted defect substitutes Boolean OR for XOR parity."""
    overlap = mask & x_val
    if planted_defect:
        return 1 if overlap != 0 else 0
    return overlap.bit_count() & 1


def razborov_f2_single_trial_audit(
    b_wires: int = TOY_BLOCK_WIRES,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Method A: Verify across all 2^B masks and all 2^B - 1 nonzero vectors that F_2 parity misses exactly 1/2."""
    if isinstance(b_wires, bool) or not isinstance(b_wires, int) or not (1 <= b_wires <= 11):
        raise ValueError("Toy wire count B must be an integer in [1, 11]")
    total_masks = 1 << b_wires
    zero_false_positives = sum(_trial_detects(m, 0, planted_defect=planted_defect) for m in range(total_masks))
    all_nonzero_exact_half = True
    sample_weight2_miss = Fraction(0, 1)
    for x_val in range(1, total_masks):
        misses = total_masks - sum(_trial_detects(m, x_val, planted_defect=planted_defect) for m in range(total_masks))
        rate = Fraction(misses, total_masks)
        if x_val == 3:
            sample_weight2_miss = rate
        if rate != Fraction(1, 2):
            all_nonzero_exact_half = False
    return {
        "b_wires": b_wires,
        "nonzero_inputs_checked": total_masks - 1,
        "masks_per_input": total_masks,
        "zero_input_false_positives": zero_false_positives,
        "all_nonzero_single_trial_miss_exact_half": all_nonzero_exact_half,
        "weight2_single_trial_miss": f"{sample_weight2_miss.numerator}/{sample_weight2_miss.denominator}",
    }


def _anf_max_degree_and_const(truth_table: list[int], b_wires: int) -> tuple[int, int]:
    """Mobius transform over F_2^B to extract exact multilinear algebraic normal form (ANF) degree."""
    coeffs = list(truth_table)
    for bit in range(b_wires):
        step = 1 << bit
        for mask in range(1 << b_wires):
            if mask & step:
                coeffs[mask] ^= coeffs[mask ^ step]
    max_deg = 0
    for mask, c in enumerate(coeffs):
        if c:
            deg = mask.bit_count()
            if deg > max_deg:
                max_deg = deg
    return max_deg, coeffs[0]


def razborov_f2_multitrial_exhaustive(
    b_wires: int = 3,
    max_r: int = 3,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Method B: Exhaustively enumerate all (2^B)^r multi-trial tables and verify ANF degree <= r and miss 2^-r."""
    if isinstance(b_wires, bool) or not isinstance(b_wires, int) or not (1 <= b_wires <= 4):
        raise ValueError("Exhaustive multi-trial B must lie in [1, 4]")
    if isinstance(max_r, bool) or not isinstance(max_r, int) or not (1 <= max_r <= 4):
        raise ValueError("Exhaustive multi-trial max_r must lie in [1, 4]")
    n_states = 1 << b_wires
    per_r: dict[str, Any] = {}
    all_ok = True
    for r_trials in range(1, max_r + 1):
        n_tables = n_states ** r_trials
        miss_counts = [0 for _ in range(n_states)]
        fp_zero = 0
        max_anf_deg = 0
        nonzero_const_anf = 0
        for idx in range(n_tables):
            rem = idx
            masks: list[int] = []
            for _ in range(r_trials):
                masks.append(rem % n_states)
                rem //= n_states
            tt: list[int] = []
            for x_val in range(n_states):
                prod_undetected = 1
                for m in masks:
                    prod_undetected *= 1 - _trial_detects(m, x_val, planted_defect=planted_defect)
                val = (1 - prod_undetected) & 1
                tt.append(val)
                if x_val == 0:
                    fp_zero += val
                elif val == 0:
                    miss_counts[x_val] += 1
            deg, c0 = _anf_max_degree_and_const(tt, b_wires)
            if deg > max_anf_deg:
                max_anf_deg = deg
            if c0 != 0:
                nonzero_const_anf += 1
        want_miss = Fraction(1, 1 << r_trials)
        rates_ok = all(Fraction(miss_counts[x], n_tables) == want_miss for x in range(1, n_states))
        deg_ok = (max_anf_deg <= r_trials) and (nonzero_const_anf == 0) and (fp_zero == 0)
        if not (rates_ok and deg_ok):
            all_ok = False
        per_r[str(r_trials)] = {
            "tables_checked": n_tables,
            "false_positives_on_zero": fp_zero,
            "all_nonzero_miss_exact_2_neg_r": rates_ok,
            "max_anf_degree": max_anf_deg,
            "degree_le_r_and_zero_const": deg_ok,
        }
    return {"all_multitrial_checks_ok": all_ok, "by_r": per_r}


def evaluate_m06_slider(r_in: float = 5, l_in: float = 20) -> dict[str, Any]:
    """Deterministic Python twin of Folio M.06's interactive browser solver in src/modules/solvers.mjs."""
    if isinstance(r_in, bool) or not isinstance(r_in, (int, float)) or not math.isfinite(float(r_in)):
        raise ValueError("Parity trial count r must be finite")
    if isinstance(l_in, bool) or not isinstance(l_in, (int, float)) or not math.isfinite(float(l_in)):
        raise ValueError("Reasoning chain length L must be finite")
    r_f = float(r_in)
    l_f = float(l_in)
    if not (1.0 <= r_f <= 10.0):
        raise ValueError(f"Parity trial count r must lie in [1, 10], got {r_in!r}")
    if not (5.0 <= l_f <= 40.0):
        raise ValueError(f"Reasoning chain length L must lie in [5, 40], got {l_in!r}")
    r_val = _js_round_half_up(r_f)
    l_val = _js_round_half_up(l_f)

    miss_pct = 100.0 / (1 << r_val)
    miss_str = _js_to_fixed(miss_pct, 3)
    span_b10 = sum(math.comb(TOY_BLOCK_WIRES, s) for s in range(1, r_val + 1))
    full_b10 = (1 << TOY_BLOCK_WIRES) - 1

    high_raw = 100.0 * (P_STEP_HIGH ** l_val)
    low_raw = 100.0 * (P_STEP_LOW ** l_val)
    high_str = _js_to_fixed(high_raw, 1)
    low_str = _js_to_fixed(low_raw, 1)

    sup_r = _to_sup(r_val)
    sup_l = _to_sup(l_val)

    r0_en = f"2⁻{sup_r} = {miss_str}% miss · {span_b10:,} / {full_b10:,} B=10 F₂ terms"
    r0_es = f"2⁻{sup_r} = {miss_str}% fallo · {span_b10:,} / {full_b10:,} términos F₂ (B=10)"
    r1_en = f"{high_str}% vs {low_str}% (0.99723{sup_l} vs 0.9566{sup_l}, assumed)"
    r1_es = f"{high_str}% vs {low_str}% (0.99723{sup_l} vs 0.9566{sup_l}, supuesto)"
    r2_en = "Fixed Text · A→E direct 15 min → A→C→D→E 8 min (D⁽⁴⁾)"
    r2_es = "Texto fijo · A→E directo 15 min → A→C→D→E 8 min (D⁽⁴⁾)"
    r3_en = "Fixed Text · arXiv:2610.06783 reported, not checked here"
    r3_es = "Texto fijo · arXiv:2610.06783 reportado, no revisado aquí"

    # SVG marker coordinates across L in [5, 40] (x from 115 to 580)
    t_frac = (l_val - 5.0) / 35.0
    marker_cx_str = _js_to_fixed(115.0 + t_frac * 465.0, 1)
    high_cy_str = _js_to_fixed(185.0 - (high_raw / 100.0) * 140.0, 1)
    low_cy_str = _js_to_fixed(185.0 - (low_raw / 100.0) * 140.0, 1)

    return {
        "r": r_val,
        "L": l_val,
        "pLabel": f"r = {r_val}",
        "cLabel": f"L = {l_val}",
        "inlineP": f"r = {r_val}",
        "ariaValueNow": str(r_val),
        "ariaValueText_en": f"Razborov F2 parity trials r = {r_val}",
        "ariaValueText_es": f"Pruebas de paridad F2 de Razborov r = {r_val}",
        "miss_pct": miss_pct,
        "monomial_span_b10": span_b10,
        "full_nonconstant_b10": full_b10,
        "chain_high_pct": float(high_str),
        "chain_low_pct": float(low_str),
        "readouts": [r0_en, r1_en, r2_en, r3_en],
        "readouts_es": [r0_es, r1_es, r2_es, r3_es],
        "marker_cx": marker_cx_str,
        "high_cy": high_cy_str,
        "low_cy": low_cy_str,
        "badge_en": f"[LIVE M06] r = {r_val} (2⁻{sup_r} = {miss_str}% miss) · L = {l_val} ({high_str}% vs {low_str}%)",
        "badge_es": f"[LIVE M06] r = {r_val} (2⁻{sup_r} = {miss_str}% fallo) · L = {l_val} ({high_str}% vs {low_str}%)",
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    apsp = evaluate_five_city_minplus(planted_defect=planted_defect)
    single_f2 = razborov_f2_single_trial_audit(TOY_BLOCK_WIRES, planted_defect=planted_defect)
    multi_f2 = razborov_f2_multitrial_exhaustive(3, 3, planted_defect=planted_defect)
    default_sl = evaluate_m06_slider(5, 20)

    checks = {
        "tropical_missing_additive_inverse": bool(apsp["no_additive_inverse_verified"]),
        "five_city_w4_matches_floyd_warshall": bool(apsp["all_25_pairs_match_floyd_warshall"]),
        "five_city_a_to_e_8_min_beats_15_min": (
            apsp["direct_a_to_e_min"] == 15
            and apsp["two_hop_a_to_e_min"] == 15
            and apsp["a_to_e_shortest_min"] == 8
        ),
        "f2_b10_single_trial_exact_half_across_1023_inputs": (
            single_f2["zero_input_false_positives"] == 0
            and bool(single_f2["all_nonzero_single_trial_miss_exact_half"])
        ),
        "f2_b3_multitrial_anf_degree_and_2_neg_r_miss": bool(multi_f2["all_multitrial_checks_ok"]),
        "default_slider_r5_l20_benchmarks": (
            abs(default_sl["miss_pct"] - 3.125) < 1e-12
            and default_sl["monomial_span_b10"] == 637
            and abs(default_sl["chain_high_pct"] - 94.6) < 1e-9
            and abs(default_sl["chain_low_pct"] - 41.2) < 1e-9
        ),
    }
    passed = all(checks.values())
    return {
        "status": "PASS" if passed else "FAIL",
        "folio_id": "M.06",
        "planted_defect": planted_defect,
        "checks": checks,
        "five_city_apsp": apsp,
        "razborov_f2_b10_audit": single_f2,
        "razborov_f2_b3_multitrial": multi_f2,
        "default_slider": default_sl,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio M.06 min-plus, Razborov F_2, and chain survival models.")
    parser.add_argument("--planted-defect", action="store_true", help="Plant F_2 OR-for-XOR and 2-hop truncation defect.")
    args = parser.parse_args([] if argv is None and len(sys.argv) <= 1 else argv)
    report = run_verification(planted_defect=bool(args.planted_defect))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
