#!/usr/bin/env python3
"""Deterministic verifier for Folio M.14: Sphere Packing, Cohn-Elkies LP Bounds & E8/Leech Lattices.

Pure Python standard library offline verification (math, fractions, itertools, re).
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no site pages to compare with


def laguerre_coeffs_exact(k: int, alpha: Fraction) -> list[Fraction]:
    if k == 0:
        return [Fraction(1)]
    if k == 1:
        return [alpha + 1, Fraction(-1)]
    p0, p1 = [Fraction(1)], [alpha + 1, Fraction(-1)]
    for j in range(1, k):
        pn = [Fraction(0)] * (j + 2)
        c1, c2, d = Fraction(2 * j + 1) + alpha, Fraction(j) + alpha, Fraction(j + 1)
        for i, v in enumerate(p1):
            pn[i] += c1 * v / d
            pn[i + 1] -= v / d
        for i, v in enumerate(p0):
            pn[i] -= c2 * v / d
        p0, p1 = p1, pn
    return p1


def trim_poly(p: list[Fraction]) -> list[Fraction]:
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def mul_poly_exact(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def eval_poly_exact(poly: list[Fraction], u: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(poly):
        acc = acc * u + c
    return acc


def deriv_poly(p: list[Fraction]) -> list[Fraction]:
    return [Fraction(i) * p[i] for i in range(1, len(p))] if len(p) > 1 else [Fraction(0)]


def divmod_poly(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a, b = trim_poly(a), trim_poly(b)
    if len(b) == 1 and b[0] == 0:
        raise ZeroDivisionError("Zero divisor")
    if len(a) < len(b):
        return [Fraction(0)], a
    rem, q = list(a), [Fraction(0)] * (len(a) - len(b) + 1)
    for k in range(len(q) - 1, -1, -1):
        c = rem[k + len(b) - 1] / b[-1]
        q[k] = c
        for j, bv in enumerate(b):
            rem[k + j] -= c * bv
    return trim_poly(q), trim_poly(rem)


def gcd_poly(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a, b = trim_poly(a), trim_poly(b)
    while len(b) > 1 or b[0] != 0:
        _, b = b, divmod_poly(a, b)[1]
        a = _
    return [c / a[-1] for c in a]


def sturm_pos_roots_squarefree(z: list[Fraction]) -> int:
    z = trim_poly(z)
    if len(z) <= 1:
        return 0
    seq = [z, deriv_poly(z)]
    while len(seq[-1]) > 1:
        _, rem = divmod_poly(seq[-2], seq[-1])
        if len(rem) == 1 and rem[0] == 0:
            break
        seq.append([-c for c in rem])
    chg = lambda vs: sum(1 for x, y in itertools.pairwise([1 if v > 0 else -1 for v in vs if v != 0]) if x != y)
    return chg([p[0] for p in seq]) - chg([p[-1] for p in seq])


def check_poly_nonnegative_on_halfline(d: int, poly: list[Fraction]) -> None:
    if not poly or poly[-1] == 0:
        raise ValueError(f"Dual polynomial in d={d} needs non-zero leading term")
    if poly[0] <= 0:
        raise ValueError(f"Cohn-Elkies violation in d={d}: P_hat(0)={poly[0]} <= 0")
    if poly[-1] < 0:
        raise ValueError(f"Cohn-Elkies dual tail negativity in d={d}: leading coeff {poly[-1]} < 0")
    fm = [c / poly[-1] for c in poly]
    c = gcd_poly(fm, deriv_poly(fm))
    w, _ = divmod_poly(fm, c)
    m = 1
    while len(w) > 1:
        y = gcd_poly(w, c)
        z, _ = divmod_poly(w, y)
        if m % 2 == 1 and len(z) > 1 and sturm_pos_roots_squarefree(z) > 0:
            raise ValueError(f"Cohn-Elkies dual negativity in d={d}: odd-multiplicity root on (0, +inf)")
        w, c, m = y, divmod_poly(c, y)[0], m + 1


def shift_poly_exact(poly: list[Fraction], u0: Fraction) -> list[Fraction]:
    out, lin = [Fraction(0)] * len(poly), [u0, Fraction(1)]
    for k, coef in enumerate(poly):
        if coef == 0:
            continue
        term = [Fraction(1)]
        for _ in range(k):
            term = mul_poly_exact(term, lin)
        for j, tv in enumerate(term):
            out[j] += coef * tv
    return out


def monomial_to_laguerre_exact(poly: list[Fraction], alpha: Fraction) -> list[Fraction]:
    deg = len(poly) - 1
    lb = [laguerre_coeffs_exact(k, alpha) + [Fraction(0)] * (deg - k) for k in range(deg + 1)]
    rem, coeffs = list(poly), [Fraction(0)] * (deg + 1)
    for k in range(deg, -1, -1):
        c = rem[k] / lb[k][k]
        coeffs[k] = c
        for j in range(k + 1):
            rem[j] -= c * lb[k][j]
    if any(r != 0 for r in rem):
        raise AssertionError("Laguerre remainder")
    return coeffs


def laguerre_to_monomial_exact(coeffs: list[Fraction], alpha: Fraction) -> list[Fraction]:
    out = [Fraction(0)] * len(coeffs)
    for k, ck in enumerate(coeffs):
        for j, lv in enumerate(laguerre_coeffs_exact(k, alpha)):
            out[j] += ck * lv
    return out


def build_phat_factored(alpha_shift: Fraction, double_roots: list[Fraction]) -> list[Fraction]:
    poly = [alpha_shift, Fraction(1)]
    for s in double_roots:
        poly = mul_poly_exact(poly, [s * s, Fraction(-2) * s, Fraction(1)])
    return poly


def ce_rational_params(d: int, m_deg: int) -> tuple[Fraction, list[Fraction]]:
    if isinstance(d, bool) or not isinstance(d, int) or d < 2 or d > 24:
        raise ValueError(f"Dimension d must be an integer in 2..24, got {d!r}")
    if m_deg not in (3, 5):
        raise ValueError(f"Laguerre degree M must be 3 or 5, got {m_deg!r}")
    anc = {
        (4, 3): (Fraction(7, 4), [Fraction(19, 2)]), (4, 5): (Fraction(3, 2), [Fraction(7), Fraction(37, 2)]),
        (8, 3): (Fraction(2), [Fraction(27, 2)]), (8, 5): (Fraction(2), [Fraction(10), Fraction(22)]),
        (24, 3): (Fraction(9, 4), [Fraction(79, 4)]), (24, 5): (Fraction(2), [Fraction(24), Fraction(40)]),
    }
    if (d, m_deg) in anc:
        return anc[(d, m_deg)]
    if m_deg == 3:
        return (Fraction(7, 4) if d < 8 else Fraction(2), [Fraction(3 * d + 14, 2)])
    r0 = Fraction(d + 2) if d >= 6 else Fraction(2 * d + 6, 2)
    return (Fraction(3, 2) if d < 8 else Fraction(2), [r0, Fraction(3 * d + 26, 2)])


def verify_cohn_elkies_poly(
    d: int,
    phat_poly: list[Fraction],
    sample_points: list[Fraction] | None = None,
    u_cut_override: Fraction | None = None,
) -> dict:
    """Laguerre-Gaussian bound for integer d >= 2 (alpha = d/2 - 1 > -1, Vol = (u_cut/8)^(d/2)/Gamma(d/2+1))."""
    if isinstance(d, bool) or not isinstance(d, int) or d < 2:
        raise ValueError(f"Integer dimension d >= 2 required, got {d!r}")
    for s in (sample_points or []):
        if phat_poly and eval_poly_exact(phat_poly, s) < 0:
            raise ValueError(f"Cohn-Elkies dual negativity in d={d}: P_hat({s}) < 0")
    check_poly_nonnegative_on_halfline(d, phat_poly)

    alpha = Fraction(d, 2) - 1
    phat_0 = phat_poly[0]
    c_hat = monomial_to_laguerre_exact(phat_poly, alpha)
    p_poly = laguerre_to_monomial_exact([((-1) ** k) * ck for k, ck in enumerate(c_hat)], alpha)
    p_0 = p_poly[0]
    if p_0 <= 0:
        raise ValueError(f"Cohn-Elkies primal violation in d={d}: P(0)={p_0} <= 0")
    if p_poly[-1] >= 0:
        raise ValueError(f"Cohn-Elkies primal tail violation in d={d}: leading coeff {p_poly[-1]} >= 0")

    if u_cut_override is not None:
        u_cut = u_cut_override
    else:
        step, lp = Fraction(1, 16), Fraction(0)
        for idx in range(1, 1600):
            u = idx * step
            if eval_poly_exact(p_poly, u) > 0:
                lp = u
        lo, hi = lp, lp + step
        while eval_poly_exact(p_poly, hi) > 0:
            hi += step
        for _ in range(28):
            mid = (lo + hi) / 2
            if eval_poly_exact(p_poly, mid) > 0:
                lo = mid
            else:
                hi = mid
        u_cut = hi

    if u_cut <= 0:
        raise ValueError(f"Cutoff u_cut must be positive, got {u_cut}")
    shifted = shift_poly_exact(p_poly, u_cut)
    if any(c > 0 for c in shifted) or shifted[-1] >= 0:
        raise ValueError(f"Shifted polynomial P(u_cut + w) in d={d} has positive coefficient: {shifted}")

    vol = float((u_cut / 8) ** (d // 2) / math.factorial(d // 2)) if d % 2 == 0 else ((float(u_cut) / 8.0) ** (d / 2.0)) / math.gamma(d / 2.0 + 1.0)
    return {
        "dimension": d, "degree": len(phat_poly) - 1, "u_cut_approx": round(float(u_cut), 8),
        "r_cut": round(math.sqrt(float(u_cut) / (2.0 * math.pi)), 8),
        "p0_over_phat0": round(float(p_0 / phat_0), 8),
        "density_upper_bound": round(vol * float(p_0 / phat_0), 8),
        "shifted_nonpositive_checked": bool(1),
    }


def verify_cohn_elkies_bound(
    d: int, alpha_shift: Fraction, double_roots: list[Fraction],
    planted_defect: bool = False, u_cut_override: Fraction | None = None,
) -> dict:
    if isinstance(d, bool) or not isinstance(d, int) or d < 2:
        raise ValueError(f"Integer dimension d >= 2 required, got {d!r}")
    if not planted_defect and (alpha_shift <= 0 or not double_roots or any(s <= 0 for s in double_roots)):
        raise ValueError("alpha_shift and double_roots must be positive rationals")
    phat = build_phat_factored(alpha_shift, double_roots)
    if planted_defect:
        phat[0] -= Fraction(1, 2) * (alpha_shift + double_roots[0])
    out = verify_cohn_elkies_poly(d, phat, sample_points=double_roots, u_cut_override=u_cut_override)
    out["alpha_shift"], out["double_roots_u"] = float(alpha_shift), [float(s) for s in double_roots]
    return out


def verify_golay_g24_and_leech_kissing() -> dict:
    qr11, b_rows = {1, 3, 4, 5, 9}, []
    for i in range(11):
        row = 1 << 11
        for j in range(11):
            if (j - i) % 11 == 0 or (j - i) % 11 not in qr11:
                row |= 1 << j
        b_rows.append(row)
    b_rows.append((1 << 11) - 1)
    cws: list[tuple[int, int]] = [(0, 0)]
    for i in range(12):
        cws.extend([(lw ^ (1 << i), rw ^ b_rows[i]) for lw, rw in cws])
    wts: dict[int, int] = {}
    for lw, rw in cws:
        w = lw.bit_count() + rw.bit_count()
        wts[w] = wts.get(w, 0) + 1
    if wts != {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}:
        raise AssertionError(f"Invalid G24 weights: {wts}")
    ta, tb, tc = 4 * math.comb(24, 2), wts[8] * (2 ** 7), 24 * (2 ** 12)
    if ta + tb + tc != 196560:
        raise AssertionError("Leech kissing mismatch")
    return {
        "golay_codewords": len(cws), "weight_enumerator": {str(k): v for k, v in sorted(wts.items())},
        "leech_kissing_breakdown": {"type_2sq": ta, "type_octad": tb, "type_3_1": tc},
        "leech_kissing_number": ta + tb + tc,
    }


def verify_root_lattice_kissing() -> dict:
    a2 = sum(1 for a, b in itertools.product((-1, 0, 1), repeat=2) if a * a + a * b + b * b == 1)
    dn = {k: sum(1 for v in itertools.product((-1, 0, 1), repeat=k) if sum(x * x for x in v) == 2 and sum(v) % 2 == 0) for k in (3, 4, 5)}
    e8: list[tuple[int, ...]] = []
    for i, j in itertools.combinations(range(8), 2):
        for si, sj in itertools.product((-2, 2), repeat=2):
            v = [0] * 8
            v[i], v[j] = si, sj
            e8.append(tuple(v))
    e8.extend(b for b in itertools.product((-1, 1), repeat=8) if b.count(-1) % 2 == 0)
    out = {"A2": a2, "D3": dn[3], "D4": dn[4], "D5": dn[5], "E6": sum(1 for v in e8 if v[5] == v[6] == v[7]), "E7": sum(1 for v in e8 if v[6] == v[7]), "E8": len(e8)}
    if tuple(out.values()) != (6, 12, 24, 40, 72, 126, 240):
        raise AssertionError(f"Kissing mismatch: {out}")
    return out


def lattice_benchmark_for_dim(d: int, kl: dict, lk: int) -> dict:
    spec = {
        2: ("A_2", math.pi / math.sqrt(12.0), kl["A2"], "MATCHED_D2"),
        3: ("D_3", math.pi / (3.0 * math.sqrt(2.0)), kl["D3"], "MATCHED_HALES_2017"),
        4: ("D_4", (math.pi ** 2) / 16.0, kl["D4"], "OPEN_DENSITY_KISSING_24_MUSIN_2008"),
        5: ("D_5", (math.pi ** 2) / (15.0 * math.sqrt(2.0)), kl["D5"], "OPEN_DENSITY_D5_BENCHMARK"),
        6: ("E_6", (math.pi ** 3) / (48.0 * math.sqrt(3.0)), kl["E6"], "OPEN_DENSITY_E6_BENCHMARK"),
        7: ("E_7", (math.pi ** 3) / 105.0, kl["E7"], "OPEN_DENSITY_E7_BENCHMARK"),
        8: ("E_8", (math.pi ** 4) / 384.0, kl["E8"], "MATCHED_VIAZOVSKA_2017"),
        24: ("Leech", (math.pi ** 12) / math.factorial(12), lk, "MATCHED_CKMRV_2017"),
    }
    if d in spec:
        nm, dens, tau, st = spec[d]
    else:
        nm, dens, tau, st = f"D_{d}", (math.pi ** (d / 2.0)) / ((2.0 ** ((d + 2.0) / 2.0)) * math.gamma(d / 2.0 + 1.0)), 2 * d * (d - 1), "OPEN_DENSITY_CHECKERBOARD_BENCHMARK"
    return {"dimension": d, "lattice": nm, "density": round(dens, 8), "kissing": tau, "status": st}


def verify_solvers_js_table(js_text: str, all_dim_table: dict[str, dict]) -> None:
    m_tbl = re.search(r"const\s+M14_CE_TABLE\s*=\s*\{(.*?)\n\s*\};", js_text, re.S)
    if not m_tbl:
        raise AssertionError("M14_CE_TABLE block missing from solvers.mjs")
    rx = re.compile(r"^\s*(\d+):\s*\{\s*3:\s*\{\s*b:\s*([0-9.]+),\s*rc:\s*([0-9.]+)\s*\},\s*5:\s*\{\s*b:\s*([0-9.]+),\s*rc:\s*([0-9.]+)\s*\}\s*\}", re.M)
    rows = {int(m.group(1)): (float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5))) for m in rx.finditer(m_tbl.group(1))}
    if set(rows) != set(range(2, 25)):
        raise AssertionError(f"solvers.mjs M14_CE_TABLE keys drifted: {sorted(rows)}")
    for d, (b3, rc3, b5, rc5) in rows.items():
        c3, c5 = all_dim_table[str(d)]["deg3"], all_dim_table[str(d)]["deg5"]
        if abs(b3 - c3["density_upper_bound"]) > 1e-8 or abs(rc3 - round(c3["r_cut"], 4)) > 1e-4:
            raise AssertionError(f"solvers.mjs M=3 drift at d={d}")
        if abs(b5 - c5["density_upper_bound"]) > 1e-8 or abs(rc5 - round(c5["r_cut"], 4)) > 1e-4:
            raise AssertionError(f"solvers.mjs M=5 drift at d={d}")


def run_planted_defect_suite() -> None:
    ig = mul_poly_exact([Fraction(2), Fraction(1)], [Fraction(1, 64) - Fraction(1, 100), Fraction(-1, 4), Fraction(1)])
    cases = [
        ("dual_negativity", lambda: verify_cohn_elkies_bound(4, Fraction(7, 4), [Fraction(19, 2)], planted_defect=bool(1))),
        ("inter_grid_sturm", lambda: verify_cohn_elkies_poly(8, ig)),
        ("dual_negative_tail", lambda: verify_cohn_elkies_poly(8, [Fraction(100000), Fraction(0), Fraction(0), Fraction(0), Fraction(-1, 1000)])),
        ("even_degree_positive_tail", lambda: verify_cohn_elkies_poly(8, mul_poly_exact([Fraction(100), Fraction(-20), Fraction(1)], [Fraction(400), Fraction(-40), Fraction(1)]))),
        ("premature_cutoff_shift", lambda: verify_cohn_elkies_bound(8, Fraction(2), [Fraction(10), Fraction(22)], u_cut_override=Fraction(4))),
    ]
    caught: list[str] = []
    for label, fn in cases:
        try:
            fn()
        except ValueError as exc:
            caught.append(f"{label}: {exc}")
            continue
        raise RuntimeError(f"Planted {label} escaped")
    raise ValueError("Planted defect rejections: " + " | ".join(caught))


def run_verification(planted_defect: bool = False) -> dict:
    if planted_defect:
        run_planted_defect_suite()
    kl, gl = verify_root_lattice_kissing(), verify_golay_g24_and_leech_kissing()
    tbl: dict[str, dict] = {}
    for d in range(2, 25):
        li, c3, c5 = lattice_benchmark_for_dim(d, kl, gl["leech_kissing_number"]), verify_cohn_elkies_bound(d, *ce_rational_params(d, 3)), verify_cohn_elkies_bound(d, *ce_rational_params(d, 5))
        if not (li["density"] < c5["density_upper_bound"] < c3["density_upper_bound"]):
            raise AssertionError(f"Monotonicity violation at d={d}")
        tbl[str(d)] = {"lattice": li, "deg3": c3, "deg5": c5}

    lats = {f"d{d}_{n}": tbl[str(d)]["lattice"] for d, n in [(2, "A2"), (3, "D3"), (4, "D4"), (8, "E8"), (24, "Leech")]}
    bnds = {f"d{d}_deg{m}": tbl[str(d)][f"deg{m}"] for d in (4, 8, 24) for m in (3, 5)}
    pb = {"d4_deg3": 0.700415, "d4_deg5": 0.672477, "d8_deg3": 0.346486, "d8_deg5": 0.303541, "d24_deg3": 0.087466, "d24_deg5": 0.008955}
    pd = {"d2_A2": 0.906900, "d3_D3": 0.740480, "d4_D4": 0.616850, "d8_E8": 0.253670, "d24_Leech": 0.001930}
    pr = [("d8_deg3", "d8_E8", "1.3659", 4), ("d8_deg5", "d8_E8", "1.1966", 4), ("d24_deg3", "d24_Leech", "45.3", 1), ("d24_deg5", "d24_Leech", "4.64", 2)]
    for k, s in pb.items():
        if abs(bnds[k]["density_upper_bound"] - s) > 5e-7:
            raise AssertionError(f"Bound mismatch {k}")
    for k, s in pd.items():
        if abs(lats[k]["density"] - s) > 5e-7:
            raise AssertionError(f"Density mismatch {k}")
    for bk, lk, s, pl in pr:
        if f"{bnds[bk]['density_upper_bound'] / lats[lk]['density']:.{pl}f}" != s:
            raise AssertionError(f"Ratio mismatch {bk}/{lk}")
    if f"{(bnds['d4_deg5']['density_upper_bound'] / lats['d4_D4']['density'] - 1) * 100:.2f}%" != "9.02%" or f"{bnds['d8_deg5']['r_cut']:.4f}" != "1.6683":
        raise AssertionError("Printed gap or r_cut mismatch")

    if IN_REPO:
        fsrc, ssrc = ROOT / "tools/folios/math/m14.py", ROOT / "src/modules/solvers.mjs"
        txt = fsrc.read_text(encoding="utf-8")
        exp = [f"{v:.6f}" for v in pb.values()] + [f"{v:.6f}" for v in pd.values()] + [r[2] for r in pr] + ["9.02%", "1.6683", "quinta parte"]
        if any(x not in txt for x in exp) or "veintava parte" in txt:
            raise AssertionError("Folio m14.py drifted")
        verify_solvers_js_table(ssrc.read_text(encoding="utf-8"), tbl)

    return {
        "status": "PASS", "folio_id": "M.14", "slug": "m14", "planted_defect": planted_defect,
        "dimensions_checked": 23, "states_checked": 46, "lattices": lats, "kissing_enumerated": kl,
        "golay_g24": gl, "cohn_elkies_bounds": bnds, "all_dimensions": tbl,
        "d4_deg5_ratio_to_D4": round(bnds["d4_deg5"]["density_upper_bound"] / lats["d4_D4"]["density"], 6),
        "d8_deg5_ratio_to_E8": round(bnds["d8_deg5"]["density_upper_bound"] / lats["d8_E8"]["density"], 6),
        "d24_deg5_ratio_to_Leech": round(bnds["d24_deg5"]["density_upper_bound"] / lats["d24_Leech"]["density"], 6),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Folio M.14 sphere packing & Cohn-Elkies bounds.")
    ap.add_argument("--planted-defect", action="store_true", help="Run negative-control defect checks.")
    args = ap.parse_args()
    try:
        print(json.dumps(run_verification(planted_defect=args.planted_defect), indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "folio_id": "M.14", "error": str(exc)}, indent=2))
        return 1


if __name__ == "__main__":
    sys.exit(main())
