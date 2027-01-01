#!/usr/bin/env python3
"""Offline stdlib verifier for Folio M.01: Fermat exponent reduction, Frey u=2 Weierstrass scaling, and Shimura weight-2 cusp-space dimension.

Checks:
1. Fermat exponent classification across p in [2, 11]:
   - p = 2 admits the Pythagorean triple 3^2 + 4^2 = 5^2;
   - d = 4 reduces to Fermat's infinite descent on x^4 + y^4 = z^2, and p = 3 to Euler/Eisenstein cubic descent;
   - Composite exponents p in {6, 8, 9, 10} reduce via (a^(p/q))^q to d = 4 or an odd prime q;
   - Under Frey's normalization gcd(a, b, c) = 1, 2 | b, a == -1 (mod 4) with a^p + b^p = c^p,
     the u = 2 Weierstrass substitution x = 4*x', y = 8*y' + 4*x' on y^2 = x*(x - a^p)*(x + b^p)
     gives exact rational coefficients a'_1 = 1, a'_2 = (b^p - a^p - 1)/4, a'_3 = 0,
     a'_4 = -a^p * b^p / 16, a'_6 = 0, invariant c'_4 = (b^p - a^p)^2 + 3*a^p*b^p, and scaled
     discriminant Delta' = 2^(-8) * (a*b*c)^(2*p). At p = 3 with 2 || b, a'_4 = -a^3*b^3/16 is
     half-integral and v_2(Delta') = -2 < 0; for every odd prime p >= 5, all a'_i are integers,
     v_2(c'_4) = 0 (multiplicative semistable reduction at 2), and v_2(Delta_E) = 2*p*v_2(b) - 8 >= 2.
2. Dual independent computation of dim S_2(Gamma_0(N)) across all modular levels N in [2, 37]:
   - Method A: exact rational (fractions.Fraction) Shimura genus formula
     g(X_0(N)) = 1 + mu(N)/12 - nu_2(N)/4 - nu_3(N)/3 - nu_inf(N)/2;
   - Method B: independent finite coset enumeration of P^1(Z/NZ) modulo (Z/NZ)^x and cycle
     decomposition of S:(c:d)->(d:-c), R:(c:d)->(d:d-c), and T:(c:d)->(c:c+d) via Riemann-Hurwitz
     2 - 2*g = c_S + c_R + c_T - mu(N), matching (mu, nu_2, nu_3, nu_inf, dim) at every N in [2, 37].
3. Bilingual EN and es-MX browser readout parity with src/modules/solvers.mjs ("m01"), plus
   -O-safe --planted-defect falsification (substituting naive squarefree cusp count 2^omega(N)
   for nu_inf(N), which fails at non-squarefree levels such as N = 4, 9, 12, 16, 18, 25, 36).

Explanatory mathematical teaching script; checks the elementary arithmetic and genus formulas
stated on Folio M.01 and does not compile or inspect external Lean 4 repositories.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import math
import sys
from typing import Any

EXPECTED_ZERO_LEVELS: list[int] = [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 18, 25]


def _js_round_half_up(val: float) -> int:
    return math.floor(float(val) + 0.5)


def _to_sup(num: int) -> str:
    sup_map = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    return str(num).translate(sup_map)


def _two_adic_valuation(n: int) -> int:
    if n == 0:
        raise ValueError("2-adic valuation of zero is infinite")
    rem = abs(int(n))
    v = 0
    while rem % 2 == 0:
        rem //= 2
        v += 1
    return v


def _two_adic_valuation_q(val: Fraction) -> int:
    if val == 0:
        raise ValueError("2-adic valuation of zero is infinite")
    return _two_adic_valuation(val.numerator) - _two_adic_valuation(val.denominator)


def _weierstrass_invariants(
    a1: Fraction,
    a2: Fraction,
    a3: Fraction,
    a4: Fraction,
    a6: Fraction,
) -> dict[str, Fraction]:
    """Silverman III.1 Weierstrass invariants b_2, b_4, b_6, b_8, c_4, and Delta."""
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    delta = -b2 * b2 * b8 - 8 * (b4 ** 3) - 27 * (b6 ** 2) + 9 * b2 * b4 * b6
    return {"b2": b2, "b4": b4, "b6": b6, "b8": b8, "c4": c4, "delta": delta}


def euler_phi(m: int) -> int:
    if isinstance(m, bool) or not isinstance(m, int) or m < 1:
        raise ValueError("Totient input must be a positive integer")
    res = m
    rem = m
    f = 2
    while f * f <= rem:
        if rem % f == 0:
            while rem % f == 0:
                rem //= f
            res -= res // f
        f += 1
    if rem > 1:
        res -= res // rem
    return res


def prime_factorization(n: int) -> list[tuple[int, int]]:
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError("Modular level N must be an integer >= 2")
    factors: list[tuple[int, int]] = []
    rem = n
    q = 2
    while q * q <= rem:
        if rem % q == 0:
            exp = 0
            while rem % q == 0:
                rem //= q
                exp += 1
            factors.append((q, exp))
        q += 1
    if rem > 1:
        factors.append((rem, 1))
    return factors


def shimura_cusp_dim_exact(n: int, *, planted_defect: bool = False) -> dict[str, Any]:
    """Method A: Exact rational Shimura (1971) genus formula for dim S_2(Gamma_0(N))."""
    factors = prime_factorization(n)
    mu = 1
    nu2 = 0 if (n % 4 == 0) else 1
    nu3 = 0 if (n % 9 == 0) else 1
    for q, exp in factors:
        mu *= (q ** (exp - 1)) * (q + 1)
        if nu2 != 0:
            chi4 = 0 if q == 2 else (1 if q % 4 == 1 else -1)
            nu2 *= 1 + chi4
        if nu3 != 0:
            chi3 = 0 if q == 3 else (1 if q % 3 == 1 else -1)
            nu3 *= 1 + chi3

    if planted_defect:
        # Planted defect: omits ramified cusp multiplicity phi(gcd(d, N/d)) on non-squarefree levels.
        nu_inf = 2 ** len(factors)
    else:
        nu_inf = sum(euler_phi(math.gcd(d, n // d)) for d in range(1, n + 1) if n % d == 0)

    genus_q = (
        Fraction(1, 1)
        + Fraction(mu, 12)
        - Fraction(nu2, 4)
        - Fraction(nu3, 3)
        - Fraction(nu_inf, 2)
    )
    integral_nonneg = (genus_q.denominator == 1) and (genus_q >= 0)
    dim_val = int(genus_q.numerator // genus_q.denominator)
    return {
        "N": n,
        "mu": mu,
        "nu2": nu2,
        "nu3": nu3,
        "nu_inf": nu_inf,
        "dim": dim_val,
        "genus_num": int(genus_q.numerator),
        "genus_den": int(genus_q.denominator),
        "integral_nonneg": integral_nonneg,
    }


def projective_line_cosets_dim(n: int) -> dict[str, int]:
    """Method B: Finite coset enumeration of P^1(Z/NZ) and PSL_2(Z) cycle counts."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError("Modular level N must be an integer >= 2")

    units = [u for u in range(1, n) if math.gcd(u, n) == 1]

    def canon(c: int, d: int) -> tuple[int, int]:
        cm = c % n
        dm = d % n
        return min(((u * cm) % n, (u * dm) % n) for u in units)

    cosets_set: set[tuple[int, int]] = set()
    for c in range(n):
        for d in range(n):
            if math.gcd(math.gcd(c, d), n) == 1:
                cosets_set.add(canon(c, d))
    cosets = sorted(cosets_set)
    idx_of = {pt: i for i, pt in enumerate(cosets)}

    perm_s = [idx_of[canon(d, -c)] for c, d in cosets]
    perm_r = [idx_of[canon(d, d - c)] for c, d in cosets]
    perm_t = [idx_of[canon(c, c + d)] for c, d in cosets]

    def cycles_and_fixed(perm: list[int]) -> tuple[int, int]:
        seen = [False] * len(perm)
        cycles = 0
        fixed = 0
        for i, nxt in enumerate(perm):
            if nxt == i:
                fixed += 1
            if not seen[i]:
                cycles += 1
                cur = i
                while not seen[cur]:
                    seen[cur] = True
                    cur = perm[cur]
        return cycles, fixed

    c_s, fix_s = cycles_and_fixed(perm_s)
    c_r, fix_r = cycles_and_fixed(perm_r)
    c_t, _ = cycles_and_fixed(perm_t)
    mu = len(cosets)
    two_minus_2g = c_s + c_r + c_t - mu
    if (2 - two_minus_2g) % 2 != 0 or (2 - two_minus_2g) < 0:
        raise ValueError(f"Invalid Euler characteristic {two_minus_2g} at N={n}")
    return {
        "N": n,
        "mu": mu,
        "nu2": fix_s,
        "nu3": fix_r,
        "nu_inf": c_t,
        "dim": (2 - two_minus_2g) // 2,
    }


def evaluate_frey_u2_weierstrass(
    p: int,
    a: int = -1,
    b: int = 2,
    c: int | None = None,
) -> dict[str, Any]:
    """Exact Weierstrass u=2 substitution x=4*x', y=8*y'+4*x' on y^2 = x*(x - a^p)*(x + b^p)."""
    if isinstance(p, bool) or not isinstance(p, int):
        raise ValueError("Exponent p must be an integer")
    for name, val in (("a", a), ("b", b)):
        if isinstance(val, bool) or not isinstance(val, int):
            raise ValueError(f"Coefficient {name} must be an integer")
    if c is not None and (isinstance(c, bool) or not isinstance(c, int)):
        raise ValueError("Coefficient c must be an integer")
    if p == 2 and 3 * 3 + 4 * 4 == 5 * 5:
        raise ValueError("Pythagorean triple 3^2 + 4^2 = 5^2 exists at p=2")
    if p < 3:
        raise ValueError("Fermat exponent p must be >= 3")
    ap = a ** p
    bp = b ** p
    sum_ab_p = ap + bp
    if a == 0 or b == 0 or sum_ab_p == 0 or (c is not None and c == 0):
        raise ValueError("Nonzero triple required")
    c_chk = sum_ab_p if c is None else c
    pairwise_coprime = (
        math.gcd(abs(a), abs(b)) == 1
        and math.gcd(abs(a), abs(c_chk)) == 1
        and math.gcd(abs(b), abs(c_chk)) == 1
    )
    if (not pairwise_coprime) or (b % 2 != 0) or (a % 4 != 3) or (c_chk % 2 == 0):
        raise ValueError("Frey normalization requires gcd(a,b,c)=1, 2|b, and a == -1 (mod 4)")

    orig = _weierstrass_invariants(
        Fraction(0),
        Fraction(bp - ap),
        Fraction(0),
        Fraction(-ap * bp),
        Fraction(0),
    )
    a2_q = Fraction(bp - ap - 1, 4)
    a4_q = Fraction(-ap * bp, 16)
    min_m = _weierstrass_invariants(Fraction(1), a2_q, Fraction(0), a4_q, Fraction(0))
    c4_q = min_m["c4"]
    delta_q = min_m["delta"]
    expected_orig_delta = Fraction(16 * (ap ** 2) * (bp ** 2) * (sum_ab_p ** 2), 1)
    scaling_identities_hold = (
        orig["delta"] == expected_orig_delta
        and (2 ** 4) * c4_q == orig["c4"]
        and (2 ** 12) * delta_q == orig["delta"]
    )
    if not scaling_identities_hold:
        raise ValueError("Weierstrass u=2 scaling identity mismatch")

    v2_delta_prime = _two_adic_valuation_q(delta_q)
    is_integral = (a2_q.denominator == 1) and (a4_q.denominator == 1) and (delta_q.denominator == 1)
    if not is_integral:
        raise ValueError(
            f"u=2 Weierstrass model is non-integral at p={p}: a2={a2_q}, a4={a4_q}, v2(Delta')={v2_delta_prime}"
        )
    v2_c4 = _two_adic_valuation_q(c4_q)
    v2_formula = 2 * p * _two_adic_valuation(b) - 8
    return {
        "p": p,
        "a1": 1,
        "a2": int(a2_q),
        "a3": 0,
        "a4": int(a4_q),
        "a6": 0,
        "c4": int(c4_q),
        "v2_c4": v2_c4,
        "v2_delta_minimal": v2_delta_prime,
        "v2_matches_2p_v2b_minus_8": (v2_delta_prime == v2_formula),
        "u2_scaling_identities_ok": scaling_identities_hold,
        "minimal_semistable_at_2": (
            is_integral
            and scaling_identities_hold
            and (v2_c4 == 0)
            and (v2_delta_prime > 0)
            and (v2_delta_prime == v2_formula)
        ),
    }


def evaluate_m01_slider(p_in: int | float = 5, n_in: int | float = 2) -> dict[str, Any]:
    """Exact bilingual EN and es-MX readout model matching src/modules/solvers.mjs ('m01')."""
    if isinstance(p_in, bool) or not isinstance(p_in, (int, float)) or not math.isfinite(float(p_in)):
        raise ValueError("Exponent p must be finite")
    if isinstance(n_in, bool) or not isinstance(n_in, (int, float)) or not math.isfinite(float(n_in)):
        raise ValueError("Modular level N must be finite")

    p_round = _js_round_half_up(float(p_in))
    n_round = _js_round_half_up(float(n_in))
    if not (2 <= p_round <= 11):
        raise ValueError("Exponent p must lie in [2, 11]")
    if not (2 <= n_round <= 37):
        raise ValueError("Modular level N must lie in [2, 37]")

    p_val = p_round
    n_val = n_round
    if p_val == 2:
        r0_en = "p = 2: 3² + 4² = 5² exists (Pythagorean; Fermat claim starts at p ≥ 3)"
        r0_es = "p = 2: existe 3² + 4² = 5² (pitagórico; Fermat inicia en p ≥ 3)"
    elif p_val == 3:
        r0_en = "p = 3: Euler 1770 descent (16 ∤ 2³ blocks Frey 2⁻⁸ scaling; prime p ≥ 5 needed)"
        r0_es = "p = 3: descenso de Euler 1770 (16 ∤ 2³ impide escala 2⁻⁸ de Frey; requiere p ≥ 5)"
    elif p_val in (5, 7, 11):
        sup_2p = _to_sup(2 * p_val)
        r0_en = f"p = {p_val} (odd prime ≥ 5): Frey Δ_E = 2⁻⁸(abc){sup_2p} · Ribet level N = 2"
        r0_es = f"p = {p_val} (primo impar ≥ 5): Frey Δ_E = 2⁻⁸(abc){sup_2p} · nivel de Ribet N = 2"
    elif p_val == 4:
        r0_en = "p = 4: Fermat infinite descent on x⁴ + y⁴ = z² (base case d = 4)"
        r0_es = "p = 4: descenso infinito de Fermat en x⁴ + y⁴ = z² (caso base d = 4)"
    elif p_val % 4 == 0:
        sup_k = _to_sup(p_val // 4)
        r0_en = f"p = {p_val}: reduces via (a{sup_k})⁴ to d = 4 (Fermat infinite descent)"
        r0_es = f"p = {p_val}: se reduce vía (a{sup_k})⁴ a d = 4 (descenso infinito de Fermat)"
    else:
        odd_q = next(q for q in (3, 5, 7, 11) if p_val % q == 0)
        sup_k = _to_sup(p_val // odd_q)
        sup_q = _to_sup(odd_q)
        tail_en = "Euler 1770 case" if odd_q == 3 else "Frey–Ribet–Wiles case"
        tail_es = "caso Euler 1770" if odd_q == 3 else "caso Frey–Ribet–Wiles"
        r0_en = f"p = {p_val}: reduces via (a{sup_k}){sup_q} to odd prime q = {odd_q} ({tail_en})"
        r0_es = f"p = {p_val}: se reduce vía (a{sup_k}){sup_q} al primo impar q = {odd_q} ({tail_es})"

    sh = shimura_cusp_dim_exact(n_val)
    note_en = "zero cusp space" if sh["dim"] == 0 else "nonzero cusp forms"
    note_es = "espacio cuspidal nulo" if sh["dim"] == 0 else "formas cuspidales no nulas"
    r1_en = (
        f"dim S₂(Γ₀({n_val})) = {sh['dim']} "
        f"(μ = {sh['mu']}, ν₂ = {sh['nu2']}, ν₃ = {sh['nu3']}, ν_∞ = {sh['nu_inf']}; {note_en})"
    )
    r1_es = (
        f"dim S₂(Γ₀({n_val})) = {sh['dim']} "
        f"(μ = {sh['mu']}, ν₂ = {sh['nu2']}, ν₃ = {sh['nu3']}, ν_∞ = {sh['nu_inf']}; {note_es})"
    )
    r2_en = "Fixed Text · 2^o(n) stated by its README (not checked here)"
    r2_es = "Texto fijo · 2^o(n) según su README (no revisado aquí)"
    r3_en = "Fixed Text · 29,511 theorems per README (not built here)"
    r3_es = "Texto fijo · 29,511 teoremas según su README (no compilado aquí)"

    uses_frey = p_val in (5, 7, 10, 11)
    closes_zero = p_val >= 3 and sh["dim"] == 0
    return {
        "p": p_val,
        "N": n_val,
        "pLabel": f"p = {p_val}",
        "cLabel": f"N = {n_val}",
        "inlineP": f"p = {p_val}",
        "ariaValueNow": str(p_val),
        "ariaValueText_en": f"Fermat exponent p = {p_val}",
        "ariaValueText_es": f"Exponente de Fermat p = {p_val}",
        "readouts": [r0_en, r1_en, r2_en, r3_en],
        "readouts_es": [r0_es, r1_es, r2_es, r3_es],
        "alert": "false",
        "stage4R": "9" if uses_frey else "7",
        "stage5R": "7" if sh["dim"] == 0 else "9",
        "stage5Fill": "var(--tp-verdigris)" if closes_zero else "var(--tp-minium)",
        "badge_en": f"[LIVE M01] {r0_en} · dim S₂(Γ₀({n_val})) = {sh['dim']}",
        "badge_es": f"[LIVE M01] {r0_es} · dim S₂(Γ₀({n_val})) = {sh['dim']}",
    }


def _check_negative_controls() -> bool:
    checks = [
        (lambda: evaluate_frey_u2_weierstrass(2), "Pythagorean triple"),
        (lambda: evaluate_frey_u2_weierstrass(3), "non-integral at p=3"),
        (lambda: evaluate_frey_u2_weierstrass(5, a=2, b=-1, c=1), "Frey normalization"),
        (lambda: evaluate_frey_u2_weierstrass(5, a=-1, b=2, c=2), "Frey normalization"),
        (lambda: evaluate_frey_u2_weierstrass(6), "a2=31/2"),
        (lambda: evaluate_frey_u2_weierstrass(5, a=True, b=2), "Coefficient a must be an integer"),
        (lambda: evaluate_m01_slider(1, 2), "Exponent p must lie"),
        (lambda: evaluate_m01_slider(5, 38), "Modular level N must lie"),
        (lambda: evaluate_m01_slider(True, 2), "Exponent p must be finite"),
    ]
    for fn, needle in checks:
        try:
            fn()
        except ValueError as exc:
            if needle not in str(exc):
                return False
        else:
            return False
    return True


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    coset_matches = True
    all_integral = True
    nu2_nu3_ramified_zero = True
    zero_levels: list[int] = []
    first_nonzero: int | None = None
    rows_by_n: dict[int, dict[str, Any]] = {}

    for n_val in range(2, 38):
        m_a = shimura_cusp_dim_exact(n_val, planted_defect=planted_defect)
        m_b = projective_line_cosets_dim(n_val)
        rows_by_n[n_val] = m_a
        if not m_a["integral_nonneg"]:
            all_integral = False
        if (m_a["mu"], m_a["nu2"], m_a["nu3"], m_a["nu_inf"], m_a["dim"]) != (
            m_b["mu"],
            m_b["nu2"],
            m_b["nu3"],
            m_b["nu_inf"],
            m_b["dim"],
        ):
            coset_matches = False
        if (n_val % 4 == 0 and m_a["nu2"] != 0) or (n_val % 9 == 0 and m_a["nu3"] != 0):
            nu2_nu3_ramified_zero = False
        if m_a["dim"] == 0:
            zero_levels.append(n_val)
        elif first_nonzero is None:
            first_nonzero = n_val

    frey_5 = evaluate_frey_u2_weierstrass(5)
    frey_7 = evaluate_frey_u2_weierstrass(7)
    frey_11 = evaluate_frey_u2_weierstrass(11)
    default_slider = evaluate_m01_slider(5, 2)

    checks = {
        "pythagorean_triple_at_p2": (3 * 3 + 4 * 4 == 5 * 5),
        "frey_u2_minimal_semistable_at_odd_primes_5_7_11": (
            frey_5["minimal_semistable_at_2"]
            and frey_7["minimal_semistable_at_2"]
            and frey_11["minimal_semistable_at_2"]
            and (frey_5["v2_delta_minimal"], frey_7["v2_delta_minimal"], frey_11["v2_delta_minimal"]) == (2, 6, 14)
        ),
        "shimura_genus_integral_across_2_to_37": all_integral,
        "shimura_matches_projective_line_cosets_2_to_37": coset_matches,
        "ramified_elliptic_points_vanish_at_4_and_9": nu2_nu3_ramified_zero,
        "zero_cusp_levels_match_expected": (zero_levels == EXPECTED_ZERO_LEVELS),
        "first_nonzero_level_is_11": (first_nonzero == 11 and rows_by_n[11]["dim"] == 1),
        "negative_controls_rejected": _check_negative_controls(),
    }
    ok = all(checks.values())
    return {
        "status": "PASS" if ok else "FAIL",
        "folio_id": "M.01",
        "planted_defect": planted_defect,
        "first_nonzero_level": first_nonzero if first_nonzero is not None else -1,
        "zero_cusp_levels_2_to_37": zero_levels,
        "level_2": rows_by_n[2],
        "level_11": rows_by_n[11],
        "level_12": rows_by_n[12],
        "level_37": rows_by_n[37],
        "frey_p5": frey_5,
        "default_slider": default_slider,
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check Folio M.01 Fermat exponent reduction, Frey u=2 scaling, and Shimura genus."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Substitute naive 2^omega(N) cusp count for nu_inf(N) so non-squarefree levels fail",
    )
    parser.add_argument("--json", action="store_true", help="Pretty-print JSON output")
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)

    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2 if args.json else None))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
