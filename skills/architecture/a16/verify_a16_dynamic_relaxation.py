#!/usr/bin/env python3
"""Independent offline verifier for Folio A.16 (Dynamic Relaxation with Kinetic Damping on a Cable Net).

Standard library only. It rebuilds the A.15 model net (30.0 m square, 10 x 10 bays, edge nodes fixed, one
force density q in every bar, a uniform load w lumped at the free nodes) and finds its sag a second way: by
letting a fictitious dynamic system move until it stops. For the vertical sag z (measured downward) of free
node i the residual is

    R_i = w a^2 - q (4 z_i - sum of the four neighbouring z)         (neighbours on the edge have z = 0)

and each free node is given a fictitious mass m. The explicit (leapfrog) update with time step dt is

    v <- v + (dt / m) R ;  z <- z + dt v

Without damping that system oscillates forever, so energy has to be removed. Two ways are compared:

  * kinetic damping: when the kinetic energy passes a peak, go back to the position where the fastest step began
    (the position before the previous update), set every velocity to zero and carry on;
  * viscous damping: a constant factor on the velocity, found here by scanning 0.01 to 0.99 in steps of 0.01 for
    the fewest steps to the tolerance.

It checks:

  * the converged sag equals the direct force density solve (the dense elimination below, which repeats the
    A.15 solve) to better than 1e-6 m, and every free-node residual falls under 1e-9 kN;
  * the largest eigenvalue of D = q * (4 I - neighbour sum), found by power iteration, equals the closed form
    4 q (1 + cos(pi / N)), and the explicit scheme is stable below dt_max = 2 sqrt(m / lambda_max) and blows up
    just above it;
  * how many steps each damping rule needs (the counts printed on the page);
  * that the published pages print the same numbers.

Usage:
  python skills/architecture/a16/verify_a16_dynamic_relaxation.py
  python skills/architecture/a16/verify_a16_dynamic_relaxation.py --planted-defect
  python skills/architecture/a16/verify_a16_dynamic_relaxation.py --planted-defect=no-reset

Model values for an idealized, weightless, inextensible-geometry cable net under a uniform vertical load,
with fictitious masses that have no physical meaning. This is an explanation of a solution method, not a
design method: none of its numbers may be used on a real structure.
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
    ROOT / "src" / "architecture" / "a16" / "index.html",
    ROOT / "src" / "es-mx" / "architecture" / "a16" / "index.html",
)

_DEFECT_ARG = next((a for a in sys.argv[1:] if a.startswith("--planted-defect")), "")
DEFECT = (_DEFECT_ARG.split("=", 1)[1] if "=" in _DEFECT_ARG else "step-over-limit") if _DEFECT_ARG else ""
VALID_DEFECTS = {"", "step-over-limit", "no-reset"}

# Reference net (the A.15 model net; model values, not a real roof).
L_M = 30.0
N_BAYS = 10
Q_KN_M = 10.0
W_KN_M2 = 0.30
MASS_T = 1.0  # fictitious nodal mass in tonnes (kN s^2 / m): it has no physical meaning
DT_S = 0.10  # reference time step in seconds
TOL_KN = 1e-9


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


def direct_sag(n_bays: int = N_BAYS, side_m: float = L_M, q: float = Q_KN_M, w: float = W_KN_M2) -> list[float]:
    """The A.15 force density solve for the sag: q (4 z_i - sum of neighbours) = w a^2, dense elimination."""
    a = side_m / n_bays
    m = n_bays - 1
    d = [[0.0] * (m * m) for _ in range(m * m)]
    for j in range(m):
        for i in range(m):
            k = j * m + i
            d[k][k] = 4.0 * q
            if i > 0:
                d[k][k - 1] = -q
            if i < m - 1:
                d[k][k + 1] = -q
            if j > 0:
                d[k][k - m] = -q
            if j < m - 1:
                d[k][k + m] = -q
    return _solve_dense(d, [w * a * a] * (m * m))


def residual(z: list[float], n_bays: int, side_m: float, q: float, w: float) -> list[float]:
    a = side_m / n_bays
    m = n_bays - 1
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
            out[k] = w * a * a - q * s
    return out


def lambda_max_power(n_bays: int = N_BAYS, q: float = Q_KN_M, iters: int = 4000) -> float:
    """Largest eigenvalue of D = q (4 I - neighbour sum) on the free nodes, by power iteration."""
    m = n_bays - 1
    # Start from a checkerboard-like vector: it overlaps the highest mode.
    x = [1.0 if (i + j) % 2 == 0 else -1.0 for j in range(m) for i in range(m)]
    x = [v + 0.01 * math.sin(0.7 * k + 1.0) for k, v in enumerate(x)]
    lam = 0.0
    for _ in range(iters):
        y = [-r for r in residual(x, n_bays, 0.0 + 1.0, q, 0.0)]  # w = 0: D x = -R
        lam_new = sum(a * b for a, b in zip(x, y)) / sum(a * a for a in x)
        norm = math.sqrt(sum(v * v for v in y))
        x = [v / norm for v in y]
        if abs(lam_new - lam) < 1e-13:
            lam = lam_new
            break
        lam = lam_new
    return lam


def lambda_range_closed_form(n_bays: int = N_BAYS, q: float = Q_KN_M) -> tuple[float, float]:
    c = math.cos(math.pi / n_bays)
    return 4.0 * q * (1.0 - c), 4.0 * q * (1.0 + c)


def relax(
    mode: str,
    *,
    dt: float = DT_S,
    mass: float = MASS_T,
    damping: float = 0.0,
    n_bays: int = N_BAYS,
    side_m: float = L_M,
    q: float = Q_KN_M,
    w: float = W_KN_M2,
    max_steps: int = 5000,
    tol: float = TOL_KN,
    planted_defect: str = "",
) -> dict[str, float | int | bool | list[float]]:
    """Explicit dynamic relaxation of the sag; returns the final sag field and step counts.

    mode = "kinetic": reset the velocities to zero at each kinetic-energy peak.
    mode = "viscous": multiply the velocity by (1 - damping) every step.
    """
    if mode not in ("kinetic", "viscous"):
        raise ValueError("Damping mode must be 'kinetic' or 'viscous'")
    if dt <= 0.0 or mass <= 0.0:
        raise ValueError("Time step and mass must be positive")
    m = n_bays - 1
    n = m * m
    z = [0.0] * n
    z_prev = z[:]
    v = [0.0] * n
    ke_prev = 0.0
    ke_prev2 = 0.0
    resets = 0
    for step in range(1, max_steps + 1):
        r = residual(z, n_bays, side_m, q, w)
        if max(abs(e) for e in r) < tol:
            return {
                "diverged": False,
                "converged": True,
                "steps": step - 1,
                "resets": resets,
                "z": z,
                "residual_kn": max(abs(e) for e in r),
                "centre_sag_m": z[(m // 2) * m + (m // 2)],
            }
        # Explicit update: velocity first, then position.
        v = [vi + (dt / mass) * ri for vi, ri in zip(v, r)]
        if mode == "viscous":
            v = [vi * (1.0 - damping) for vi in v]
        z_new = [zi + dt * vi for zi, vi in zip(z, v)]
        ke = 0.5 * mass * sum(vi * vi for vi in v)
        if mode == "kinetic" and planted_defect != "no-reset":
            # The kinetic energy rose and then fell: the peak was at the previous step. Go back to the position
            # where that step began, zero every velocity, and carry on from rest.
            if ke < ke_prev and ke_prev >= ke_prev2 and ke_prev > 0.0:
                z = z_prev[:]
                v = [0.0] * n
                resets += 1
                ke_prev = 0.0
                ke_prev2 = 0.0
                continue
        z_prev, z = z, z_new
        ke_prev2, ke_prev = ke_prev, ke
        if not all(math.isfinite(e) for e in z) or max(abs(e) for e in z) > 1e12:
            return {"diverged": True, "converged": False, "steps": step, "resets": resets, "z": z, "residual_kn": float("inf")}
    final_resid = max(abs(e) for e in residual(z, n_bays, side_m, q, w))
    return {
        "diverged": False,
        "converged": False,
        "steps": max_steps,
        "resets": resets,
        "z": z,
        "residual_kn": final_resid,
        "centre_sag_m": z[(m // 2) * m + (m // 2)],
    }


def best_viscous(dt: float, mass: float, q: float, n_bays: int = N_BAYS) -> tuple[float, dict]:
    """Scan the viscous factor and return the one that reaches the tolerance in the fewest steps."""
    best = (0.0, {"steps": 10 ** 9})
    for k in range(1, 100):
        c = k / 100.0
        res = relax("viscous", dt=dt, mass=mass, damping=c, q=q, n_bays=n_bays)
        if res.get("converged") and res["steps"] < best[1]["steps"]:
            best = (c, res)
    return best


def stability_limit(mass: float, q: float, n_bays: int = N_BAYS) -> float:
    return 2.0 * math.sqrt(mass / lambda_range_closed_form(n_bays, q)[1])


def fmt(ref: dict[str, object]) -> dict[str, str]:
    return {
        "dt_max": f"{ref['dt_max_s']:.4f} s",
        "lam_max": f"{ref['lambda_max_kn_m']:.3f} kN/m",
        "kinetic": f"{ref['kinetic_steps']} steps",
        "viscous": f"{ref['viscous_steps']} steps",
        "sag": f"{ref['centre_sag_m']:.3f} m",
        "cond": f"{ref['condition_number']:.1f}",
    }


def check_html_readouts(ref: dict[str, object]) -> list[str]:
    errs: list[str] = []
    f = fmt(ref)
    printed_values = (f["dt_max"], f["kinetic"], f["sag"])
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


def reference_run(planted_defect: str = "") -> dict[str, object]:
    direct = direct_sag()
    m = N_BAYS - 1
    centre = (m // 2) * m + (m // 2)
    dt = DT_S
    if planted_defect == "step-over-limit":
        dt = 1.05 * stability_limit(MASS_T, Q_KN_M)
    kin = relax("kinetic", dt=dt, planted_defect=planted_defect)
    lam_lo, lam_hi = lambda_range_closed_form()
    c_visc, visc = best_viscous(DT_S, MASS_T, Q_KN_M)
    gap = max(abs(zi - di) for zi, di in zip(kin["z"], direct)) if not kin["diverged"] else float("inf")
    return {
        "direct_centre_sag_m": direct[centre],
        "centre_sag_m": kin.get("centre_sag_m", float("nan")),
        "max_gap_to_direct_m": gap,
        "kinetic_diverged": kin["diverged"],
        "kinetic_converged": bool(kin.get("converged")),
        "kinetic_steps": kin["steps"],
        "kinetic_resets": kin["resets"],
        "kinetic_residual_kn": kin["residual_kn"],
        "viscous_factor": c_visc,
        "viscous_steps": visc["steps"],
        "lambda_min_kn_m": lam_lo,
        "lambda_max_kn_m": lam_hi,
        "condition_number": lam_hi / lam_lo,
        "dt_max_s": stability_limit(MASS_T, Q_KN_M),
        "dt_s": dt,
    }


def main() -> int:
    if DEFECT not in VALID_DEFECTS:
        print(json.dumps({"status": "FAIL", "error": f"Unknown planted defect {DEFECT!r}; expected one of {sorted(VALID_DEFECTS - {''})}"}))
        return 1
    ref = reference_run(DEFECT)
    failures: list[str] = []

    # Convergence to the direct solve.
    if ref["kinetic_diverged"]:
        failures.append("Kinetic damping run diverged at the reference time step")
    else:
        if not ref["kinetic_converged"]:
            failures.append(f"Kinetic damping did not reach {TOL_KN} kN in the step budget (residual {ref['kinetic_residual_kn']:.3e})")
        if float(ref["max_gap_to_direct_m"]) > 1e-6:
            failures.append(f"Relaxed sag differs from the direct solve by {ref['max_gap_to_direct_m']:.3e} m")
        if float(ref["kinetic_residual_kn"]) > TOL_KN:
            failures.append(f"Residual {ref['kinetic_residual_kn']:.3e} kN above {TOL_KN}")

    # Printed values (tolerance on the value, not only its order).
    expected = {
        "direct_centre_sag_m": (1.974, 0.0005),
        "centre_sag_m": (1.974, 0.0005),
        "dt_max_s": (0.2264, 0.00005),
        "lambda_max_kn_m": (78.042, 0.0005),
        "lambda_min_kn_m": (1.958, 0.0005),
        "condition_number": (39.9, 0.05),
    }
    for key, (val, tol) in expected.items():
        if not close(float(ref[key]), val, tol):
            failures.append(f"Expected {key}={val} (±{tol}), got {ref[key]}")
    expected_steps = {"kinetic_steps": 231, "kinetic_resets": 30, "viscous_steps": 187}
    for key, val in expected_steps.items():
        if int(ref[key]) != val:
            failures.append(f"Expected {key}={val}, got {ref[key]}")

    # The closed-form eigenvalue range against power iteration.
    lam_pi = lambda_max_power()
    if not close(lam_pi, float(ref["lambda_max_kn_m"]), 1e-6):
        failures.append(f"Power iteration gives lambda_max={lam_pi:.6f}, closed form {ref['lambda_max_kn_m']:.6f}")

    # Stability: stable just under the limit, divergent just over it.
    dt_lim = float(ref["dt_max_s"])
    under = relax("viscous", dt=0.98 * dt_lim, damping=0.0, max_steps=3000)
    over = relax("viscous", dt=1.02 * dt_lim, damping=0.0, max_steps=3000)
    zmax_under = max(abs(e) for e in under["z"]) if not under["diverged"] else float("inf")
    if under["diverged"] or zmax_under > 50.0:
        failures.append(f"Undamped scheme at 0.98 dt_max grew without bound (max |z| {zmax_under})")
    if not over["diverged"]:
        failures.append("Undamped scheme at 1.02 dt_max did not diverge")

    # Doubling q at fixed mass shrinks dt_max by sqrt(2); doubling mass raises it by sqrt(2).
    if not close(stability_limit(MASS_T, 2.0 * Q_KN_M) * math.sqrt(2.0), dt_lim, 1e-12):
        failures.append("dt_max does not scale as 1/sqrt(q)")
    if not close(stability_limit(2.0 * MASS_T, Q_KN_M) / math.sqrt(2.0), dt_lim, 1e-12):
        failures.append("dt_max does not scale as sqrt(m)")

    # Worked slider cases the page prints: (q, mass) -> dt_max (s).
    for (qc, mc), want in {(20.0, 1.0): 0.1601, (10.0, 4.0): 0.4528, (30.0, 0.25): 0.0654}.items():
        got = stability_limit(mc, qc)
        if not close(got, want, 0.00005):
            failures.append(f"q={qc}, m={mc}: expected dt_max {want}, got {got:.5f}")

    # Kinetic damping converges to the same sag at other loads and force densities (the answer does not depend on the path).
    for qc, wc in ((20.0, 0.30), (10.0, 0.60)):
        dtc = 0.5 * stability_limit(MASS_T, qc)
        rc = relax("kinetic", q=qc, w=wc, dt=dtc, planted_defect=DEFECT)
        dc = direct_sag(q=qc, w=wc)
        mm = N_BAYS - 1
        if rc["diverged"] or max(abs(zi - di) for zi, di in zip(rc["z"], dc)) > 1e-6:
            failures.append(f"Kinetic relaxation at q={qc}, w={wc} did not reach the direct solve")

    # Step counts the page prints for other time steps, and where this implementation stops converging.
    for dtc, want_steps in ((0.05, 357), (0.12, 196)):
        rc = relax("kinetic", dt=dtc, planted_defect=DEFECT)
        if not rc.get("converged") or int(rc["steps"]) != want_steps:
            failures.append(f"Kinetic damping at dt={dtc}: expected {want_steps} steps, got {rc['steps']} (converged={rc.get('converged')})")
    for dtc in (0.15, 0.20):
        rc = relax("kinetic", dt=dtc, planted_defect=DEFECT)
        if rc.get("converged"):
            failures.append(f"Kinetic damping at dt={dtc} converged; the page says it does not within 5,000 steps")
    # Tuned viscous damping is faster than untuned kinetic damping at the reference step (the page says so), and
    # the plain scheme with no damping never settles.
    if int(ref["viscous_steps"]) >= int(ref["kinetic_steps"]):
        failures.append(f"Best viscous ({ref['viscous_steps']}) is not faster than kinetic ({ref['kinetic_steps']}) at dt={DT_S}")
    if not close(float(ref["viscous_factor"]), 0.22, 1e-9):
        failures.append(f"Expected best viscous factor 0.22, got {ref['viscous_factor']}")
    undamped = relax("viscous", dt=DT_S, damping=0.0, max_steps=3000)
    if undamped.get("converged"):
        failures.append("An undamped run settled; energy should not leave the system")

    # The drawn sag field is the same one A.15 draws: its centre line must match the direct solve.
    a16_src = ROOT / "tools" / "folios" / "architecture" / "a16.py"
    if IN_REPO:
        mp = re.search(r'id="tp-a16-profile" points="([^"]+)"', a16_src.read_text(encoding="utf-8"))
        if not mp:
            failures.append("a16.py has no tp-a16-profile polyline")
        else:
            direct = direct_sag()
            mm = N_BAYS - 1
            solved = [0.0] + [direct[(mm // 2) * mm + i] for i in range(mm)] + [0.0]
            drawn = [(float(p.split(",")[1]) - 60.0) / 30.0 for p in mp.group(1).split()]
            if len(drawn) != len(solved) or any(abs(d - s) > 0.002 for d, s in zip(drawn, solved)):
                failures.append(f"Drawn section {drawn} does not match solved centre line {[round(s, 3) for s in solved]}")

    # The page's sliders use the closed form for dt_max and the A.15 sag coefficient.
    js = ROOT / "src" / "modules" / "solvers.mjs"
    if IN_REPO:
        jt = js.read_text(encoding="utf-8")
        mk = re.search(r"A16_LAMBDA_COEFF\s*=\s*([0-9.]+)", jt)
        ms = re.search(r"A16_SAG_COEFF\s*=\s*([0-9.]+)", jt)
        want_lam = lambda_range_closed_form()[1] / Q_KN_M
        want_sag = float(ref["direct_centre_sag_m"]) / (W_KN_M2 * L_M ** 2 / Q_KN_M)
        if not mk or not close(float(mk.group(1)), want_lam, 5e-6):
            failures.append(f"solvers.mjs A16_LAMBDA_COEFF missing or not {want_lam:.6f}")
        if not ms or not close(float(ms.group(1)), want_sag, 5e-6):
            failures.append(f"solvers.mjs A16_SAG_COEFF missing or not {want_sag:.6f}")

    # Other numbers the page prints.
    if not close(DT_S / dt_lim, 0.44, 0.005):
        failures.append(f"Reference step is {DT_S / dt_lim:.4f} of the limit, not 0.44")
    if not close(DT_S / stability_limit(MASS_T, 2.0 * Q_KN_M), 0.62, 0.005):
        failures.append("At q=20 the reference step is not 0.62 of the limit")
    if not close(DT_S / stability_limit(0.25, 30.0), 1.53, 0.005):
        failures.append("At q=30, m=0.25 the reference step is not 1.53 times the limit")
    if not close(stability_limit(4.0, Q_KN_M) / dt_lim, 2.0, 1e-9):
        failures.append("Quadrupling the mass did not double the limit")
    if not close(dt_lim * math.sqrt(2.0), 0.3202, 0.00005):
        failures.append("Doubling the mass does not give 0.3202 s")
    want_sag_30 = float(ref["direct_centre_sag_m"]) * Q_KN_M / 30.0
    if not close(want_sag_30, 0.658, 0.0005):
        failures.append(f"Sag at q=30 is {want_sag_30:.4f} m, not 0.658 m")
    if not close(L_M / float(ref["direct_centre_sag_m"]), 15.2, 0.05):
        failures.append("Span over sag is not 15.2")
    visc_005 = best_viscous(0.05, MASS_T, Q_KN_M)
    if int(visc_005[1]["steps"]) != 364:
        failures.append(f"Best viscous at dt=0.05 needs {visc_005[1]['steps']} steps, not 364")
    for dtc in (0.15, 0.20):
        rc = relax("kinetic", dt=dtc, planted_defect=DEFECT)
        if int(rc["resets"]) < 1000:
            failures.append(f"Kinetic damping at dt={dtc} restored only {rc['resets']} times; the page says again and again")

    # Negative tests name the error they expect.
    for bad, pattern in (
        ({"mode": "mystery"}, r"Damping mode must be"),
        ({"mode": "kinetic", "dt": -1.0}, r"Time step and mass must be positive"),
    ):
        try:
            relax(**bad)
            failures.append(f"Negative test {bad} did not raise")
        except ValueError as exc:
            if not re.search(pattern, str(exc)):
                failures.append(f"Negative test {bad} raised the wrong error: {exc}")

    if IN_REPO:
        failures.extend(check_html_readouts(ref))

    payload = {
        "status": "FAIL" if failures else "PASS",
        "folio_id": "A.16",
        "planted_defect": DEFECT or None,
        "reference": {k: (round(v, 6) if isinstance(v, float) else v) for k, v in ref.items()},
        "printed": fmt(ref) if not ref["kinetic_diverged"] else {},
        "power_iteration_lambda_max": round(lam_pi, 6),
        "failures": failures,
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
