# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.16 · Damping Paradoxes, Critical Coupling & Tuned Absorber Sieves.

Pure-Python stdlib rational (fractions.Fraction) 1-DOF Kelvin–Voigt base transmissibility kernel
(T^2(r, zeta) = [1 + (2*zeta*r)^2] / [(1 - r^2)^2 + (2*zeta*r)^2]) with crossover at r = sqrt(2)
and high-frequency damping reversal, single-port temporal coupled-mode critical coupling
(A(gamma_i, gamma_r) = 4*gamma_i*gamma_r / (gamma_i + gamma_r)^2 <= 1, swap symmetry & phase flip),
2-DOF Den Hartog tuned absorber (f = 1 / (1 + mu)) fixed-point damping invariance
(H_1^2(r_P) = H_1^2(r_Q) = 1 + 2/mu), independent 2x2 complex linear solver, independent 4th-order
Runge–Kutta (RK4) transient ODE cross-checks with quadrature demodulation, Lean 4 Prelude audit
harness, and bilingual (EN / es-MX) monograph data for Informatico.ai's Cross-Scale Essay ES.16
(/essays/damping-paradox-resonance-sieve/).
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

CODE = "ES.16"
SLUG = "damping-paradox-resonance-sieve"
PLATE_SLUG = "essay16"

_SUB_SUP_DIGITS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻₀₁₂₃₄₅₆₇₈₉", "0123456789-0123456789")
_NUM_RE = re.compile(r"(?<![A-Za-z])[-−]?\d+(?:,\d{3})*(?:\.\d+)?(?:[eE][-−+]?\d+)?")

_LEAN_SECONDS = [0.0]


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
# 1. Rational 1-DOF Kelvin–Voigt Base Transmissibility & RK4 Transient Solver
# ---------------------------------------------------------------------------

def evaluate_transmissibility(
    r: Fraction | int,
    zeta: Fraction | int,
    t_sq_ceiling: Fraction | int = Fraction(1, 4),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate 1-DOF Kelvin–Voigt base-excited squared transmissibility T^2(r, zeta).

    Model: x'' + 2*zeta*x' + x = y + 2*zeta*y' with harmonic base motion y(tau) = cos(r*tau).
    Both spring and dashpot attach between mass and moving base (Kelvin–Voigt coupling).
    Raises ValueError on non-positive frequency ratio r, negative damping zeta, or non-positive ceiling.
    """
    fr = Fraction(r)
    fz = Fraction(zeta)
    fceil = Fraction(t_sq_ceiling)
    if fr <= 0 or fz < 0 or fceil <= 0:
        raise ValueError("r and t_sq_ceiling must be strictly positive, and zeta must be non-negative")
    if fr == 1 and fz == 0:
        raise ValueError("Undamped resonance at r = 1, zeta = 0 has zero denominator")

    r2 = fr * fr
    d_term = (2 * fz * fr) * (2 * fz * fr)
    num = 1 + d_term
    den = (1 - r2) * (1 - r2) + d_term
    t_sq = num / den
    t_sq_minus_one = (r2 * (2 - r2)) / den
    if t_sq - 1 != t_sq_minus_one:
        raise RuntimeError("Internal transmissibility crossover identity mismatch")

    dt_sq_dzeta_sq = (4 * r2 * r2 * (r2 - 2)) / (den * den)

    # Naive skyhook / force-excited proxy omits the base-coupled dashpot numerator (2*zeta*r)^2
    t_sq_naive = Fraction(1, 1) / den
    if planted_defect:
        reported_t_sq = t_sq_naive
        isolation_pass = t_sq_naive <= fceil
    else:
        reported_t_sq = t_sq
        isolation_pass = t_sq <= fceil

    return {
        "r": float(fr),
        "r_exact": f"{fr.numerator}/{fr.denominator}",
        "zeta": float(fz),
        "zeta_exact": f"{fz.numerator}/{fz.denominator}",
        "t_sq": float(t_sq),
        "t_sq_exact": f"{t_sq.numerator}/{t_sq.denominator}",
        "t_amp": math.sqrt(float(t_sq)),
        "t_sq_minus_one_exact": f"{t_sq_minus_one.numerator}/{t_sq_minus_one.denominator}",
        "dt_sq_dzeta_sq": float(dt_sq_dzeta_sq),
        "dt_sq_dzeta_sq_sign": 1 if dt_sq_dzeta_sq > 0 else (-1 if dt_sq_dzeta_sq < 0 else 0),
        "t_sq_naive": float(t_sq_naive),
        "t_sq_naive_exact": f"{t_sq_naive.numerator}/{t_sq_naive.denominator}",
        "reported_t_sq": float(reported_t_sq),
        "isolation_pass": isolation_pass,
        "below_crossover": r2 < 2,
    }


def solve_1dof_transmissibility_rk4(
    r: float,
    zeta: float,
    min_tau: float = 160.0,
    steps_per_cycle: int = 64,
    avg_cycles: int = 4,
) -> dict[str, float]:
    """Independent 4th-order Runge–Kutta transient ODE solver for 1-DOF Kelvin–Voigt isolation.

    Integrates x'' + 2*zeta*x' + x = cos(r*tau) - 2*zeta*r*sin(r*tau) from rest using an exact
    integer number of substeps per forcing period and recovers steady amplitude via quadrature.
    """
    fr = float(r)
    fz = float(zeta)
    if not (math.isfinite(fr) and math.isfinite(fz)) or fr <= 0.0 or fz <= 0.0:
        raise ValueError("r and zeta must be finite and strictly positive for RK4 steady-state settling")
    if steps_per_cycle < 16 or avg_cycles < 1 or not math.isfinite(min_tau) or min_tau <= 0.0:
        raise ValueError("Invalid RK4 integration controls")

    period = 2.0 * math.pi / fr
    tau_need = max(min_tau, 18.0 / fz)
    n_settle_cycles = max(20, int(math.ceil(tau_need / period)))
    total_cycles = n_settle_cycles + avg_cycles
    dt = period / steps_per_cycle

    # Check RK4 linear stability margin against max eigenvalue magnitude
    eig_mag = max(1.0, 2.0 * fz)
    if eig_mag * dt > 1.5:
        scale = int(math.ceil((eig_mag * dt) / 0.5))
        steps_per_cycle *= scale
        dt = period / steps_per_cycle

    def rhs(tau: float, x: float, v: float) -> tuple[float, float]:
        f_drive = math.cos(fr * tau) - 2.0 * fz * fr * math.sin(fr * tau)
        return v, f_drive - 2.0 * fz * v - x

    x = 0.0
    v = 0.0
    tau = 0.0
    n_settle_steps = n_settle_cycles * steps_per_cycle
    n_total_steps = total_cycles * steps_per_cycle

    sum_cos = 0.0
    sum_sin = 0.0
    n_quad = 0

    for step in range(n_total_steps):
        if step >= n_settle_steps:
            sum_cos += x * math.cos(fr * tau)
            sum_sin += x * math.sin(fr * tau)
            n_quad += 1

        k1x, k1v = rhs(tau, x, v)
        k2x, k2v = rhs(tau + 0.5 * dt, x + 0.5 * dt * k1x, v + 0.5 * dt * k1v)
        k3x, k3v = rhs(tau + 0.5 * dt, x + 0.5 * dt * k2x, v + 0.5 * dt * k2v)
        k4x, k4v = rhs(tau + dt, x + dt * k3x, v + dt * k3v)
        x += (dt / 6.0) * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
        v += (dt / 6.0) * (k1v + 2.0 * k2v + 2.0 * k3v + k4v)
        tau = (step + 1) * dt

    a_cos = (2.0 / n_quad) * sum_cos
    a_sin = (2.0 / n_quad) * sum_sin
    t_amp_rk4 = math.hypot(a_cos, a_sin)
    return {
        "t_amp_rk4": t_amp_rk4,
        "t_sq_rk4": t_amp_rk4 * t_amp_rk4,
        "tau_end": tau,
        "steps_per_cycle": float(steps_per_cycle),
    }


# ---------------------------------------------------------------------------
# 2. Rational Single-Port Critical Coupling & Impedance-Matching Kernel
# ---------------------------------------------------------------------------

def evaluate_critical_coupling(
    gamma_i: Fraction | int,
    gamma_r: Fraction | int,
    delta: Fraction | int = 0,
    a_floor: Fraction | int = Fraction(3, 4),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate single-port temporal coupled-mode absorption A and reflection Gamma.

    On resonance (delta = 0): A = 4*gamma_i*gamma_r / (gamma_i + gamma_r)^2 = 1 - Gamma^2,
    with signed amplitude reflection Gamma = (gamma_r - gamma_i) / (gamma_r + gamma_i).
    Convention: gamma_r > gamma_i is overcoupled (Gamma > 0); gamma_i > gamma_r is undercoupled
    (Gamma < 0); gamma_i = gamma_r is critically coupled (Gamma = 0, A = 1).
    """
    gi = Fraction(gamma_i)
    gr = Fraction(gamma_r)
    fd = Fraction(delta)
    ffloor = Fraction(a_floor)
    if gi <= 0 or gr <= 0:
        raise ValueError("gamma_i and gamma_r must be strictly positive")
    if ffloor <= 0 or ffloor > 1:
        raise ValueError("a_floor must lie in (0, 1]")

    g_sum = gi + gr
    den = fd * fd + g_sum * g_sum
    absorption = (4 * gi * gr) / den
    reflectance = (fd * fd + (gi - gr) * (gi - gr)) / den
    if absorption + reflectance != 1:
        raise RuntimeError("Internal energy-conservation identity A + R = 1 mismatch")

    gamma_on_res = (gr - gi) / g_sum
    bandwidth_factor = (4 * gi * gr) / g_sum  # Integral over detuning divided by pi

    # Naive monotone-friction proxy assumes absorption climbs monotonically as gi / (gi + gr)
    naive_a = gi / g_sum
    if planted_defect:
        reported_a = naive_a
        absorption_pass = naive_a >= ffloor
    else:
        reported_a = absorption
        absorption_pass = absorption >= ffloor

    regime = "critically_coupled" if gi == gr else ("undercoupled" if gi > gr else "overcoupled")
    return {
        "gamma_i_exact": f"{gi.numerator}/{gi.denominator}",
        "gamma_r_exact": f"{gr.numerator}/{gr.denominator}",
        "absorption": float(absorption),
        "absorption_exact": f"{absorption.numerator}/{absorption.denominator}",
        "reflectance": float(reflectance),
        "reflectance_exact": f"{reflectance.numerator}/{reflectance.denominator}",
        "gamma_on_res": float(gamma_on_res),
        "gamma_on_res_exact": f"{gamma_on_res.numerator}/{gamma_on_res.denominator}",
        "bandwidth_over_pi_exact": f"{bandwidth_factor.numerator}/{bandwidth_factor.denominator}",
        "naive_a": float(naive_a),
        "reported_a": float(reported_a),
        "absorption_pass": absorption_pass,
        "regime": regime,
    }


# ---------------------------------------------------------------------------
# 3. 2-DOF Den Hartog Tuned Absorber Kernel, 2x2 Complex Solver & 4-State RK4
# ---------------------------------------------------------------------------

def evaluate_den_hartog_absorber(
    mu: Fraction | int,
    r_sq: Fraction | int,
    zeta2: Fraction | int,
    f_ratio: Fraction | int | None = None,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate 2-DOF undamped primary + damped secondary absorber squared receptance H_1^2(r).

    Convention: omega_2 = f * omega_1, zeta_2 = c_2 / (2 * m_2 * omega_2), default Den Hartog
    optimal tuning f = 1 / (1 + mu). Raises ValueError on non-positive mu, f, negative r_sq or zeta2,
    or zero denominator at undamped poles.
    """
    fmu = Fraction(mu)
    fr2 = Fraction(r_sq)
    fz2 = Fraction(zeta2)
    if fmu <= 0 or fr2 < 0 or fz2 < 0:
        raise ValueError("mu must be strictly positive; r_sq and zeta2 must be non-negative")
    ff = Fraction(1, 1) / (1 + fmu) if f_ratio is None else Fraction(f_ratio)
    if ff <= 0:
        raise ValueError("Tuning ratio f_ratio must be strictly positive")

    f2 = ff * ff
    z_term = 4 * fz2 * fz2 * f2 * fr2
    a_term = (f2 - fr2) * (f2 - fr2)
    c_term = ((1 - fr2) * (f2 - fr2) - fmu * f2 * fr2) ** 2
    d_term = (1 - (1 + fmu) * fr2) ** 2
    den = c_term + z_term * d_term
    if den == 0:
        raise ValueError("Undamped pole reached: denominator is zero")

    h1_sq = (a_term + z_term) / den
    fp_h1_sq = 1 + Fraction(2, 1) / fmu
    mu_f = float(fmu)
    r_p_sq = (1.0 / (1.0 + mu_f)) * (1.0 - math.sqrt(mu_f / (2.0 + mu_f)))
    r_q_sq = (1.0 / (1.0 + mu_f)) * (1.0 + math.sqrt(mu_f / (2.0 + mu_f)))
    zeta_opt_sq = (3 * fmu) / (8 * (1 + fmu))
    zeta_opt = math.sqrt(float(zeta_opt_sq))

    # Undamped split poles at optimal tuning f = 1/(1+mu): ((1+mu)*lambda)^2 - (2+mu)*((1+mu)*lambda) + 1 = 0
    disc_u = math.sqrt(mu_f * (mu_f + 4.0))
    lam_minus = (1.0 + 0.5 * mu_f - 0.5 * disc_u) / (1.0 + mu_f)
    lam_plus = (1.0 + 0.5 * mu_f + 0.5 * disc_u) / (1.0 + mu_f)
    r_lock_sq = Fraction(1, 1) / (1 + fmu)

    # Naive locked-mass proxy ignores secondary slip and evaluates single-mass receptance at r_sq
    if planted_defect:
        reported_h1_sq = Fraction(1, 1)  # Defective claim that absorber flattens response to 1
    else:
        reported_h1_sq = h1_sq

    return {
        "mu": mu_f,
        "f_ratio_exact": f"{ff.numerator}/{ff.denominator}",
        "h1_sq": float(h1_sq),
        "h1_sq_exact": f"{h1_sq.numerator}/{h1_sq.denominator}",
        "h1_amp": math.sqrt(float(h1_sq)),
        "reported_h1_sq": float(reported_h1_sq),
        "fp_h1_sq": float(fp_h1_sq),
        "fp_h1_sq_exact": f"{fp_h1_sq.numerator}/{fp_h1_sq.denominator}",
        "fp_h1_amp": math.sqrt(float(fp_h1_sq)),
        "r_p_sq": r_p_sq,
        "r_q_sq": r_q_sq,
        "zeta_opt_sq_exact": f"{zeta_opt_sq.numerator}/{zeta_opt_sq.denominator}",
        "zeta_opt": zeta_opt,
        "lam_minus": lam_minus,
        "lam_plus": lam_plus,
        "r_lock_sq_exact": f"{r_lock_sq.numerator}/{r_lock_sq.denominator}",
    }


def solve_2dof_complex_linear(
    mu: float,
    r: float,
    zeta2: float,
    f_ratio: float | None = None,
) -> dict[str, float]:
    """Independent 2x2 complex matrix inversion for the 2-DOF absorber steady-state response."""
    fmu = float(mu)
    fr = float(r)
    fz2 = float(zeta2)
    if not (math.isfinite(fmu) and math.isfinite(fr) and math.isfinite(fz2)) or fmu <= 0.0 or fr < 0.0 or fz2 < 0.0:
        raise ValueError("mu must be positive; r and zeta2 must be finite and non-negative")
    ff = (1.0 / (1.0 + fmu)) if f_ratio is None else float(f_ratio)
    if not math.isfinite(ff) or ff <= 0.0:
        raise ValueError("f_ratio must be finite and strictly positive")

    k2 = fmu * ff * ff
    c2 = 2.0 * fmu * fz2 * ff
    z_couple = complex(k2, c2 * fr)
    m11 = complex(1.0 - fr * fr, 0.0) + z_couple
    m12 = -z_couple
    m21 = -z_couple
    m22 = complex(-fmu * fr * fr, 0.0) + z_couple

    det = m11 * m22 - m12 * m21
    if abs(det) < 1e-15:
        raise ValueError("Singular 2x2 impedance matrix at undamped pole")
    x1 = m22 / det
    x2 = -m21 / det
    h1_amp = abs(x1)
    h2_amp = abs(x2)
    return {
        "h1_amp_complex": h1_amp,
        "h1_sq_complex": h1_amp * h1_amp,
        "h2_amp_complex": h2_amp,
    }


def solve_2dof_absorber_rk4(
    mu: float,
    r: float,
    zeta2: float,
    f_ratio: float | None = None,
    min_tau: float = 280.0,
    steps_per_cycle: int = 64,
    avg_cycles: int = 4,
) -> dict[str, float]:
    """Independent 4-state RK4 transient ODE integration for the 2-DOF tuned absorber.

    Intended for moderate absorber damping (e.g. zeta2 in [0.10, 0.40]) where transients decay
    cleanly within moderate integration windows without stiffness blow-up.
    """
    fmu = float(mu)
    fr = float(r)
    fz2 = float(zeta2)
    if not (math.isfinite(fmu) and math.isfinite(fr) and math.isfinite(fz2)) or fmu <= 0.0 or fr <= 0.0 or fz2 <= 0.0:
        raise ValueError("mu, r, and zeta2 must be finite and strictly positive for 2-DOF RK4 settling")
    ff = (1.0 / (1.0 + fmu)) if f_ratio is None else float(f_ratio)
    if not math.isfinite(ff) or ff <= 0.0:
        raise ValueError("f_ratio must be finite and strictly positive")
    if steps_per_cycle < 16 or avg_cycles < 1 or not math.isfinite(min_tau) or min_tau <= 0.0:
        raise ValueError("Invalid 2-DOF RK4 integration controls")

    period = 2.0 * math.pi / fr
    # Estimate slow modal decay rate ~ mu * zeta2 / 2
    slow_decay = max(1e-3, 0.35 * fmu * fz2)
    tau_need = max(min_tau, 12.0 / slow_decay)
    n_settle_cycles = max(30, int(math.ceil(tau_need / period)))
    total_cycles = n_settle_cycles + avg_cycles
    dt = period / steps_per_cycle

    lam_fast = max(1.5, 2.0 * (1.0 + fmu) * fz2 * ff)
    if lam_fast * dt > 1.2:
        scale = int(math.ceil((lam_fast * dt) / 0.4))
        steps_per_cycle *= scale
        dt = period / steps_per_cycle

    f2 = ff * ff
    c_over_m2 = 2.0 * fz2 * ff

    def rhs(tau: float, x1: float, v1: float, x2: float, v2: float) -> tuple[float, float, float, float]:
        rel_x = x1 - x2
        rel_v = v1 - v2
        f_couple_over_m2 = f2 * rel_x + c_over_m2 * rel_v
        a1 = math.cos(fr * tau) - x1 - fmu * f_couple_over_m2
        a2 = f_couple_over_m2
        return v1, a1, v2, a2

    x1 = v1 = x2 = v2 = 0.0
    tau = 0.0
    n_settle_steps = n_settle_cycles * steps_per_cycle
    n_total_steps = total_cycles * steps_per_cycle
    sum_cos = 0.0
    sum_sin = 0.0
    n_quad = 0

    for step in range(n_total_steps):
        if step >= n_settle_steps:
            sum_cos += x1 * math.cos(fr * tau)
            sum_sin += x1 * math.sin(fr * tau)
            n_quad += 1

        k1 = rhs(tau, x1, v1, x2, v2)
        k2 = rhs(
            tau + 0.5 * dt,
            x1 + 0.5 * dt * k1[0],
            v1 + 0.5 * dt * k1[1],
            x2 + 0.5 * dt * k1[2],
            v2 + 0.5 * dt * k1[3],
        )
        k3 = rhs(
            tau + 0.5 * dt,
            x1 + 0.5 * dt * k2[0],
            v1 + 0.5 * dt * k2[1],
            x2 + 0.5 * dt * k2[2],
            v2 + 0.5 * dt * k2[3],
        )
        k4 = rhs(
            tau + dt,
            x1 + dt * k3[0],
            v1 + dt * k3[1],
            x2 + dt * k3[2],
            v2 + dt * k3[3],
        )
        x1 += (dt / 6.0) * (k1[0] + 2.0 * k2[0] + 2.0 * k3[0] + k4[0])
        v1 += (dt / 6.0) * (k1[1] + 2.0 * k2[1] + 2.0 * k3[1] + k4[1])
        x2 += (dt / 6.0) * (k1[2] + 2.0 * k2[2] + 2.0 * k3[2] + k4[2])
        v2 += (dt / 6.0) * (k1[3] + 2.0 * k2[3] + 2.0 * k3[3] + k4[3])
        tau = (step + 1) * dt

    a_cos = (2.0 / n_quad) * sum_cos
    a_sin = (2.0 / n_quad) * sum_sin
    h1_amp = math.hypot(a_cos, a_sin)
    return {
        "h1_amp_rk4": h1_amp,
        "h1_sq_rk4": h1_amp * h1_amp,
        "tau_end": tau,
        "steps_per_cycle": float(steps_per_cycle),
    }


# ---------------------------------------------------------------------------
# 4. Lean 4 Prelude Audit Harness (zero external imports, zero sorry/axiom)
# ---------------------------------------------------------------------------

def _strip_lean_comments(src: str) -> str:
    no_block = re.sub(r"/--?.*?-/", "", src, flags=re.S)
    return re.sub(r"--.*?$", "", no_block, flags=re.M)


def _filter_elan_shim_output(text: str) -> str:
    """Filter elan offline release-query warning lines while preserving every Lean compiler message."""
    kept: list[str] = []
    for line in (text or "").splitlines():
        if re.fullmatch(
            r"\s*warning:\s+failed to query latest release, using existing version '[^']+'\s*",
            line,
        ):
            continue
        if line.strip():
            kept.append(line)
    return "\n".join(kept)


def audit_lean_companion(lean_path: Path) -> dict[str, object]:
    """Audit DampingResonanceSieve.lean for zero imports, zero sorry/axiom, >= 12 theorems, and clean compile."""
    if not lean_path.is_file():
        raise FileNotFoundError(f"Missing Lean 4 companion: {lean_path}")
    raw = lean_path.read_text(encoding="utf-8")
    code = _strip_lean_comments(raw)
    if re.search(r"^\s*import\s+", code, flags=re.M):
        raise AssertionError("DampingResonanceSieve.lean must have zero external imports (pure Prelude)")
    if re.search(r"\b(sorry|sorryAx|admit|axiom)\b", code):
        raise AssertionError("Forbidden sorry/sorryAx/admit/axiom found in DampingResonanceSieve.lean")
    theorems = re.findall(r"\btheorem\s+(\w+)", code)
    if len(theorems) < 12:
        raise AssertionError(f"Expected >= 12 theorems in DampingResonanceSieve.lean, found {len(theorems)}")

    lean_bin = shutil.which("lean")
    compiled = False
    lean_version = "unavailable"
    if lean_bin:
        t0 = time.perf_counter()
        ver = subprocess.run([lean_bin, "--version"], capture_output=True, text=True, encoding="utf-8", timeout=20)
        lean_version = (ver.stdout or ver.stderr).strip().splitlines()[0] if (ver.stdout or ver.stderr) else "unknown"
        with tempfile.TemporaryDirectory() as tmpdir:
            olean_out = Path(tmpdir) / "DampingResonanceSieve.olean"
            res = subprocess.run(
                [lean_bin, "-o", str(olean_out), lean_path.name],
                cwd=str(lean_path.parent),
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=60,
            )
        _LEAN_SECONDS[0] = round(time.perf_counter() - t0, 4)
        stderr_clean = _filter_elan_shim_output(res.stderr)
        stdout_clean = _filter_elan_shim_output(res.stdout)
        if res.returncode != 0:
            raise AssertionError(f"Lean compile failed (rc={res.returncode}): {stdout_clean}\n{stderr_clean}")
        if stderr_clean or stdout_clean:
            raise AssertionError(f"Lean compiler emitted warnings: {stdout_clean}\n{stderr_clean}")
        compiled = True

    return {
        "lean_path": str(lean_path),
        "theorem_count": len(theorems),
        "theorems": theorems,
        "compiled": compiled,
        "lean_version": lean_version,
        "lean_seconds": _LEAN_SECONDS[0],
    }


# ---------------------------------------------------------------------------
# 5. Bilingual Essay Data Dictionary (EN + es-MX tú-form, zero decimal commas)
# ---------------------------------------------------------------------------

ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_damping_resonance.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-19",
    "published": "2026-12-19",
    "instrument": {"kind": "damping_resonance_sieve"},
    "instrument_kind": "damping_resonance_sieve",
    "kicker_en": "Cross-Scale Essay · ES.16 · Movement VI · Damping Paradoxes, Critical Coupling & Absorbers",
    "kicker_es": "Ensayo entre Escalas · ES.16 · Movimiento VI · Paradojas de Amortiguamiento y Acoplamiento",
    "reading_time_en": "14 min read",
    "reading_time_es": "14 min de lectura",
    "seo": (
        "Damping Paradoxes, Critical Coupling & Absorbers",
        "Why extra damping raises high-frequency shake past the square-root-of-two crossover, turns absorbers reflective, and requires matched absorber friction.",
        "Paradojas de Amortiguamiento y Acoplamiento",
        "Por qué más amortiguamiento sube la vibración rápida, vuelve reflectante a un absorbedor resonante y exige fricción balanceada en dos grados de libertad.",
    ),
    "title_en": "More Friction Can Amplify Shake: High-Frequency Crossover, Critical Coupling, and Tuned-Absorber Fixed Points",
    "title_es": "Más Fricción Puede Aumentar la Vibración: Cruce de Alta Frecuencia, Acoplamiento Crítico y Puntos Fijos del Absorbedor Sintonizado",
    "standfirst_en": (
        "Add heavier damping to a base-coupled oscillator shaking at three times its natural frequency and transmitted "
        "power jumps more than seventeenfold instead of dropping. Stuff nine times more internal friction into a "
        "single-port acoustic resonator and absorption falls to 0.36 while 0.64 bounces back. Using rational algebra, "
        "2×2 complex impedance, Runge–Kutta ODE checks, and 12 Lean 4 Prelude theorems, this essay maps three regimes "
        "where adding damping backfires."
    ),
    "standfirst_es": (
        "Agrega más amortiguamiento a un oscilador acoplado a la base que vibra al triple de su frecuencia natural y "
        "la potencia transmitida sube más de diecisiete veces en lugar de bajar. Mete nueve veces más fricción interna "
        "en un resonador acústico de un puerto y la absorción cae a 0.36 mientras 0.64 rebota. Con álgebra racional, "
        "impedancia compleja 2×2, integración Runge–Kutta y 12 teoremas en Lean 4 Prelude, este ensayo traza tres "
        "regímenes donde añadir fricción produce el efecto contrario."
    ),
    "card_dek_en": (
        "Kelvin–Voigt r = √2 crossover reversal, single-port γ_i = γ_r critical coupling, and Den Hartog fixed-point "
        "damping invariance checked by RK4 ODE solvers and 12 Lean 4 Prelude theorems."
    ),
    "card_dek_es": (
        "Inversión en el cruce r = √2 de Kelvin–Voigt, acoplamiento crítico γ_i = γ_r en un puerto e invarianza de "
        "puntos fijos de Den Hartog, revisados con Runge–Kutta y 12 teoremas en Lean 4 Prelude."
    ),
    "plate_caption_en": (
        "Plate ES.16 (zero-text Okabe–Ito triptych). Left: 1-DOF Kelvin–Voigt base transmissibility T(r, ζ) for light "
        "(ζ = 0.1) and critical (ζ = 1.0) damping crossing at r = √2, where heavier damping worsens isolation at r = 3. "
        "Right top: single-port absorption A(γ_i / γ_r) peaking at unity for γ_i = γ_r and falling to 0.36 at 9:1 mismatch. "
        "Right bottom: 2-DOF Den Hartog tuned absorber (μ = 0.1) curves passing through both damping-invariant fixed points "
        "at H₁ = √21 while both ζ₂ = 0 and locked ζ₂ → ∞ diverge."
    ),
    "plate_caption_es": (
        "Lámina ES.16 (tríptico Okabe–Ito sin texto). Izquierda: transmisibilidad base 1-GDL de Kelvin–Voigt T(r, ζ) "
        "para amortiguamiento ligero (ζ = 0.1) y crítico (ζ = 1.0) cruzando en r = √2, donde mayor fricción empeora "
        "el aislamiento en r = 3. Derecha arriba: absorción de un puerto A(γ_i / γ_r) con máximo unitario en γ_i = γ_r "
        "y caída a 0.36 en desajuste 9:1. Derecha abajo: curvas del absorbedor de Den Hartog (μ = 0.1) pasando por ambos "
        "puntos fijos invariantes en H₁ = √21 mientras ζ₂ = 0 y el bloqueo ζ₂ → ∞ divergen."
    ),
    "predict": {
        "question_en": (
            "Before scrolling: a mass sits on a spring and dashpot tied to a shaking floor at frequency ratio r = 3 "
            "(three times its natural frequency). If you raise the damping ratio tenfold from ζ = 0.1 to critical "
            "damping ζ = 1.0, what happens to the amplitude transmitted to the mass?"
        ),
        "question_es": (
            "Antes de bajar: una masa descansa sobre un resorte y un amortiguador unidos a un piso que vibra a razón "
            "de frecuencia r = 3 (el triple de su frecuencia natural). Si subes diez veces la razón de amortiguamiento "
            "de ζ = 0.1 al amortiguamiento crítico ζ = 1.0, ¿qué le pasa a la amplitud transmitida a la masa?"
        ),
        "choices": [
            {
                "id": "a",
                "en": "It drops sharply because critical damping absorbs vibration energy faster.",
                "es": "Baja con fuerza porque el amortiguamiento crítico absorbe energía más rápido.",
            },
            {
                "id": "b",
                "en": "It rises more than fourfold in amplitude because the base-coupled dashpot transmits high-frequency velocity.",
                "es": "Sube más de cuatro veces en amplitud porque el amortiguador acoplado a la base transmite velocidad rápida.",
            },
            {
                "id": "c",
                "en": "It stays unchanged at r = 3 because damping matters only at r = 1.",
                "es": "Sigue igual en r = 3 porque el amortiguamiento importa solo en r = 1.",
            },
        ],
        "answer": "b",
        "explain_en": (
            "Because T² − 1 = r²(2 − r²) / [(1 − r²)² + (2 ζ r)²], every damping curve crosses T = 1 at "
            "r = √2 ≈ 1.4142 and flips ordering above it. At r = 3, light damping ζ = 0.1 gives T² = 34/1609 ≈ 0.0211 "
            "(T ≈ 0.1454), whereas critical damping ζ = 1.0 raises T² to 37/100 = 0.3700 (T ≈ 0.6083)—4.18× higher "
            "amplitude and 17.51× higher transmitted power."
        ),
        "explain_es": (
            "Como T² − 1 = r²(2 − r²) / [(1 − r²)² + (2 ζ r)²], toda curva de amortiguamiento cruza T = 1 en "
            "r = √2 ≈ 1.4142 e invierte el orden arriba. En r = 3, ζ = 0.1 da T² = 34/1609 ≈ 0.0211 "
            "(T ≈ 0.1454), mientras el amortiguamiento crítico ζ = 1.0 eleva T² a 37/100 = 0.3700 (T ≈ 0.6083): "
            "4.18× más amplitud y 17.51× más potencia transmitida."
        ),
    },
    "sections": [
        {
            "id": "sec-question",
            "short_en": "I · Question",
            "short_es": "I · Pregunta",
            "h2_en": "I. When Extra Damping Makes a System Shake Harder or Reflect More",
            "h2_es": "I. Cuándo Más Amortiguamiento Hace Vibrar Más o Reflejar Más",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Everyday intuition treats friction as a one-way brake: if a floor trembles, a room echoes, or "
                        "a tower sways, adding a stiffer shock absorber or thicker absorbent foam sounds safer. Yet in "
                        "linear wave and vibration physics, damping enters both the energy sink and the coupling path. "
                        "Push damping past a sharp crossover and three distinct systems flip sign: a base isolator "
                        "transmits more fast vibration, a single-port acoustic resonator bounces incoming sound back "
                        "as a mirror, and a locked tuned mass damper creates a fresh resonance peak."
                    ),
                    "es": (
                        "La intuición diaria trata la fricción como un freno de un solo sentido: si un piso tiembla, "
                        "una sala retumba o una torre oscila, añadir un amortiguador más duro o espuma más densa suena "
                        "más seguro. Sin embargo, en la física lineal de ondas y vibraciones, el amortiguamiento entra "
                        "tanto en el disipador como en la vía de acoplamiento. Si lo empujas más allá de un cruce "
                        "definido, tres sistemas cambian de signo: un aislador de base transmite más vibración rápida, "
                        "un resonador acústico de un puerto rebota el sonido como un espejo y un absorbedor sintonizado "
                        "bloqueado abre otro pico de resonancia."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In Plain Words · Explanation, Not a Design Method",
                    "kicker_es": "En Palabras Simples · Explicación, No Método de Diseño",
                    "paras": [
                        (
                            "A damper opposes relative velocity between the two pieces it connects. When the floor "
                            "vibrates rapidly, a heavy dashpot tied to that floor grabs the mass and drags it along "
                            "instead of letting the mass float quietly in place. Something parallel happens to a "
                            "tuned cavity absorber: if internal friction overwhelms the opening that lets sound enter, "
                            "the air inside barely moves and the wave reflects off the face.",
                            "Un amortiguador se opone a la velocidad relativa entre las dos piezas que une. Cuando el "
                            "piso vibra rápido, un amortiguador pesado unido al piso arrastra la masa consigo en vez "
                            "de dejarla flotar quieta. Algo paralelo pasa en una cavidad resonante: si la fricción "
                            "interna supera la abertura que deja entrar el sonido, el aire interior casi no se mueve "
                            "y la onda rebota en la cara.",
                        ),
                        (
                            "Scope boundary: this essay is an idealized linear mathematical explanation, not a "
                            "structural, seismic, acoustic, or clinical design method. None of its dimensionless "
                            "ratios (frequency ratio r, damping ratio ζ, loss ratio γ_i/γ_r, or mass ratio μ = 0.1) "
                            "may be used to size, qualify, or inspect a real building, bridge, bearing, or room.",
                            "Límite de alcance: este ensayo es una explicación matemática lineal idealizada, no un "
                            "método de diseño estructural, sísmico, acústico ni clínico. Ninguna de sus razones "
                            "adimensionales (r, ζ, γ_i/γ_r o μ = 0.1) puede usarse para dimensionar, calificar ni "
                            "inspeccionar un edificio, puente, apoyo o sala reales.",
                        ),
                    ],
                },
                {
                    "type": "analogy",
                    "kicker_en": "Everyday Analogy · The Bicycle Shock and the Bottle Mouth",
                    "kicker_es": "Analogía Cotidiana · El Amortiguador de Bicicleta y la Boca de Botella",
                    "title_en": "Two ways extra resistance locks out calm",
                    "title_es": "Dos formas en que más resistencia impide la calma",
                    "paras": [
                        (
                            "Picture riding a bicycle with a front fork shock over rapid cobblestones. Over one long "
                            "dip, stiff oil damping stops the handlebars from bouncing like a pogo stick. Over fast "
                            "cobbles, however, thick oil locks the fork tubes together so every sharp jolt travels "
                            "straight into your wrists. Now picture humming across the mouth of a glass bottle stuffed "
                            "tightly with wet cotton: instead of trapping the hum inside the neck, the plugged mouth "
                            "acts like a solid wall and sends the sound right back.",
                            "Imagina rodar en bicicleta con suspensión delantera sobre adoquines rápidos. En un bache "
                            "largo, un aceite espeso evita que el manubrio rebote como resorte. Sobre adoquines "
                            "rápidos, en cambio, el aceite espeso traba los tubos y cada golpe sube directo a tus "
                            "muñecas. Ahora imagina tararear frente a la boca de una botella llena de algodón "
                            "apretado: en lugar de atrapar el sonido en el cuello, la boca tapada actúa como muro "
                            "sólido y devuelve la onda.",
                        ),
                        (
                            "Where the picture stops: real bicycle forks have nonlinear valves and tire compliance, "
                            "lead-rubber seismic bearings (Robinson 1982) exhibit hysteretic behavior beyond linear "
                            "viscous damping, and real acoustic panels carry multiple coupled modes and grazing flow. "
                            "The sieves below govern only linear, steady-harmonic models with constant coefficients.",
                            "Dónde se detiene la analogía: una suspensión real tiene válvulas no lineales y llantas "
                            "elásticas, los apoyos sísmicos de plomo-caucho (Robinson 1982) muestran comportamiento "
                            "histerético más allá del amortiguamiento viscoso lineal, y los paneles acústicos reales "
                            "acoplan múltiples modos. Las cribas de abajo rigen solo modelos lineales con coeficientes constantes.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "sec-crossover",
            "short_en": "II · r = √2 Crossover",
            "short_es": "II · Cruce r = √2",
            "h2_en": "II. Gate 1: The Kelvin–Voigt Crossover at r = √2 and the 17.5× Penalty at r = 3",
            "h2_es": "II. Compuerta 1: El Cruce de Kelvin–Voigt en r = √2 y la Penalización de 17.5× en r = 3",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Place a unit mass on a linear spring and parallel dashpot (Kelvin–Voigt coupling) anchored to "
                        "a base moving harmonically at frequency ratio r = ω / ω₀ > 0 with damping ratio ζ = c / (2 m ω₀) ≥ 0. "
                        "Because the dashpot connects the mass directly to the moving base, the drive force carries "
                        "both displacement and velocity terms, placing (2 ζ r)² inside both numerator and denominator "
                        "of the squared displacement transmissibility T²(r, ζ)."
                    ),
                    "es": (
                        "Coloca una masa unitaria sobre un resorte lineal y un amortiguador en paralelo (acoplamiento "
                        "de Kelvin–Voigt) unidos a una base que oscila armónicamente a razón de frecuencia "
                        "r = ω / ω₀ > 0 con razón de amortiguamiento ζ = c / (2 m ω₀) ≥ 0. Como el amortiguador une "
                        "la masa directo con la base móvil, el forzamiento incluye posición y velocidad, colocando "
                        "(2 ζ r)² tanto en el numerador como en el denominador de la transmisibilidad al cuadrado T²(r, ζ)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 1 · Kelvin–Voigt Transmissibility Crossover & Damping-Sign Derivative",
                    "label_es": "Compuerta 1 · Cruce de Transmisibilidad Kelvin–Voigt y Signo de la Derivada",
                    "formula": "T²(r, ζ) − 1 = r²(2 − r²) / [(1 − r²)² + (2 ζ r)²]   |   ∂T²/∂(ζ²) = 4 r⁴ (r² − 2) / [(1 − r²)² + (2 ζ r)²]²",
                    "note_en": (
                        "For every ζ > 0, T² − 1 vanishes at r = √2 ≈ 1.4142, stays strictly positive for 0 < r < √2 "
                        "(isolation is impossible), and flips ∂T²/∂(ζ²) positive for r > √2. Lean 4 Theorems 2–4 "
                        "verify the cleared-denominator identities over integers; RK4 quadrature cross-checks T(3, 0.1) "
                        "and T(3, 1.0) to within 10⁻⁴."
                    ),
                    "note_es": (
                        "Para todo ζ > 0, T² − 1 se anula en r = √2 ≈ 1.4142, sigue positivo en 0 < r < √2 (el "
                        "aislamiento es imposible) y vuelve positiva a ∂T²/∂(ζ²) en r > √2. Los Teoremas 2–4 en "
                        "Lean 4 verifican las identidades enteras sin denominadores; la cuadratura RK4 verifica "
                        "T(3, 0.1) y T(3, 1.0) con error menor a 10⁻⁴."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Notice the sharp trap caught by our planted defect: if an analyst drops the base-coupled "
                        "dashpot term (2 ζ r)² from the numerator—treating a Kelvin–Voigt mount like a skyhook damper "
                        "tied to an inertial frame—then at r = 3 and critical damping ζ = 1, the naive formula reports "
                        "T² = 1/100 = 0.01 (T = 0.10). The linear Kelvin–Voigt model actually gives T² = 37/100 = 0.37 "
                        "(T ≈ 0.6083), a 37-fold underestimate in transmitted power that falsely passes a 0.25 ceiling. "
                        "Keeping light damping ζ = 0.1 at r = 3 yields T² = 34/1609 ≈ 0.0211 (T ≈ 0.1454), more than "
                        "4.18× quieter in amplitude and 17.51× lower in transmitted power than ζ = 1."
                    ),
                    "es": (
                        "Observa la trampa que captura nuestro defecto plantado: si alguien omite el término "
                        "(2 ζ r)² del numerador —tratando un apoyo Kelvin–Voigt como un amortiguador skyhook unido a "
                        "un marco fijo—, en r = 3 y ζ = 1 la fórmula ingenua reporta T² = 1/100 = 0.01 (T = 0.10). El "
                        "modelo lineal de Kelvin–Voigt da en realidad T² = 37/100 = 0.37 (T ≈ 0.6083), una "
                        "subestimación de 37 veces en potencia que pasa en falso un techo de 0.25. Con ζ = 0.1 en "
                        "r = 3 se obtiene T² = 34/1609 ≈ 0.0211 (T ≈ 0.1454), más de 4.18× menor en amplitud y "
                        "17.51× menor en potencia que con ζ = 1."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 1 · Rational 1-DOF Kelvin–Voigt Transmissibility vs. Independent RK4 Quadrature (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 1 · Transmisibilidad Racional 1-GDL de Kelvin–Voigt vs. Cuadratura RK4 Independiente (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Case (r, ζ)", "Rational T²", "Amplitude T", "RK4 T (quadrature)", "Naive skyhook T²", "Regime (T² ≤ 0.25)"],
                    "headers_es": ["Caso (r, ζ)", "T² racional", "Amplitud T", "T RK4 (cuadratura)", "T² skyhook ingenuo", "Régimen (T² ≤ 0.25)"],
                    "rows": [
                        [("(1, 0.1)", "(1, 0.1)"), ("26/1", "26/1"), ("5.0990", "5.0990"), ("5.0990", "5.0990"), ("25/1", "25/1"), ("FAIL · Resonance peak", "FALLA · Pico resonante")],
                        [("(1, 1.0)", "(1, 1.0)"), ("5/4", "5/4"), ("1.1180", "1.1180"), ("1.1180", "1.1180"), ("1/4", "1/4"), ("FAIL · Below r = √2", "FALLA · Bajo r = √2")],
                        [("(√2, any ζ > 0)", "(√2, todo ζ > 0)"), ("1/1", "1/1"), ("1.0000", "1.0000"), ("1.0000", "1.0000"), ("1/(1 + 8ζ²)", "1/(1 + 8ζ²)"), ("Crossover invariant", "Invariante de cruce")],
                        [("(3, 0.1)", "(3, 0.1)"), ("34/1609", "34/1609"), ("0.1454", "0.1454"), ("0.1454", "0.1454"), ("25/1609", "25/1609"), ("PASS · Light isolation", "PASA · Aislamiento ligero")],
                        [("(3, 1.0)", "(3, 1.0)"), ("37/100", "37/100"), ("0.6083", "0.6083"), ("0.6083", "0.6083"), ("1/100 (37× low)", "1/100 (37× bajo)"), ("FAIL · 17.51× power jump", "FALLA · Salto 17.51×")],
                    ],
                },
            ],
        },
        {
            "id": "sec-coupling",
            "short_en": "III · Critical Coupling",
            "short_es": "III · Acoplamiento Crítico",
            "h2_en": "III. Gate 2: Single-Port Critical Coupling, Swap Symmetry, and the Overdamped Mirror",
            "h2_es": "III. Compuerta 2: Acoplamiento Crítico de Un Puerto, Simetría y el Espejo Sobreamortiguado",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "A single-port resonant wave absorber—such as a sub-wavelength Helmholtz cavity backed by a "
                        "rigid wall (Romero-García et al. 2016; Yang & Sheng 2017) with viscothermal neck dissipation "
                        "(Stinson 1991)—is governed on resonance (Δ = 0) by two rates: internal loss γ_i > 0 and "
                        "radiative leakage γ_r > 0 into the incident channel. In single-port temporal coupled-mode "
                        "theory, energy conservation locks absorption A and amplitude reflection Γ to a single "
                        "rational ratio."
                    ),
                    "es": (
                        "Un absorbedor resonante de ondas de un puerto —como una cavidad de Helmholtz sub-longitud de "
                        "onda con pared trasera rígida (Romero-García et al. 2016; Yang y Sheng 2017) y pérdida "
                        "viscotérmica en el cuello (Stinson 1991)— queda regido en resonancia (Δ = 0) por dos tasas: "
                        "pérdida interna γ_i > 0 y fuga radiativa γ_r > 0 hacia el canal incidente. En teoría modal "
                        "acoplada de un puerto, la conservación de energía ata la absorción A y la reflexión Γ a una "
                        "sola razón racional."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 2 · Single-Port Critical Coupling & Reflection Phase Inversion",
                    "label_es": "Compuerta 2 · Acoplamiento Crítico de Un Puerto e Inversión de Fase",
                    "formula": "A(γ_i, γ_r) = 4 γ_i γ_r / (γ_i + γ_r)² = 1 − [(γ_i − γ_r) / (γ_i + γ_r)]² ≤ 1   |   Γ = (γ_r − γ_i) / (γ_r + γ_i)",
                    "note_en": (
                        "Equality A = 1 holds if and only if γ_i = γ_r (critical coupling, Γ = 0). Swapping "
                        "(γ_i, γ_r) ↔ (γ_r, γ_i) leaves A unchanged while flipping Γ from −4/5 (undercoupled, "
                        "γ_i = 9, γ_r = 1) to +4/5 (overcoupled, γ_i = 1, γ_r = 9), a π phase shift. Verified in "
                        "Lean 4 Theorems 5–7."
                    ),
                    "note_es": (
                        "La igualdad A = 1 vale si y solo si γ_i = γ_r (acoplamiento crítico, Γ = 0). Intercambiar "
                        "(γ_i, γ_r) ↔ (γ_r, γ_i) conserva A pero invierte Γ de −4/5 (subacoplado, γ_i = 9, γ_r = 1) "
                        "a +4/5 (sobreacoplado, γ_i = 1, γ_r = 9), un giro de fase π. Verificado en los Teoremas 5–7 "
                        "de Lean 4."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Here again, piling on internal friction backfires. Starting from a matched resonator "
                        "(γ_i = 1, γ_r = 1, A = 1), multiplying internal loss ninefold to γ_i = 9 drops on-resonance "
                        "absorption to A = 36/100 = 9/25 = 0.36 while 16/25 = 0.64 of incident power bounces straight "
                        "back (Γ = −4/5). A naive monotone-friction proxy γ_i / (γ_i + γ_r) would report 9/10 = 0.90 "
                        "and falsely clear an illustrative 0.75 absorption floor. Notice also the dual symmetry: an "
                        "overcoupled cavity (γ_i = 1, γ_r = 9) has the same A = 0.36 yet opposite reflection sign "
                        "Γ = +4/5, so intensity by itself hides which side of critical coupling you stand on—phase reveals it."
                    ),
                    "es": (
                        "De nuevo, acumular fricción interna juega en contra. Partiendo de un resonador acoplado "
                        "(γ_i = 1, γ_r = 1, A = 1), multiplicar nueve veces la pérdida interna a γ_i = 9 baja la "
                        "absorción en resonancia a A = 36/100 = 9/25 = 0.36 mientras 16/25 = 0.64 de la potencia "
                        "rebota (Γ = −4/5). Un proxy monótono γ_i / (γ_i + γ_r) reportaría 9/10 = 0.90 y pasaría en "
                        "falso un piso ilustrativo de 0.75. Observa además la simetría dual: una cavidad sobreacoplada "
                        "(γ_i = 1, γ_r = 9) comparte A = 0.36 con signo opuesto Γ = +4/5, así que la intensidad por "
                        "sí sola oculta de qué lado del acoplamiento crítico estás; la fase lo delata."
                    ),
                },
            ],
        },
        {
            "id": "sec-denhartog",
            "short_en": "IV · Fixed Points",
            "short_es": "IV · Puntos Fijos",
            "h2_en": "IV. Gate 3: Two-Mode Splitting and Den Hartog Fixed-Point Damping Invariance",
            "h2_es": "IV. Compuerta 3: Desdoblamiento Modal e Invarianza de Puntos Fijos de Den Hartog",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Attach a secondary absorber of mass ratio μ = m₂ / m₁ > 0 to an undamped primary mass, with "
                        "natural frequency ratio f = ω₂ / ω₁ and secondary damping ratio ζ₂ = c₂ / (2 m₂ ω₂). At "
                        "Den Hartog optimal tuning f = 1 / (1 + μ), setting ζ₂ = 0 splits the single primary resonance "
                        "into two unbounded poles satisfying ((1 + μ) λ)² − (2 + μ)((1 + μ) λ) + 1 = 0, so "
                        "λ₊ λ₋ = 1 / (1 + μ)² and (λ₊ − λ₋)² = μ(μ + 4) / (1 + μ)². Locking the secondary dashpot "
                        "(ζ₂ → ∞) is no rescue either: the two masses move as one rigid mass 1 + μ and diverge at "
                        "r_lock² = 1 / (1 + μ)."
                    ),
                    "es": (
                        "Acopla un absorbedor secundario con razón de masa μ = m₂ / m₁ > 0 a una masa primaria sin "
                        "amortiguar, con razón de frecuencias f = ω₂ / ω₁ y amortiguamiento secundario "
                        "ζ₂ = c₂ / (2 m₂ ω₂). En la sintonía óptima de Den Hartog f = 1 / (1 + μ), fijar ζ₂ = 0 "
                        "desdobla la resonancia primaria en dos polos no acotados que cumplen "
                        "((1 + μ) λ)² − (2 + μ)((1 + μ) λ) + 1 = 0, con λ₊ λ₋ = 1 / (1 + μ)² y "
                        "(λ₊ − λ₋)² = μ(μ + 4) / (1 + μ)². Bloquear el amortiguador (ζ₂ → ∞) tampoco salva el "
                        "sistema: ambas masas se mueven juntas como masa 1 + μ y divergen en r_lock² = 1 / (1 + μ)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Gate 3 · Den Hartog Fixed-Point Invariance at f = 1 / (1 + μ)",
                    "label_es": "Compuerta 3 · Invarianza en Puntos Fijos de Den Hartog en f = 1 / (1 + μ)",
                    "formula": "r_{P,Q}² = [1 / (1 + μ)] (1 ∓ √[μ / (2 + μ)])   ⟹   H₁²(r_P) = H₁²(r_Q) = 1 + 2/μ   (∀ ζ₂ ≥ 0)",
                    "note_en": (
                        "Every damping curve passes through both fixed points (r_P, √(1 + 2/μ)) and (r_Q, √(1 + 2/μ)), "
                        "setting √(1 + 2/μ) as a strict lower bound on max_r H₁(r) across all ζ₂ ≥ 0. For "
                        "μ = 1/10 (f = 10/11), H₁² = 21 (H₁ ≈ 4.5826) at r_P² ≈ 0.7107 and r_Q² ≈ 1.1075, strictly "
                        "interleaved with λ₋ ≈ 0.6635 < r_P² < 10/11 < r_Q² < λ₊ ≈ 1.2456. Verified algebraically in "
                        "Lean 4 Theorems 8–11."
                    ),
                    "note_es": (
                        "Toda curva de amortiguamiento pasa por ambos puntos fijos (r_P, √(1 + 2/μ)) y "
                        "(r_Q, √(1 + 2/μ)), lo que fija a √(1 + 2/μ) como cota inferior estricta de max_r H₁(r) para "
                        "todo ζ₂ ≥ 0. Con μ = 1/10 (f = 10/11), H₁² = 21 (H₁ ≈ 4.5826) en r_P² ≈ 0.7107 y "
                        "r_Q² ≈ 1.1075, intercalados con λ₋ ≈ 0.6635 < r_P² < 10/11 < r_Q² < λ₊ ≈ 1.2456. Verificado "
                        "algebraicamente en los Teoremas 8–11 de Lean 4."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Because both zero damping and infinite damping blow up on opposite sides of the fixed points, "
                        "the peak primary response is minimized at an intermediate damping ratio near Den Hartog's "
                        "value ζ_opt = √[3 μ / (8 (1 + μ))] (for μ = 1/10, ζ_opt² = 3/88, ζ_opt ≈ 0.1846). Note the "
                        "precision of the theorem: √(1 + 2/μ) ≈ 4.5826 is a lower bound on the worst-case peak, not "
                        "a flat ceiling—at ζ_opt ≈ 0.1846 the peak sits slightly above √21 at 4.5902 (and 4.6452 at "
                        "ζ₂ = 0.20), whereas cutting ζ₂ to 0.02 pushes the twin peaks to 28.04 and raising ζ₂ to 2.0 "
                        "drives the locked peak to 41.97. Both an independent 2×2 complex impedance solver and a "
                        "4-state RK4 transient integration at ζ₂ = 0.20 match the rational formula within 5 × 10⁻³."
                    ),
                    "es": (
                        "Como tanto el amortiguamiento nulo como el infinito divergen en lados opuestos de los puntos "
                        "fijos, el pico primario se minimiza en un valor intermedio cercano al de Den Hartog "
                        "ζ_opt = √[3 μ / (8 (1 + μ))] (para μ = 1/10, ζ_opt² = 3/88, ζ_opt ≈ 0.1846). Nota la "
                        "precisión del resultado: √(1 + 2/μ) ≈ 4.5826 es una cota inferior del pico máximo y no un "
                        "techo plano —en ζ_opt ≈ 0.1846 el pico queda apenas sobre √21 en 4.5902 (y 4.6452 en "
                        "ζ₂ = 0.20), mientras bajar ζ₂ a 0.02 dispara los picos gemelos a 28.04 y subir ζ₂ a 2.0 "
                        "eleva el pico bloqueado a 41.97. Tanto el solucionador complejo 2×2 como la integración RK4 "
                        "de 4 estados en ζ₂ = 0.20 coinciden con la fórmula racional dentro de 5 × 10⁻³."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 2 · 2-DOF Den Hartog Absorber (μ = 1/10, f = 10/11) Across Damping Regimes (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla 2 · Absorbedor de Den Hartog 2-GDL (μ = 1/10, f = 10/11) por Régimen de Amortiguamiento (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Absorber damping ζ₂", "H₁ at r_P (0.8430)", "H₁ at r_lock (0.9535)", "H₁ at r_Q (1.0524)", "Peak H₁ on r ∈ [0.5, 1.5]", "Regime"],
                    "headers_es": ["Amortiguamiento ζ₂", "H₁ en r_P (0.8430)", "H₁ en r_lock (0.9535)", "H₁ en r_Q (1.0524)", "Pico H₁ en r ∈ [0.5, 1.5]", "Régimen"],
                    "rows": [
                        [("0.02 (near undamped)", "0.02 (casi sin fricción)"), ("4.5826", "4.5826"), ("1.0844", "1.0844"), ("4.5826", "4.5826"), ("28.04", "28.04"), ("Split twin spikes near λ₋, λ₊", "Picos gemelos cerca de λ₋, λ₊")],
                        [("0.1846 (ζ_opt = √(3/88))", "0.1846 (ζ_opt = √(3/88))"), ("4.5826", "4.5826"), ("4.0000", "4.0000"), ("4.5826", "4.5826"), ("4.59", "4.59"), ("Near fixed-point lower bound √21", "Cerca de la cota inferior √21")],
                        [("0.20 (RK4 cross-check)", "0.20 (cruce RK4)"), ("4.5826", "4.5826"), ("4.3128", "4.3128"), ("4.5826", "4.5826"), ("4.65", "4.65"), ("RK4 agrees within 5 × 10⁻³", "RK4 coincide dentro de 5 × 10⁻³")],
                        [("2.00 (overdamped lock)", "2.00 (bloqueo alto)"), ("4.5826", "4.5826"), ("41.9643", "41.9643"), ("4.5826", "4.5826"), ("41.97", "41.97"), ("Locked single-mass spike at 10/11", "Pico bloqueado en 10/11")],
                    ],
                },
            ],
        },
        {
            "id": "sec-scales",
            "short_en": "V · Cross-Scale Ledger",
            "short_es": "V · Escalas y Límites",
            "h2_en": "V. Across Scales: Bearings, Inerters, Acoustic Metamaterials, Nanoresonators & Complex Fluids",
            "h2_es": "V. Entre Escalas: Apoyos, Inerters, Metamateriales Acústicos, Nanoresonadores y Fluidos Complejos",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "The same rational tradeoffs recur where loss couples to inertia or radiation across orders "
                        "of magnitude in mass. In civil structures, lead-rubber bearings (Robinson 1982) shift a "
                        "structure's period above seismic forcing while balancing hysteresis against high-frequency "
                        "transmissibility, and mechanical network synthesis with inerters (Smith 2002; Lazar et al. "
                        "2014) tunes two-mode vibration suppression around fixed-point dynamics. In acoustics, "
                        "sub-wavelength resonator arrays (Fang et al. 2006; Romero-García et al. 2016; Yang & Sheng "
                        "2017) rely on matching viscothermal neck loss (Stinson 1991) to radiation leakage so waves "
                        "enter before dissipating."
                    ),
                    "es": (
                        "Los mismos compromisos racionales reaparecen cuando las pérdidas se acoplan a la inercia o "
                        "la radiación a través de órdenes de magnitud en masa. En estructuras civiles, los apoyos de "
                        "plomo-caucho (Robinson 1982) desplazan el periodo por encima del forzamiento equilibrando "
                        "histéresis y transmisibilidad rápida, y la síntesis de redes mecánicas con inerters (Smith "
                        "2002; Lazar et al. 2014) sintoniza la supresión modal alrededor de puntos fijos. En acústica, "
                        "los arreglos resonantes sub-longitud de onda (Fang et al. 2006; Romero-García et al. 2016; "
                        "Yang y Sheng 2017) igualan la pérdida viscotérmica (Stinson 1991) con la fuga radiativa para "
                        "que la onda entre antes de disiparse."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "At the opposite end of the mass ladder, precision physics pushes damping down to isolate "
                        "milligram torsional pendulums (Agafonova et al. 2026) and levitated nanomechanical "
                        "oscillators with ultrahigh quality factors (Dania et al. 2024), while optical microrheology "
                        "of complex fluids and polymer hydrogels tracks the frequency-dependent balance between "
                        "elastic storage and viscous loss moduli (Mason & Weitz 1995). In every one of those "
                        "domains, the algebraic sieves of this essay remain educational abstractions—not design codes, "
                        "not laboratory calibrations, and not clinical guidance—that expose when a monotonic "
                        "more-damping-is-better proxy breaks down."
                    ),
                    "es": (
                        "En el otro extremo de la escala de masas, la física de precisión reduce el amortiguamiento "
                        "para aislar péndulos de torsión de un miligramo (Agafonova et al. 2026) y osciladores "
                        "nanomecánicos levitados de factor de calidad ultraalto (Dania et al. 2024), mientras la "
                        "microrreología óptica de fluidos complejos e hidrogeles mide el balance dependiente de la "
                        "frecuencia entre módulo elástico y viscoso (Mason y Weitz 1995). En cada uno de estos "
                        "ámbitos, las cribas algebraicas de este ensayo son abstracciones educativas —no códigos de "
                        "diseño, calibraciones de laboratorio ni guía clínica— que muestran dónde falla la regla "
                        "monótona de más fricción es mejor."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Kelvin–Voigt vs. Skyhook Coupling",
            "label_es": "Nota al Margen 1 · Kelvin–Voigt vs. Skyhook",
            "en": (
                "The high-frequency damping penalty (∂T²/∂(ζ²) > 0 for r > √2) arises specifically because the "
                "Kelvin–Voigt dashpot connects to the moving base. An active skyhook damper referenced to an "
                "inertial frame removes (2 ζ r)² from the numerator."
            ),
            "es": (
                "La penalización por amortiguamiento en alta frecuencia (∂T²/∂(ζ²) > 0 para r > √2) ocurre "
                "porque el amortiguador Kelvin–Voigt se une a la base móvil. Un amortiguador skyhook activo "
                "referido a un marco inercial elimina (2 ζ r)² del numerador."
            ),
        },
        {
            "label_en": "Sidenote 2 · Sign Convention for Reflection Γ",
            "label_es": "Nota al Margen 2 · Convención de Signo para Γ",
            "en": (
                "With Γ = (γ_r − γ_i)/(γ_r + γ_i), γ_r > γ_i is overcoupled (Γ > 0), γ_i > γ_r is undercoupled "
                "(Γ < 0), and γ_i = γ_r is critical coupling (Γ = 0, A = 1). Both (9, 1) and (1, 9) share A = 9/25."
            ),
            "es": (
                "Con Γ = (γ_r − γ_i)/(γ_r + γ_i), γ_r > γ_i es sobreacoplado (Γ > 0), γ_i > γ_r es subacoplado "
                "(Γ < 0) y γ_i = γ_r es acoplamiento crítico (Γ = 0, A = 1). Tanto (9, 1) como (1, 9) dan A = 9/25."
            ),
        },
        {
            "label_en": "Sidenote 3 · Den Hartog ζ₂ Convention",
            "label_es": "Nota al Margen 3 · Convención de ζ₂ en Den Hartog",
            "en": (
                "We pin ζ₂ = c₂ / (2 m₂ ω₂) with ω₂ = f ω₁ and f = 1/(1 + μ), yielding ζ_opt = √[3μ/(8(1 + μ))]. "
                "Defining damping against ω₁ instead shifts ζ_opt by a factor of 1/(1 + μ)."
            ),
            "es": (
                "Fijamos ζ₂ = c₂ / (2 m₂ ω₂) con ω₂ = f ω₁ y f = 1/(1 + μ), lo que da ζ_opt = √[3μ/(8(1 + μ))]. "
                "Definir el amortiguamiento respecto a ω₁ desplaza ζ_opt por un factor 1/(1 + μ)."
            ),
        },
        {
            "label_en": "Sidenote 4 · Non-Design & Assumed Inputs (Derived, Not Measured)",
            "label_es": "Nota al Margen 4 · Límite No-Diseño y Entradas Supuestas (Derivado, No Medido)",
            "en": (
                "Dimensionless ratios (r ∈ [0.40, 3.50], ζ ∈ [0.10, 1.50], γ_i/γ_r ∈ [1/9, 9], ζ₂ ∈ [0.02, 2.00], "
                "μ = 0.1) and thresholds (T² ≤ 0.25, A ≥ 0.75) are illustrative model inputs (DERIVED, NOT MEASURED), "
                "not structural, seismic, acoustic, or clinical specifications."
            ),
            "es": (
                "Las razones adimensionales (r ∈ [0.40, 3.50], ζ ∈ [0.10, 1.50], γ_i/γ_r ∈ [1/9, 9], ζ₂ ∈ [0.02, 2.00], "
                "μ = 0.1) y los umbrales (T² ≤ 0.25, A ≥ 0.75) son entradas ilustrativas (DERIVADO, NO MEDIDO), no "
                "normas estructurales, sísmicas, acústicas ni clínicas."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES16-ROBINSON1982",
            "citation": "Robinson, W. H. — Lead-rubber hysteretic bearings suitable for protecting structures during earthquakes, Earthquake Engineering & Structural Dynamics 10(4), 593–604",
            "doi": "10.1002/eqe.4290100408",
            "year": 1982,
            "role_en": "Reference for lead-rubber hysteretic bearings in earthquake base isolation.",
            "role_es": "Referencia sobre apoyos histeréticos de plomo-caucho para aislamiento sísmico.",
        },
        {
            "id": "ES16-STINSON1991",
            "citation": "Stinson, M. R. — The propagation of plane sound waves in narrow and wide circular tubes, and generalization to uniform tubes of arbitrary cross-sectional shape, Journal of the Acoustical Society of America 89(2), 550–558",
            "doi": "10.1121/1.400379",
            "year": 1991,
            "role_en": "Reference for viscothermal acoustic wave propagation and loss in narrow tubes.",
            "role_es": "Referencia sobre propagación acústica y pérdida viscotérmica en tubos estrechos.",
        },
        {
            "id": "ES16-MASON1995",
            "citation": "Mason, T. G., & Weitz, D. A. — Optical Measurements of Frequency-Dependent Linear Viscoelastic Moduli of Complex Fluids, Physical Review Letters 74(7), 1250–1253",
            "doi": "10.1103/physrevlett.74.1250",
            "year": 1995,
            "role_en": "Reference on frequency-dependent linear viscoelastic storage and loss moduli in complex fluids.",
            "role_es": "Referencia sobre módulos viscoelásticos lineales dependientes de frecuencia en fluidos complejos.",
        },
        {
            "id": "ES16-SMITH2002",
            "citation": "Smith, M. C. — Synthesis of mechanical networks: the inerter, IEEE Transactions on Automatic Control 47(10), 1648–1662",
            "doi": "10.1109/tac.2002.803532",
            "year": 2002,
            "role_en": "Foundational mechanical network synthesis introducing the inerter element.",
            "role_es": "Síntesis fundacional de redes mecánicas que introduce el elemento inerter.",
        },
        {
            "id": "ES16-FANG2006",
            "citation": "Fang, N., Xi, D., Xu, J., Ambati, M., Srituravanich, W., Sun, C., & Zhang, X. — Ultrasonic metamaterials with negative modulus, Nature Materials 5(6), 452–456",
            "doi": "10.1038/nmat1644",
            "year": 2006,
            "role_en": "Reference on resonant sub-wavelength acoustic metamaterials with negative effective bulk modulus.",
            "role_es": "Referencia sobre metamateriales acústicos resonantes con módulo volumétrico efectivo negativo.",
        },
        {
            "id": "ES16-LAZAR2014",
            "citation": "Lazar, I. F., Neild, S. A., & Wagg, D. J. — Using an inerter-based device for structural vibration suppression, Earthquake Engineering & Structural Dynamics 43(8), 1129–1147",
            "doi": "10.1002/eqe.2390",
            "year": 2014,
            "role_en": "Reference on tuned inerter-based absorber devices for structural vibration suppression.",
            "role_es": "Referencia sobre absorbedores sintonizados basados en inerter para supresión de vibraciones.",
        },
        {
            "id": "ES16-ROMERO2016",
            "citation": "Romero-García, V., Theocharis, G., Richoux, O., Merkel, A., Tournat, V., & Pagneux, V. — Perfect and broadband acoustic absorption by critically coupled sub-wavelength resonators, Scientific Reports 6, 19519",
            "doi": "10.1038/srep19519",
            "year": 2016,
            "role_en": "Reference on critical coupling of sub-wavelength acoustic resonators for matched absorption.",
            "role_es": "Referencia sobre acoplamiento crítico en resonadores acústicos sub-longitud de onda.",
        },
        {
            "id": "ES16-YANG2017",
            "citation": "Yang, M., & Sheng, P. — Sound Absorption Structures: From Porous Media to Acoustic Metamaterials, Annual Review of Materials Research 47, 83–114",
            "doi": "10.1146/annurev-matsci-070616-124032",
            "year": 2017,
            "role_en": "Review of sound absorption physics from porous media to critically coupled metamaterials.",
            "role_es": "Revisión de física de absorción sonora desde medios porosos hasta metamateriales acoplados.",
        },
        {
            "id": "ES16-DANIA2024",
            "citation": "Dania, L., Bykov, D. S., Goschin, F., Teller, M., Kassid, A., & Northup, T. E. — Ultrahigh Quality Factor of a Levitated Nanomechanical Oscillator, Physical Review Letters 132(13), 133602",
            "doi": "10.1103/physrevlett.132.133602",
            "year": 2024,
            "role_en": "Reference on ultrahigh quality factors in isolated levitated nanomechanical oscillators.",
            "role_es": "Referencia sobre factores de calidad ultraaltos en osciladores nanomecánicos levitados.",
        },
        {
            "id": "ES16-AGAFONOVA2026",
            "citation": "Agafonova, S., et al. — One-milligram torsional pendulum toward experiments at the quantum-gravity interface, Communications Physics",
            "doi": "10.1038/s42005-026-02514-w",
            "year": 2026,
            "role_en": "Reference on low-damping milligram torsional pendulum isolation toward precision gravity tests.",
            "role_es": "Referencia sobre aislamiento de bajo amortiguamiento en péndulos de torsión de un miligramo.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_damping_resonance.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational "
        "transmissibility, critical-coupling and Den Hartog kernels, 2×2 complex impedance and RK4 ODE "
        "cross-checks, 12-theorem Lean 4 Prelude companion, and Python verifier were drafted with AI "
        "assistance and checked against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los núcleos "
        "racionales de transmisibilidad, acoplamiento crítico y Den Hartog, las comprobaciones complejas 2×2 "
        "y RK4, los 12 teoremas en Lean 4 Prelude y el verificador en Python se redactaron con apoyo de IA y "
        "DOIs en caché."
    ),
}
