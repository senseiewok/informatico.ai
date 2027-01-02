#!/usr/bin/env python3
"""Check the numbers in S.03, "The rainbow a starship would not see". Python 3 standard library, no network.

Written apart from simulations/space_frontier_sim.py and by other routes: light as an energy-momentum vector
boosted step by step, photons counted one band at a time, a rocket burned in small steps, and a bubble ray
followed with finite-difference slopes. --planted-defect drops 1 + beta cos(theta) from the star-angle formula.
"""
from __future__ import annotations

import argparse
import json
import math

BETA = 0.994


def star_angle_formula(cos_star: float, beta: float, broken: bool) -> float:
    return (cos_star + beta) / (1.0 if broken else 1.0 + beta * cos_star)


def boosted(cos_star: float, steps: int = 64) -> tuple[float, float]:
    """(cos of the angle seen, energy gain) from many small boosts that add up to BETA."""
    w = math.atanh(BETA) / steps
    ch, sh = math.cosh(w), math.sinh(w)
    e, p = 1.0, cos_star
    for _ in range(steps):
        e, p = ch * e + sh * p, ch * p + sh * e
    return p / e, e


def planck(x: float) -> float:
    return x**3 / math.expm1(x)


def shifted_spectrum_error(deg: float, broken: bool) -> float:
    """Count photons from a star at rest as the ship meets them, against a hotter star's own spectrum.

    Each photon gains energy by g, they arrive g times as often, they spread over a band g times as wide, and the
    star's image shrinks as the star-angle formula says. If that adds up to another black body, no rainbow forms."""
    c, h = math.cos(math.radians(deg)), 1.0e-5
    g = boosted(c)[1]
    image = (star_angle_formula(c + h, BETA, broken) - star_angle_formula(c - h, BETA, broken)) / (2.0 * h)
    worst = 0.0
    for i in range(1, 60):
        nu = 0.25 * i * g
        seen = planck(nu / g) * g * g / g / image
        hotter = nu**3 / math.expm1(nu / g)
        worst = max(worst, abs(seen / hotter - 1.0))
    return worst


def light_rocket_ratio(steps: int = 200000) -> float:
    """Burn mass to light in small steps, in the ship's own frame: d(rapidity) = -dm/m."""
    w, m, target, h = 0.0, 1.0, math.atanh(BETA), math.atanh(BETA) / steps
    while w < target - 0.5 * h:
        m *= (1.0 - 0.5 * h) / (1.0 + 0.5 * h)
        w += h
    return 1.0 / m


def bubble_ray(seen_deg: float, sigma: float) -> tuple[float, float]:
    """(star's own angle, seen energy / sent energy) for light reaching the center of Alcubierre's bubble."""
    def shape(r: float) -> float:
        return (math.tanh(sigma * (r + 1.0)) - math.tanh(sigma * (r - 1.0))) / (2.0 * math.tanh(sigma))

    def ham(x: float, y: float, px: float, py: float) -> float:
        return math.hypot(px, py) - BETA * (1.0 - shape(math.hypot(x, y))) * px

    def rate(u: list[float]) -> list[float]:
        e, out = 1.0e-5, []
        for k in range(4):
            hi, lo = list(u), list(u)
            hi[k] += e
            lo[k] -= e
            out.append((ham(*hi) - ham(*lo)) / (2.0 * e))
        return [out[2], out[3], -out[0], -out[1]]

    a = math.radians(seen_deg)
    u = [0.0, 0.0, -math.cos(a), -math.sin(a)]
    h = -0.01 / sigma
    while math.hypot(u[0], u[1]) < 1.0 + 12.0 / sigma:
        mid = [q + 0.5 * h * k for q, k in zip(u, rate(u))]
        u = [q + h * k for q, k in zip(u, rate(mid))]
    return math.degrees(math.atan2(-u[3], -u[2])), 1.0 / math.hypot(u[2], u[3])


def run(broken: bool = False) -> tuple[dict[str, object], int]:
    failures: list[str] = []

    def need(name: str, got: float, want: float, tol: float) -> None:
        if not abs(got - want) <= tol:
            failures.append(f"{name}: {got:.6g}, expected {want:.6g}")

    worst = 0.0
    for deg in range(5, 180, 5):
        c = math.cos(math.radians(deg))
        seen, gain = boosted(c)
        worst = max(worst, abs(seen - star_angle_formula(c, BETA, broken)))
        need(f"gain at {deg}", gain, (1.0 + BETA * c) / math.sqrt(1.0 - BETA * BETA), 1.0e-9)
    need("largest gap between the angle formula and a boost", worst, 0.0, 1.0e-9)
    side, gamma = boosted(0.0)
    _, ahead = boosted(1.0)
    cone = math.degrees(math.acos(side))
    need("gamma", gamma, 9.1424, 5.0e-5)
    need("side star, degrees from ahead", cone, 6.28, 5.0e-3)
    need("gain straight ahead", ahead, 18.230, 5.0e-4)
    for deg in (30.0, 60.0, 90.0, 120.0, 150.0):
        need(f"no rainbow: star at {deg:g} degrees against a hotter black body", shifted_spectrum_error(deg, broken), 0.0, 1.0e-5)
    ratio = light_rocket_ratio()
    need("light rocket start/end mass", ratio, ahead, 1.0e-3)

    soft, e_soft = bubble_ray(150.0, 4.0)
    hard, e_hard = bubble_ray(150.0, 16.0)
    for name, star, energy in (("soft wall", soft, e_soft), ("hard wall", hard, e_hard)):
        need(f"bubble energy, {name}", energy, 1.0 + BETA * math.cos(math.radians(star)), 1.0e-4)
    if not 0.0 < 150.0 - hard < 150.0 - soft:
        failures.append("bubble: the star's shift does not shrink with a thinner wall")
    need("bubble, star at the side", bubble_ray(90.0, 4.0)[0], 90.0, 1.0e-4)

    status = "PASS" if not failures else "FAIL"
    return {
        "status": status,
        "planted_defect": broken,
        "gamma": round(gamma, 4),
        "side_star_deg": round(cone, 3),
        "gain_ahead": round(ahead, 3),
        "light_rocket_mass_ratio": round(ratio, 3),
        "bubble_star_deg_for_150_seen": {"sigma_4": round(soft, 2), "sigma_16": round(hard, 2)},
        "failures": failures,
    }, (0 if status == "PASS" else 1)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--planted-defect", "--falsify", dest="planted_defect", action="store_true", help="drop 1 + beta cos(theta); the check must fail")
    payload, code = run(ap.parse_args(argv).planted_defect)
    print(json.dumps(payload))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
