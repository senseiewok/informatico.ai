# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.23 · Fracture, Size Effect & Fatigue-Life Sieves.

Pure-Python stdlib rational (fractions.Fraction) and multi-solver fracture mechanics kernels:
  1. Gate 1 — Inglis-Kirsch uniaxial elliptical stress concentration K_t(r) = 1 + 2*r
     (r = a/b = sqrt(a/rho) > 0, infinite linear-elastic plate under uniaxial remote tension):
     circular Kirsch hole K_t(1) = 3, slender notches K_t(2,4,8,16) = 5, 9, 17, 33, and the
     sharp-crack divergence as rho -> 0 that breaks local-stress criteria;
  2. Gate 2 — Griffith elastic energy release G/G_c = (sigma/sigma_0)^2 * (a/a_0) (effective
     modulus E' = E in plane stress or E/(1 - nu^2) in plane strain; G_c = 2*gamma in ideal
     brittle fracture or effective fracture energy) and Bažant Type-2 quasibrittle size effect
     (sigma_N/f_0)^2 = 1 / (1 + D/D_0) for geometrically similar notched bodies (a_0/D = const),
     strictly below both asymptotes with algebraic crossover 1/sqrt(2) (~0.7071) at D = D_0;
  3. Gate 3 — Stage-II Paris-Erdogan fatigue life da/dN = C*(Y(2a/W)*Delta_sigma*sqrt(pi*a))^m
     (Delta K_th < Delta K < K_c, R >= 0, m-specific N_ref): exact rational m = 4 closed form
     N_f/N_ref = (1/s^4)*(1/a_i - 1/a_c) with 4th-power stress cliff (s = 5/4 -> 256/625 = 40.96%,
     s = 2 -> 1/16) and initial-flaw dominance (halving a_i adds 20x more life than doubling a_c at
     a_i = 1/10, a_c = 1); cross-checked across m in {2, 3, 4} (including exact logarithmic m = 2
     branch) by log-space composite Simpson (x = ln a) and midpoint quadrature, plus empirical
     Feddersen center-cracked finite-width factor Y(2a/W) = sqrt(sec(pi*a/W)) (strictly enforced
     to 2*a_c/W <= 0.70);
paired with a 15-theorem pure Lean 4 Prelude companion (including non-vacuous Z[sqrt(2)] crossover
and Litster 1975 2D fluid lipid-bilayer pore scaling r_c = gamma/sigma) and bilingual
(EN / Mexico City tu-form es-MX) monograph data for Informatico.ai ES.23
(/essays/fracture-size-effect-fatigue-sieve/).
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

CODE = "ES.23"
SLUG = "fracture-size-effect-fatigue-sieve"
PLATE_SLUG = "essay23"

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
# 1. Gate 1 — Inglis-Kirsch Uniaxial Stress Concentration Kernel
# ---------------------------------------------------------------------------

def evaluate_inglis_notch(
    aspect_ratio: Fraction | int,
    nominal_stress_ratio: Fraction | int = Fraction(1, 5),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational Inglis-Kirsch uniaxial elliptical stress concentration K_t = 1 + 2*r.

    Assumes an infinite linear-elastic isotropic plate under uniaxial remote tension
    perpendicular to semi-axis `a`, with ellipse aspect ratio `r = a / b = sqrt(a / rho) > 0`.
    (Equibiaxial remote tension around a circular hole gives K_t = 2, not 3.)
    If planted_defect=True, ignores stress concentration (sets K_t = 1).
    """
    fr = _require_fraction(aspect_ratio, "aspect_ratio")
    fnom = _require_fraction(nominal_stress_ratio, "nominal_stress_ratio")
    if fr <= 0:
        raise ValueError("aspect_ratio must be strictly positive")
    if fnom <= 0:
        raise ValueError("nominal_stress_ratio must be strictly positive")

    kt_exact = Fraction(1, 1) + 2 * fr
    kt_reported = Fraction(1, 1) if planted_defect else kt_exact
    peak_exact = kt_exact * fnom
    peak_reported = kt_reported * fnom
    return {
        "aspect_ratio": float(fr),
        "aspect_ratio_exact": f"{fr.numerator}/{fr.denominator}",
        "nominal_stress_ratio": float(fnom),
        "nominal_stress_ratio_exact": f"{fnom.numerator}/{fnom.denominator}",
        "kt": float(kt_exact),
        "kt_exact": f"{kt_exact.numerator}/{kt_exact.denominator}",
        "reported_kt": float(kt_reported),
        "peak_stress_ratio": float(peak_exact),
        "peak_stress_ratio_exact": f"{peak_exact.numerator}/{peak_exact.denominator}",
        "reported_peak_ratio": float(peak_reported),
        "elastic_ceiling_pass": peak_reported <= Fraction(1, 1),
    }


# ---------------------------------------------------------------------------
# 2. Gate 2 — Griffith Energy Release & Bažant Type-2 Size Effect Kernel
# ---------------------------------------------------------------------------

def evaluate_griffith_balance(
    stress_ratio: Fraction | int,
    crack_ratio: Fraction | int,
) -> dict[str, object]:
    """Exact rational dimensionless Griffith energy release ratio G/G_c = (sigma/sigma_0)^2 * (a/a_0).

    Uses effective modulus E' = E (plane stress) or E/(1 - nu^2) (plane strain) and critical
    energy release G_c = 2*gamma (ideal brittle two-surface cost) or effective fracture energy.
    """
    fs = _require_fraction(stress_ratio, "stress_ratio")
    fa = _require_fraction(crack_ratio, "crack_ratio")
    if fs <= 0 or fa <= 0:
        raise ValueError("stress_ratio and crack_ratio must be strictly positive")

    g_ratio = fs * fs * fa
    crit_stress_sq = Fraction(1, 1) / fa
    return {
        "stress_ratio": float(fs),
        "crack_ratio": float(fa),
        "g_ratio": float(g_ratio),
        "g_ratio_exact": f"{g_ratio.numerator}/{g_ratio.denominator}",
        "critical_stress_sq_exact": f"{crit_stress_sq.numerator}/{crit_stress_sq.denominator}",
        "critical_stress_ratio": math.sqrt(float(crit_stress_sq)),
        "fracture_arrested": g_ratio < Fraction(1, 1),
    }


def evaluate_bazant_size_effect(
    beta: Fraction | int,
    strength_floor: Fraction | int = Fraction(4, 5),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational Bažant Type-2 size-effect law (sigma_N / f_0)^2 = 1 / (1 + beta).

    Applies strictly to geometrically similar notched/cracked bodies (a_0 / D = const)
    with brittleness ratio beta = D / D_0 > 0.
    If planted_defect=True, replaces the smooth transitional curve with naive piecewise
    asymptotes min(1, 1/sqrt(beta)), which returns 1.0000 at D = D_0 instead of 1/sqrt(2).
    """
    fb = _require_fraction(beta, "beta")
    ffloor = _require_fraction(strength_floor, "strength_floor")
    if fb <= 0:
        raise ValueError("beta (D/D_0) must be strictly positive")
    if ffloor <= 0 or ffloor > 1:
        raise ValueError("strength_floor must lie in (0, 1]")

    sq_bazant = Fraction(1, 1) / (Fraction(1, 1) + fb)
    sq_lefm = Fraction(1, 1) / fb
    sq_naive = min(Fraction(1, 1), sq_lefm)
    if not (sq_bazant < Fraction(1, 1) and sq_bazant < sq_lefm):
        raise RuntimeError("Bažant harmonic ceiling identity violated")

    sq_reported = sq_naive if planted_defect else sq_bazant
    amp_bazant = math.sqrt(float(sq_bazant))
    amp_naive = math.sqrt(float(sq_naive))
    amp_reported = math.sqrt(float(sq_reported))
    floor_sq = ffloor * ffloor
    return {
        "beta": float(fb),
        "beta_exact": f"{fb.numerator}/{fb.denominator}",
        "sigma_sq_exact": f"{sq_bazant.numerator}/{sq_bazant.denominator}",
        "sigma_sq": float(sq_bazant),
        "sigma_amp": amp_bazant,
        "naive_sq_exact": f"{sq_naive.numerator}/{sq_naive.denominator}",
        "naive_amp": amp_naive,
        "knockdown_vs_naive_pct": (amp_bazant / amp_naive - 1.0) * 100.0,
        "reported_amp": amp_reported,
        "floor_pass": sq_reported >= floor_sq,
    }


# ---------------------------------------------------------------------------
# 3. Gate 3 — Paris-Erdogan Stage-II Fatigue Life & Feddersen Finite-Width
# ---------------------------------------------------------------------------

def evaluate_paris_m4_rational(
    stress_scale: Fraction | int,
    a_initial: Fraction | int = Fraction(1, 10),
    a_critical: Fraction | int = Fraction(1, 1),
    life_floor_ratio: Fraction | int = Fraction(1, 2),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Exact rational Stage-II Paris-Erdogan m = 4 infinite-plate fatigue life kernel.

    Normalized to m-specific N_ref,4 = 1 / (C_4 * pi^2 * Delta_sigma_0^4 * a_ref) under
    constant-amplitude Mode-I loading in Stage II (Delta K_th < Delta K < K_c, R >= 0):
      N_f / N_ref,4 = (1 / s^4) * (1 / a_i - 1 / a_c).
    Relative life ratio vs baseline s = 1 at the same (a_i, a_c) is 1 / s^4.
    If planted_defect=True, substitutes naive linear stress scaling 1 / s instead of 1 / s^4.
    """
    fs = _require_fraction(stress_scale, "stress_scale")
    fai = _require_fraction(a_initial, "a_initial")
    fac = _require_fraction(a_critical, "a_critical")
    ffloor = _require_fraction(life_floor_ratio, "life_floor_ratio")
    if fs <= 0:
        raise ValueError("stress_scale must be strictly positive")
    if fai <= 0 or fac <= 0:
        raise ValueError("a_initial and a_critical must be strictly positive")
    if fai >= fac:
        raise ValueError("a_critical must be strictly greater than a_initial")
    if ffloor <= 0 or ffloor > 1:
        raise ValueError("life_floor_ratio must lie in (0, 1]")

    geom_factor = (Fraction(1, 1) / fai) - (Fraction(1, 1) / fac)
    stress_factor_exact = Fraction(1, 1) / (fs ** 4)
    stress_factor_linear = Fraction(1, 1) / fs
    nf_exact = stress_factor_exact * geom_factor
    rel_exact = stress_factor_exact
    rel_reported = stress_factor_linear if planted_defect else stress_factor_exact
    return {
        "stress_scale": float(fs),
        "stress_scale_exact": f"{fs.numerator}/{fs.denominator}",
        "a_initial_exact": f"{fai.numerator}/{fai.denominator}",
        "a_critical_exact": f"{fac.numerator}/{fac.denominator}",
        "geom_factor_exact": f"{geom_factor.numerator}/{geom_factor.denominator}",
        "nf_exact": f"{nf_exact.numerator}/{nf_exact.denominator}",
        "nf_float": float(nf_exact),
        "relative_life_exact": f"{rel_exact.numerator}/{rel_exact.denominator}",
        "relative_life_float": float(rel_exact),
        "linear_life_exact": f"{stress_factor_linear.numerator}/{stress_factor_linear.denominator}",
        "reported_relative_life": float(rel_reported),
        "life_floor_pass": rel_reported >= ffloor,
    }


def feddersen_geometry_factor(u_width_ratio: float) -> float:
    """Empirical Feddersen (1966) secant finite-width factor for a center-cracked panel.

    With half-crack `a` and total panel width `W`, the dimensionless crack-to-width ratio is
    `u = 2*a / W`. Empirical validity is restricted strictly to `0 <= u <= 0.70`
    (`Y(u) = sqrt(sec(pi * u / 2)) = sqrt(sec(pi * a / W))`).
    """
    u = _require_finite_float(u_width_ratio, "u_width_ratio")
    if u < 0.0 or u > 0.70 + 1e-12:
        raise ValueError("u_width_ratio (2*a/W) must lie in [0, 0.70] for Feddersen validity")
    if u == 0.0:
        return 1.0
    c = math.cos(0.5 * math.pi * u)
    if c <= 0.0:
        raise ValueError("secant singularity reached as 2*a/W -> 1")
    return math.sqrt(1.0 / c)


def solve_paris_closed_form_infinite(
    a_initial: float,
    a_critical: float,
    m_exp: float,
    stress_scale: float = 1.0,
) -> float:
    """Exact infinite-plate (Y = 1) dimensionless Paris integral with explicit m = 2 log branch."""
    ai = _require_finite_float(a_initial, "a_initial")
    ac = _require_finite_float(a_critical, "a_critical")
    m = _require_finite_float(m_exp, "m_exp")
    s = _require_finite_float(stress_scale, "stress_scale")
    if ai <= 0.0 or ac <= ai:
        raise ValueError("Require 0 < a_initial < a_critical")
    if m <= 0.0 or s <= 0.0:
        raise ValueError("m_exp and stress_scale must be strictly positive")

    if abs(m - 2.0) < 1e-12:
        integral = math.log(ac / ai)
    else:
        p = 1.0 - 0.5 * m
        integral = (ac ** p - ai ** p) / p
    return integral / (s ** m)


def integrate_paris_logspace(
    a_initial: float,
    a_critical: float,
    m_exp: float,
    stress_scale: float = 1.0,
    u_max_ratio: float = 0.0,
    steps: int = 4000,
) -> dict[str, float]:
    """Independent log-space (x = ln a) composite Simpson and midpoint quadrature of Paris life.

    Change of variables `a = exp(x)`, `da = exp(x) dx` transforms
      int_{a_i}^{a_c} da / (Y(2a/W) * sqrt(a))^m
    into
      int_{ln a_i}^{ln a_c} exp(x * (1 - m/2)) / Y(u_max * exp(x) / a_c)^m dx,
    eliminating uniform-grid accuracy loss near small initial flaws `a_i`.
    `u_max_ratio = 2 * a_c / W` is enforced to lie in `[0.0, 0.70]`.
    """
    ai = _require_finite_float(a_initial, "a_initial")
    ac = _require_finite_float(a_critical, "a_critical")
    m = _require_finite_float(m_exp, "m_exp")
    s = _require_finite_float(stress_scale, "stress_scale")
    umax = _require_finite_float(u_max_ratio, "u_max_ratio")
    _reject_bool(steps, "steps")
    n = int(steps)
    if ai <= 0.0 or ac <= ai:
        raise ValueError("Require 0 < a_initial < a_critical")
    if m <= 0.0 or s <= 0.0:
        raise ValueError("m_exp and stress_scale must be strictly positive")
    if umax < 0.0 or umax > 0.70 + 1e-12:
        raise ValueError("u_max_ratio (2*a_c/W) must lie in [0, 0.70] for Feddersen validity")
    if n < 20 or n % 2 != 0:
        raise ValueError("steps must be an even integer >= 20")

    x0 = math.log(ai)
    x1 = math.log(ac)
    h = (x1 - x0) / n
    pow_x = 1.0 - 0.5 * m

    def integrand(x: float) -> float:
        a_val = math.exp(x)
        u_val = umax * (a_val / ac) if umax > 0.0 else 0.0
        y_val = feddersen_geometry_factor(u_val)
        return math.exp(x * pow_x) / (y_val ** m)

    simp = integrand(x0) + integrand(x1)
    for k in range(1, n):
        simp += (4.0 if k % 2 == 1 else 2.0) * integrand(x0 + k * h)
    simp = (simp * h / 3.0) / (s ** m)

    mid = 0.0
    for k in range(n):
        mid += integrand(x0 + (k + 0.5) * h)
    mid = (mid * h) / (s ** m)

    inf_val = solve_paris_closed_form_infinite(ai, ac, m, s)
    y_end = feddersen_geometry_factor(umax)
    return {
        "u_max_ratio": umax,
        "y_at_ac": y_end,
        "nf_simpson": simp,
        "nf_midpoint": mid,
        "nf_infinite": inf_val,
        "quadrature_diff": abs(simp - mid),
        "shift_vs_infinite_pct": (simp / inf_val - 1.0) * 100.0,
    }


def evaluate_litster_2d_pore(
    edge_tension: Fraction | int,
    membrane_tension: Fraction | int,
) -> dict[str, object]:
    """Exact rational Litster (1975) 2D fluid lipid-bilayer pore barrier r_c = gamma / sigma.

    E(r) / pi = 2*gamma*r - sigma*r^2 yields critical radius r_c = gamma / sigma (scaling as
    1/sigma, in contrast to Griffith's 1/sigma^2 in 3D elastic solids) and E(r_c)/pi = gamma^2/sigma.
    """
    fg = _require_fraction(edge_tension, "edge_tension")
    fs = _require_fraction(membrane_tension, "membrane_tension")
    if fg <= 0 or fs <= 0:
        raise ValueError("edge_tension and membrane_tension must be strictly positive")
    rc = fg / fs
    barrier_over_pi = (fg * fg) / fs
    return {
        "r_c_exact": f"{rc.numerator}/{rc.denominator}",
        "r_c": float(rc),
        "barrier_over_pi_exact": f"{barrier_over_pi.numerator}/{barrier_over_pi.denominator}",
        "second_deriv_over_pi_exact": f"{(-2 * fs).numerator}/{(-2 * fs).denominator}",
    }


# ---------------------------------------------------------------------------
# 4. Pure Lean 4 Companion Auditor (matches ES.19 elan-shim hygiene)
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
    """Audit FractureSizeFatigueSieve.lean for zero imports, zero sorry/axiom, >= 15 public theorems."""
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
    if len(public_theorems) < 15:
        raise AssertionError(f"Expected >= 15 public theorems in {lean_path.name}, found {len(public_theorems)}")

    lean_bin = shutil.which("lean")
    compiled = False
    lean_elapsed = 0.0
    if lean_bin:
        t0 = time.perf_counter()
        with tempfile.TemporaryDirectory() as td:
            out_olean = Path(td) / "FractureSizeFatigueSieve.olean"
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
    "published": "2026-12-25",
    "date": "2026-12-25",
    "kicker_en": "Movement VII · Cross-Scale Essay ES.23 · Fracture, Size Effect & Fatigue",
    "kicker_es": "Movimiento VII · Ensayo entre Escalas ES.23 · Fractura, Escala y Fatiga",
    "reading_time_en": "14 min read · 3 exact gates · Lean 4",
    "reading_time_es": "14 min de lectura · 3 compuertas · Lean 4",
    "headline_en": "Why a Bigger Cracked Beam Breaks at a Lower Stress",
    "headline_es": "Por Qué una Viga Agrietada Más Grande se Rompe a un Esfuerzo Menor",
    "search_words": "crack grieta fatigue fatiga",
    "title_en": "Fracture, Size Effect & Fatigue-Life Sieves",
    "title_es": "Fractura, Efecto de Escala y Fatiga",
    "card_dek_en": (
        "Why a tiny notch multiplies stress 9x, why scaling a cracked beam up drops its nominal strength "
        "below both yield and brittle lines, and why +25% cyclic load cuts m = 4 fatigue life by 59%."
    ),
    "card_dek_es": (
        "Por qué una muesca multiplica el esfuerzo 9 veces, por qué agrandar una viga fisurada abate su "
        "resistencia nominal y por qué +25% de carga cíclica corta 59% la vida en m = 4."
    ),
    "seo": (
        "Fracture, Size Effect & Fatigue-Life Sieves",
        "How Inglis stress concentration, Griffith-Bazant size effect, and Paris fatigue bounds govern brittle rupture and cyclic life in a verified model.",
        "Fractura, Efecto de Escala y Fatiga",
        "Cómo la concentración de Inglis, el efecto de escala de Griffith-Bazant y la ley de Paris rigen la fractura frágil y la fatiga en un modelo.",
    ),
    "standfirst_en": (
        "In compression (ES.19), slender structures snap before their material yields. In tension, a small "
        "notch or crack creates the mirror trap: local stress diverges as the tip sharpens, larger notched "
        "members break at lower average stress along Bažant's smooth crossover, and repeated modest loads "
        "consume most of a component's life while the crack is still tiny."
    ),
    "standfirst_es": (
        "En compresión (ES.19), las estructuras esbeltas saltan antes de fluir. En tensión, una muesca "
        "pequeña crea la trampa espejo: el esfuerzo local diverge al afilarse la punta, las piezas "
        "grandes con muesca rompen a menor esfuerzo promedio según Bažant y las cargas repetidas "
        "consumen casi toda la vida cuando la grieta aún es diminuta."
    ),
    "plate_caption_en": (
        "Zero-text schematic plate (essay23.png): left, Inglis elliptical notch stress concentration "
        "K_t = 1 + 2r vs. flat nominal stress; top-right, Bažant Type-2 size effect 1/sqrt(1 + D/D_0) "
        "strictly below both strength and brittle asymptotes (1/sqrt(2) ≈ 0.7071 at D = D_0); "
        "bottom-right, Paris m = 4 fatigue-life cliff (40.96% at s = 5/4) and Feddersen finite-width shift."
    ),
    "plate_caption_es": (
        "Lámina sin texto (essay23.png): izquierda, concentración elíptica de Inglis K_t = 1 + 2r "
        "frente al esfuerzo nominal; arriba-derecha, efecto de escala Tipo 2 de Bažant 1/sqrt(1 + D/D_0) "
        "debajo de ambas asíntotas (1/sqrt(2) ≈ 0.7071 en D = D_0); abajo-derecha, caída de vida de "
        "Paris en m = 4 (40.96% en s = 5/4) y ajuste de ancho finito de Feddersen."
    ),
    "instrument_kind": "fracture_fatigue_sieve",
    "predict": {
        "kicker_en": "Predict First · 10-Second Intuition Check",
        "kicker_es": "Predice Primero · Prueba de Intuición de 10 Segundos",
        "answer": "b",
        "question_en": (
            "In a Stage-II Paris-Erdogan fatigue model with exponent m = 4 (from a_i = 0.10 to a_c = 1.00), "
            "you increase the repeated stress range by +25% (s = 5/4). Roughly how much cycle life remains?"
        ),
        "question_es": (
            "En un modelo de fatiga de Paris-Erdogan en Etapa II con exponente m = 4 (de a_i = 0.10 a "
            "a_c = 1.00), subes el rango de esfuerzo repetido en +25% (s = 5/4). ¿Cuánta vida queda?"
        ),
        "choices": [
            {
                "id": "a",
                "en": "About 80% — a 25% load increase should cut life by roughly one fifth.",
                "es": "Cerca de 80% — subir la carga 25% debería quitar alrededor de un quinto de vida.",
                "correct": False,
            },
            {
                "id": "b",
                "en": "Exactly 256/625 = 40.96% — a 59.04% loss from the fourth-power stress cliff.",
                "es": "Exactamente 256/625 = 40.96% — una pérdida de 59.04% por el precipicio de cuarta potencia.",
                "correct": True,
            },
            {
                "id": "c",
                "en": "Exactly 50% — fatigue life scales inversely with the square of stress.",
                "es": "Exactamente 50% — la vida por fatiga escala con el inverso del cuadrado del esfuerzo.",
                "correct": False,
            },
        ],
        "explain_en": (
            "In the infinite-plate Stage-II Paris model with m = 4, cycle life scales as 1 / s⁴. Raising "
            "stress to s = 5/4 gives (4/5)⁴ = 256/625 = 40.96%, a 59.04% drop—more than double the "
            "loss predicted by linear 1/s = 80.00%."
        ),
        "explain_es": (
            "En el modelo de Paris de placa infinita en Etapa II con m = 4, la vida escala como 1 / s⁴. "
            "Subir el esfuerzo a s = 5/4 da (4/5)⁴ = 256/625 = 40.96%, una caída de 59.04%, más del "
            "doble de la pérdida lineal 1/s = 80.00%."
        ),
    },
    "sections": [
        {
            "id": "sec-story",
            "short_en": "I · Why Notches Win",
            "short_es": "I · Por Qué Gana la Muesca",
            "h2_en": "I. Why a Microscopic Nick Defeats an Average-Stress Check",
            "h2_es": "I. Por Qué una Muesca Diminuta Derrota al Esfuerzo Promedio",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "In 1920, Alan Arnold Griffith pulled thin glass fibers in a British aerodynamics "
                        "laboratory and noticed a stark puzzle: slender fibers carried far more tensile "
                        "stress per unit area than thick glass rods made from the same melt (Griffith 1921). "
                        "A naive material rule says every sample of the same glass breaks at one fixed stress. "
                        "The glass disagreed because tiny surface flaws concentrate force and release stored "
                        "elastic energy faster than fresh fracture surfaces can absorb it. This essay is an "
                        "educational mathematical explanation, not a structural design method or inspection code: "
                        "none of its dimensionless numbers may be used on a real bridge, aircraft, pressure vessel, "
                        "or building."
                    ),
                    "es": (
                        "En 1920, Alan Arnold Griffith estiró fibras delgadas de vidrio en un laboratorio "
                        "británico de aerodinámica y notó un contraste claro: las fibras finas soportaban mucho "
                        "más esfuerzo por unidad de área que varillas gruesas del mismo vidrio (Griffith 1921). "
                        "Una regla ingenua supone una sola resistencia fija para todo el material. El vidrio "
                        "mostró otra cosa porque las microfisuras concentran la fuerza y liberan energía elástica "
                        "más rápido de lo que las nuevas superficies pueden absorberla. Este ensayo es una "
                        "explicación matemática educativa, no un método de diseño ni reglamento: ninguno de sus "
                        "números adimensionales puede usarse en puentes, aviones, recipientes ni edificios reales."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In plain words",
                    "kicker_es": "En palabras simples",
                    "paras": [
                        (
                            "In plain words: average pull across a wide cross-section hides what happens at a "
                            "sharp corner. First, a narrow notch funnels load onto a few atomic bonds at its tip, "
                            "so a gentle pull outside becomes a severe pull inside. Second, bigger cracked parts "
                            "store more spring energy around a proportional flaw than small ones do, so scaling a "
                            "notched beam up lowers the average stress that breaks it. Third, repeated mild pulls "
                            "grow a tiny flaw step by step, and most cycles pass while the crack is still hard to "
                            "see. Because growth speed rises steeply with stress range, a small overload can erase "
                            "more than half of the remaining cycle life.",
                            "En palabras simples: el esfuerzo promedio sobre toda una sección oculta lo que pasa "
                            "en una esquina aguda. Primero, una muesca angosta concentra la carga en pocos enlaces "
                            "de su punta, así que un jalón suave afuera se vuelve severo adentro. Segundo, una pieza "
                            "fisurada grande guarda más energía elástica alrededor de una falla proporcional que una "
                            "chica, por lo que agrandar la viga reduce el esfuerzo promedio de ruptura. Tercero, los "
                            "ciclos repetidos hacen crecer una grieta diminuta paso a paso, y casi todos los ciclos "
                            "ocurren mientras apenas se ve. Como la velocidad crece con gran potencia del esfuerzo, "
                            "una sobrecarga chica borra más de la mitad de la vida restante.",
                        ),
                    ],
                },
                {
                    "type": "analogy",
                    "kicker_en": "Everyday tactile picture",
                    "kicker_es": "Imagen cotidiana",
                    "title_en": "The Foil Snack Bag and the Bent Paperclip",
                    "title_es": "La Bolsa Metalizada y el Clip Doblado",
                    "paras": [
                        (
                            "Try pulling an uncut foil snack bag straight apart with both hands: the whole film "
                            "stretches and resists. Now make a tiny factory nick on one edge and pull lightly—the "
                            "bag splits cleanly in one stroke because every bit of pull crowds into the sharp root "
                            "of that nick. For repeated cycles, take a steel paperclip: one modest bend leaves it "
                            "intact, yet bending it back and forth ten times snaps it in two because each cycle "
                            "advances microscopic cracks from the surface.",
                            "Intenta abrir una bolsa metalizada sin muesca jalando parejo con ambas manos: toda la "
                            "película se estira y resiste. Ahora haz un corte mínimo en el borde y jala suave: la "
                            "bolsa se rasga de un tirón porque toda la fuerza se acumula en la punta aguda de esa "
                            "muesca. Para ciclos repetidos, toma un clip de acero: un doblez moderado lo deja sano, "
                            "pero doblarlo diez veces lo parte porque cada ciclo hace avanzar grietas microscópicas.",
                        ),
                        (
                            "Where the picture stops: snack-bag film is a stretchy, layered polymer whose tearing "
                            "depends on pull speed and direction, and a bent paperclip yields plastically, hardens, "
                            "and heats up on every bend. The three textbook sieves below isolate linear-elastic "
                            "plates, geometrically similar quasibrittle notched beams, and constant-amplitude Stage-II "
                            "Mode-I crack growth—not polymer film tearing or large-strain metal bending.",
                            "Dónde se detiene la imagen: la película de una bolsa es un polímero viscoelástico con "
                            "capas cuyo rasgado depende de la velocidad y la dirección, y un clip fluye en plástico, "
                            "se endurece y se calienta en cada doblez. Las tres cribas de abajo aíslan placas "
                            "elásticas lineales, vigas cuasifrágiles semejantes con muesca y crecimiento en Etapa II "
                            "Modo I de amplitud constante, no rasgado de películas ni doblado plástico severo.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "sec-gate1",
            "short_en": "II · Gate 1 · Inglis–Kirsch",
            "short_es": "II · Compuerta 1 · Inglis–Kirsch",
            "h2_en": "II. Gate 1: Elliptical Stress Concentration and the Sharp-Crack Paradox",
            "h2_es": "II. Compuerta 1: Concentración Elíptica y la Paradoja de la Punta Aguda",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Consider an infinite linear-elastic isotropic plate pulled in uniaxial remote tension "
                        "perpendicular to an elliptical hole with semi-axes a (across the load) and b (along "
                        "the load), with aspect ratio r = a/b = √(a/ρ) where ρ = b²/a is the tip radius of "
                        "curvature. In the classical Inglis–Kirsch textbook elasticity solution, the peak "
                        "local stress at the ellipse tip equals K_t = 1 + 2r times the remote nominal stress "
                        "(under equibiaxial remote tension around a circular hole, the factor drops from 3 to 2). "
                        "A circular hole (r = 1) triples local stress regardless of whether its radius is 1 mm "
                        "or 100 mm; stretching the opening to r = 4 multiplies local stress by 9."
                    ),
                    "es": (
                        "Considera una placa elástica lineal infinita e isotrópica bajo tensión remota uniaxial "
                        "perpendicular a un orificio elíptico de semiejes a (transversal a la carga) y b (en "
                        "la dirección de la carga), con razón r = a/b = √(a/ρ), donde ρ = b²/a es el radio de "
                        "curvatura en la punta. En la solución elástica clásica de Inglis–Kirsch, el esfuerzo "
                        "máximo en la punta vale K_t = 1 + 2r veces el esfuerzo nominal remoto (en tensión "
                        "equibiaxial alrededor de un círculo el factor baja de 3 a 2). Un orificio circular "
                        "(r = 1) triplica el esfuerzo local sin importar si su radio mide 1 mm o 100 mm; estirar "
                        "la abertura a r = 4 multiplica el esfuerzo local por 9."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 1 · Uniaxial Inglis–Kirsch Stress Concentration (Infinite Elastic Plate)",
                    "label_es": "Compuerta 1 · Concentración Uniaxial de Inglis–Kirsch (Placa Elástica Infinita)",
                    "formula": "K_t(r) = 1 + 2r = 1 + 2√(a / ρ) ,    r = 1 ⇒ K_t = 3 ,    r = 4 ⇒ K_t = 9",
                    "note_en": (
                        "Exact rational in r = a/b > 0. Under nominal load σ_nom / σ_u = 1/5 (0.20), a "
                        "circular hole stays at 3/5 = 0.60 ≤ 1, a 2:1 notch hits 5/5 = 1.00, and a 4:1 notch "
                        "reaches 9/5 = 1.80 > 1. Ignoring K_t (setting K_t = 1, the Gate 1 planted defect) "
                        "falsely passes the 4:1 notch. As tip radius ρ → 0, K_t → ∞—breaking every purely "
                        "local elastic stress rule and forcing Gate 2's energy balance."
                    ),
                    "note_es": (
                        "Racional exacta en r = a/b > 0. Bajo carga nominal σ_nom / σ_u = 1/5 (0.20), un "
                        "círculo queda en 3/5 = 0.60 ≤ 1, una muesca 2:1 toca 5/5 = 1.00 y una muesca 4:1 "
                        "llega a 9/5 = 1.80 > 1. Ignorar K_t (poner K_t = 1, defecto plantado de la Compuerta 1) "
                        "aprueba falsamente la muesca 4:1. Cuando ρ → 0, K_t → ∞, rompiendo toda regla local "
                        "elástica y obligando al balance de energía de la Compuerta 2."
                    ),
                },
            ],
        },
        {
            "id": "sec-gate2",
            "short_en": "III · Gate 2 · Griffith & Bažant",
            "short_es": "III · Compuerta 2 · Griffith y Bažant",
            "h2_en": "III. Gate 2: Griffith Energy Release and Bažant's Type-2 Size-Effect Bridge",
            "h2_es": "III. Compuerta 2: Energía de Griffith y Puente de Escala Tipo 2 de Bažant",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Because an idealized zero-radius crack tip predicts infinite elastic stress, Griffith "
                        "(1921) tracked global energy instead: a crack advances when elastic strain energy "
                        "released per unit new crack area exceeds the surface-creation cost (2γ for two fresh "
                        "ideal brittle faces, generalized by Irwin 1957 via near-tip stress-field energy "
                        "equivalence K_I² = G E' where E' = E in plane stress and E' = E/(1 − ν²) in plane "
                        "strain). Dimensionlessly, G / G_c = (σ / σ_0)² (a / a_0): doubling stress quadruples "
                        "energy release, and quadrupling crack length a cuts critical stress σ_c in half."
                    ),
                    "es": (
                        "Como una grieta ideal de radio cero predice esfuerzo elástico infinito, Griffith "
                        "(1921) siguió la energía global: una grieta avanza cuando la energía elástica liberada "
                        "por área nueva supera el costo de crear superficie (2γ por dos caras frágiles ideales, "
                        "generalizado por Irwin 1957 mediante equivalencia energética en la punta K_I² = G E', "
                        "con E' = E en esfuerzo plano y E' = E/(1 − ν²) en deformación plana). En forma "
                        "adimensional, G / G_c = (σ / σ_0)² (a / a_0): duplicar el esfuerzo cuadruplica la "
                        "energía liberada y cuadruplicar la grieta a reduce a la mitad el esfuerzo crítico σ_c."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Real concrete, rock, and notched timber are neither purely plastic nor ideally brittle: "
                        "a finite fracture process zone (Hillerborg et al. 1976) blunts the crack tip. For "
                        "geometrically similar notched or pre-cracked bodies (constant a_0 / D), Bažant (1984, "
                        "1990, 2009) derived the Type-2 Size Effect Law: squared nominal strength follows the "
                        "exact rational harmonic law (σ_N / f_0)² = 1 / (1 + β) with β = D / D_0. Small "
                        "specimens (β ≪ 1) hug the flat strength ceiling; giant specimens (β ≫ 1) drop along "
                        "the brittle D^(−1/2) line; and at the crossover β = 1, true strength falls to "
                        "1/√2 ≈ 0.7071—a 29.29% knockdown below the naive piecewise kink min(1, 1/√β) = 1.0000."
                    ),
                    "es": (
                        "El concreto, la roca y la madera con muesca no son puramente plásticos ni frágiles "
                        "ideales: una zona de proceso de fractura finita (Hillerborg et al. 1976) roma la "
                        "punta. Para cuerpos geométricamente semejantes con muesca o grieta previa (a_0 / D "
                        "constante), Bažant (1984, 1990, 2009) derivó la ley de efecto de escala Tipo 2: el "
                        "cuadrado de la resistencia nominal sigue (σ_N / f_0)² = 1 / (1 + β) con β = D / D_0. "
                        "Las piezas chicas (β ≪ 1) rozan el techo plástico plano; las grandes (β ≫ 1) caen como "
                        "D^(−1/2); y en el cruce β = 1 la resistencia real baja a 1/√2 ≈ 0.7071, un abatimiento "
                        "de 29.29% debajo del quiebre ingenuo min(1, 1/√β) = 1.0000."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 2 · Griffith Energy Balance & Bažant Type-2 Size-Effect Crossover",
                    "label_es": "Compuerta 2 · Balance de Griffith y Cruce de Escala Tipo 2 de Bažant",
                    "formula": "G / G_c = (σ / σ_0)² (a / a_0) ,    (σ_N / f_0)² = 1 / (1 + D / D_0) < min(1, D_0 / D)",
                    "note_en": (
                        "Strictly below both asymptotes for every D > 0. At D = D_0 (β = 1), squared strength "
                        "is exactly 1/2 (amplitude 1/√2 ≈ 0.7071 < 0.80, verified non-vacuously in Lean 4's "
                        "Z[√2] ring), whereas the Gate 2 planted defect min(1, 1/√β) falsely returns 1.0000 ≥ 0.80."
                    ),
                    "note_es": (
                        "Estrictamente debajo de ambas asíntotas para todo D > 0. En D = D_0 (β = 1), la "
                        "resistencia al cuadrado es exactamente 1/2 (amplitud 1/√2 ≈ 0.7071 < 0.80, verificada "
                        "de forma no vacua en el anillo Z[√2] en Lean 4), mientras el defecto plantado de la "
                        "Compuerta 2 min(1, 1/√β) devuelve falsamente 1.0000 ≥ 0.80."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 1 · Exact Rational Inglis Notch & Bažant Type-2 Size-Effect Benchmarks (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 1 · Puntos Exactos de Muesca de Inglis y Efecto de Escala Tipo 2 de Bažant (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Case & Gate", "Parameter", "Exact Rational Value", "Decimal / Amplitude", "Floor / Ceiling Check"],
                    "headers_es": ["Caso y Compuerta", "Parámetro", "Valor Racional Exacto", "Decimal / Amplitud", "Prueba de Umbral"],
                    "rows": [
                        [("Gate 1 · Kirsch circle", "Compuerta 1 · Círculo Kirsch"), ("r = 1, σ_nom/σ_u = 1/5", "r = 1, σ_nom/σ_u = 1/5"), ("K_t = 3, peak = 3/5", "K_t = 3, pico = 3/5"), ("0.6000", "0.6000"), ("PASS (≤ 1.00)", "PASA (≤ 1.00)")],
                        [("Gate 1 · 4:1 notch", "Compuerta 1 · Muesca 4:1"), ("r = 4, σ_nom/σ_u = 1/5", "r = 4, σ_nom/σ_u = 1/5"), ("K_t = 9, peak = 9/5", "K_t = 9, pico = 9/5"), ("1.8000", "1.8000"), ("FAIL (> 1.00; K_t=1 hides)", "FALLA (> 1.00; K_t=1 oculta)")],
                        [("Gate 2 · Small notched", "Compuerta 2 · Chica con muesca"), ("β = D/D_0 = 1/4", "β = D/D_0 = 1/4"), ("(σ_N/f_0)² = 4/5", "(σ_N/f_0)² = 4/5"), ("0.8944", "0.8944"), ("PASS (≥ 0.80)", "PASA (≥ 0.80)")],
                        [("Gate 2 · Crossover", "Compuerta 2 · Cruce"), ("β = D/D_0 = 1", "β = D/D_0 = 1"), ("(σ_N/f_0)² = 1/2", "(σ_N/f_0)² = 1/2"), ("0.7071 (1/√2)", "0.7071 (1/√2)"), ("FAIL (< 0.80; −29.29% vs min)", "FALLA (< 0.80; −29.29% vs min)")],
                        [("Gate 2 · Transitional", "Compuerta 2 · Transición"), ("β = D/D_0 = 3", "β = D/D_0 = 3"), ("(σ_N/f_0)² = 1/4", "(σ_N/f_0)² = 1/4"), ("0.5000 (1/2)", "0.5000 (1/2)"), ("FAIL (< 0.80)", "FALLA (< 0.80)")],
                        [("Gate 2 · Large LEFM", "Compuerta 2 · Grande LEFM"), ("β = D/D_0 = 15", "β = D/D_0 = 15"), ("(σ_N/f_0)² = 1/16", "(σ_N/f_0)² = 1/16"), ("0.2500 (1/4)", "0.2500 (1/4)"), ("FAIL (< 0.80)", "FALLA (< 0.80)")],
                    ],
                },
            ],
        },
        {
            "id": "sec-gate3",
            "short_en": "IV · Gate 3 · Paris & Feddersen",
            "short_es": "IV · Compuerta 3 · Paris y Feddersen",
            "h2_en": "IV. Gate 3: The Fourth-Power Fatigue Cliff, Initial-Flaw Dominance, and Finite Width",
            "h2_es": "IV. Compuerta 3: El Precipicio de Cuarta Potencia, la Falla Inicial y el Ancho Finito",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Even when a peak load sits safely below Griffith rupture, repeating it grows a flaw "
                        "subcritically. Paris and Erdogan (1963) compared empirical crack-propagation laws in "
                        "Stage II (above threshold ΔK_th and below critical K_c, under non-negative stress ratio "
                        "R ≥ 0), where crack advance per cycle follows a power law da/dN = C (ΔK)^m with "
                        "typical alloy exponents m ≈ 2 to 4 (the constant C carries m-dependent dimensions, so "
                        "every reference cycle count N_ref is specific to m). Integrating an infinite plate "
                        "(Y = 1) reveals a branch cliff at m = 2—where the general 1/(1 − m/2) formula divides "
                        "by zero and switches to ln(a_c / a_i)—and exact rational life at m = 4: "
                        "N_f / N_ref,4 = (1 / s⁴)(1/a_i − 1/a_c)."
                    ),
                    "es": (
                        "Incluso cuando la carga pico queda debajo de la ruptura de Griffith, repetirla hace "
                        "crecer la fisura de modo subcrítico. Paris y Erdogan (1963) compararon leyes empíricas "
                        "de propagación en Etapa II (arriba del umbral ΔK_th y debajo de K_c, con relación de "
                        "esfuerzos R ≥ 0), donde el avance por ciclo sigue una ley de potencia da/dN = C (ΔK)^m "
                        "con exponentes típicos m ≈ 2 a 4 en aleaciones (la constante C tiene dimensiones que "
                        "dependen de m, así que cada escala N_ref es propia de m). Integrar una placa infinita "
                        "(Y = 1) muestra un corte de rama en m = 2 —donde 1/(1 − m/2) divide entre cero y cambia "
                        "a ln(a_c / a_i)— y vida racional exacta en m = 4: N_f / N_ref,4 = (1 / s⁴)(1/a_i − 1/a_c)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 3 · Stage-II Paris–Erdogan Life (m = 4 Exact Rational & Finite-Width Integral)",
                    "label_es": "Compuerta 3 · Vida de Paris–Erdogan Etapa II (m = 4 Racional Exacta e Integral de Ancho Finito)",
                    "formula": "N_f / N_ref,4 = (1 / s⁴) (1 / a_i − 1 / a_c) ,    Y_Fed(u) = √sec(π u / 2) ,    u = 2a / W ≤ 0.70",
                    "note_en": (
                        "For m = 4 and s = 5/4 (+25% stress), relative life plunges to (4/5)⁴ = 256/625 = "
                        "40.96% (< 50% floor, a −59.04% loss), whereas linear 1/s = 80.00% (Gate 3 planted "
                        "defect) falsely passes. At s = 2, life drops 16× to 6.25%. For finite-width panels "
                        "with half-crack a and total width W, the empirical Feddersen secant correction uses "
                        "u = 2a/W (strictly ≤ 0.70) and is integrated in log-crack space x = ln a."
                    ),
                    "note_es": (
                        "Para m = 4 y s = 5/4 (+25% de esfuerzo), la vida relativa cae a (4/5)⁴ = 256/625 = "
                        "40.96% (< piso de 50%, pérdida de −59.04%), mientras la regla lineal 1/s = 80.00% "
                        "(defecto plantado de la Compuerta 3) pasa falsamente. En s = 2 la vida baja 16× a "
                        "6.25%. En paneles de ancho finito W con semigrieta a, la corrección empírica secante "
                        "de Feddersen usa u = 2a/W (estricto ≤ 0.70) y se integra en espacio logarítmico x = ln a."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 2 · Paris m = 4 Stress Cliff & Initial-Flaw Dominance (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 2 · Precipicio de Esfuerzo y Dominio de la Falla Inicial en Paris m = 4 (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Scenario", "Inputs (s, a_i, a_c)", "Exact N_f / N_ref,4", "Relative vs. Baseline", "Takeaway"],
                    "headers_es": ["Escenario", "Entradas (s, a_i, a_c)", "N_f / N_ref,4 Exacto", "Relativo vs. Base", "Lectura"],
                    "rows": [
                        [("Baseline", "Referencia"), ("s = 1, a_i = 1/10, a_c = 1", "s = 1, a_i = 1/10, a_c = 1"), ("9/1", "9/1"), ("100.00%", "100.00%"), ("Reference cycle budget", "Presupuesto base de ciclos")],
                        [("+25% stress cliff", "Sobrecarga +25%"), ("s = 5/4, a_i = 1/10, a_c = 1", "s = 5/4, a_i = 1/10, a_c = 1"), ("2304/625 (3.6864)", "2304/625 (3.6864)"), ("40.96% (−59.04%)", "40.96% (−59.04%)"), ("FAIL < 50% (1/s gives 80%)", "FALLA < 50% (1/s da 80%)")],
                        [("2× stress cliff", "Doble esfuerzo 2×"), ("s = 2, a_i = 1/10, a_c = 1", "s = 2, a_i = 1/10, a_c = 1"), ("9/16 (0.5625)", "9/16 (0.5625)"), ("6.25% (1/16)", "6.25% (1/16)"), ("16× life collapse", "Colapso de vida 16×")],
                        [("Double critical a_c", "Duplicar grieta final a_c"), ("s = 1, a_i = 1/10, a_c = 2", "s = 1, a_i = 1/10, a_c = 2"), ("19/2 (9.5000)", "19/2 (9.5000)"), ("105.56% (+5.56%)", "105.56% (+5.56%)"), ("Tiny gain (+0.50 units)", "Ganancia mínima (+0.50)")],
                        [("Halve initial a_i", "Reducir a la mitad a_i"), ("s = 1, a_i = 1/20, a_c = 1", "s = 1, a_i = 1/20, a_c = 1"), ("19/1 (19.0000)", "19/1 (19.0000)"), ("211.11% (+111.11%)", "211.11% (+111.11%)"), ("20× larger added life (+10)", "20× más vida añadida (+10)")],
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Table 2 highlights initial-flaw dominance: at (a_i, a_c) = (1/10, 1), doubling the "
                        "final allowable crack a_c to 2 adds only +5.56% to cycle life, whereas halving the "
                        "starting flaw a_i to 1/20 adds +111.11%—an exact 20× ratio in added life. The same "
                        "mechanism explains Table 3: transforming the finite-width integral to x = ln a and "
                        "cross-checking composite Simpson against midpoint quadrature (agreeing within 2×10⁻⁷ "
                        "across 4000 steps, and matching exact closed forms for m = 2, 3, 4 within 10⁻¹³ at "
                        "Y = 1) shows that even when the empirical Feddersen secant factor hits Y(0.70) = "
                        "1.48415 at final rupture (multiplying instantaneous da/dN by Y⁴ ≈ 4.85×), total "
                        "m = 4 cycle life drops by −10.45% because most cycles occur while 2a/W is still small."
                    ),
                    "es": (
                        "La Tabla 2 muestra el dominio de la falla inicial: en (a_i, a_c) = (1/10, 1), duplicar "
                        "la grieta crítica final a_c a 2 apenas añade +5.56% de vida, mientras reducir a la "
                        "mitad la falla inicial a_i a 1/20 añade +111.11%: una razón exacta de 20× en vida "
                        "ganada. El mismo mecanismo explica la Tabla 3: al transformar la integral de ancho "
                        "finito a x = ln a y cruzar Simpson compuesto contra punto medio (acuerdo dentro de "
                        "2×10⁻⁷ en 4000 pasos, y dentro de 10⁻¹³ frente a formas cerradas en m = 2, 3, 4 con "
                        "Y = 1), incluso cuando el factor secante empírico de Feddersen llega a Y(0.70) = "
                        "1.48415 al final (multiplicando da/dN instantáneo por Y⁴ ≈ 4.85×), la vida total en "
                        "m = 4 cae −10.45% porque casi todos los ciclos pasan cuando 2a/W aún es pequeño."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 3 · Finite-Width Feddersen Secant Quadrature (x = ln a, m = 4, a_i = 0.10, a_c = 1.00, DERIVED)",
                    "caption_es": "Tabla 3 · Cuadratura Secante de Feddersen (x = ln a, m = 4, a_i = 0.10, a_c = 1.00, DERIVADO)",
                    "headers_en": ["Width ratio u_max = 2a_c/W", "End factor Y(u_max)", "Log-Simpson N_f", "Log-Midpoint N_f", "Shift vs. Infinite"],
                    "headers_es": ["Razón u_max = 2a_c/W", "Factor final Y(u_max)", "Log-Simpson N_f", "Log-Punto Medio N_f", "Cambio vs. Infinita"],
                    "rows": [
                        [("0.00 (infinite plate)", "0.00 (placa infinita)"), ("1.00000", "1.00000"), ("9.00000", "9.00000"), ("9.00000", "9.00000"), ("0.00%", "0.00%")],
                        [("0.20 (W = 10 a_c)", "0.20 (W = 10 a_c)"), ("1.02541", "1.02541"), ("8.91225", "8.91225"), ("8.91225", "8.91225"), ("−0.98%", "−0.98%")],
                        [("0.40 (W = 5 a_c)", "0.40 (W = 5 a_c)"), ("1.11179", "1.11179"), ("8.66146", "8.66146"), ("8.66146", "8.66146"), ("−3.76%", "−3.76%")],
                        [("0.60 (W = 10/3 a_c)", "0.60 (W = 10/3 a_c)"), ("1.30434", "1.30434"), ("8.28219", "8.28219"), ("8.28219", "8.28219"), ("−7.98%", "−7.98%")],
                        [("0.70 (Feddersen cap)", "0.70 (límite Feddersen)"), ("1.48415", "1.48415"), ("8.05935", "8.05935"), ("8.05935", "8.05935"), ("−10.45%", "−10.45%")],
                    ],
                },
            ],
        },
        {
            "id": "sec-scales",
            "short_en": "V · Cross-Scale Ledger",
            "short_es": "V · Escalas y Límites",
            "h2_en": "V. Across Scales: Glass Fibers, Dam Concrete, Steel Bridges, Notched Timber, and Lipid Pores",
            "h2_es": "V. Entre Escalas: Fibras de Vidrio, Concreto de Presas, Puentes de Acero, Madera y Poros Lipídicos",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "The competition between stored driving energy and local fracture cost crosses seven "
                        "orders of magnitude—and knowing where the exponent shifts is part of the sieve. In "
                        "civil infrastructure, Hillerborg et al. (1976) introduced cohesive crack modeling for "
                        "concrete, Bažant (1984, 1990, 2009) developed size-effect scaling across concrete, "
                        "rock, and metal, and Qin et al. (2024) examined fracture size effect in dam concrete "
                        "through physical experiments and mesoscale simulation. In steel and timber structures, "
                        "Ya et al. (2011) evaluated fatigue in welded orthotropic steel bridge decks, while "
                        "Jockwer et al. (2014) reviewed approaches for notched timber beams where sharp corners "
                        "trigger brittle splitting."
                    ),
                    "es": (
                        "La competencia entre la energía almacenada que empuja la grieta y el costo local de "
                        "fractura cruza siete órdenes de magnitud, y saber dónde cambia el exponente forma parte "
                        "de la criba. En obra civil, Hillerborg et al. (1976) introdujeron el modelo de grieta "
                        "cohesiva en concreto, Bažant (1984, 1990, 2009) desarrolló las leyes de efecto de "
                        "escala en concreto, roca y metal, y Qin et al. (2024) estudiaron el efecto de escala en "
                        "fractura de concreto para presas con experimentos y simulación mesoscópica. En acero y "
                        "madera, Ya et al. (2011) evaluaron fatiga en tableros ortotrópicos soldados de puentes "
                        "y Jockwer et al. (2014) revisaron vigas de madera con muescas donde las esquinas agudas "
                        "disparan rajaduras frágiles."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "At the nanometer scale, a fluid lipid bilayer exhibits an instructive geometric shift. "
                        "Litster (1975) modeled pore nucleation in a stretched 2D fluid membrane by balancing "
                        "pore-edge line tension cost (2π γ r) against released membrane-area tension energy "
                        "(π σ r²). Because a fluid membrane stores tension over a 2D area rather than 3D elastic "
                        "bulk strain around a slit crack, the unstable critical pore radius r_c = γ / σ scales "
                        "as 1/σ instead of Griffith's 1/σ² (checked formally in Theorem 15 of our Lean 4 "
                        "companion). Across glass, concrete, steel, timber, and lipid membranes alike, these "
                        "closed-form equations remain idealized educational models—never structural design "
                        "calculations, inspection limits, or medical advice."
                    ),
                    "es": (
                        "A escala nanométrica, una bicapa lipídica fluida muestra un cambio geométrico "
                        "revelador. Litster (1975) modeló la nucleación de poros en una membrana fluida 2D "
                        "tensa balanceando el costo de tensión de borde (2π γ r) contra la energía liberada "
                        "en el área del poro (π σ r²). Como una membrana fluida almacena tensión en un área 2D "
                        "y no en deformación elástica volumétrica 3D alrededor de una grieta, el radio crítico "
                        "inestable r_c = γ / σ escala como 1/σ y no como 1/σ² de Griffith (verificado en el "
                        "Teorema 15 de nuestro archivo en Lean 4). En vidrio, concreto, acero, madera y "
                        "membranas lipídicas por igual, estas fórmulas cerradas son modelos educativos "
                        "idealizados, nunca cálculos de diseño estructural, límites de inspección ni consejo médico."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Textbook Elasticity vs. Cited DOIs",
            "label_es": "Nota al Margen 1 · Elasticidad de Texto vs. DOIs Citados",
            "en": (
                "The uniaxial ellipse factor K_t = 1 + 2a/b (Inglis 1913; Kirsch 1898 for a circle) and "
                "the empirical center-cracked secant fit Y = √sec(πa/W) (Feddersen 1966) are classical "
                "textbook formulas checked in Python and Lean 4; the 11 DOIs below anchor Griffith, "
                "Irwin, Paris–Erdogan, Hillerborg, Bažant, bridge fatigue, notched timber, dam concrete, "
                "and Litster's 2D lipid-pore stability analysis."
            ),
            "es": (
                "El factor elíptico uniaxial K_t = 1 + 2a/b (Inglis 1913; Kirsch 1898 para un círculo) "
                "y el ajuste secante empírico Y = √sec(πa/W) (Feddersen 1966) son fórmulas clásicas de "
                "texto verificadas en Python y Lean 4; los 11 DOIs respaldan a Griffith, Irwin, "
                "Paris–Erdogan, Hillerborg, Bažant, fatiga en puentes, madera con muesca, concreto de "
                "presas y la estabilidad de poros 2D de Litster."
            ),
        },
        {
            "label_en": "Sidenote 2 · Plane Stress vs. Plane Strain & Bažant Type-2 Scope",
            "label_es": "Nota al Margen 2 · Esfuerzo Plano vs. Deformación Plana y Alcance Tipo 2",
            "en": (
                "In K_I² = G E', the effective modulus is E' = E in plane stress and E' = E/(1 − ν²) "
                "in plane strain; G_c equals 2γ only for ideal brittle surface creation and includes "
                "process-zone dissipation in real solids. Bažant's Type-2 formula 1/√(1 + D/D_0) "
                "applies strictly to geometrically similar notched or cracked specimens (a_0/D fixed), "
                "not unnotched Type-1 structures."
            ),
            "es": (
                "En K_I² = G E', el módulo efectivo es E' = E en esfuerzo plano y E' = E/(1 − ν²) en "
                "deformación plana; G_c equivale a 2γ solo en fractura frágil ideal e incluye disipación "
                "de zona de proceso en sólidos reales. La fórmula Tipo 2 de Bažant 1/√(1 + D/D_0) aplica "
                "estrictamente a probetas geométricamente semejantes con muesca o grieta (a_0/D fijo), "
                "no a piezas sin muesca Tipo 1."
            ),
        },
        {
            "label_en": "Sidenote 3 · Algebraic Crossover 1/√2 in Lean 4's Z[√2]",
            "label_es": "Nota al Margen 3 · Cruce Algebraico 1/√2 en Z[√2] en Lean 4",
            "en": (
                "At D = D_0, Bažant's squared nominal strength is rational (1/2) while its amplitude "
                "1/√2 = √2/2 is irrational. Using the pure-Prelude ring Z[√2] (`ZSqrt2`) at positive "
                "witness s = 2, d = √2 (with 0 < 2 < 4 ruling out −√2), FractureSizeFatigueSieve.lean "
                "checks 2 d² = s² and (5√2)² = 50 < 64 = 8² (1/√2 < 4/5) with zero real-number imports."
            ),
            "es": (
                "En D = D_0, el cuadrado de la resistencia nominal de Bažant es racional (1/2), pero su "
                "amplitud 1/√2 = √2/2 es irracional. Usando el anillo puro Z[√2] (`ZSqrt2`) con testigo "
                "positivo s = 2, d = √2 (y 0 < 2 < 4 para descartar −√2), FractureSizeFatigueSieve.lean "
                "comprueba 2 d² = s² y (5√2)² = 50 < 64 = 8² (1/√2 < 4/5) sin importar números reales."
            ),
        },
        {
            "label_en": "Sidenote 4 · Non-Design Safety Boundary (Derived, Not Measured)",
            "label_es": "Nota al Margen 4 · Límite de Seguridad No-Diseño (Derivado, No Medido)",
            "en": (
                "Dimensionless thresholds (σ_nom/σ_u = 1/5, σ_N/f_0 ≥ 0.80, N_f/N_ref ≥ 0.50), crack "
                "ratios (a_i = 0.10, a_c = 1.00), and Feddersen ratios (2a_c/W ≤ 0.70) are idealized "
                "model inputs (DERIVED, NOT MEASURED), omitting plasticity, R-curves, load-spectrum "
                "retardation, corrosion, and inspection uncertainty—never for real structures."
            ),
            "es": (
                "Los umbrales adimensionales (σ_nom/σ_u = 1/5, σ_N/f_0 ≥ 0.80, N_f/N_ref ≥ 0.50), "
                "grietas (a_i = 0.10, a_c = 1.00) y razones de Feddersen (2a_c/W ≤ 0.70) son entradas "
                "idealizadas (DERIVADO, NO MEDIDO) que omiten plasticidad, curvas R, retardo por espectro, "
                "corrosión e incertidumbre de inspección: nunca para estructuras reales."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES23-GRIFFITH1921",
            "citation": "Griffith, A. A. — VI. The phenomena of rupture and flow in solids, Philosophical Transactions of the Royal Society of London A 221, 163–198",
            "doi": "10.1098/rsta.1921.0006",
            "year": 1921,
            "role_en": "Foundational energy-balance criterion for brittle rupture and glass-fiber size behavior.",
            "role_es": "Criterio fundacional de balance de energía para ruptura frágil y fibras de vidrio.",
        },
        {
            "id": "ES23-IRWIN1957",
            "citation": "Irwin, G. R. — Analysis of Stresses and Strains Near the End of a Crack Traversing a Plate, Journal of Applied Mechanics 24(3), 361–364",
            "doi": "10.1115/1.4011547",
            "year": 1957,
            "role_en": "Near-tip elastic stress-field characterization and strain-energy release equivalence.",
            "role_es": "Caracterización del campo de esfuerzos en la punta de grieta y equivalencia energética.",
        },
        {
            "id": "ES23-PARIS1963",
            "citation": "Paris, P., & Erdogan, F. — A Critical Analysis of Crack Propagation Laws, Journal of Basic Engineering 85(4), 528–533",
            "doi": "10.1115/1.3656900",
            "year": 1963,
            "role_en": "Primary comparison of empirical power-law Stage-II fatigue crack propagation laws.",
            "role_es": "Comparación primaria de leyes empíricas de potencia para propagación de grietas en fatiga.",
        },
        {
            "id": "ES23-LITSTER1975",
            "citation": "Litster, J. D. — Stability of lipid bilayers and red blood cell membranes, Physics Letters A 53(3), 193–194",
            "doi": "10.1016/0375-9601(75)90402-8",
            "year": 1975,
            "role_en": "2D fluid lipid-bilayer pore nucleation model (r_c = γ/σ) contrasted with 3D Griffith cracks.",
            "role_es": "Modelo 2D de nucleación de poros en bicapas lipídicas (r_c = γ/σ) frente a grietas 3D.",
        },
        {
            "id": "ES23-HILLERBORG1976",
            "citation": "Hillerborg, A., Modéer, M., & Petersson, P.-E. — Analysis of crack formation and crack growth in concrete by means of fracture mechanics and finite elements, Cement and Concrete Research 6(6), 773–781",
            "doi": "10.1016/0008-8846(76)90007-7",
            "year": 1976,
            "role_en": "Cohesive fracture process zone model bridging uncracked strength and brittle cracking in concrete.",
            "role_es": "Modelo de zona de proceso cohesivo que une resistencia sin grieta y fractura en concreto.",
        },
        {
            "id": "ES23-BAZANT1984",
            "citation": "Bažant, Z. P. — Size Effect in Blunt Fracture: Concrete, Rock, Metal, Journal of Engineering Mechanics 110(4), 518–535",
            "doi": "10.1061/(asce)0733-9399(1984)110:4(518)",
            "year": 1984,
            "role_en": "Primary derivation of the Type-2 quasibrittle size-effect law for geometrically similar notched bodies.",
            "role_es": "Derivación primaria de la ley de efecto de escala Tipo 2 para cuerpos semejantes con muesca.",
        },
        {
            "id": "ES23-BAZANT1990",
            "citation": "Bažant, Z. P., & Kazemi, M. T. — Determination of fracture energy, process zone length and brittleness number from size effect, with application to rock and concrete, International Journal of Fracture 44(2), 111–131",
            "doi": "10.1007/bf00047063",
            "year": 1990,
            "role_en": "Extracts fracture energy and characteristic process-zone length D_0 from size-effect scaling.",
            "role_es": "Extrae energía de fractura y longitud característica de zona de proceso D_0 del efecto de escala.",
        },
        {
            "id": "ES23-BAZANT2009",
            "citation": "Bažant, Z. P., & Yu, Q. — Universal Size Effect Law and Effect of Crack Depth on Quasi-Brittle Structure Strength, Journal of Engineering Mechanics 135(2), 78–84",
            "doi": "10.1061/(asce)0733-9399(2009)135:2(78)",
            "year": 2009,
            "role_en": "Distinguishes notched Type-2 from unnotched Type-1 size-effect scaling across crack depths.",
            "role_es": "Distingue el escalamiento Tipo 2 con muesca del Tipo 1 sin muesca según profundidad de grieta.",
        },
        {
            "id": "ES23-YA2011",
            "citation": "Ya, S., Yamada, K., & Ishikawa, T. — Fatigue Evaluation of Rib-to-Deck Welded Joints of Orthotropic Steel Bridge Deck, Journal of Bridge Engineering 16(4), 492–499",
            "doi": "10.1061/(asce)be.1943-5592.0000181",
            "year": 2011,
            "role_en": "Civil-scale application of cyclic fatigue evaluation in welded orthotropic steel bridge decks.",
            "role_es": "Aplicación civil de evaluación de fatiga cíclica en tableros ortotrópicos soldados de puentes.",
        },
        {
            "id": "ES23-JOCKWER2014",
            "citation": "Jockwer, R., Steiger, R., & Frangi, A. — State-of-the-Art Review of Approaches for the Design of Timber Beams with Notches, Journal of Structural Engineering 140(3), 04013068",
            "doi": "10.1061/(asce)st.1943-541x.0000838",
            "year": 2014,
            "role_en": "Review of fracture-mechanics approaches to brittle corner splitting in notched timber beams.",
            "role_es": "Revisión de enfoques de mecánica de fractura para rajadura frágil en vigas de madera con muesca.",
        },
        {
            "id": "ES23-QIN2024",
            "citation": "Qin, H., Kang, F., & Li, J. — Syncretic investigation on size effect in fracture behavior of dam concrete with physical experiment and mesoscale simulation, Theoretical and Applied Fracture Mechanics 134, 104649",
            "doi": "10.1016/j.tafmec.2024.104649",
            "year": 2024,
            "role_en": "Recent experimental and mesoscale study of fracture size effect in large-scale dam concrete.",
            "role_es": "Estudio experimental y mesoscópico reciente del efecto de escala de fractura en concreto de presas.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_fracture_fatigue.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational "
        "Inglis–Kirsch, Griffith, Bažant Type-2, Paris m = 4, and Litster 2D pore kernels, log-space "
        "Feddersen finite-width quadrature cross-checks, 15-theorem Lean 4 Prelude companion, and "
        "Python verifier were drafted with AI assistance and checked against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los "
        "núcleos racionales de Inglis–Kirsch, Griffith, Bažant Tipo 2, Paris m = 4 y poro 2D de "
        "Litster, las comprobaciones por cuadratura logarítmica de Feddersen, los 15 teoremas en Lean 4 "
        "Prelude y el verificador en Python se redactaron con apoyo de IA y DOIs en caché."
    ),
}
