# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.24 · Smaller Pores Pull Harder—Yet Wick Slower.

Pure-Python stdlib rational (fractions.Fraction) and multi-solver capillarity kernels:
  1. Gate 1 — Young-Laplace capillary pressure & Jurin equilibrium height in a rigid circular
     cylinder (Bo = rho*g*r^2/gamma << 1, static wetting cosine c = cos(theta) in [-1, 1]):
     Delta_P / Delta_P_0 = c / rho_r, h_eq / h_0 = c / rho_r, hydrophobic entry barrier for c < 0,
     and two-surface soap-bubble inversion (Delta_P = 4*gamma/r -> smaller bubble drains into larger).
  2. Gate 2 — Lucas-Washburn imbibition paradox (strictly wetting c > 0, negligible inertia t >> rho*r^2/(8*eta)):
     L^2 / L_0^2 = c * rho_r * (t / t_0) — cutting pore radius by 4x quadruples equilibrium pull yet
     halves early-time advance and quadruples fixed-distance arrival time. Gravity-restrained vertical rise
     (Washburn 1921 / Fries & Dreyer 2008) obeys tau(u) = -u - ln(1 - u), inverted without float underflow
     via z = -ln(1 - u) > 0 (tau = z + expm1(-z), u = -expm1(-z)), cross-checked by smooth Simpson quadrature
     of dtau/du = u/(1 - u) and anchored RK4 (u_0 = 0.05) on du/dtau = (1 - u)/u. Wide (rho_w = 1) vs.
     narrow (rho_n = 1/4) race crosses at bracketed transcendental root t_tilde* = 2.188620 (h*/h_0 = 0.95696).
  3. Gate 3 — Kelvin capillary condensation & Cohan open-cylinder hysteresis (theta = 0, zero adsorbed
     film): cylindrical condensing sleeve (mean curvature sum 1/r) vs. hemispherical emptying meniscus
     (2/r) yields exact rational identity RH_evap = RH_cond^2, with geometric maximum gap 1/4 (25%) at
     RH_cond = 1/2 and continuum water Kelvin length r_K = 2*gamma*V_m/(R*T) = 1.0782 nm at 293.15 K.
Paired with a 16-theorem pure Lean 4 Prelude companion (`CapillaryKelvinSieve.lean`) and bilingual
(EN / Mexico City tu-form es-MX) essay data for Informatico.ai ES.24
(/essays/capillary-wicking-kelvin-hysteresis-sieve/).
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
from fractions import Fraction
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

CODE = "ES.24"
SLUG = "capillary-wicking-kelvin-hysteresis-sieve"
PLATE_SLUG = "essay24"

# Water continuum reference constants at T = 293.15 K (20 C)
WATER_GAMMA_N_M = 0.0728       # Surface tension (N/m)
WATER_VM_M3_MOL = 1.805e-5     # Liquid molar volume (m^3/mol)
GAS_CONST_R = 8.314462618      # Exact CODATA 2018 molar gas constant (J/(mol*K))
REF_TEMP_K = 293.15            # Reference temperature (K)

_SUB_SUP_DIGITS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻₀₁₂₃₄₅₆₇₈₉", "0123456789-0123456789")
_NUM_RE = re.compile(r"(?<![A-Za-z])[-−]?\d+(?:,\d{3})*(?:\.\d+)?(?:[eE][-−+]?\d+)?")

_LEAN_SECONDS = [0.0]


def _reject_bool(val: object, name: str) -> None:
    """Reject Python bools (which subclass int) at every numeric solver entry point."""
    if isinstance(val, bool):
        raise TypeError(f"{name} must be numeric, not bool")


def _require_finite_float(val: object, name: str) -> float:
    """Reject bools and non-finite floats (NaN, +/-Inf)."""
    _reject_bool(val, name)
    fval = float(val)  # type: ignore[arg-type]
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be a finite real number")
    return fval


def _require_fraction(val: object, name: str) -> Fraction:
    """Reject bools and non-finite floats before converting to exact Fraction."""
    _reject_bool(val, name)
    if isinstance(val, float) and not math.isfinite(val):
        raise ValueError(f"{name} must be finite")
    return Fraction(val)  # type: ignore[arg-type]


def extract_number_tokens(text: str) -> list[str]:
    """Extract normalized numeric tokens from prose or table cells for bilingual parity checks."""
    norm = text.translate(_SUB_SUP_DIGITS).replace("−", "-")
    tokens: list[str] = []
    for match in _NUM_RE.finditer(norm):
        raw = match.group(0).replace(",", "")
        try:
            tokens.append(format(Decimal(raw).normalize(), "f"))
        except InvalidOperation:
            tokens.append(raw)
    return sorted(tokens)


# ---------------------------------------------------------------------------
# 1. Gate 1 — Young-Laplace Capillary Pressure, Jurin Height & Two-Bubble Law
# ---------------------------------------------------------------------------

def evaluate_young_laplace_jurin(
    radius_ratio: Fraction | int,
    cos_theta: Fraction | int = Fraction(1, 1),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational Young-Laplace pressure & Jurin height scaling for a rigid circular pore.

    Assumes small Bond number (Bo = rho*g*r^2/gamma << 1, spherical-cap meniscus) and a single
    liquid-vapor interface (Delta_P = 2*gamma*cos(theta)/r).
    Allows cos_theta in [-1, 1]: positive values draw liquid up; negative values create a
    hydrophobic entry-pressure barrier (capillary depression).
    If planted_defect=True, drops the 1/r curvature law (sets Delta_P / Delta_P_0 = cos_theta).
    """
    fr = _require_fraction(radius_ratio, "radius_ratio")
    fc = _require_fraction(cos_theta, "cos_theta")
    if fr <= 0:
        raise ValueError("radius_ratio must be strictly positive")
    if fc < -1 or fc > 1:
        raise ValueError("cos_theta must lie in [-1, 1]")

    dp_exact = fc / fr
    dp_reported = fc if planted_defect else dp_exact
    two_bubble_pressure = Fraction(2, 1) / fr  # Relative to single-interface unit at c = 1 (4*gamma/r vs 2*gamma/r)
    return {
        "radius_ratio": float(fr),
        "radius_ratio_exact": f"{fr.numerator}/{fr.denominator}",
        "cos_theta": float(fc),
        "cos_theta_exact": f"{fc.numerator}/{fc.denominator}",
        "pressure_ratio_exact": f"{dp_exact.numerator}/{dp_exact.denominator}",
        "pressure_ratio": float(dp_exact),
        "height_ratio_exact": f"{dp_exact.numerator}/{dp_exact.denominator}",
        "reported_pressure_ratio": float(dp_reported),
        "two_bubble_ratio_exact": f"{two_bubble_pressure.numerator}/{two_bubble_pressure.denominator}",
        "hydrophobic_barrier": fc < 0,
        "exceeds_unit_pull": dp_reported > Fraction(1, 1),
    }


def evaluate_two_bubble_inversion(
    r_small: Fraction | int = Fraction(1, 1),
    r_large: Fraction | int = Fraction(2, 1),
) -> dict[str, object]:
    """Exact rational Laplace pressure ratio between two connected soap bubbles (4*gamma/r each)."""
    r1 = _require_fraction(r_small, "r_small")
    r2 = _require_fraction(r_large, "r_large")
    if r1 <= 0 or r2 <= 0:
        raise ValueError("bubble radii must be strictly positive")
    ratio = r2 / r1  # Delta_P_1 / Delta_P_2 = (4*gamma/r1) / (4*gamma/r2) = r2 / r1
    return {
        "r_small_exact": f"{r1.numerator}/{r1.denominator}",
        "r_large_exact": f"{r2.numerator}/{r2.denominator}",
        "pressure_ratio_1_over_2_exact": f"{ratio.numerator}/{ratio.denominator}",
        "pressure_ratio_1_over_2": float(ratio),
        "small_drains_into_large": ratio > Fraction(1, 1),
    }


# ---------------------------------------------------------------------------
# 2. Gate 2 — Lucas-Washburn Paradox & Gravity-Restrained Crossover Solvers
# ---------------------------------------------------------------------------

def evaluate_washburn_zero_gravity(
    radius_ratio: Fraction | int,
    cos_theta: Fraction | int = Fraction(1, 1),
    time_ratio: Fraction | int = Fraction(1, 1),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational horizontal / early-time Lucas-Washburn imbibition kernel.

    Strictly restricted to wetting pores (cos_theta > 0) after the Bosanquet inertial transient
    (t >> t_visc = rho*r^2/(8*eta)):
      L^2 / L_0^2 = cos_theta * radius_ratio * time_ratio,
      t_arrive(L = L_0) / t_0 = 1 / (cos_theta * radius_ratio).
    If planted_defect=True, substitutes naive pressure-driven scaling L^2 / L_0^2 = (cos_theta / radius_ratio) * time_ratio,
    which falsely predicts that narrower pores wick faster at early times.
    """
    fr = _require_fraction(radius_ratio, "radius_ratio")
    fc = _require_fraction(cos_theta, "cos_theta")
    ft = _require_fraction(time_ratio, "time_ratio")
    if fr <= 0:
        raise ValueError("radius_ratio must be strictly positive")
    if fc <= 0 or fc > 1:
        raise ValueError("cos_theta must lie in (0, 1] for wetting Lucas-Washburn imbibition")
    if ft <= 0:
        raise ValueError("time_ratio must be strictly positive")

    l2_exact = fc * fr * ft
    l2_naive = (fc / fr) * ft
    l2_reported = l2_naive if planted_defect else l2_exact
    t_arrive_exact = Fraction(1, 1) / (fc * fr)
    pull_exact = fc / fr
    return {
        "radius_ratio_exact": f"{fr.numerator}/{fr.denominator}",
        "cos_theta_exact": f"{fc.numerator}/{fc.denominator}",
        "l2_ratio_exact": f"{l2_exact.numerator}/{l2_exact.denominator}",
        "l_ratio": math.sqrt(float(l2_exact)),
        "reported_l2_ratio": float(l2_reported),
        "reported_l_ratio": math.sqrt(float(l2_reported)),
        "arrive_time_exact": f"{t_arrive_exact.numerator}/{t_arrive_exact.denominator}",
        "equilibrium_pull_exact": f"{pull_exact.numerator}/{pull_exact.denominator}",
        "narrow_slower_than_unit": l2_reported < ft,
    }


def washburn_gravity_tau(u: float) -> float:
    """Exact dimensionless implicit time tau(u) = -u - ln(1 - u) for vertical rise u = h / h_eq in [0, 1)."""
    uv = _require_finite_float(u, "u")
    if uv < 0.0 or uv >= 1.0:
        raise ValueError("u must lie in [0, 1)")
    return -uv - math.log1p(-uv)


def solve_washburn_gravity_u(tau: float) -> float:
    """Underflow-safe inversion of tau = -u - ln(1 - u) via z = -ln(1 - u) > 0.

    Since tau = z + expm1(-z) with strictly positive derivative dtau/dz = -expm1(-z) = u,
    z lies strictly in (tau, tau + 1) for every tau > 0, eliminating IEEE-754 underflow in 1 - u
    even for tau >> 50. Returns u = -expm1(-z) in [0, 1] (rounds to 1.0 in float64 for tau >= 37).
    """
    tv = _require_finite_float(tau, "tau")
    if tv < 0.0:
        raise ValueError("tau must be non-negative")
    if tv == 0.0:
        return 0.0
    lo = tv
    hi = tv + 1.0
    z = math.sqrt(2.0 * tv) if tv < 0.2 else tv + (1.0 - math.exp(-tv))
    if not (lo < z < hi):
        z = 0.5 * (lo + hi)
    for _ in range(80):
        f = z + math.expm1(-z) - tv
        if abs(f) < 1e-15 * max(1.0, tv):
            break
        if f < 0.0:
            lo = z
        else:
            hi = z
        fp = -math.expm1(-z)
        cand = z - f / fp if fp > 1e-15 else 0.5 * (lo + hi)
        if lo < cand < hi:
            z = cand
        else:
            z = 0.5 * (lo + hi)
    return -math.expm1(-z)


def integrate_tau_simpson(u_end: float, steps: int = 4000) -> float:
    """Independent Solver 2: smooth composite Simpson quadrature of dtau/du = u / (1 - u) on [0, u_end]."""
    ue = _require_finite_float(u_end, "u_end")
    _reject_bool(steps, "steps")
    if ue < 0.0 or ue >= 1.0:
        raise ValueError("u_end must lie in [0, 1)")
    if steps < 2 or steps % 2 != 0:
        raise ValueError("steps must be an even integer >= 2")
    if ue == 0.0:
        return 0.0
    h = ue / steps
    acc = ue / (1.0 - ue)  # f(0) = 0
    for k in range(1, steps):
        uk = k * h
        acc += (4.0 if k % 2 == 1 else 2.0) * (uk / (1.0 - uk))
    return acc * h / 3.0


def integrate_u_rk4_anchored(tau_end: float, u_start: float = 0.05, steps: int = 4000) -> float:
    """Independent Solver 3: classical RK4 integration of du/dtau = (1 - u)/u from smooth anchor u_start > 0."""
    te = _require_finite_float(tau_end, "tau_end")
    us = _require_finite_float(u_start, "u_start")
    _reject_bool(steps, "steps")
    if us <= 0.0 or us >= 1.0:
        raise ValueError("u_start must lie in (0, 1)")
    if steps < 1:
        raise ValueError("steps must be >= 1")
    tau0 = washburn_gravity_tau(us)
    if te <= tau0:
        raise ValueError("tau_end must exceed anchor time tau(u_start)")
    dt = (te - tau0) / steps
    u = us
    for _ in range(steps):
        k1 = (1.0 - u) / u
        u2 = u + 0.5 * dt * k1
        k2 = (1.0 - u2) / u2
        u3 = u + 0.5 * dt * k2
        k3 = (1.0 - u3) / u3
        u4 = u + dt * k3
        k4 = (1.0 - u4) / u4
        u += (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return u


def find_wide_narrow_crossover(rho_narrow: float = 0.25) -> dict[str, float]:
    """Bracketed transcendental root t_tilde* where narrow pore (rho_narrow) overtakes unit pore (rho_w = 1).

    In physical time scaled by wide-pore gravity time t_g(r_0), tau_w = t_tilde and
    tau_n = (rho_narrow^3) * t_tilde, with h_w/h_0 = u(t_tilde) and h_n/h_0 = (1/rho_narrow) * u(rho_narrow^3 * t_tilde).
    """
    rn = _require_finite_float(rho_narrow, "rho_narrow")
    if rn <= 0.0 or rn >= 1.0:
        raise ValueError("rho_narrow must lie in (0, 1)")
    rn3 = rn * rn * rn
    inv_rn = 1.0 / rn
    lo, hi = 0.05, 1.0
    while inv_rn * solve_washburn_gravity_u(rn3 * hi) - solve_washburn_gravity_u(hi) <= 0.0:
        hi *= 2.0
        if hi > 1e6:
            raise RuntimeError("Failed to bracket crossover root")
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        diff = inv_rn * solve_washburn_gravity_u(rn3 * mid) - solve_washburn_gravity_u(mid)
        if diff < 0.0:
            lo = mid
        else:
            hi = mid
    t_star = 0.5 * (lo + hi)
    h_star = solve_washburn_gravity_u(t_star)
    return {
        "rho_narrow": rn,
        "t_cross": t_star,
        "h_cross": h_star,
        "residual": abs(inv_rn * solve_washburn_gravity_u(rn3 * t_star) - h_star),
    }


# ---------------------------------------------------------------------------
# 3. Gate 3 — Kelvin Capillary Condensation & Cohan Hysteresis Kernel
# ---------------------------------------------------------------------------

def water_kelvin_length_nm(
    gamma_n_m: float = WATER_GAMMA_N_M,
    vm_m3_mol: float = WATER_VM_M3_MOL,
    temp_k: float = REF_TEMP_K,
) -> float:
    """Continuum Kelvin length r_K = 2*gamma*V_m / (R*T) in nanometers (zero contact angle)."""
    g = _require_finite_float(gamma_n_m, "gamma_n_m")
    vm = _require_finite_float(vm_m3_mol, "vm_m3_mol")
    tk = _require_finite_float(temp_k, "temp_k")
    if g <= 0.0 or vm <= 0.0 or tk <= 0.0:
        raise ValueError("gamma_n_m, vm_m3_mol, and temp_k must be strictly positive")
    return (2.0 * g * vm / (GAS_CONST_R * tk)) * 1e9


def evaluate_cohan_hysteresis(
    rh_cond: Fraction | int,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational Cohan (1938) open-ended cylindrical pore hysteresis RH_evap = RH_cond^2.

    Assumes a smooth, open-ended circular cylinder with zero contact angle (theta = 0) and zero
    pre-adsorbed multilayer film (t = 0): condensation via cylindrical sleeve (mean curvature sum 1/r)
    vs. emptying via hemispherical meniscus (2/r).
    If planted_defect=True, assumes reversible condensation/evaporation (RH_evap = RH_cond, gap = 0).
    """
    fx = _require_fraction(rh_cond, "rh_cond")
    if fx <= 0 or fx >= 1:
        raise ValueError("rh_cond must lie strictly in (0, 1)")

    evap_exact = fx * fx
    gap_exact = fx - evap_exact
    evap_reported = fx if planted_defect else evap_exact
    gap_reported = fx - evap_reported
    r_over_rk = -1.0 / (2.0 * math.log(float(fx)))
    r_nm = r_over_rk * water_kelvin_length_nm()
    return {
        "rh_cond_exact": f"{fx.numerator}/{fx.denominator}",
        "rh_cond": float(fx),
        "rh_evap_exact": f"{evap_exact.numerator}/{evap_exact.denominator}",
        "rh_evap": float(evap_exact),
        "gap_exact": f"{gap_exact.numerator}/{gap_exact.denominator}",
        "gap": float(gap_exact),
        "reported_rh_evap": float(evap_reported),
        "reported_gap": float(gap_reported),
        "r_over_rk": r_over_rk,
        "continuum_r_nm_293k": r_nm,
        "has_hysteresis_gap": gap_reported > Fraction(0, 1),
    }


# ---------------------------------------------------------------------------
# 4. Pure Lean 4 Companion Auditor
# ---------------------------------------------------------------------------

def _filter_elan_shim_output(text: str) -> str:
    """Strip benign elan release-check chatter while preserving genuine Lean compiler diagnostics."""
    kept: list[str] = []
    for line in text.splitlines():
        low = line.strip().lower()
        if not low:
            continue
        if "failed to query latest release" in low or "using existing version" in low:
            continue
        kept.append(line)
    return "\n".join(kept)


def audit_lean_companion(lean_path: Path, require_lean: bool = False) -> dict[str, object]:
    """Audit CapillaryKelvinSieve.lean for zero imports, zero sorry/axiom, >= 16 public theorems."""
    if not lean_path.is_file():
        raise FileNotFoundError(f"Missing Lean 4 companion: {lean_path}")
    raw = lean_path.read_text(encoding="utf-8")
    code = re.sub(r"/-.*?-/", "", raw, flags=re.S)
    code = re.sub(r"--.*?$", "", code, flags=re.M)

    if re.search(r"^\s*import\s+", code, flags=re.M):
        raise AssertionError(f"{lean_path.name} must have zero external imports")
    if re.search(r"\b(sorry|sorryAx|admit|axiom)\b", code):
        raise AssertionError(f"{lean_path.name} contains forbidden sorry/admit/axiom")

    public_theorems = re.findall(r"(?m)^\s*theorem\s+([A-Za-z_][A-Za-z0-9_']*)\b", code)
    if len(public_theorems) < 16:
        raise AssertionError(f"Expected >= 16 public theorems in {lean_path.name}, found {len(public_theorems)}")

    lean_bin = shutil.which("lean")
    compiled = False
    lean_elapsed = 0.0
    if lean_bin:
        t0 = time.perf_counter()
        with tempfile.TemporaryDirectory() as td:
            out_olean = Path(td) / "CapillaryKelvinSieve.olean"
            res = subprocess.run(
                [lean_bin, "-o", str(out_olean), lean_path.name],
                cwd=str(lean_path.parent),
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=120,
            )
            lean_elapsed = time.perf_counter() - t0
            _LEAN_SECONDS[0] = lean_elapsed
            diag = _filter_elan_shim_output((res.stdout or "") + "\n" + (res.stderr or ""))
            if res.returncode != 0:
                raise AssertionError(f"Lean compilation failed ({res.returncode}): {diag}")
            if diag:
                raise AssertionError(f"Unexpected Lean compiler diagnostics: {diag}")
            compiled = True
    elif require_lean:
        raise RuntimeError("`lean` executable not found on PATH while --require-lean was set")

    return {
        "file": str(lean_path.name),
        "public_theorem_count": len(public_theorems),
        "public_theorems": public_theorems,
        "compiled": compiled,
        "lean_seconds": round(lean_elapsed, 4),
    }


# ---------------------------------------------------------------------------
# 5. Bilingual Essay Data Dictionary (EN + Mexico City tu-form es-MX)
# ---------------------------------------------------------------------------

ESSAY: dict[str, object] = {
    "code": CODE,
    "slug": SLUG,
    "plate_slug": PLATE_SLUG,
    "published": "2026-12-26",
    "date": "2026-12-26",
    "kicker_en": "Movement VII · Cross-Scale Essay ES.24 · Capillarity, Wicking & Condensation",
    "kicker_es": "Movimiento VII · Ensayo entre Escalas ES.24 · Capilaridad, Ascenso y Condensación",
    "reading_time_en": "13 min read · 3 exact gates · Lean 4",
    "reading_time_es": "13 min de lectura · 3 compuertas · Lean 4",
    "title_en": "Smaller Pores Pull Harder—Yet Wick Slower",
    "title_es": "Poros Más Finos Jalan Más—Pero Corren Más Lento",
    "card_dek_en": (
        "Why quartering a pore radius quadruples capillary pull yet halves early wicking speed, "
        "why a narrow tube overtakes a wide one only after gravity stalls the wide front, and why "
        "open-cylinder condensation traps water down to RH_evap = RH_cond²."
    ),
    "card_dek_es": (
        "Por qué dividir el radio entre 4 cuadruplica la succión capilar pero reduce a la mitad el avance inicial, "
        "por qué el tubo fino rebasa al ancho solo cuando la gravedad frena al ancho, y por qué la condensación "
        "en cilindros abiertos atrapa agua hasta RH_evap = RH_cond²."
    ),
    "seo": (
        "Smaller Pores Pull Harder—Yet Wick Slower",
        "Explore why cutting a pore radius by 4x multiplies Young-Laplace pull by 4x, slows Lucas-Washburn wicking by 2x, and locks open-cylinder Kelvin hysteresis.",
        "Poros Más Finos Jalan Más—Pero Corren Más Lento",
        "Descubre por qué reducir un poro 4 veces cuadruplica la succión de Young-Laplace, frena a la mitad el ascenso de Washburn y fija la histéresis de Kelvin.",
    ),
    "standfirst_en": (
        "Dip two glass tubes of different widths into a cup of water. The thinner tube climbs higher, "
        "yet at the start the wider tube races ahead. Shrinking a circular pore by 4× multiplies its "
        "Young–Laplace pull by 4×, cuts its early Lucas–Washburn wicking distance in half, and—at the "
        "nanometer scale—traps condensed water inside an irreversible hysteresis loop where emptying "
        "waits until relative humidity falls to the square of the filling humidity."
    ),
    "standfirst_es": (
        "Sumerge dos tubos de vidrio de distinto ancho en una taza de agua. El tubo más fino sube más "
        "alto, pero al principio el más ancho le gana la carrera. Reducir un poro circular 4× multiplica "
        "4× su succión de Young–Laplace, corta a la mitad su avance inicial de Lucas–Washburn y, a escala "
        "nanométrica, atrapa agua condensada en un lazo de histéresis donde el vaciado espera hasta que la "
        "humedad relativa cae al cuadrado de la humedad de llenado."
    ),
    "boundary_en": (
        "Physics and applied-mathematics education, not waterproofing design, geotechnical specification, "
        "or clinical guidance. The rigid-cylinder equations here omit tortuosity, pore-size distributions, "
        "contact-angle hysteresis, wall compliance, surfactant gradients, and active biological transport; "
        "never use these model numbers to specify real masonry, concrete durability, or respiratory care."
    ),
    "boundary_es": (
        "Educación en física y matemática aplicada, no diseño de impermeabilización, especificación "
        "geotécnica ni orientación clínica. Las ecuaciones de cilindro rígido omiten tortuosidad, "
        "distribuciones de poros, histéresis de ángulo de contacto, paredes deformables, surfactantes "
        "y transporte biológico activo; nunca uses estos números para especificar mampostería, concreto "
        "ni atención respiratoria."
    ),
    "plate_alt_en": (
        "Three-zone schematic plate without text: left shows wide versus quarter-radius capillary rise "
        "crossing over on a logarithmic time axis beside two glass tubes; top right shows opposing "
        "inverse-radius pull and square-root wicking speed crossing at unit radius; bottom right shows "
        "the Cohan sorption hysteresis loop between the diagonal filling line and squared emptying curve."
    ),
    "plate_alt_es": (
        "Lámina esquemática de tres zonas sin texto: a la izquierda, el ascenso en un tubo ancho frente "
        "a uno de un cuarto de radio se cruzan en tiempo logarítmico junto a dos tubos; arriba a la derecha, "
        "la succión inversa al radio y la velocidad raíz cuadrada se cruzan en radio unidad; abajo a la "
        "derecha, el lazo de histéresis de Cohan entre la diagonal de llenado y la curva cuadrática de vaciado."
    ),
    "plate_caption_en": (
        "Plate ES.24 · Three coupled capillary sieves (zero-text schematic drawn from the essay's equations): "
        "(left) gravity-restrained race between unit radius ρ_w = 1 (blue) and quarter radius ρ_n = 1/4 "
        "(green) crossing at t̃* = 2.189, h*/h₀ = 0.957; (top right) Young–Laplace pull 1/ρ_r (vermillion) "
        "versus early Lucas–Washburn advance √ρ_r (blue); (bottom right) open-cylinder Cohan hysteresis "
        "RH_evap = RH_cond² (blue) below reversible filling (amber), peaking at gap 1/4 at RH_cond = 1/2."
    ),
    "plate_caption_es": (
        "Lámina ES.24 · Tres cribas capilares acopladas (esquema sin texto trazado desde las ecuaciones): "
        "(izquierda) carrera con gravedad entre radio unidad ρ_w = 1 (azul) y un cuarto de radio ρ_n = 1/4 "
        "(verde) con cruce en t̃* = 2.189, h*/h₀ = 0.957; (arriba derecha) succión Young–Laplace 1/ρ_r "
        "(bermellón) frente al avance temprano Lucas–Washburn √ρ_r (azul); (abajo derecha) histéresis de "
        "Cohan en cilindro abierto RH_evap = RH_cond² (azul) bajo el llenado reversible (ámbar), con brecha "
        "máxima 1/4 en RH_cond = 1/2."
    ),
    "plate_credit_en": "Diagram: generated deterministically from the essay's verified solvers. Free to reuse with credit, CC BY 4.0.",
    "plate_credit_es": "Diagrama: generado de forma determinista con los solucionadores verificados del ensayo. Libre para reutilizar con crédito, CC BY 4.0.",
    "instrument": {"kind": "capillary_kelvin_sieve"},
    "instrument_kind": "capillary_kelvin_sieve",
    "predict": {
        "question_en": (
            "You cut the radius of a clean, wetting glass capillary to one-quarter (r → r/4). "
            "At equilibrium it pulls water 4× higher. Right after you dip both tubes into water, "
            "how far does the narrower tube wick in the same short time compared with the wider one?"
        ),
        "question_es": (
            "Reduces el radio de un capilar de vidrio limpio y humectable a una cuarta parte (r → r/4). "
            "En equilibrio sube el agua 4× más alto. Justo después de mojar ambos tubos, ¿qué distancia "
            "recorre el tubo fino en el mismo instante corto frente al tubo ancho?"
        ),
        "answer": "b",
        "choices": [
            {"id": "a", "en": "Twice as far (2×), because its capillary pull is 4× stronger.", "es": "El doble de lejos (2×), porque su succión capilar es 4× más fuerte."},
            {"id": "b", "en": "Half as far (1/2×), because viscous drag grows faster than capillary pull.", "es": "La mitad de lejos (1/2×), porque el arrastre viscoso crece más rápido que la succión."},
            {"id": "c", "en": "The exact same distance, because pressure and drag cancel out.", "es": "Exactamente la misma distancia, porque la presión y el arrastre se cancelan."},
        ],
        "explain_en": (
            "Poiseuille viscous conductance shrinks as r² while Laplace suction grows only as 1/r. "
            "Multiplying them leaves L²/t proportional to r, so dividing r by 4 cuts early-time distance L(t) in half."
        ),
        "explain_es": (
            "La conductancia viscosa de Poiseuille se encoge como r² mientras la succión de Laplace solo "
            "crece como 1/r. Al multiplicarlas, L²/t resulta proporcional a r, así que dividir r entre 4 "
            "reduce a la mitad el avance temprano L(t)."
        ),
    },
    "sections": [
        {
            "id": "sec-opening",
            "short_en": "I · Plain Picture & Analogy",
            "short_es": "I · Idea Clara y Analogía",
            "h2_en": "I. Why Stronger Suction Loses the Sprint—and Wins the Marathon",
            "h2_es": "I. Por Qué una Succión Más Fuerte Pierde el Arranque y Gana el Maratón",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Dip a corner of a paper towel into spilled coffee and the dark front climbs against "
                        "gravity without a pump. In 1805, Thomas Young described how surface cohesion bends a "
                        "liquid surface into a curved meniscus at a solid wall; over a century later, Richard "
                        "Lucas (1918) and Edward Washburn (1921) wrote down how fast that curved front advances "
                        "inside a narrow cylindrical tube. Put those two classical laws next to Lord Kelvin's "
                        "1871 vapor-pressure formula and a sharp surprise appears: shrinking a pore strengthens "
                        "its static pull, slows its early rush, and locks condensed water inside a drying delay. "
                        "Every formula on this page is an idealized rigid-cylinder educational model—never a "
                        "masonry waterproofing design rule, concrete durability code, or clinical recommendation."
                    ),
                    "es": (
                        "Mete la esquina de una servilleta de papel en café derramado y el frente oscuro trepa "
                        "contra la gravedad sin ninguna bomba. En 1805, Thomas Young explicó en prosa cómo la "
                        "cohesión superficial curva la superficie líquida junto a una pared sólida; más de un "
                        "siglo después, Richard Lucas (1918) y Edward Washburn (1921) escribieron qué tan rápido "
                        "avanza ese frente dentro de un tubo cilíndrico estrecho. Pon esas dos leyes junto a la "
                        "fórmula de presión de vapor de Lord Kelvin (1871) y aparece una sorpresa nítida: "
                        "encoger un poro refuerza su succión estática, frena su arranque temprano y atrapa agua "
                        "condensada en un retraso de secado. Cada fórmula de esta página es un modelo educativo "
                        "idealizado de cilindro rígido, nunca una regla de diseño ni una recomendación clínica."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In Plain Words",
                    "kicker_es": "En Palabras Simples",
                    "paras": [
                        (
                            "In plain words: a curved water surface pulls harder inside a tighter tube because "
                            "the curve bends more sharply across a smaller gap. That sharper pull sets the final "
                            "height water can reach against gravity. Yet pulling water through a narrow tube also "
                            "squeezes it close to the walls, where sticky viscous drag grows much faster than the "
                            "pull. Divide the radius by 4 and the pull grows 4×, while viscous resistance "
                            "per unit speed grows 16×. So a wide pore sprints ahead at first, hits its low gravity "
                            "ceiling, and stops—only then does the slow, tight pore overtake it and climb 4× higher. "
                            "Shrink the pore down to nanometers and the same curved surface lets vapor condense "
                            "below 100% humidity, while emptying requires an even sharper curve, trapping "
                            "liquid until the air dries much further.",
                            "En palabras simples: una superficie curva de agua jala más fuerte dentro de un tubo "
                            "angosto porque la curva se dobla con más fuerza en un hueco pequeño. Ese jalón fija la "
                            "altura final que el agua alcanza contra la gravedad. Pero jalar agua por un tubo fino "
                            "también la aprieta contra las paredes, donde el arrastre viscoso crece mucho más rápido "
                            "que el jalón. Divide el radio entre 4 y el jalón crece 4×, pero la resistencia viscosa "
                            "por unidad de velocidad crece 16×. Así que un poro ancho arranca delante, choca pronto "
                            "con su techo de gravedad y se frena; solo entonces el poro fino lo rebasa y sube 4× más "
                            "alto. Si encoges el poro a nanómetros, la misma curvatura hace que el vapor condense "
                            "antes de 100% de humedad, pero vaciarlo exige una curva más cerrada y atrapa el líquido "
                            "hasta que el aire se seque mucho más.",
                        ),
                    ],
                },
                {
                    "type": "analogy",
                    "kicker_en": "Everyday Picture & Where It Stops",
                    "kicker_es": "Imagen Cotidiana y Dónde Termina",
                    "paras": [
                        (
                            "Picture two hikers towing sleds up a snowy ridge through narrow alleyways. The first "
                            "hiker walks down a wide lane with a gentle winch; the second walks down a cramped "
                            "crack with a winch four times stronger, yet the tight walls scrape the sled sixteen "
                            "times harder for every step. At the whistle, the wide-lane hiker sprints ahead. "
                            "Because the wide lane's winch stalls low on the ridge, the cramped-lane hiker keeps "
                            "grinding upward and passes them near the wide lane's ceiling. Inside a soap-bubble "
                            "pair joined by a straw, the tighter skin on the small bubble pushes air into the big "
                            "bubble for the exact same curvature reason.",
                            "Imagina a dos personas jalando trineos cuesta arriba por callejones distintos. Una "
                            "avanza por un pasillo ancho con un malacate suave; la otra entra por una rendija "
                            "angosta con un malacate cuatro veces más fuerte, pero las paredes raspan su trineo "
                            "dieciséis veces más fuerte en cada paso. Al silbatazo, quien va por el pasillo ancho "
                            "toma la delantera. Como su malacate se agota pronto en la pendiente, quien va por la "
                            "rendija sigue subiendo despacio y la rebasa cerca del techo del pasillo ancho. Si "
                            "conectas dos burbujas de jabón con un popote, la piel más curva de la burbuja chica "
                            "empuja aire hacia la grande por esa misma razón de curvatura.",
                        ),
                        (
                            "Where the picture stops: a real brick, mortar joint, plant xylem wall, or wet tissue "
                            "is not a single straight, rigid glass cylinder. Real pores branch, pinch into ink-bottle "
                            "throats, hold pre-adsorbed water films on their walls, show different advancing and "
                            "receding contact angles, and experience brief inertial transients right at t = 0 "
                            "(Bosanquet 1923) before viscous Poiseuille drag takes over.",
                            "Dónde termina la analogía: un ladrillo real, una junta de mortero, la pared del xilema "
                            "o un tejido húmedo no son un solo cilindro recto y rígido de vidrio. Los poros reales se "
                            "ramifican, se estrechan en cuellos tipo tintero, guardan películas adsorbidas en sus "
                            "paredes, cambian su ángulo de contacto al avanzar o retroceder y pasan por un breve "
                            "transitorio inercial al inicio t = 0 (Bosanquet 1923) antes de que domine Poiseuille.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "sec-gate1",
            "short_en": "II · Gate 1 · Young–Laplace",
            "short_es": "II · Compuerta 1 · Young–Laplace",
            "h2_en": "II. Gate 1: Curvature Sets Suction, Barriers, and the Two-Bubble Paradox",
            "h2_es": "II. Compuerta 1: La Curvatura Fija Succión, Barreras y la Paradoja de Dos Burbujas",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Across a curved liquid–vapor interface of surface tension γ, pressure jumps higher on the "
                        "concave side by γ times the sum of the two principal curvatures (1/R₁ + 1/R₂). Inside a "
                        "rigid circular capillary of radius r small enough that gravity barely distorts the "
                        "spherical cap (Bond number Bo = ρ g r² / γ ≪ 1), a single wetting meniscus of static "
                        "contact angle θ has radius of curvature r / cos θ in both directions, giving the "
                        "Young–Laplace pressure jump ΔP = 2 γ cos θ / r and Jurin equilibrium height "
                        "h_eq = 2 γ cos θ / (ρ g r). Notice the sign: when θ < 90° (cos θ > 0), liquid climbs; "
                        "when θ > 90° (cos θ < 0), the curvature flips and produces a hydrophobic entry-pressure "
                        "barrier that resists liquid intrusion until external pressure exceeds |ΔP|."
                    ),
                    "es": (
                        "A través de una interfaz líquido–vapor con tensión superficial γ, la presión salta hacia "
                        "el lado cóncavo en γ veces la suma de sus dos curvaturas principales (1/R₁ + 1/R₂). "
                        "Dentro de un capilar circular rígido de radio r lo bastante chico para que la gravedad "
                        "casi no deforme el casquete esférico (número de Bond Bo = ρ g r² / γ ≪ 1), un menisco "
                        "único con ángulo de contacto estático θ tiene radio de curvatura r / cos θ en ambas "
                        "direcciones, dando el salto de Young–Laplace ΔP = 2 γ cos θ / r y la altura de equilibrio "
                        "de Jurin h_eq = 2 γ cos θ / (ρ g r). Fíjate en el signo: con θ < 90° (cos θ > 0) el "
                        "líquido sube; con θ > 90° (cos θ < 0) la curvatura se invierte y forma una barrera "
                        "hidrofóbica que bloquea la entrada hasta superar |ΔP|."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 1 · Young–Laplace Pressure, Jurin Height & Two-Surface Soap Film",
                    "label_es": "Compuerta 1 · Presión de Young–Laplace, Altura de Jurin y Película de Jabón",
                    "formula": "ΔP = 2 γ cos θ / r ,    h_eq = 2 γ cos θ / (ρ g r) ,    ΔP_bubble = 4 γ / r",
                    "note_en": (
                        "Exact SI dimensions checked in Theorems 1–2 of CapillaryKelvinSieve.lean. A soap bubble "
                        "has two liquid–air surfaces (inner and outer) at constant γ, doubling the prefactor to "
                        "4 γ / r: connecting bubbles of radii r₁ = 1 and r₂ = 2 gives ΔP₁ / ΔP₂ = 2/1, so air "
                        "drains from the smaller bubble into the larger one (Theorems 6–7)."
                    ),
                    "note_es": (
                        "Dimensiones SI exactas verificadas en los Teoremas 1–2 de CapillaryKelvinSieve.lean. Una "
                        "burbuja de jabón tiene dos superficies líquido–aire (interna y externa) con γ constante, "
                        "duplicando el factor a 4 γ / r: al unir burbujas de radios r₁ = 1 y r₂ = 2 resulta "
                        "ΔP₁ / ΔP₂ = 2/1, así que el aire fluye de la burbuja chica a la grande (Teoremas 6–7)."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 1 · Exact Rational Gate 1 Benchmarks (DERIVED from ΔP/ΔP₀ = cos θ / ρ_r, Bo ≪ 1)",
                    "caption_es": "Tabla 1 · Puntos Exactos de Compuerta 1 (DERIVADO de ΔP/ΔP₀ = cos θ / ρ_r, Bo ≪ 1)",
                    "headers_en": ["Pore radius ratio ρ_r = r/r₀", "Wetting c = cos θ", "Exact ΔP/ΔP₀ = h_eq/h₀", "Regime", "Planted Defect (no 1/r)"],
                    "headers_es": ["Razón de radio ρ_r = r/r₀", "Mojado c = cos θ", "Exacto ΔP/ΔP₀ = h_eq/h₀", "Régimen", "Defecto Sembrado (sin 1/r)"],
                    "rows": [
                        [("1 (reference pore)", "1 (poro de referencia)"), ("1 (θ = 0°)", "1 (θ = 0°)"), ("1/1 (1.00×)", "1/1 (1.00×)"), ("Baseline wetting rise", "Ascenso base humectable"), ("1.00× (agrees only here)", "1.00× (coincide solo aquí)")],
                        [("1/2 (half radius)", "1/2 (mitad de radio)"), ("1 (θ = 0°)", "1 (θ = 0°)"), ("2/1 (2.00×)", "2/1 (2.00×)"), ("2× suction & height", "2× succión y altura"), ("1.00× (misses 2× pull)", "1.00× (pierde el 2×)")],
                        [("1/4 (quarter radius)", "1/4 (cuarto de radio)"), ("1 (θ = 0°)", "1 (θ = 0°)"), ("4/1 (4.00×)", "4/1 (4.00×)"), ("4× suction & height", "4× succión y altura"), ("1.00× (misses 4× pull)", "1.00× (pierde el 4×)")],
                        [("1/4 (quarter radius)", "1/4 (cuarto de radio)"), ("1/2 (θ = 60°)", "1/2 (θ = 60°)"), ("2/1 (2.00×)", "2/1 (2.00×)"), ("Partial wetting", "Mojado parcial"), ("0.50× (misses 4× boost)", "0.50× (pierde factor 4×)")],
                        [("1/4 (quarter radius)", "1/4 (cuarto de radio)"), ("−1/2 (θ = 120°)", "−1/2 (θ = 120°)"), ("−2/1 (−2.00×)", "−2/1 (−2.00×)"), ("Hydrophobic barrier", "Barrera hidrofóbica"), ("−0.50× (4× too weak)", "−0.50× (4× demasiado débil)")],
                    ],
                },
            ],
        },
        {
            "id": "sec-gate2",
            "short_en": "III · Gate 2 · Washburn Race",
            "short_es": "III · Compuerta 2 · Carrera Washburn",
            "h2_en": "III. Gate 2: The Lucas–Washburn Paradox and the Gravity-Restrained Crossover",
            "h2_es": "III. Compuerta 2: La Paradoja de Lucas–Washburn y el Cruce con Gravedad",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Now restrict attention strictly to wetting pores (cos θ > 0) after the brief Bosanquet "
                        "inertial startup (t ≫ t_visc = ρ r² / (8 η)), where laminar Poiseuille drag balances "
                        "capillary suction. Washburn (1921) showed that the front speed in a horizontal cylinder "
                        "is dL/dt = (r² / (8 η L)) · (2 γ cos θ / r) = (γ r cos θ) / (4 η L), which integrates "
                        "to L(t)² = (γ r cos θ / (2 η)) · t. Even though driving pressure scales as 1/r, viscous "
                        "conductance scales as r², leaving L²/t directly proportional to r. Quartering the radius "
                        "(ρ_r = 1/4) therefore multiplies equilibrium pull by 4× yet cuts early-time distance L(t) "
                        "in half and multiplies the time to wick a fixed distance L₀ by 4× (Theorems 8–9)."
                    ),
                    "es": (
                        "Ahora restringe el análisis estrictamente a poros humectables (cos θ > 0) después del "
                        "breve arranque inercial de Bosanquet (t ≫ t_visc = ρ r² / (8 η)), cuando el arrastre "
                        "laminar de Poiseuille equilibra la succión capilar. Washburn (1921) demostró que la "
                        "velocidad del frente en un cilindro horizontal es dL/dt = (r² / (8 η L)) · (2 γ cos θ / r) "
                        "= (γ r cos θ) / (4 η L), que al integrarse da L(t)² = (γ r cos θ / (2 η)) · t. Aunque la "
                        "presión motriz escala como 1/r, la conductancia viscosa escala como r², dejando L²/t "
                        "directamente proporcional a r. Dividir el radio entre 4 (ρ_r = 1/4) multiplica 4× la "
                        "succión en equilibrio, pero corta a la mitad el avance inicial L(t) y cuadruplica el "
                        "tiempo para recorrer una distancia fija L₀ (Teoremas 8–9)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 2 · Lucas–Washburn Early Imbibition & Gravity-Restrained Implicit Law",
                    "label_es": "Compuerta 2 · Imbibición Temprana Lucas–Washburn y Ley Implícita con Gravedad",
                    "formula": "L(t)² = (γ r cos θ / (2 η)) t ,    τ(u) = −u − ln(1 − u) ,    t_g = 16 η γ cos θ / (ρ² g² r³)",
                    "note_en": (
                        "Here u = h / h_eq ∈ [0, 1) and τ = t / t_g (Washburn 1921; Lambert-W analytic inversion "
                        "in Fries & Dreyer 2008). Because t_g ∝ 1/r³, a quarter-radius pore has a 64× longer "
                        "gravity timescale (Theorem 10): at physical time t̃ = t / t_g(r₀), τ_w = t̃ while "
                        "τ_n = t̃ / 64 and h_n/h₀ = 4 u(t̃ / 64). Note that du/dτ = (1 − u)/u diverges at u = 0 "
                        "because Washburn omits inertia at t = 0; our verifier inverts τ = z + expm1(−z) with "
                        "z = −ln(1 − u) and cross-checks it against smooth Simpson quadrature of dτ/du = u/(1 − u) "
                        "and RK4 anchored at u₀ = 0.05."
                    ),
                    "note_es": (
                        "Aquí u = h / h_eq ∈ [0, 1) y τ = t / t_g (Washburn 1921; inversión analítica con W de "
                        "Lambert en Fries y Dreyer 2008). Como t_g ∝ 1/r³, un poro de un cuarto de radio tiene una "
                        "escala gravitacional 64× más larga (Teorema 10): en tiempo físico t̃ = t / t_g(r₀), "
                        "τ_w = t̃ mientras τ_n = t̃ / 64 y h_n/h₀ = 4 u(t̃ / 64). Nota que du/dτ = (1 − u)/u "
                        "diverge en u = 0 porque Washburn omite la inercia en t = 0; nuestro verificador invierte "
                        "τ = z + expm1(−z) con z = −ln(1 − u) y lo cruza con Simpson suave sobre dτ/du = u/(1 − u) "
                        "y con RK4 anclado en u₀ = 0.05."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Put a unit-radius tube (ρ_w = 1) beside a quarter-radius tube (ρ_n = 1/4) in the same "
                        "bath of wetting liquid and watch the race unfold in Table 2. At t̃ = 0.10, the wide tube "
                        "leads at 0.3832 h₀ against 0.2195 h₀ (ratio 0.573). Even at t̃ = 2.00, the wide tube is "
                        "still slightly ahead (0.9475 vs. 0.9185), though it has nearly hit its 1.0000 gravity "
                        "ceiling. At the bracketed transcendental crossover root t̃* = 2.1886 (found numerically "
                        "to < 10⁻¹² residual, not a closed rational), both menisci stand level at h*/h₀ = 0.9570. "
                        "Past t̃*, gravity pins the wide meniscus near 1.0000 while the narrow meniscus keeps "
                        "climbing—reaching 1.8403 at t̃ = 10, 3.1712 at t̃ = 50, and 3.9343 at t̃ = 200 on its "
                        "way toward 4.0000."
                    ),
                    "es": (
                        "Pon un tubo de radio unidad (ρ_w = 1) junto a uno de un cuarto de radio (ρ_n = 1/4) en "
                        "el mismo baño de líquido humectable y sigue la carrera en la Tabla 2. En t̃ = 0.10, el "
                        "tubo ancho lidera con 0.3832 h₀ frente a 0.2195 h₀ (razón 0.573). Aún en t̃ = 2.00, el "
                        "tubo ancho sigue apenas arriba (0.9475 frente a 0.9185), aunque ya casi toca su techo "
                        "gravitacional de 1.0000. En la raíz trascendente acotada de cruce t̃* = 2.1886 (calculada "
                        "numéricamente con residuo < 10⁻¹², no racional cerrada), ambos meniscos se emparejan en "
                        "h*/h₀ = 0.9570. Después de t̃*, la gravedad detiene al tubo ancho cerca de 1.0000 mientras "
                        "el fino sigue subiendo: 1.8403 en t̃ = 10, 3.1712 en t̃ = 50 y 3.9343 en t̃ = 200 rumbo a 4.0000."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 2 · Gravity-Restrained Race: Wide (ρ_w = 1) vs. Narrow (ρ_n = 1/4) Pore (DERIVED, c = 1)",
                    "caption_es": "Tabla 2 · Carrera con Gravedad: Poro Ancho (ρ_w = 1) vs. Fino (ρ_n = 1/4) (DERIVADO, c = 1)",
                    "headers_en": ["Scaled time t̃ = t/t_g(r₀)", "Wide h_w/h₀ = u(t̃)", "Narrow h_n/h₀ = 4 u(t̃/64)", "Ratio h_n / h_w", "Leader"],
                    "headers_es": ["Tiempo t̃ = t/t_g(r₀)", "Ancho h_w/h₀ = u(t̃)", "Fino h_n/h₀ = 4 u(t̃/64)", "Razón h_n / h_w", "Líder"],
                    "rows": [
                        [("0.1000", "0.1000"), ("0.3832", "0.3832"), ("0.2195", "0.2195"), ("0.5727", "0.5727"), ("Wide leads (viscous sprint)", "Gana ancho (arranque viscoso)")],
                        [("0.5000", "0.5000"), ("0.6983", "0.6983"), ("0.4794", "0.4794"), ("0.6865", "0.6865"), ("Wide leads", "Gana ancho")],
                        [("1.0000", "1.0000"), ("0.8414", "0.8414"), ("0.6661", "0.6661"), ("0.7916", "0.7916"), ("Wide slowing near ceiling", "Ancho frena cerca del techo")],
                        [("2.1886 (t̃*)", "2.1886 (t̃*)"), ("0.9570", "0.9570"), ("0.9570", "0.9570"), ("1.0000", "1.0000"), ("Crossover level", "Nivel de cruce")],
                        [("4.0000", "4.0000"), ("0.9932", "0.9932"), ("1.2527", "1.2527"), ("1.2612", "1.2612"), ("Narrow overtakes", "El fino rebasa")],
                        [("10.0000", "10.0000"), ("1.0000", "1.0000"), ("1.8403", "1.8403"), ("1.8403", "1.8403"), ("Wide stalled · narrow climbs", "Ancho parado · fino sube")],
                        [("50.0000", "50.0000"), ("1.0000", "1.0000"), ("3.1712", "3.1712"), ("3.1712", "3.1712"), ("Narrow > 3× wide", "Fino > 3× ancho")],
                        [("200.0000", "200.0000"), ("1.0000", "1.0000"), ("3.9343", "3.9343"), ("3.9343", "3.9343"), ("Narrow nears 4.00 ceiling", "Fino cerca del techo 4.00")],
                    ],
                },
            ],
        },
        {
            "id": "sec-gate3",
            "short_en": "IV · Gate 3 · Kelvin & Cohan",
            "short_es": "IV · Compuerta 3 · Kelvin y Cohan",
            "h2_en": "IV. Gate 3: Kelvin Condensation and the Squared Hysteresis Trap",
            "h2_es": "IV. Compuerta 3: Condensación de Kelvin y la Trampa Cuadrática de Histéresis",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Shrink the pore down to nanometers and the same Young–Laplace curvature shift alters "
                        "phase equilibrium itself. In 1871, William Thomson (Lord Kelvin) showed that a concave "
                        "liquid meniscus lowers equilibrium vapor pressure below flat-surface saturation p_sat; "
                        "in modern thermodynamic form, ln(p / p_sat) = −κ_sum γ V_m / (R T), where κ_sum = 1/R₁ + 1/R₂ "
                        "is the sum of principal curvatures and V_m is the liquid molar volume. For liquid water "
                        "at 293.15 K (using γ = 0.0728 N/m, V_m = 1.805×10⁻⁵ m³/mol, R = 8.314462618 J/(mol·K), "
                        "cos θ = 1), the hemispherical continuum Kelvin length is r_K = 2 γ V_m / (R T) = 1.0782 nm."
                    ),
                    "es": (
                        "Encoge el poro hasta la escala de nanómetros y el mismo salto de curvatura de "
                        "Young–Laplace altera el equilibrio de fases. En 1871, William Thomson (Lord Kelvin) "
                        "mostró que un menisco cóncavo reduce la presión de vapor de equilibrio bajo la "
                        "saturación plana p_sat; en forma termodinámica moderna, ln(p / p_sat) = −κ_sum γ V_m / (R T), "
                        "donde κ_sum = 1/R₁ + 1/R₂ es la suma de curvaturas principales y V_m el volumen molar del "
                        "líquido. Para agua líquida a 293.15 K (con γ = 0.0728 N/m, V_m = 1.805×10⁻⁵ m³/mol, "
                        "R = 8.314462618 J/(mol·K), cos θ = 1), la longitud continua de Kelvin hemisférica vale "
                        "r_K = 2 γ V_m / (R T) = 1.0782 nm."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 3 · Open-Cylinder Cohan Hysteresis & Exact Maximum-Gap Identity",
                    "label_es": "Compuerta 3 · Histéresis de Cohan en Cilindro Abierto e Identidad de Brecha Máxima",
                    "formula": "RH_cond = exp(−r_K / (2 r)) ,    RH_evap = exp(−r_K / r) = RH_cond² ,    RH_cond − RH_cond² = 1/4 − (RH_cond − 1/2)²",
                    "note_en": (
                        "Strict geometry boundary (Cohan 1938; Everett & Haynes 1972): applies to a smooth, "
                        "open-ended circular cylinder with zero contact angle and zero pre-adsorbed film thickness "
                        "(t = 0). Filling proceeds from a cylindrical sleeve curved in one direction (κ_sum = 1/r), "
                        "whereas emptying recedes from a hemispherical meniscus curved in two directions "
                        "(κ_sum = 2/r), squaring the relative humidity and capping the geometric hysteresis gap "
                        "at ΔRH_max = 1/4 (25%) at RH_cond = 1/2 (Theorems 12–16)."
                    ),
                    "note_es": (
                        "Frontera geométrica estricta (Cohan 1938; Everett y Haynes 1972): aplica a un cilindro "
                        "circular liso y abierto en ambos extremos con ángulo de contacto cero y sin película "
                        "adsorbida previa (t = 0). El llenado ocurre sobre un manguito cilíndrico curvo en una "
                        "dirección (κ_sum = 1/r), mientras el vaciado retrocede desde un menisco hemisférico "
                        "curvo en dos direcciones (κ_sum = 2/r), elevando al cuadrado la humedad relativa y "
                        "acotando la brecha geométrica en ΔRH_max = 1/4 (25%) cuando RH_cond = 1/2 (Teoremas 12–16)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "This single factor of 2 in curvature explains why drying lags behind wetting even in "
                        "an idealized pore with zero contact-angle friction: if an open cylinder condenses full "
                        "at RH_cond = 4/5 (80%, continuum radius 2.42 nm for water at 293.15 K), dropping room "
                        "humidity to 70% will not empty it—evaporation waits until RH_evap = (4/5)² = 16/25 "
                        "(64%), a 16-percentage-point hysteresis trap. Be careful where this model stops: "
                        "pre-adsorbed multilayer films t(RH) narrow the core radius to r − t and shrink the loop; "
                        "closed-end blind pores form a hemispherical meniscus on both branches and show no Cohan "
                        "delay; real pore networks add ink-bottle pore blocking and cavitation; and below a few "
                        "nanometers (such as the 0.78 nm continuum row at RH_cond = 1/2), bulk surface tension "
                        "and continuum Kelvin radii give way to molecular layering and disjoining forces."
                    ),
                    "es": (
                        "Ese solo factor de 2 en curvatura explica por qué el secado va detrás del mojado incluso "
                        "en un poro ideal sin fricción de ángulo de contacto: si un cilindro abierto se llena en "
                        "RH_cond = 4/5 (80%, radio continuo de 2.42 nm para agua a 293.15 K), bajar la humedad del "
                        "cuarto a 70% no lo vacía; la evaporación espera hasta RH_evap = (4/5)² = 16/25 (64%), "
                        "una trampa de histéresis de 16 puntos porcentuales. Fíjate dónde termina este modelo: las "
                        "películas multicapa adsorbidas t(RH) estrechan el núcleo a r − t y achican el lazo; los "
                        "poros ciegos cerrados de un extremo forman un menisco hemisférico al llenar y vaciar sin "
                        "retraso de Cohan; las redes reales agregan bloqueo tipo tintero y cavitación; y por "
                        "debajo de unos pocos nanómetros (como la fila continua de 0.78 nm en RH_cond = 1/2), la "
                        "tensión superficial macroscópica cede ante el empaquetamiento molecular y la presión de disyunción."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 3 · Open-Cylinder Cohan Hysteresis & Water Continuum Scale (DERIVED, r_K = 1.0782 nm at 293.15 K)",
                    "caption_es": "Tabla 3 · Histéresis de Cohan en Cilindro Abierto y Escala Continua del Agua (DERIVADO, r_K = 1.0782 nm a 293.15 K)",
                    "headers_en": ["Condensation RH_cond", "Emptying RH_evap = RH_cond²", "Hysteresis Gap ΔRH", "Ratio r / r_K", "Continuum r (water, 293.15 K)"],
                    "headers_es": ["Condensación RH_cond", "Vaciado RH_evap = RH_cond²", "Brecha ΔRH", "Razón r / r_K", "Radio continuo r (agua, 293.15 K)"],
                    "rows": [
                        [("9/10 (90%)", "9/10 (90%)"), ("81/100 (81%)", "81/100 (81%)"), ("9/100 (9%)", "9/100 (9%)"), ("4.7456", "4.7456"), ("5.12 nm (mesopore)", "5.12 nm (mesoporo)")],
                        [("4/5 (80%)", "4/5 (80%)"), ("16/25 (64%)", "16/25 (64%)"), ("4/25 (16%)", "4/25 (16%)"), ("2.2407", "2.2407"), ("2.42 nm (few-nm edge)", "2.42 nm (borde pocos nm)")],
                        [("3/5 (60%)", "3/5 (60%)"), ("9/25 (36%)", "9/25 (36%)"), ("6/25 (24%)", "6/25 (24%)"), ("0.9788", "0.9788"), ("1.06 nm (continuum limit)", "1.06 nm (límite continuo)")],
                        [("1/2 (50%)", "1/2 (50%)"), ("1/4 (25%)", "1/4 (25%)"), ("1/4 (25%, max)", "1/4 (25%, máx.)"), ("0.7213", "0.7213"), ("0.78 nm (sub-continuum)", "0.78 nm (subcontinuo)")],
                    ],
                },
            ],
        },
        {
            "id": "sec-scales",
            "short_en": "V · Cross-Scale Ledger",
            "short_es": "V · Escalas y Límites",
            "h2_en": "V. Across Scales: Mortars, Trees, Atomic Slits, and Where the Model Stops",
            "h2_es": "V. Entre Escalas: Morteros, Árboles, Rendijas Atómicas y Dónde Se Detiene el Modelo",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "The same three capillary mechanisms—and the same strict need to track geometry—recur "
                        "across civil materials, plant hydraulics, and nanoscale experiments. In cement-based "
                        "mortars and concretes, Hall (1989) reviewed water sorptivity as a measurable macroscopic "
                        "property characterizing capillary water absorption; real mortar pores form tortuous "
                        "multi-scale networks rather than uniform straight tubes, so macroscopic sorptivity "
                        "aggregates pore-size distribution and connectivity rather than testing a single radius. "
                        "In vertical tubes, Fries & Dreyer (2008) turned Washburn's implicit gravity-restrained "
                        "time relation into an explicit Lambert-W height function h(t)."
                    ),
                    "es": (
                        "Los mismos tres mecanismos capilares —y la misma necesidad estricta de vigilar la "
                        "geometría— reaparecen en materiales civiles, hidráulica vegetal y experimentos a "
                        "nanoescala. En morteros y concretos cementantes, Hall (1989) revisó la sorptividad como "
                        "propiedad macroscópica medible que caracteriza la absorción capilar de agua; los poros "
                        "reales forman redes tortuosas multiescala y no tubos rectos uniformes, así que la "
                        "sorptividad resume su distribución y conectividad en lugar de un solo radio. En tubos "
                        "verticales, Fries y Dreyer (2008) convirtieron la relación implícita con gravedad de "
                        "Washburn en una función explícita h(t) mediante la función W de Lambert."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "In vascular plants, Sperry & Tyree (1988) studied sugar maple (Acer saccharum) stems "
                        "and reported experiments supporting the hypothesis that water-stress xylem embolism "
                        "arises when air is aspirated into water-filled vessels through intervessel pit-membrane "
                        "pores at pressure differences exceeding 3 MPa, and Choat et al. (2008) reviewed how "
                        "bordered pit membranes limit embolism spread while bordered pits account for more than 50% of total "
                        "xylem hydraulic resistance across species. That air-seeding threshold is a liquid–air "
                        "Young–Laplace pressure barrier (Gate 1), distinct from vapor-phase Cohan condensation "
                        "(Gate 3). On the vapor-condensation side, Fisher, Gamble & Middlehurst (1981) tested "
                        "the Kelvin equation for water, and Yang et al. (2020) investigated water capillary "
                        "condensation inside atomic-scale slit capillaries—noting that the Kelvin equation holds "
                        "well down to menisci several nanometers across while atomic-scale slit confinement "
                        "differs from open cylindrical pores and probes the limits of continuum descriptions. "
                        "Across masonry, concrete, xylem, and nanoscale pores alike, our rigid-cylinder formulas "
                        "remain educational models—never engineering specifications or clinical guidance."
                    ),
                    "es": (
                        "En plantas vasculares, Sperry y Tyree (1988) estudiaron tallos de arce azucarero "
                        "(Acer saccharum) y reportaron experimentos que respaldan la hipótesis de que la "
                        "embolia del xilema por estrés hídrico ocurre al aspirar aire hacia vasos llenos de agua "
                        "a través de poros en membranas de punteaduras cuando la diferencia de presión supera "
                        "3 MPa, y Choat et al. (2008) revisaron cómo esas membranas de punteaduras frenan la propagación de "
                        "embolias mientras las punteaduras areoladas aportan más de 50% de la resistencia hidráulica total del xilema. Ese "
                        "umbral de entrada de aire es una barrera de presión líquido–aire de Young–Laplace "
                        "(Compuerta 1), distinta de la condensación en fase vapor de Cohan (Compuerta 3). En el "
                        "lado del vapor, Fisher, Gamble y Middlehurst (1981) examinaron la ecuación de Kelvin "
                        "para el agua, y Yang et al. (2020) estudiaron la condensación capilar en rendijas de "
                        "escala atómica, señalando que la ecuación de Kelvin funciona bien hasta meniscos de "
                        "varios nanómetros mientras el confinamiento atómico en rendija difiere de un cilindro "
                        "abierto y pone a prueba los límites continuos. En mampostería, concreto, xilema y poros "
                        "nanométricos por igual, nuestras fórmulas de cilindro rígido son modelos educativos, "
                        "nunca especificaciones de ingeniería ni orientación clínica."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Historical Notation vs. Modern Equations",
            "label_es": "Nota al Margen 1 · Notación Histórica vs. Ecuaciones Modernas",
            "en": (
                "Young (1805) explained surface cohesion, curved interfaces, and contact angles in prose "
                "without modern symbolic equations; Laplace formalized the curvature-pressure jump shortly "
                "after, Kelvin (1871) derived the curved-vapor relation, and Lucas (1918) and Washburn "
                "(1921) gave the viscous imbibition rate law verified here."
            ),
            "es": (
                "Young (1805) explicó la cohesión superficial, las interfaces curvas y los ángulos de "
                "contacto en prosa sin ecuaciones simbólicas modernas; Laplace formalizó poco después el "
                "salto de presión por curvatura, Kelvin (1871) derivó la relación de vapor curvo y Lucas "
                "(1918) y Washburn (1921) dieron la ley viscosa de imbibición verificada aquí."
            ),
        },
        {
            "label_en": "Sidenote 2 · Why We Invert z = −ln(1 − u) Instead of Running RK4 at u = 0",
            "label_es": "Nota al Margen 2 · Por Qué Invertimos z = −ln(1 − u) y No RK4 en u = 0",
            "en": (
                "Because Washburn neglects initial inertia (Bosanquet 1923), du/dτ = (1 − u)/u diverges "
                "as 1/√(2τ) at τ = 0, and 1 − u underflows IEEE-754 float64 when τ > 35. Substituting "
                "z = −ln(1 − u) turns τ(u) into τ = z + expm1(−z) with smooth positive slope u, bracketed "
                "in (τ, τ + 1) for every τ > 0 and cross-checked against smooth Simpson dτ/du = u/(1 − u) "
                "and RK4 anchored at u₀ = 0.05."
            ),
            "es": (
                "Como Washburn omite la inercia inicial (Bosanquet 1923), du/dτ = (1 − u)/u diverge como "
                "1/√(2τ) en τ = 0, y 1 − u sufre subdesbordamiento en IEEE-754 float64 cuando τ > 35. Sustituir "
                "z = −ln(1 − u) convierte τ(u) en τ = z + expm1(−z) con pendiente suave positiva u, "
                "acotada en (τ, τ + 1) para todo τ > 0 y cruzada con Simpson en dτ/du = u/(1 − u) y RK4 "
                "anclado en u₀ = 0.05."
            ),
        },
        {
            "label_en": "Sidenote 3 · Cleared-Denominator Lean 4 Proofs vs. Transcendental Python Checks",
            "label_es": "Nota al Margen 3 · Pruebas en Lean 4 Sin División vs. Cruces en Python",
            "en": (
                "CapillaryKelvinSieve.lean (16 theorems, 0 imports, 0 sorry, 0 axioms) uses strictly "
                "cleared-denominator Int identities (such as 4x(D − x) + (2x − D)² = D² and (4r)³ = 64 r³) "
                "with zero truncating Nat division. Transcendental roots (t̃* = 2.188620), Simpson "
                "quadrature, and anchored RK4 ODE checks live in verify_essay_capillary_kelvin.py."
            ),
            "es": (
                "CapillaryKelvinSieve.lean (16 teoremas, 0 importaciones, 0 sorry, 0 axiomas) usa "
                "estrictamente identidades enteras sin denominadores (como 4x(D − x) + (2x − D)² = D² y "
                "(4r)³ = 64 r³) sin división truncada en Nat. Las raíces trascendentes (t̃* = 2.188620), "
                "Simpson y RK4 viven en verify_essay_capillary_kelvin.py."
            ),
        },
        {
            "label_en": "Sidenote 4 · Non-Design & Non-Clinical Boundary (Derived, Not Measured)",
            "label_es": "Nota al Margen 4 · Límite No-Diseño y No-Clínico (Derivado, No Medido)",
            "en": (
                "Every table entry and curve on this page is DERIVED from idealized rigid-cylinder "
                "equations at Bo ≪ 1, constant γ, and zero contact-angle hysteresis. Real porous media "
                "and biological surfaces add tortuosity, ink-bottle throats, multilayer adsorbed films, "
                "surfactants, and deformable walls—never use these numbers for structural design or care."
            ),
            "es": (
                "Cada tabla y curva de esta página es DERIVADA de ecuaciones idealizadas de cilindro "
                "rígido con Bo ≪ 1, γ constante y sin histéresis de ángulo de contacto. Los medios "
                "porosos y superficies biológicas reales añaden tortuosidad, cuellos tipo tintero, "
                "películas adsorbidas, surfactantes y paredes deformables: nunca para diseño ni clínica."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES24-YOUNG1805",
            "citation": "Young, T. — III. An essay on the cohesion of fluids, Philosophical Transactions of the Royal Society of London 95, 65–87",
            "doi": "10.1098/rstl.1805.0005",
            "year": 1805,
            "role_en": "Foundational prose treatise linking fluid cohesion, surface tension, and curved capillary interfaces.",
            "role_es": "Tratado fundacional en prosa sobre cohesión de fluidos, tensión superficial e interfaces capilares.",
        },
        {
            "id": "ES24-KELVIN1871",
            "citation": "Thomson, W. (Lord Kelvin) — LX. On the equilibrium of vapour at a curved surface of liquid, Philosophical Magazine 42(282), 448–452",
            "doi": "10.1080/14786447108640606",
            "year": 1871,
            "role_en": "Original derivation of equilibrium vapor-pressure shift over curved liquid surfaces.",
            "role_es": "Derivación original del cambio de presión de vapor de equilibrio sobre superficies curvas.",
        },
        {
            "id": "ES24-LUCAS1918",
            "citation": "Lucas, R. — Ueber das Zeitgesetz des kapillaren Aufstiegs von Flüssigkeiten, Kolloid-Zeitschrift 23, 15–22",
            "doi": "10.1007/bf01461107",
            "year": 1918,
            "role_en": "Square-root time law for viscous capillary imbibition in narrow channels.",
            "role_es": "Ley de raíz cuadrada del tiempo para el ascenso capilar viscoso en canales estrechos.",
        },
        {
            "id": "ES24-WASHBURN1921",
            "citation": "Washburn, E. W. — The Dynamics of Capillary Flow, Physical Review 17(3), 273–283",
            "doi": "10.1103/physrev.17.273",
            "year": 1921,
            "role_en": "Viscous Poiseuille-Laplace penetration rate dl/dt = P(r² + 4εr)/(8ηl) and √(γrt cos θ / 2η) law.",
            "role_es": "Tasa de penetración viscosa Poiseuille-Laplace y ley √(γrt cos θ / 2η) en capilares cilíndricos.",
        },
        {
            "id": "ES24-BOSANQUET1923",
            "citation": "Bosanquet, C. H. — LV. On the flow of liquids into capillary tubes, Philosophical Magazine 45(267), 525–531",
            "doi": "10.1080/14786442308634144",
            "year": 1923,
            "role_en": "Inertial startup correction delimiting the early-time validity of zero-inertia Washburn flow.",
            "role_es": "Corrección inercial de arranque que delimita la validez temprana del flujo sin inercia de Washburn.",
        },
        {
            "id": "ES24-COHAN1938",
            "citation": "Cohan, L. H. — Sorption Hysteresis and the Vapor Pressure of Concave Surfaces, Journal of the American Chemical Society 60(2), 433–435",
            "doi": "10.1021/ja01269a058",
            "year": 1938,
            "role_en": "Cylindrical-condensation versus hemispherical-evaporation curvature ratio producing sorption hysteresis.",
            "role_es": "Razón de curvatura cilindro vs. hemisferio que produce histéresis de sorción en poros abiertos.",
        },
        {
            "id": "ES24-EVERETT1972",
            "citation": "Everett, D. H., & Haynes, J. M. — Model studies of capillary condensation. I. Cylindrical pore model with zero contact angle, Journal of Colloid and Interface Science 38(1), 125–137",
            "doi": "10.1016/0021-9797(72)90228-7",
            "year": 1972,
            "role_en": "Thermodynamic analysis of cylindrical-pore capillary condensation at zero contact angle.",
            "role_es": "Análisis termodinámico de condensación capilar en poros cilíndricos con ángulo de contacto cero.",
        },
        {
            "id": "ES24-FISHER1981",
            "citation": "Fisher, L. R., Gamble, R. A., & Middlehurst, J. — The Kelvin equation and the capillary condensation of water, Nature 290, 575–576",
            "doi": "10.1038/290575a0",
            "year": 1981,
            "role_en": "Experimental examination of the Kelvin equation for capillary condensation of water.",
            "role_es": "Examen experimental de la ecuación de Kelvin para la condensación capilar del agua.",
        },
        {
            "id": "ES24-SPERRY1988",
            "citation": "Sperry, J. S., & Tyree, M. T. — Mechanism of Water Stress-Induced Xylem Embolism, Plant Physiology 88(3), 581–587",
            "doi": "10.1104/pp.88.3.581",
            "year": 1988,
            "role_en": "Sugar-maple xylem experiments linking water-stress embolism to air aspiration across pit-membrane pores (> 3 MPa).",
            "role_es": "Experimentos en arce azucarero que vinculan la embolia del xilema a aspiración de aire en poros de punteaduras (> 3 MPa).",
        },
        {
            "id": "ES24-HALL1989",
            "citation": "Hall, C. — Water sorptivity of mortars and concretes: a review, Magazine of Concrete Research 41(147), 51–61",
            "doi": "10.1680/macr.1989.41.147.51",
            "year": 1989,
            "role_en": "Review of macroscopic water sorptivity and unsaturated capillary absorption in mortars and concretes.",
            "role_es": "Revisión de sorptividad macroscópica de agua y absorción capilar no saturada en morteros y concretos.",
        },
        {
            "id": "ES24-CHOAT2008",
            "citation": "Choat, B., Cobb, A. R., & Jansen, S. — Structure and function of bordered pits: new discoveries and impacts on whole-plant hydraulic function, New Phytologist 177(3), 608–626",
            "doi": "10.1111/j.1469-8137.2007.02317.x",
            "year": 2008,
            "role_en": "Review of bordered-pit membranes balancing > 50% of xylem hydraulic resistance against embolism containment.",
            "role_es": "Revisión de membranas de punteaduras que equilibran > 50% de la resistencia hidráulica frente a embolias.",
        },
        {
            "id": "ES24-FRIES2008",
            "citation": "Fries, N., & Dreyer, M. — An analytic solution of capillary rise restrained by gravity, Journal of Colloid and Interface Science 320(1), 259–263",
            "doi": "10.1016/j.jcis.2008.01.009",
            "year": 2008,
            "role_en": "Explicit Lambert-W analytic rearrangement of Washburn's gravity-restrained capillary rise law.",
            "role_es": "Solución analítica explícita con función W de Lambert para el ascenso capilar frenado por gravedad.",
        },
        {
            "id": "ES24-YANG2020",
            "citation": "Yang, Q., Sun, P. Z., Fumagalli, L., Stebunov, Y. V., Haigh, S. J., Zhou, Z. W., Grigorieva, I. V., Wang, F. C., & Geim, A. K. — Capillary condensation under atomic-scale confinement, Nature 588, 250–253",
            "doi": "10.1038/s41586-020-2978-1",
            "year": 2020,
            "role_en": "Experimental probe of water capillary condensation in atomic-scale slits delimiting continuum Kelvin validity.",
            "role_es": "Estudio experimental de condensación capilar en rendijas atómicas que delimita la validez continua de Kelvin.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_capillary_kelvin.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational "
        "Young–Laplace, Lucas–Washburn, and Cohan hysteresis kernels, z-variable gravity inversion with "
        "Simpson and anchored-RK4 cross-checks, 16-theorem Lean 4 Prelude companion, and Python verifier "
        "were drafted with AI assistance and checked against cached Crossref DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los "
        "núcleos racionales de Young–Laplace, Lucas–Washburn e histéresis de Cohan, la inversión con "
        "gravedad en variable z cruzada con Simpson y RK4 anclado, los 16 teoremas en Lean 4 Prelude y "
        "el verificador en Python se redactaron con apoyo de IA y DOIs verificados en caché."
    ),
}
