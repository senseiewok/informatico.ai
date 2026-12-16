#!/usr/bin/env python3
"""BOUNTY-M1 Harness — Erdős Sidon B_2 Sets (Golomb Rulers) & Erdős–Turán–Lindström Bound.
Worked Python example; not a prize entry and does not run Lean 4.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections.abc import Sequence


def _validate_positive_int(value: int, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a positive integer, got {value!r}")
    return value


def _validate_elements(elements: Sequence[int]) -> list[int]:
    if isinstance(elements, (str, bytes)) or not isinstance(elements, Sequence):
        raise ValueError("elements must be a sequence of integers")
    out: list[int] = []
    for item in elements:
        if isinstance(item, bool) or not isinstance(item, int):
            raise ValueError(f"every element must be an integer, got {item!r}")
        out.append(item)
    return out


def erdos_turan_lindstrom_bound(limit_n: int) -> float:
    n = _validate_positive_int(limit_n, "limit_n")
    return math.sqrt(n) + (n ** 0.25) + 1.0


def mian_chowla_sidon(limit_n: int) -> list[int]:
    n = _validate_positive_int(limit_n, "limit_n")
    sidon: list[int] = []
    sums: set[int] = set()
    for c in range(1, n + 1):
        new_sums = {c + s for s in sidon} | {2 * c}
        if new_sums.isdisjoint(sums):
            sidon.append(c)
            sums |= new_sums
    return sidon


def count_sidon_b2_collisions(elements: Sequence[int]) -> tuple[int, int]:
    elems = _validate_elements(elements)
    seen: set[int] = set()
    collisions = 0
    for i, a in enumerate(elems):
        for j in range(i, len(elems)):
            s = a + elems[j]
            if s in seen:
                collisions += 1
            else:
                seen.add(s)
    return len(seen), collisions


def verify_sidon_b2(elements: Sequence[int]) -> bool:
    elems = _validate_elements(elements)
    return len(set(elems)) == len(elems) and count_sidon_b2_collisions(elems)[1] == 0


def verify_sidon_benchmark(
    limit_n: int = 500,
    candidate_elements: Sequence[int] | None = None,
) -> dict:
    n = _validate_positive_int(limit_n, "limit_n")
    mc = mian_chowla_sidon(n)
    elems = list(mc) if candidate_elements is None else _validate_elements(candidate_elements)
    if not elems:
        raise ValueError("candidate_elements must not be empty")
    distinct = len(set(elems)) == len(elems)
    in_interval = distinct and all(1 <= x <= n for x in elems)
    unique_sums, collisions = count_sidon_b2_collisions(elems)
    pairwise_unique = distinct and collisions == 0
    bound = erdos_turan_lindstrom_bound(n)
    within_bound = len(elems) < bound
    passes = in_interval and pairwise_unique and within_bound
    return {
        "bounty_id": "BOUNTY-M1",
        "N": n,
        "mian_chowla_cardinality": len(mc),
        "candidate_cardinality": len(elems),
        "erdos_turan_upper_bound": round(bound, 4),
        "unique_pairwise_sums": unique_sums,
        "collision_count": collisions,
        "in_interval": in_interval,
        "pairwise_sums_unique": pairwise_unique,
        "within_upper_bound": within_bound,
        "passes_sidon_benchmark": passes,
        "verdict": "PASS" if passes else "FAIL",
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="BOUNTY-M1 Sidon B_2 verifier.")
    ap.add_argument("--planted-defect", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(sys.argv[1:] if argv is None else argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if args.planted_defect:
        mc = mian_chowla_sidon(500)
        c1 = verify_sidon_benchmark(500, mc[:-1] + [7])
        extras = [x for x in range(1, 501) if x not in set(mc)][: 31 - len(mc)]
        c2 = verify_sidon_benchmark(500, sorted(mc + extras))
        c3 = verify_sidon_benchmark(500, mian_chowla_sidon(600))
        caught = (
            not c1["passes_sidon_benchmark"] and c1["in_interval"] and c1["within_upper_bound"] and not c1["pairwise_sums_unique"]
            and not c2["passes_sidon_benchmark"] and c2["in_interval"] and not c2["within_upper_bound"] and not c2["pairwise_sums_unique"]
            and not c3["passes_sidon_benchmark"] and c3["pairwise_sums_unique"] and c3["within_upper_bound"] and not c3["in_interval"]
        )
        rep = {
            "bounty_id": "BOUNTY-M1",
            "planted_defect": True,
            "sub_bound_collision_case": c1,
            "envelope_breach_case": c2,
            "horizon_escape_case": c3,
            "verdict": "FAIL" if caught else "PASS",
        }
        print(json.dumps(rep, indent=2))
        return 1 if rep["verdict"] == "FAIL" else 0

    rep = verify_sidon_benchmark(500)
    if args.json:
        print(json.dumps(rep, indent=2))
    else:
        print(f"[BOUNTY-M1] N={rep['N']}: |A_MC|={rep['mian_chowla_cardinality']} < bound {rep['erdos_turan_upper_bound']:.4f} · Unique sums={rep['unique_pairwise_sums']} · {rep['verdict']}")
    return 0 if rep["passes_sidon_benchmark"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
