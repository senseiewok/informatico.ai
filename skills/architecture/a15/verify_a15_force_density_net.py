#!/usr/bin/env python3
"""Independent offline verifier for Folio A.15 (Cable-Net Form Finding with the Force Density Method).

Standard library only. Builds a square cable net (plan side L, N x N bays, edge nodes fixed),
assigns one force density q to every bar and one vertical load P = w a^2 to every free node,
and solves the linear force-density equations D x_free = p - D_f x_fixed for all three
coordinates. It then checks:

  * equilibrium at every free node to machine precision,
  * that the plan grid stays square under uniform q (the x and y equations are load-free),
  * that sag scales exactly with w / q (the z equations are linear),
  * the center sag, the largest bar force, and the ratio to the continuous membrane value
    z_c = k w L^2 / q, where k is the center value of the Poisson problem lap(u) = -1 on the
    unit square (summed here as a double Fourier series, not typed in),
  * that the discrete sag approaches z_c as the net is refined (N = 10, 20, 40),
  * and that the published page prints the same numbers.

Usage:
  python skills/architecture/a15/verify_a15_force_density_net.py
  python skills/architecture/a15/verify_a15_force_density_net.py --planted-defect
  python skills/architecture/a15/verify_a15_force_density_net.py --planted-defect=sign-flip

Model values for an idealized, weightless, inextensible-geometry cable net under a uniform
vertical load. This is an explanation of a form-finding method, not a design method:
none of its numbers may be used on a real structure.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no site pages to compare with
PAGES = (
    ROOT / "src" / "architecture" / "a15" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a15" / "index.html",
)

_DEFECT_ARG = next((a for a in sys.argv[1:] if a.startswith("--planted-defect")), "")
DEFECT = (_DEFECT_ARG.split("=", 1)[1] if "=" in _DEFECT_ARG else "drop-tributary") if _DEFECT_ARG else ""
VALID_DEFECTS = {"", "drop-tributary", "sign-flip"}

# Reference net (model values, not a real roof).
L_M = 30.0
N_BAYS = 10
Q_KN_M = 10.0
W_KN_M2 = 0.30


def poisson_centre_coefficient(terms: int = 401) -> float:
    """Center value of u on the unit square with lap(u) = -1 and u = 0 on the edge.

    u(x, y) = sum over odd m, n of 16 / (pi^4 m n (m^2 + n^2)) sin(m pi x) sin(n pi y).
    """
    total = 0.0
    for m in range(1, terms, 2):
        sm = 1.0 if (m // 2) % 2 == 0 else -1.0
        for n in range(1, terms, 2):
            sn = 1.0 if (n // 2) % 2 == 0 else -1.0
            total += sm * sn / (m * n * (m * m + n * n))
    return 16.0 * total / math.pi ** 4


def _solve_dense(a: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[piv][col]) < 1e-14:
            raise ValueError("Force density matrix is singular")
        m[col], m[piv] = m[piv], m[col]
        inv = 1.0 / m[col][col]
        for r in range(col + 1, n):
            f = m[r][col] * inv
            if f:
                row_r, row_c = m[r], m[col]
                for c in range(col, n + 1):
                    row_r[c] -= f * row_c[c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        s = m[r][n] - sum(m[r][c] * x[c] for c in range(r + 1, n))
        x[r] = s / m[r][r]
    return x


def build_net(n_bays: int, side_m: float):
    """Nodes on an (n+1) x (n+1) plan grid; bars join orthogonal neighbors."""
    a = side_m / n_bays
    nodes = [(i, j) for j in range(n_bays + 1) for i in range(n_bays + 1)]
    index = {ij: k for k, ij in enumerate(nodes)}
    bars = []
    for (i, j) in nodes:
        if i < n_bays:
            bars.append((index[(i, j)], index[(i + 1, j)]))
        if j < n_bays:
            bars.append((index[(i, j)], index[(i, j + 1)]))
    fixed = [k for k, (i, j) in enumerate(nodes) if i in (0, n_bays) or j in (0, n_bays)]
    coords = [[i * a, j * a, 0.0] for (i, j) in nodes]
    return a, nodes, bars, fixed, coords


def force_density_solve(
    side_m: float = L_M,
    n_bays: int = N_BAYS,
    q_kn_m: float = Q_KN_M,
    w_kn_m2: float = W_KN_M2,
    planted_defect: str = "",
) -> dict[str, object]:
    if side_m <= 0.0 or n_bays < 2:
        raise ValueError("Net side must be positive and the net needs at least 2 bays per side")
    if q_kn_m <= 0.0:
        raise ValueError("Force density must be positive for a tension-only net")
    a, nodes, bars, fixed, coords = build_net(n_bays, side_m)
    fixed_set = set(fixed)
    free = [k for k in range(len(nodes)) if k not in fixed_set]
    fpos = {k: r for r, k in enumerate(free)}
    nf = len(free)

    tributary = 1.0 if planted_defect == "drop-tributary" else a * a
    p_node = w_kn_m2 * tributary
    load_sign = 1.0 if planted_defect == "sign-flip" else -1.0  # gravity acts in -z

    d = [[0.0] * nf for _ in range(nf)]
    rhs = [[0.0] * nf for _ in range(3)]
    for (u, v) in bars:
        for s, t in ((u, v), (v, u)):
            if s in fpos:
                r = fpos[s]
                d[r][r] += q_kn_m
                if t in fpos:
                    d[r][fpos[t]] -= q_kn_m
                else:
                    for c in range(3):
                        rhs[c][r] += q_kn_m * coords[t][c]
    for r in range(nf):
        rhs[2][r] += load_sign * p_node

    sol = [_solve_dense(d, rhs[c]) for c in range(3)]
    xyz = [row[:] for row in coords]
    for k in free:
        for c in range(3):
            xyz[k][c] = sol[c][fpos[k]]

    # Equilibrium residual at each free node: sum of q (x_t - x_s) + p = 0.
    p_true = w_kn_m2 * a * a  # the true gravity load, independent of planted defects
    resid = [[0.0, 0.0, -p_true] for _ in range(nf)]
    forces = []
    for (u, v) in bars:
        dx = [xyz[v][c] - xyz[u][c] for c in range(3)]
        length = math.sqrt(sum(e * e for e in dx))
        forces.append(q_kn_m * length)
        for s, sign in ((u, 1.0), (v, -1.0)):
            if s in fpos:
                for c in range(3):
                    resid[fpos[s]][c] += sign * q_kn_m * dx[c]
    max_resid = max(abs(e) for row in resid for e in row)
    plan_drift = max(
        max(abs(xyz[k][0] - nodes[k][0] * a), abs(xyz[k][1] - nodes[k][1] * a)) for k in free
    )
    center_idx = nodes.index((n_bays // 2, n_bays // 2))
    sag = -xyz[center_idx][2]
    k_poisson = poisson_centre_coefficient()
    z_cont = k_poisson * w_kn_m2 * side_m ** 2 / q_kn_m
    return {
        "side_m": side_m,
        "n_bays": n_bays,
        "spacing_m": round(a, 3),
        "free_nodes": nf,
        "bars": len(bars),
        "fixed_nodes": len(fixed),
        "centre_line_sag_m": [-xyz[nodes.index((i, n_bays // 2))][2] for i in range(n_bays + 1)],
        "q_kn_m": q_kn_m,
        "w_kn_m2": w_kn_m2,
        "nodal_load_kn": round(p_node, 3),
        "centre_sag_m": sag,
        "max_bar_force_kn": max(forces),
        "min_bar_force_kn": min(forces),
        "max_residual_kn": max_resid,
        "plan_drift_m": plan_drift,
        "k_poisson": k_poisson,
        "continuous_sag_m": z_cont,
        "discrete_over_continuous": sag / z_cont if z_cont else float("nan"),
        "sag_over_span": sag / side_m,
    }


def centre_sag_cg(n_bays: int, side_m: float, q: float, w: float, tol: float = 1e-12) -> float:
    """Matrix-free conjugate gradient on q * (4 z_ij - sum of neighbors) = w a^2 (z = sag, + down)."""
    a = side_m / n_bays
    m = n_bays - 1
    b = [w * a * a] * (m * m)

    def apply(z):
        out = [0.0] * (m * m)
        for j in range(m):
            for i in range(m):
                k = j * m + i
                s = 4.0 * z[k]
                if i > 0:
                    s -= z[k - 1]
                if i < m - 1:
                    s -= z[k + 1]
                if j > 0:
                    s -= z[k - m]
                if j < m - 1:
                    s -= z[k + m]
                out[k] = q * s
        return out

    z = [0.0] * (m * m)
    r = b[:]
    p = r[:]
    rr = sum(e * e for e in r)
    for _ in range(10 * m * m):
        ap = apply(p)
        alpha = rr / sum(p[i] * ap[i] for i in range(len(p)))
        z = [z[i] + alpha * p[i] for i in range(len(z))]
        r = [r[i] - alpha * ap[i] for i in range(len(r))]
        rr_new = sum(e * e for e in r)
        if math.sqrt(rr_new) < tol:
            break
        p = [r[i] + (rr_new / rr) * p[i] for i in range(len(p))]
        rr = rr_new
    c = (m // 2) * m + (m // 2)
    return z[c]


def fmt(ref: dict[str, object]) -> dict[str, str]:
    return {
        "sag": f"{ref['centre_sag_m']:.3f} m",
        "force": f"{ref['max_bar_force_kn']:.2f} kN",
        "ratio": f"{ref['discrete_over_continuous']:.3f}",
        "cont": f"{ref['continuous_sag_m']:.3f} m",
        "span": f"1/{1.0 / ref['sag_over_span']:.1f}",
    }


def check_html_readouts(ref: dict[str, object]) -> list[str]:
    errs: list[str] = []
    f = fmt(ref)
    printed_values = (f["sag"], f["force"], f["ratio"], f["cont"], f["span"])
    for page in PAGES:
        if not page.is_file():
            errs.append(f"Missing built HTML page: {page.relative_to(ROOT).as_posix()}")
            continue
        txt = page.read_text(encoding="utf-8")
        strip = re.search(r'<div class="tp-readout-strip".*?</div>\s*</div>', txt, re.S)
        if not strip:
            errs.append(f"{page.relative_to(ROOT).as_posix()} has no readout strip")
            continue
        scope = strip.group(0)
        for shown in printed_values:
            if shown not in scope:
                errs.append(f"{page.relative_to(ROOT).as_posix()} missing readout value {shown!r}")
    return errs


def close(a: float, b: float, tol: float) -> bool:
    return abs(a - b) <= tol


def main() -> int:
    if DEFECT not in VALID_DEFECTS:
        print(json.dumps({"status": "FAIL", "error": f"Unknown planted defect {DEFECT!r}; expected one of {sorted(VALID_DEFECTS - {''})}"}))
        return 1
    ref = force_density_solve(planted_defect=DEFECT)
    stiff = force_density_solve(q_kn_m=2.0 * Q_KN_M, planted_defect=DEFECT)
    heavy = force_density_solve(w_kn_m2=2.0 * W_KN_M2, planted_defect=DEFECT)
    failures: list[str] = []

    # Printed reference values (tolerance on the value, not only its order).
    expected = {
        "centre_sag_m": (1.974, 0.0005),
        "max_bar_force_kn": (30.99, 0.005),
        "min_bar_force_kn": (30.00, 0.005),
        "continuous_sag_m": (1.989, 0.0005),
        "discrete_over_continuous": (0.992, 0.0005),
        "k_poisson": (0.07367, 0.000005),
    }
    for key, (val, tol) in expected.items():
        if not close(float(ref[key]), val, tol):
            failures.append(f"Expected {key}={val} (±{tol}), got {ref[key]}")

    for key, val in (("nodal_load_kn", 2.7), ("free_nodes", 81), ("bars", 220), ("fixed_nodes", 40)):
        if not close(float(ref[key]), val, 1e-9):
            failures.append(f"Expected {key}={val}, got {ref[key]}")
    if not close(1.0 / float(ref["sag_over_span"]), 15.2, 0.05):
        failures.append(f"Expected sag/span 1/15.2, got 1/{1.0 / float(ref['sag_over_span']):.2f}")

    # Every worked slider case the page prints: (q, w) -> (sag m, largest bar force kN, span ratio or None).
    cases = {
        (20.0, 0.30): (0.987, 60.50, None),
        (10.0, 0.60): (3.947, 33.80, None),
        (5.0, 0.30): (3.947, None, None),
        (30.0, 0.10): (0.219, 90.04, 136.8),
    }
    for (qc, wc), (sag_e, force_e, span_e) in cases.items():
        rc = force_density_solve(q_kn_m=qc, w_kn_m2=wc, planted_defect=DEFECT)
        if not close(float(rc["centre_sag_m"]), sag_e, 0.0005):
            failures.append(f"q={qc}, w={wc}: expected sag {sag_e} m, got {rc['centre_sag_m']:.4f}")
        if force_e is not None and not close(float(rc["max_bar_force_kn"]), force_e, 0.005):
            failures.append(f"q={qc}, w={wc}: expected s_max {force_e} kN, got {rc['max_bar_force_kn']:.3f}")
        if span_e is not None and not close(1.0 / float(rc["sag_over_span"]), span_e, 0.05):
            failures.append(f"q={qc}, w={wc}: expected sag/span 1/{span_e}, got 1/{1.0 / float(rc['sag_over_span']):.2f}")

    # The drawn center-line section (30 px per meter below y = 60) must match the solve.
    a15_src = ROOT / "tools" / "folios" / "architecture" / "a15.py"
    if IN_REPO:
        mp = re.search(r'id="tp-a15-profile" points="([^"]+)"', a15_src.read_text(encoding="utf-8"))
        if not mp:
            failures.append("a15.py has no tp-a15-profile polyline")
        else:
            drawn = [(float(p.split(",")[1]) - 60.0) / 30.0 for p in mp.group(1).split()]
            solved = [float(z) for z in ref["centre_line_sag_m"]]
            if len(drawn) != len(solved) or any(abs(d - s) > 0.002 for d, s in zip(drawn, solved)):
                failures.append(f"Drawn section {drawn} does not match solved center line {[round(s, 3) for s in solved]}")

    if float(ref["max_residual_kn"]) > 1e-9:
        failures.append(f"Equilibrium residual too large: {ref['max_residual_kn']:.3e} kN")
    if float(ref["plan_drift_m"]) > 1e-9:
        failures.append(f"Plan grid moved under uniform q: drift {ref['plan_drift_m']:.3e} m")
    if float(ref["min_bar_force_kn"]) <= 0.0:
        failures.append(f"A bar went slack or into compression: {ref['min_bar_force_kn']}")
    if float(ref["centre_sag_m"]) <= 0.0:
        failures.append(f"Net sags upward under gravity: center sag {ref['centre_sag_m']}")

    r_q = float(ref["centre_sag_m"]) / float(stiff["centre_sag_m"])
    r_w = float(heavy["centre_sag_m"]) / float(ref["centre_sag_m"])
    if not close(r_q, 2.0, 1e-9):
        failures.append(f"Doubling q did not halve the sag exactly: ratio {r_q:.12f}")
    if not close(r_w, 2.0, 1e-9):
        failures.append(f"Doubling w did not double the sag exactly: ratio {r_w:.12f}")

    # Refinement: discrete center sag approaches the continuous membrane value.
    k = float(ref["k_poisson"])
    conv = {}
    for nb in (10, 20, 40):
        z = centre_sag_cg(nb, L_M, Q_KN_M, W_KN_M2)
        if DEFECT == "drop-tributary":
            z = z / ((L_M / nb) ** 2)
        if DEFECT == "sign-flip":
            z = -z
        conv[nb] = z / (k * W_KN_M2 * L_M ** 2 / Q_KN_M)
    if not close(conv[10], float(ref["discrete_over_continuous"]), 1e-6):
        failures.append(f"CG and dense solves disagree at N=10: {conv[10]} vs {ref['discrete_over_continuous']}")
    if not (conv[10] < conv[20] < conv[40] < 1.0 and abs(1.0 - conv[40]) < 0.003):
        failures.append(f"Refinement does not approach the continuous value: {conv}")
    # Second-order convergence: halving the bar spacing cuts the gap by about four.
    order = [(1.0 - conv[10]) / (1.0 - conv[20]), (1.0 - conv[20]) / (1.0 - conv[40])]
    if not all(3.8 < o < 4.2 for o in order):
        failures.append(f"Gap does not shrink about fourfold per halving: {order}")
    for got, want, tol, name in (
        (conv[20], 0.99804, 5e-6, "ratio at 20 bays"),
        (conv[40], 0.99951, 5e-6, "ratio at 40 bays"),
        (order[0], 3.961, 5e-4, "gap shrink 10->20"),
        (order[1], 3.990, 5e-4, "gap shrink 20->40"),
    ):
        if not close(got, want, tol):
            failures.append(f"Expected {name}={want}, got {got:.6f}")

    # The page's sliders use two constants; they must match this solve.
    kd = float(ref["centre_sag_m"]) / (W_KN_M2 * L_M ** 2 / Q_KN_M)
    a_sp = L_M / N_BAYS
    dz_edge = math.sqrt(max(0.0, (float(ref["max_bar_force_kn"]) / Q_KN_M) ** 2 - a_sp ** 2))
    ce = dz_edge / (W_KN_M2 / Q_KN_M)
    js = ROOT / "src" / "modules" / "solvers.mjs"
    if IN_REPO:
        jt = js.read_text(encoding="utf-8")
        mk = re.search(r"A15_SAG_COEFF\s*=\s*([0-9.]+)", jt)
        me = re.search(r"A15_EDGE_DROP_COEFF\s*=\s*([0-9.]+)", jt)
        mp_k = re.search(r"A15_POISSON_K\s*=\s*([0-9.]+)", jt)
        if not mp_k or not close(float(mp_k.group(1)), k, 5e-6):
            failures.append(f"solvers.mjs A15_POISSON_K missing or not {k:.5f}")
        if not mk or not me:
            failures.append("solvers.mjs is missing A15_SAG_COEFF or A15_EDGE_DROP_COEFF")
        else:
            if not close(float(mk.group(1)), kd, 5e-6):
                failures.append(f"solvers.mjs A15_SAG_COEFF={mk.group(1)} but the solve gives {kd:.6f}")
            if not close(float(me.group(1)), ce, 5e-3):
                failures.append(f"solvers.mjs A15_EDGE_DROP_COEFF={me.group(1)} but the solve gives {ce:.3f}")

    # Negative tests name the error they expect.
    for bad, pattern in (
        ({"q_kn_m": -1.0}, r"Force density must be positive"),
        ({"n_bays": 1}, r"at least 2 bays"),
        ({"side_m": 0.0}, r"Net side must be positive"),
    ):
        try:
            force_density_solve(**bad)
            failures.append(f"Negative test {bad} did not raise")
        except ValueError as exc:
            if not re.search(pattern, str(exc)):
                failures.append(f"Negative test {bad} raised the wrong error: {exc}")

    if IN_REPO:
        failures.extend(check_html_readouts(ref))

    payload = {
        "status": "FAIL" if failures else "PASS",
        "folio_id": "A.15",
        "planted_defect": DEFECT or None,
        "reference_net": {k2: (round(v, 6) if isinstance(v, float) else v) for k2, v in ref.items()},
        "printed": fmt(ref),
        "halve_on_double_q": round(r_q, 9),
        "double_on_double_w": round(r_w, 9),
        "refinement_ratio": {str(nb): round(v, 5) for nb, v in conv.items()},
        "gap_shrink_per_halving": [round(o, 3) for o in order],
        "js_sag_coeff": round(kd, 6),
        "js_edge_drop_coeff": round(ce, 3),
        "failures": failures,
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
