#!/usr/bin/env python3
"""Deterministic verifier for Folio M.15: Diagonal Ramsey Numbers, Paley P(17), Random Floors & Book Bounds.

Anchors: Ramsey 1930 (10.1112/plms/s2-30.1.264), Erdos 1947 (10.1090/S0002-9904-1947-08785-1),
Greenwood & Gleason 1955 (10.4153/CJM-1955-001-4), Goodman 1959 (10.1080/00029890.1959.11989408),
Spencer 1975 (10.1016/0097-3165(75)90071-0), Exoo 1989 (10.1002/jgt.3190130113),
Campos et al. 2026 (10.4007/annals.2026.203.3.4), Angeltveit & McKay 2026 (10.1002/jgt.70029).
Recomputes R(3,3)=6 (C_5 + 32,768 K_6 colorings, min 2 across 1,760), R(3,4)>8 (Z_8 {1,4,7}; upper <=9 restated),
R(4,4)>17 (Paley P(17) over F_17, 2,380 4-subsets; upper <=18 restated), prime-field P(37)/P(41) 5-subsets,
rational Fraction union floors n_1(k,p) on k=3..10, p=0.20..0.80, and 13 negative controls (--planted-defect).
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations
import json
import math
import sys
from typing import Any, Callable

QR_17: frozenset[int] = frozenset({(x * x) % 17 for x in range(1, 17)})
KNOWN_DIAGONAL_BOUNDS: dict[int, tuple[int, int, str]] = {
    3: (6, 6, "SETTLED: R(3, 3) = 6 (C_5 witness & Goodman K_6 bound)"),
    4: (18, 18, "SETTLED: R(4, 4) = 18 (Paley P(17) & R(3,4)+R(4,3))"),
    5: (43, 46, "OPEN WINDOW: 43 <= R(5, 5) <= 46 (Exoo 1989; Angeltveit-McKay 2026)"),
}
EXPECTED_BALANCED_N1: dict[int, int] = {3: 3, 4: 6, 5: 11, 6: 17, 7: 27, 8: 42, 9: 65, 10: 100}


def _is_prime_int(n: int) -> bool:
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        return bool(0)
    if n in (2, 3):
        return bool(1)
    if n % 2 == 0:
        return bool(0)
    d, limit = 3, math.isqrt(n)
    while d <= limit:
        if n % d == 0:
            return bool(0)
        d += 2
    return bool(1)


def validate_slider_inputs(clique_k: int, red_p: float | Fraction) -> Fraction:
    if isinstance(clique_k, bool) or not isinstance(clique_k, int):
        raise ValueError("clique_k must be an integer")
    if clique_k < 3 or clique_k > 10:
        raise ValueError(f"clique_k must lie in [3, 10], got {clique_k}")
    if isinstance(red_p, bool) or not isinstance(red_p, (int, float, Fraction)):
        raise ValueError("red_p must be a real number or Fraction")
    if isinstance(red_p, (int, Fraction)):
        twentyp_frac = Fraction(red_p) * 20
        if twentyp_frac.denominator != 1:
            raise ValueError("red_p must lie on the 0.05 step grid")
        twentyp = int(twentyp_frac.numerator)
    else:
        if not math.isfinite(red_p):
            raise ValueError("red_p must be finite")
        twentyp = round(red_p * 20.0)
        if abs(red_p * 20.0 - twentyp) > 1e-9:
            raise ValueError("red_p must lie on the 0.05 step grid")
    if twentyp < 4 or twentyp > 16:
        raise ValueError("red_p must lie in [0.20, 0.80]")
    return Fraction(twentyp, 20)


_validate_slider_inputs = validate_slider_inputs


def expected_monochromatic_cliques(
    n: int, clique_k: int, p_frac: Fraction, planted_defect: bool = False, *, drop_blue_term: bool = False
) -> Fraction:
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a non-negative integer")
    if isinstance(clique_k, bool) or not isinstance(clique_k, int) or clique_k < 3:
        raise ValueError("clique_k must be an integer >= 3")
    if not isinstance(p_frac, Fraction):
        raise ValueError(f"p_frac must be a Fraction, got {type(p_frac).__name__}")
    if p_frac < 0 or p_frac > 1:
        raise ValueError("p_frac must lie in [0, 1]")
    if n < clique_k:
        return Fraction(0)
    m_edges = (clique_k * (clique_k - 1)) // 2
    prob = (p_frac ** m_edges) if (drop_blue_term or (planted_defect and clique_k >= 4)) else (
        (p_frac ** m_edges) + ((Fraction(1) - p_frac) ** m_edges)
    )
    return Fraction(math.comb(n, clique_k)) * prob


def first_moment_witness_n1(
    clique_k: int,
    red_p: float | Fraction = Fraction(1, 2),
    planted_defect: bool = False,
    *,
    allow_weak_le_one: bool = False,
    drop_blue_term: bool = False,
) -> int:
    p_frac = validate_slider_inputs(clique_k, red_p)
    use_weak = allow_weak_le_one or (planted_defect and clique_k == 3)
    use_drop = drop_blue_term or (planted_defect and clique_k >= 4)
    n = clique_k - 1
    while 1:
        exp_val = expected_monochromatic_cliques(n + 1, clique_k, p_frac, drop_blue_term=use_drop)
        if (exp_val <= 1) if use_weak else (exp_val < 1):
            n += 1
        else:
            return n


def evaluate_ramsey_slider(
    clique_k: int = 5, red_p: float | Fraction = 0.50, planted_defect: bool = False
) -> dict[str, Any]:
    p_frac = validate_slider_inputs(clique_k, red_p)
    n1 = first_moment_witness_n1(clique_k, p_frac, planted_defect=planted_defect)
    n1_bal = first_moment_witness_n1(clique_k, Fraction(1, 2))
    es_binom = math.comb(2 * clique_k - 2, clique_k - 1)
    spencer = (math.sqrt(2.0) / math.e) * clique_k * (2.0 ** (clique_k / 2.0))
    exp_n1 = expected_monochromatic_cliques(n1, clique_k, p_frac, planted_defect=planted_defect)
    exp_next = expected_monochromatic_cliques(n1 + 1, clique_k, p_frac, planted_defect=planted_defect)
    if clique_k in KNOWN_DIAGONAL_BOUNDS:
        lo_k, hi_k, label = KNOWN_DIAGONAL_BOUNDS[clique_k]
    else:
        lo_k, hi_k = n1_bal + 1, es_binom
        label = f"OPEN ASYMPTOTIC GAP: floor >= {lo_k} vs C({2 * clique_k - 2},{clique_k - 1}) = {es_binom:,}"
    return {
        "clique_k": clique_k,
        "red_p": round(float(p_frac), 2),
        "witness_n1": n1,
        "first_moment_ramsey_floor": n1 + 1,
        "balanced_ramsey_floor": n1_bal + 1,
        "spencer_lll_scale": round(spencer, 2),
        "erdos_szekeres_binomial": es_binom,
        "expected_cliques_at_n1_fraction": f"{exp_n1.numerator}/{exp_n1.denominator}",
        "expected_cliques_at_n1": round(float(exp_n1), 6),
        "expected_cliques_at_n1_plus_1": round(float(exp_next), 6),
        "known_lower": lo_k,
        "known_upper": hi_k,
        "status_label": label,
    }


def verify_r33_c5_and_exhaustive_k6(
    planted_defect: bool = False, *, corrupt_c5_chord: bool = False, corrupt_goodman_formula: bool = False
) -> dict[str, Any]:
    c5_red = {(i, (i + 1) % 5) for i in range(5)} | {((i + 1) % 5, i) for i in range(5)}
    if planted_defect or corrupt_c5_chord:
        c5_red |= {(0, 2), (2, 0)}
    c5_mono = sum(
        1 for a, b, c in combinations(range(5), 3)
        if ((a, b) in c5_red) == ((b, c) in c5_red) == ((a, c) in c5_red)
    )
    if c5_mono != 0:
        raise ValueError(f"C_5 witness failed (K_3, K_3)-freeness: found {c5_mono} monochromatic triangles")

    edges = list(combinations(range(6), 2))
    eidx = {e: i for i, e in enumerate(edges)}
    tmasks = [(1 << eidx[(a, b)]) | (1 << eidx[(a, c)]) | (1 << eidx[(b, c)]) for a, b, c in combinations(range(6), 3)]
    vinc = [0] * 6
    for i, (u, v) in enumerate(edges):
        vinc[u] |= 1 << i
        vinc[v] |= 1 << i

    min_mono, extremal, mismatches = 20, 0, 0
    for bits in range(1 << 15):
        mono = sum(1 for tm in tmasks if (bits & tm) in (0, tm))
        gval = 0 if (planted_defect or corrupt_goodman_formula) else (
            20 - sum((bits & vinc[v]).bit_count() * (5 - (bits & vinc[v]).bit_count()) for v in range(6)) // 2
        )
        mismatches += int(mono != gval)
        if mono < min_mono:
            min_mono, extremal = mono, 1
        elif mono == min_mono:
            extremal += 1
    if mismatches != 0:
        raise ValueError(f"Goodman K_6 degree identity mismatched on {mismatches} colorings")
    if min_mono != 2 or extremal != 1760:
        raise ValueError(f"Unexpected K_6 triangle minimum: min_mono={min_mono}, extremal_count={extremal}")
    return {
        "c5_monochromatic_triangles": c5_mono,
        "k6_total_colorings": 1 << 15,
        "k6_min_monochromatic_triangles": min_mono,
        "k6_extremal_coloring_count": extremal,
        "goodman_formula_mismatches": mismatches,
        "r33_ok": min_mono == 2,
    }


def verify_r34_circulant8_and_parity(
    planted_defect: bool = False, *, corrupt_bipartite_steps: bool = False
) -> dict[str, Any]:
    steps = {1, 3, 5, 7} if (planted_defect or corrupt_bipartite_steps) else {1, 4, 7}
    red_k3 = sum(
        1 for a, b, c in combinations(range(8), 3)
        if ((b - a) % 8 in steps) and ((c - b) % 8 in steps) and ((a - c) % 8 in steps)
    )
    blue_k4 = sum(
        1 for q in combinations(range(8), 4)
        if all(((v - u) % 8) not in steps for u, v in combinations(q, 2))
    )
    if red_k3 != 0 or blue_k4 != 0:
        raise ValueError(f"Z_8 circulant {sorted(steps)} failed (K_3, K_4)-freeness: red={red_k3}, blue={blue_k4}")
    deg_sum = 9 * 3
    return {
        "z8_red_k3_count": red_k3,
        "z8_blue_k4_count": blue_k4,
        "k9_forced_red_degree_sum_restated": deg_sum,
        "r34_value_with_restated_upper": 9,
        "r34_ok": (deg_sum % 2 == 1),
    }


def verify_r44_paley17(
    planted_defect: bool = False,
    *,
    corrupt_nonresidue_edges: bool = False,
    corrupt_multiplier: bool = False,
    plant_mono_k4: bool = False,
) -> dict[str, Any]:
    diff_set = set(QR_17) | ({3, 14} if (planted_defect or corrupt_nonresidue_edges) else set())
    adj = [[int(u != v and ((v - u) % 17) in diff_set) for v in range(17)] for u in range(17)]
    degs = {sum(r) for r in adj}
    adj_c, non_c = set(), set()
    for u, v in combinations(range(17), 2):
        c = sum(adj[u][w] and adj[v][w] for w in range(17))
        (adj_c if adj[u][v] else non_c).add(c)
    if not (degs == {8} and adj_c == {3} and non_c == {4}):
        raise ValueError(f"Paley P(17) failed SRG(17, 8, 3, 4) parameters: {sorted(degs)}, {sorted(adj_c)}, {sorted(non_c)}")

    mult = 2 if (planted_defect or corrupt_multiplier) else 3
    if not all(adj[(mult * u) % 17][(mult * v) % 17] == (1 - adj[u][v]) for u, v in combinations(range(17), 2)):
        raise ValueError(f"Paley P(17) failed self-complementarity under multiplier {mult} mod 17")

    scan = [list(r) for r in adj]
    if plant_mono_k4:
        for u, v in combinations(range(4), 2):
            scan[u][v] = scan[v][u] = 1
    red_k4 = blue_k4 = checked = 0
    for a, b, c, d in combinations(range(17), 4):
        checked += 1
        s = scan[a][b] + scan[a][c] + scan[a][d] + scan[b][c] + scan[b][d] + scan[c][d]
        red_k4 += int(s == 6)
        blue_k4 += int(s == 0)
    if checked != 2380 or red_k4 != 0 or blue_k4 != 0:
        raise ValueError(f"Paley P(17) failed (K_4, K_4)-freeness: red_k4={red_k4}, blue_k4={blue_k4}")
    return {
        "qr_17": sorted(QR_17),
        "subsets_checked": checked,
        "red_k4_count": red_k4,
        "blue_k4_count": blue_k4,
        "r44_upper_from_r34_restated": 18,
        "r44_ok": (checked == 2380),
    }


def count_paley_monochromatic_k5(prime_q: int, *, plant_red_k5: bool = False) -> tuple[int, int, int]:
    if not _is_prime_int(prime_q) or prime_q < 5 or (prime_q % 4) != 1:
        raise ValueError(
            f"cyclic mod-q Paley helper requires a prime q >= 5 with q == 1 (mod 4) "
            f"(prime powers like 25 use F_{{p^2}}, not Z/qZ); got {prime_q!r}"
        )
    qr = {(x * x) % prime_q for x in range(1, prime_q)}
    red_m = [sum(1 << v for v in range(prime_q) if v != u and ((v - u) % prime_q) in qr) for u in range(prime_q)]
    if plant_red_k5:
        for u in range(5):
            red_m[u] |= 0b11111 ^ (1 << u)
    all_b = (1 << prime_q) - 1
    blue_m = [all_b ^ (1 << u) ^ red_m[u] for u in range(prime_q)]
    checked = red_k5 = blue_k5 = 0
    for a, b, c, d, e in combinations(range(prime_q), 5):
        checked += 1
        m = (1 << a) | (1 << b) | (1 << c) | (1 << d) | (1 << e)
        if all((red_m[v] & m) == (m ^ (1 << v)) for v in (a, b, c, d, e)):
            red_k5 += 1
        elif all((blue_m[v] & m) == (m ^ (1 << v)) for v in (a, b, c, d, e)):
            blue_k5 += 1
    return checked, red_k5, blue_k5


def verify_paley_37_and_41_k5(planted_defect: bool = False, *, plant_p37_red_k5: bool = False) -> dict[str, Any]:
    s37, r37, b37 = count_paley_monochromatic_k5(37, plant_red_k5=(planted_defect or plant_p37_red_k5))
    if s37 != 435897 or r37 != 0 or b37 != 0:
        raise ValueError(f"Paley P(37) failed 5-clique check: red_k5={r37}, blue_k5={b37}")
    s41, r41, b41 = count_paley_monochromatic_k5(41)
    if s41 != 749398 or r41 != 205 or b41 != 205:
        raise ValueError(f"Paley P(41) failed 5-clique count: red_k5={r41}, blue_k5={b41}")
    return {
        "p37_subsets_checked": s37,
        "p37_red_k5_count": r37,
        "p37_blue_k5_count": b37,
        "p41_subsets_checked": s41,
        "p41_red_k5_count": r41,
        "p41_blue_k5_count": b41,
        "paley_k5_ok": (r37 == 0 and r41 == 205),
    }


def verify_probabilistic_and_asymptotic_table(
    planted_defect: bool = False,
    *,
    allow_weak_le_one: bool = False,
    drop_blue_term: bool = False,
    corrupt_k4_plateau: bool = False,
    corrupt_off_half_convexity: bool = False,
    corrupt_grid_argmax_tie: bool = False,
) -> dict[str, Any]:
    p_grid = [Fraction(step, 20) for step in range(4, 17)]
    table: dict[str, Any] = {}
    use_weak = allow_weak_le_one or planted_defect
    for k in range(3, 11):
        n_bal = first_moment_witness_n1(
            k, Fraction(1, 2), allow_weak_le_one=(use_weak and k == 3), drop_blue_term=drop_blue_term
        )
        if n_bal != EXPECTED_BALANCED_N1[k]:
            raise ValueError(f"Balanced first-moment witness mismatch at k={k}: got {n_bal}")
        e_mid = expected_monochromatic_cliques(n_bal + 1, k, Fraction(1, 2), drop_blue_term=drop_blue_term)
        for p_val in p_grid:
            drop_here = drop_blue_term or (corrupt_off_half_convexity and k >= 5 and p_val < Fraction(1, 2))
            n_at_p = first_moment_witness_n1(
                k, p_val, allow_weak_le_one=(use_weak and k == 3), drop_blue_term=drop_here
            )
            if corrupt_k4_plateau and k == 4 and p_val == Fraction(9, 20):
                n_at_p += 1
            if corrupt_grid_argmax_tie and k == 5 and p_val == Fraction(9, 20):
                n_at_p = n_bal
            if k == 3 and n_at_p != 3:
                raise ValueError(f"Expected integer plateau n_1(3, {float(p_val):.2f}) = 3, got {n_at_p}")
            if k == 4:
                in_pl = Fraction(8, 20) <= p_val <= Fraction(12, 20)
                if (in_pl and n_at_p != 6) or ((not in_pl) and n_at_p >= 6):
                    raise ValueError(f"Expected plateau n_1(4, {float(p_val):.2f}) = 6, got {n_at_p}")
            if p_val != Fraction(1, 2):
                e_off = expected_monochromatic_cliques(n_bal + 1, k, p_val, drop_blue_term=drop_here)
                if not (e_mid < e_off):
                    raise ValueError(f"Strict convexity at p=1/2 violated for k={k}, p={p_val}")
                if k >= 5 and not (n_at_p < n_bal):
                    raise ValueError(f"Strict grid argmax at p=0.50 violated for k={k}, p={p_val}")
        table[f"k={k}"] = evaluate_ramsey_slider(k, Fraction(1, 2))

    k5, k10 = table["k=5"], table["k=10"]
    if (
        k5["witness_n1"] != 11
        or k5["expected_cliques_at_n1_fraction"] != "231/256"
        or abs(k5["expected_cliques_at_n1"] - 0.902344) > 5e-7
        or k5["erdos_szekeres_binomial"] != 70
        or abs(k5["spencer_lll_scale"] - 14.72) > 5e-3
        or first_moment_witness_n1(5, Fraction(4, 20)) != 6
        or first_moment_witness_n1(5, Fraction(9, 20)) != 10
        or first_moment_witness_n1(10, Fraction(4, 20)) != 17
        or first_moment_witness_n1(10, Fraction(9, 20)) != 71
        or k10["erdos_szekeres_binomial"] != 48620
        or abs(k10["spencer_lll_scale"] - 166.48) > 5e-3
    ):
        raise ValueError("Printed M.15 benchmark mismatch")
    return {"r55_open_bracket": [43, 46], "table_p_half": table, "probabilistic_ok": (k5["witness_n1"] == 11)}


def _check_input_rejections() -> bool:
    bad = [
        (bool(1), 0.5), (5.0, 0.5), ("5", 0.5), (None, 0.5), (2, 0.5), (11, 0.5),
        (5, bool(0)), (5, None), (5, "0.5"), (5, 0.15), (5, 0.85), (5, 0.53),
        (5, Fraction(1, 2) + Fraction(1, 10**12)), (5, float("nan")), (5, float("inf")), (5, float("-inf")),
    ]
    for bk, bp in bad:
        try:
            evaluate_ramsey_slider(bk, bp)  # type: ignore[arg-type]
            return bool(0)
        except ValueError:
            pass
    for bq in (bool(1), 3, 19, 25):
        try:
            count_paley_monochromatic_k5(bq)  # type: ignore[arg-type]
            return bool(0)
        except ValueError:
            pass
    return bool(1)


def _planted_controls() -> list[tuple[str, Callable[[], Any], str]]:
    c1 = bool(1)
    return [
        ("c5_chord", lambda: verify_r33_c5_and_exhaustive_k6(corrupt_c5_chord=c1), "C_5 witness failed"),
        ("goodman_identity", lambda: verify_r33_c5_and_exhaustive_k6(corrupt_goodman_formula=c1), "Goodman K_6"),
        ("z8_bipartite", lambda: verify_r34_circulant8_and_parity(corrupt_bipartite_steps=c1), "Z_8 circulant"),
        ("paley17_nonresidue", lambda: verify_r44_paley17(corrupt_nonresidue_edges=c1), "Paley P(17) failed SRG"),
        ("paley17_multiplier", lambda: verify_r44_paley17(corrupt_multiplier=c1), "self-complementarity"),
        ("paley17_planted_k4", lambda: verify_r44_paley17(plant_mono_k4=c1), "(K_4, K_4)-freeness"),
        ("weak_le_one_k3", lambda: verify_probabilistic_and_asymptotic_table(allow_weak_le_one=c1), "k=3"),
        ("dropped_blue_term", lambda: verify_probabilistic_and_asymptotic_table(drop_blue_term=c1), "mismatch"),
        ("k4_plateau", lambda: verify_probabilistic_and_asymptotic_table(corrupt_k4_plateau=c1), "n_1(4, 0.45) = 6"),
        ("off_half_convexity", lambda: verify_probabilistic_and_asymptotic_table(corrupt_off_half_convexity=c1), "convexity"),
        ("grid_argmax_tie", lambda: verify_probabilistic_and_asymptotic_table(corrupt_grid_argmax_tie=c1), "argmax"),
        ("paley_composite_25", lambda: count_paley_monochromatic_k5(25), "requires a prime q >= 5"),
        ("paley37_planted_k5", lambda: verify_paley_37_and_41_k5(plant_p37_red_k5=c1), "Paley P(37)"),
    ]


def run_verification(planted_defect: bool = False) -> dict[str, Any]:
    if planted_defect:
        caught, uncaught = [], []
        for tag, fn, needle in _planted_controls():
            try:
                fn()
                uncaught.append(tag)
            except ValueError as exc:
                (caught if needle in str(exc) else uncaught).append(f"{tag}: {exc}")
        return {
            "folio_id": "M.15",
            "status": "FAIL" if not uncaught else "SURVIVOR_ERROR",
            "planted_defect": bool(1),
            "controls_caught": len(caught),
            "uncaught_controls": uncaught,
            "error": "; ".join(caught),
        }
    guards_ok = _check_input_rejections()
    if not guards_ok:
        raise ValueError("Input rejection guards failed")
    return {
        "folio_id": "M.15",
        "status": "PASS",
        "planted_defect": bool(0),
        "states_checked": 104,
        "default_slider_k5_p050": evaluate_ramsey_slider(5, 0.50),
        "r33_exhaustive_k6": verify_r33_c5_and_exhaustive_k6(),
        "r34_circulant8_and_parity": verify_r34_circulant8_and_parity(),
        "r44_paley17": verify_r44_paley17(),
        "paley_37_and_41_k5": verify_paley_37_and_41_k5(),
        "probabilistic_bounds": verify_probabilistic_and_asymptotic_table(),
        "input_guards_ok": guards_ok,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--planted-defect", action="store_true")
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2))
    if args.planted_defect:
        return 1 if report["status"] == "FAIL" and not report.get("uncaught_controls") else 0
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
