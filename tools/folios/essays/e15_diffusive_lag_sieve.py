# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.15 · Diffusive Lag, Laminates & Reaction–Diffusion Sieves.

Pure-Python stdlib rational (fractions.Fraction) 1D parabolic time-lag kernel (t_L = L^2 / (6 D)),
exact closed-form two-layer composite laminate time lag, strict super-additivity excess, and
9:1 stored-inventory reversal asymmetry under unit activity drop (Delta p = 1), independent
activity-based Crank–Nicolson 1D finite-volume transient PDE solver with Rannacher startup damping,
steady reaction–diffusion Thiele penetration sieve (1 / cosh(phi) and tanh(phi) / phi) paired with
an independent 2nd-order ghost-point Thomas tridiagonal finite-difference solver, Lean 4 Prelude
audit harness, and bilingual (EN / es-MX) monograph data for Informatico.ai's Cross-Scale Essay
ES.15 (/essays/diffusive-lag-penetration-sieve/).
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

CODE = "ES.15"
SLUG = "diffusive-lag-penetration-sieve"
PLATE_SLUG = "essay15"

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
# 1. Rational 1D Parabolic Slab Time-Lag & Fourier Series Cross-Check
# ---------------------------------------------------------------------------

def fourier_cumulative_flux(fo: float, n_terms: int = 80) -> float:
    """Evaluate normalized 1D slab cumulative downstream flux Q(Fo) / (C_0 * L) via Fourier series.

    Boundary conditions: C(0, t) = C_0, C(L, t) = 0, initial condition C(x, 0) = 0, constant D > 0.
    """
    if not math.isfinite(fo) or fo < 0.0:
        raise ValueError("Fourier number Fo must be finite and non-negative")
    if n_terms < 1:
        raise ValueError("n_terms must be at least 1")
    if fo == 0.0:
        return 0.0
    pi2 = math.pi * math.pi
    series = 0.0
    for n in range(1, n_terms + 1):
        sign = -1.0 if (n % 2 == 1) else 1.0
        exponent = -(n * n) * pi2 * fo
        if exponent < -700.0:
            break
        series += (sign / (n * n)) * math.exp(exponent)
    return fo - (1.0 / 6.0) - (2.0 / pi2) * series


def evaluate_parabolic_slab(
    length: Fraction | int,
    diffusivity: Fraction | int = 1,
    ref_length: Fraction | int = 2,
    t_req: Fraction | int = Fraction(1, 4),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate 1D homogeneous Fickian slab time lag t_L = L^2 / (6 D) vs. linear thickness proxy.

    Assumes constant diffusivity D > 0, rigid slab of thickness L > 0, C(0, t) = C_0, C(L, t) = 0,
    and C(x, 0) = 0. Raises ValueError on non-positive inputs.
    """
    fl = Fraction(length)
    fd = Fraction(diffusivity)
    fl0 = Fraction(ref_length)
    freq = Fraction(t_req)
    if fl <= 0 or fd <= 0 or fl0 <= 0 or freq <= 0:
        raise ValueError("length, diffusivity, ref_length, and t_req must be strictly positive")

    t_ref = (fl0 * fl0) / (6 * fd)
    t_lag = (fl * fl) / (6 * fd)
    t_linear = (fl / fl0) * t_ref
    ratio_lin_to_lag = t_linear / t_lag  # Equals L_0 / L
    lag_fraction_of_ref = t_lag / t_ref  # Equals (L / L_0)^2

    if planted_defect:
        # Defective linear-scaling proxy assumes lag scales proportionally with thickness L / L_0
        reported_lag = t_linear
        lag_pass = t_linear >= freq
    else:
        reported_lag = t_lag
        lag_pass = t_lag >= freq

    return {
        "length": float(fl),
        "length_exact": f"{fl.numerator}/{fl.denominator}",
        "ref_length_exact": f"{fl0.numerator}/{fl0.denominator}",
        "t_ref": float(t_ref),
        "t_ref_exact": f"{t_ref.numerator}/{t_ref.denominator}",
        "t_lag": float(t_lag),
        "t_lag_exact": f"{t_lag.numerator}/{t_lag.denominator}",
        "t_linear": float(t_linear),
        "t_linear_exact": f"{t_linear.numerator}/{t_linear.denominator}",
        "reported_lag": float(reported_lag),
        "ratio_lin_to_lag": float(ratio_lin_to_lag),
        "ratio_lin_to_lag_exact": f"{ratio_lin_to_lag.numerator}/{ratio_lin_to_lag.denominator}",
        "lag_fraction_of_ref": float(lag_fraction_of_ref),
        "lag_fraction_of_ref_exact": f"{lag_fraction_of_ref.numerator}/{lag_fraction_of_ref.denominator}",
        "t_req": float(freq),
        "lag_pass": lag_pass,
        "fourier_at_lag": fourier_cumulative_flux(1.0 / 6.0),
        "fourier_at_half": fourier_cumulative_flux(0.5),
    }


# ---------------------------------------------------------------------------
# 2. Rational Two-Layer Composite Laminate Kernel & Crank–Nicolson PDE Solver
# ---------------------------------------------------------------------------

def evaluate_two_layer_laminate(
    r1: Fraction | int,
    c1: Fraction | int,
    r2: Fraction | int,
    c2: Fraction | int,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate 1D two-layer linear Fickian laminate under unit activity drop (Delta p = 1).

    Layer i has series resistance R_i = L_i / (D_i * S_i) > 0 and storage capacity C_i = L_i * S_i > 0,
    with continuous activity p = c / S across the interface, p(0) = 1, p(L) = 0, and p(x, 0) = 0.
    """
    fr1, fc1 = Fraction(r1), Fraction(c1)
    fr2, fc2 = Fraction(r2), Fraction(c2)
    if fr1 <= 0 or fc1 <= 0 or fr2 <= 0 or fc2 <= 0:
        raise ValueError("Layer resistances r1, r2 and capacities c1, c2 must be strictly positive")

    r_tot = fr1 + fr2
    j_inf = Fraction(1, 1) / r_tot
    t_l1 = (fr1 * fc1) / 6
    t_l2 = (fr2 * fc2) / 6
    t_naive_sum = t_l1 + t_l2
    coupling_excess = (fr1 * fr2 * (fc1 + fc2)) / (3 * r_tot)
    t_lag = (fr1 * fr1 * fc1 + 3 * fr1 * fr2 * (fc1 + fc2) + fr2 * fr2 * fc2) / (6 * r_tot)

    if t_lag != t_naive_sum + coupling_excess:
        raise RuntimeError("Internal two-layer laminate decomposition mismatch")

    p_interface = fr2 / r_tot
    m_eq = (fc1 * (fr1 + 2 * fr2) + fc2 * fr2) / (2 * r_tot)
    m_eq_reversed = (fc2 * (fr2 + 2 * fr1) + fc1 * fr1) / (2 * r_tot)
    m_diff = m_eq - m_eq_reversed
    expected_diff = (fc1 * fr2 - fc2 * fr1) / r_tot
    if m_diff != expected_diff:
        raise RuntimeError("Internal stored-mass asymmetry identity mismatch")
    m_ratio = m_eq / m_eq_reversed

    if planted_defect:
        # Defective proxy sums individual layer lags and assumes reversal leaves stored mass unchanged
        reported_lag = t_naive_sum
        reported_m_ratio = Fraction(1, 1)
    else:
        reported_lag = t_lag
        reported_m_ratio = m_ratio

    return {
        "r_tot": float(r_tot),
        "r_tot_exact": f"{r_tot.numerator}/{r_tot.denominator}",
        "j_inf": float(j_inf),
        "j_inf_exact": f"{j_inf.numerator}/{j_inf.denominator}",
        "p_interface": float(p_interface),
        "p_interface_exact": f"{p_interface.numerator}/{p_interface.denominator}",
        "t_l1_exact": f"{t_l1.numerator}/{t_l1.denominator}",
        "t_l2_exact": f"{t_l2.numerator}/{t_l2.denominator}",
        "t_naive_sum": float(t_naive_sum),
        "t_naive_sum_exact": f"{t_naive_sum.numerator}/{t_naive_sum.denominator}",
        "coupling_excess": float(coupling_excess),
        "coupling_excess_exact": f"{coupling_excess.numerator}/{coupling_excess.denominator}",
        "t_lag": float(t_lag),
        "t_lag_exact": f"{t_lag.numerator}/{t_lag.denominator}",
        "reported_lag": float(reported_lag),
        "m_eq": float(m_eq),
        "m_eq_exact": f"{m_eq.numerator}/{m_eq.denominator}",
        "m_eq_reversed": float(m_eq_reversed),
        "m_eq_reversed_exact": f"{m_eq_reversed.numerator}/{m_eq_reversed.denominator}",
        "m_diff_exact": f"{m_diff.numerator}/{m_diff.denominator}",
        "m_ratio": float(m_ratio),
        "m_ratio_exact": f"{m_ratio.numerator}/{m_ratio.denominator}",
        "reported_m_ratio": float(reported_m_ratio),
    }


def _solve_tridiagonal_thomas(
    lower: list[float],
    diag: list[float],
    upper: list[float],
    rhs: list[float],
) -> list[float]:
    """Solve an n x n strictly diagonally dominant tridiagonal system via the Thomas algorithm."""
    n = len(diag)
    if n == 0:
        return []
    c_star = [0.0] * n
    d_star = [0.0] * n

    denom = diag[0]
    if abs(denom) < 1e-18:
        raise ValueError("Zero pivot encountered in Thomas tridiagonal solver")
    c_star[0] = upper[0] / denom if n > 1 else 0.0
    d_star[0] = rhs[0] / denom

    for i in range(1, n):
        denom = diag[i] - lower[i] * c_star[i - 1]
        if abs(denom) < 1e-18:
            raise ValueError("Zero pivot encountered in Thomas tridiagonal solver")
        c_star[i] = upper[i] / denom if i < n - 1 else 0.0
        d_star[i] = (rhs[i] - lower[i] * d_star[i - 1]) / denom

    x = [0.0] * n
    x[n - 1] = d_star[n - 1]
    for i in range(n - 2, -1, -1):
        x[i] = d_star[i] - c_star[i] * x[i + 1]
    return x


def solve_laminate_crank_nicolson(
    r1: float,
    c1: float,
    r2: float,
    c2: float,
    n_per_layer: int = 32,
    t_end_mult: float = 14.0,
    dt: float = 0.05,
) -> dict[str, float]:
    """Independent 1D finite-volume transient PDE solver in chemical activity p(x, t).

    Solves S(x) dp/dt = d/dx (D(x) S(x) dp/dx) with p(0, t) = 1, p(L, t) = 0, p(x, 0) = 0,
    using exact harmonic face transmissibilities across the layer interface and 4 Rannacher
    Backward-Euler quarter-steps before Crank–Nicolson time stepping.
    """
    if not all(math.isfinite(v) and v > 0.0 for v in (r1, c1, r2, c2)):
        raise ValueError("r1, c1, r2, c2 must be finite and strictly positive")
    if n_per_layer < 4 or not math.isfinite(dt) or dt <= 0.0 or not math.isfinite(t_end_mult) or t_end_mult <= 0.0:
        raise ValueError("Invalid finite-volume grid or time-step parameters")

    n = 2 * n_per_layer
    cell_r = [r1 / n_per_layer] * n_per_layer + [r2 / n_per_layer] * n_per_layer
    cell_c = [c1 / n_per_layer] * n_per_layer + [c2 / n_per_layer] * n_per_layer

    # Face transmissibilities: face 0 is left boundary, face n is right boundary
    trans = [0.0] * (n + 1)
    trans[0] = 2.0 / cell_r[0]
    for i in range(1, n):
        trans[i] = 2.0 / (cell_r[i - 1] + cell_r[i])
    trans[n] = 2.0 / cell_r[n - 1]

    r_tot = r1 + r2
    t_lag_ref = (r1 * r1 * c1 + 3.0 * r1 * r2 * (c1 + c2) + r2 * r2 * c2) / (6.0 * r_tot)
    t_target = max(t_end_mult * t_lag_ref, 4.0)

    def _step(p_old: list[float], step_dt: float, theta: float) -> list[float]:
        lower = [0.0] * n
        diag = [0.0] * n
        upper = [0.0] * n
        rhs = [0.0] * n
        for i in range(n):
            tl = trans[i]
            tr = trans[i + 1]
            cap = cell_c[i] / step_dt
            diag[i] = cap + theta * (tl + tr)
            if i > 0:
                lower[i] = -theta * tl
            if i < n - 1:
                upper[i] = -theta * tr

            # Explicit side (1 - theta)
            p_l = 1.0 if i == 0 else p_old[i - 1]
            p_r = 0.0 if i == n - 1 else p_old[i + 1]
            flux_old = tl * (p_l - p_old[i]) + tr * (p_r - p_old[i])
            rhs[i] = cap * p_old[i] + (1.0 - theta) * flux_old
            if i == 0:
                rhs[i] += theta * tl * 1.0
        return _solve_tridiagonal_thomas(lower, diag, upper, rhs)

    p = [0.0] * n
    t_cur = 0.0
    q_cum = 0.0

    # 4 Rannacher Backward-Euler startup quarter-steps suppress step-IC Crank-Nicolson oscillations
    q_dt = dt * 0.25
    for _ in range(4):
        p = _step(p, q_dt, 1.0)
        j_out = trans[n] * p[n - 1]
        q_cum += q_dt * j_out
        t_cur += q_dt

    n_steps = max(1, int(math.ceil((t_target - t_cur) / dt)))
    j_prev = trans[n] * p[n - 1]
    for _ in range(n_steps):
        p = _step(p, dt, 0.5)
        j_new = trans[n] * p[n - 1]
        q_cum += 0.5 * dt * (j_prev + j_new)
        j_prev = j_new
        t_cur += dt

    t_lag_pde = t_cur - r_tot * q_cum
    m_eq_pde = sum(cell_c[i] * p[i] for i in range(n))
    j_end_pde = j_prev
    return {
        "t_end": t_cur,
        "q_cum": q_cum,
        "t_lag_pde": t_lag_pde,
        "m_eq_pde": m_eq_pde,
        "j_end_pde": j_end_pde,
    }


# ---------------------------------------------------------------------------
# 3. Reaction–Diffusion Thiele Penetration Sieve & Ghost-Point Thomas FD
# ---------------------------------------------------------------------------

def evaluate_thiele_sieve(
    phi: float,
    survival_floor: float = 0.10,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate steady 1D reaction–diffusion penetration C'' - phi^2 C = 0 on [0, 1].

    Boundary conditions: C(0) = 1, C'(1) = 0 (zero-flux inner wall).
    Back-wall survival f_wall = 1 / cosh(phi), effectiveness eta = tanh(phi) / phi.
    Unconditional 4th-order Taylor bound for cosh(phi) >= 1 + phi^2/2 + phi^4/24 yields
    f_wall(phi) <= 24 / (24 + 12*phi^2 + phi^4) for all phi >= 0.
    """
    fphi = float(phi)
    ffloor = float(survival_floor)
    if fphi < 0.0 or not math.isfinite(fphi):
        raise ValueError("Thiele modulus phi must be finite and non-negative")
    if not math.isfinite(ffloor) or ffloor <= 0.0 or ffloor > 1.0:
        raise ValueError("survival_floor must be finite and lie in (0, 1]")

    f_wall = 0.0 if fphi > 709.0 else 1.0 / math.cosh(fphi)
    if fphi == 0.0:
        eta = 1.0
    elif fphi < 1e-6:
        p2 = fphi * fphi
        eta = 1.0 - p2 / 3.0 + (2.0 * p2 * p2) / 15.0
    else:
        eta = math.tanh(fphi) / fphi

    if fphi > 1e70:
        p2 = math.inf
        f_wall_taylor_upper = 0.0
    else:
        p2 = fphi * fphi
        taylor_den = 24.0 + 12.0 * p2 + p2 * p2
        f_wall_taylor_upper = 24.0 / taylor_den

    if f_wall > f_wall_taylor_upper + 1e-15:
        raise RuntimeError("Internal Thiele Taylor upper bound violated")

    if planted_defect:
        # Defective zero-reaction proxy ignores first-order consumption (assumes phi = 0)
        reported_f_wall = 1.0
        reported_eta = 1.0
        reaches_back_wall = True
    else:
        reported_f_wall = f_wall
        reported_eta = eta
        reaches_back_wall = f_wall >= ffloor

    return {
        "phi": fphi,
        "damkohler": p2,
        "f_wall": f_wall,
        "eta": eta,
        "f_wall_taylor_upper": f_wall_taylor_upper,
        "reported_f_wall": reported_f_wall,
        "reported_eta": reported_eta,
        "survival_floor": ffloor,
        "reaches_back_wall": reaches_back_wall,
    }


def solve_thiele_thomas_fd(phi: float, n_intervals: int = 400) -> dict[str, float]:
    """Independent 2nd-order finite-difference solver for C'' - phi^2 C = 0 on [0, 1].

    Uses Dirichlet C_0 = 1 and a 2nd-order ghost-point Neumann boundary C_{N+1} = C_{N-1} at x = 1.
    """
    fphi = float(phi)
    if fphi < 0.0 or not math.isfinite(fphi):
        raise ValueError("Thiele modulus phi must be finite and non-negative")
    if n_intervals < 10:
        raise ValueError("n_intervals must be at least 10")

    h = 1.0 / n_intervals
    alpha = fphi * fphi * h * h
    # Unknowns are C_1, C_2, ..., C_N (N unknowns)
    n = n_intervals
    lower = [-1.0] * n
    diag = [2.0 + alpha] * n
    upper = [-1.0] * n
    rhs = [0.0] * n

    lower[0] = 0.0
    rhs[0] = 1.0  # Known C_0 = 1 moved to RHS
    # Ghost-point Neumann at i = N: (-C_{N-1} + (2 + alpha) C_N - C_{N+1}) = 0 with C_{N+1} = C_{N-1}
    lower[n - 1] = -2.0
    upper[n - 1] = 0.0

    sol = _solve_tridiagonal_thomas(lower, diag, upper, rhs)
    c_nodes = [1.0] + sol
    f_wall_fd = c_nodes[-1]
    # Composite trapezoidal rule for effectiveness factor eta = integral_0^1 C(x) dx
    eta_fd = h * (0.5 * c_nodes[0] + sum(c_nodes[1:-1]) + 0.5 * c_nodes[-1])
    return {
        "f_wall_fd": f_wall_fd,
        "eta_fd": eta_fd,
        "n_intervals": float(n_intervals),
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
    """Audit DiffusiveLagSieve.lean for zero imports, zero sorry/axiom, >= 11 theorems, and clean compile."""
    if not lean_path.is_file():
        raise FileNotFoundError(f"Missing Lean 4 companion: {lean_path}")
    raw = lean_path.read_text(encoding="utf-8")
    code = _strip_lean_comments(raw)
    if re.search(r"^\s*import\s+", code, flags=re.M):
        raise AssertionError("DiffusiveLagSieve.lean must have zero external imports (pure Prelude)")
    if re.search(r"\b(sorry|sorryAx|admit|axiom)\b", code):
        raise AssertionError("Forbidden sorry/sorryAx/admit/axiom found in DiffusiveLagSieve.lean")
    theorems = re.findall(r"\btheorem\s+(\w+)", code)
    if len(theorems) < 11:
        raise AssertionError(f"Expected >= 11 theorems in DiffusiveLagSieve.lean, found {len(theorems)}")

    lean_bin = shutil.which("lean")
    compiled = False
    lean_version = "unavailable"
    if lean_bin:
        t0 = time.perf_counter()
        ver = subprocess.run([lean_bin, "--version"], capture_output=True, text=True, encoding="utf-8", timeout=20)
        lean_version = (ver.stdout or ver.stderr).strip().splitlines()[0] if (ver.stdout or ver.stderr) else "unknown"
        with tempfile.TemporaryDirectory() as tmpdir:
            olean_out = Path(tmpdir) / "DiffusiveLagSieve.olean"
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
# 5. Bilingual Essay Data Dictionary (EN + es-MX, zero decimal commas in es-MX)
# ---------------------------------------------------------------------------

ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_diffusive_lag.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-18",
    "published": "2026-12-18",
    "instrument": {"kind": "diffusive_lag_sieve"},
    "instrument_kind": "diffusive_lag_sieve",
    "kicker_en": "Cross-Scale Essay · ES.15 · Movement V · Diffusive Lag, Laminates & Reaction Sieves",
    "kicker_es": "Ensayo entre Escalas · ES.15 · Movimiento V · Rezago Difusivo, Laminados y Cribas",
    "reading_time_en": "14 min read",
    "reading_time_es": "14 min de lectura",
    "seo": (
        "Diffusive Lag, Laminates & Reaction Sieves",
        "Why doubling a slab quadruples diffusive lag, reversing two layers flips stored mass nine-to-one, and reaction screening blocks open pores.",
        "Rezago Difusivo, Laminados y Cribas de Reacción",
        "Por qué duplicar una capa cuadruplica el rezago difusivo, invertir dos capas cambia la masa almacenada nueve a uno y la reacción frena poros abiertos.",
    ),
    "title_en": "Steady Resistance Is Not Arrival Time: Square-Length Lag, Two-Layer Storage Asymmetry, and Reaction–Diffusion Sieves",
    "title_es": "La Resistencia Estacionaria No Es Tiempo de Llegada: Rezago Cuadrático, Asimetría de Almacenamiento en Dos Capas y Cribas de Reacción–Difusión",
    "standfirst_en": (
        "Cut a uniform diffusive slab to half its thickness and arrival lag drops to one quarter, not one half. "
        "Stack a porous sponge against a tight skin, flip their order, and steady flux and time lag stay identical "
        "while steady stored mass shifts 9 to 1. Using rational algebra, Crank–Nicolson and Thomas PDE solvers, and "
        "11 Lean 4 Prelude theorems, this essay tracks when transient lag and first-order uptake override steady flow."
    ),
    "standfirst_es": (
        "Reduzca a la mitad el espesor de una placa difusiva uniforme y el rezago de llegada cae a un cuarto, no a "
        "la mitad. Apile una esponja porosa contra una piel densa, invierta su orden y el flujo estacionario y el "
        "rezago siguen idénticos mientras la masa almacenada cambia 9 a 1. Con álgebra racional, solucionadores EDP "
        "Crank–Nicolson y Thomas y 11 teoremas en Lean 4 Prelude, este ensayo examina cuándo el rezago transitorio "
        "y el consumo de primer orden dominan sobre el flujo estacionario."
    ),
    "card_dek_en": (
        "Parabolic L²/(6D) time lag, super-additive two-layer composite lag with 9:1 stored-mass reversal, and "
        "reaction–diffusion 1/cosh(φ) screening checked in Python PDE solvers and 11 Lean 4 Prelude theorems."
    ),
    "card_dek_es": (
        "Rezago parabólico L²/(6D), rezago compuesto superaditivo en dos capas con inversión 9:1 de masa almacenada y "
        "cribado de reacción–difusión 1/cosh(φ), revisados en Python y en 11 teoremas en Lean 4 Prelude."
    ),
    "plate_caption_en": (
        "Plate ES.15 (zero-text Okabe–Ito diptych). Left: parabolic L²/(6D) time-lag curve compared against a linear "
        "thickness proxy, showing 4× growth on doubling and 2× overprediction on halving. Right top: steady activity "
        "trapezoids for a two-layer sponge–barrier laminate showing identical resistance and lag yet a 9:1 stored-mass "
        "flip on reversal. Right bottom: steady reaction–diffusion back-wall survival 1/cosh(φ) below its 4th-order "
        "Taylor upper bound 24/(24 + 12φ² + φ⁴)."
    ),
    "plate_caption_es": (
        "Lámina ES.15 (díptico Okabe–Ito sin texto). Izquierda: curva parabólica de rezago L²/(6D) comparada con una "
        "aproximación lineal en espesor, mostrando crecimiento 4× al duplicar y sobreestimación 2× al reducir a la mitad. "
        "Derecha arriba: trapecios de actividad estacionaria en un laminado esponja–barrera con resistencia y rezago "
        "idénticos pero cambio 9:1 en masa almacenada al invertirlo. Derecha abajo: supervivencia 1/cosh(φ) debajo de su "
        "cota racional de Taylor de cuarto orden 24/(24 + 12φ² + φ⁴)."
    ),
    "predict": {
        "question_en": (
            "Before scrolling: two flat linear barriers—a porous sponge (resistance 1, capacity 9) and a tight skin "
            "(resistance 9, capacity 1)—are stacked in series. If you flip their order so the tight skin faces the "
            "incoming source first, what happens to steady flux, arrival time lag, and steady stored mass?"
        ),
        "question_es": (
            "Antes de bajar: dos barreras lineales planas —una esponja porosa (resistencia 1, capacidad 9) y una piel "
            "densa (resistencia 9, capacidad 1)— se apilan en serie. Si invierte su orden para que la piel densa reciba "
            "primero la fuente, ¿qué ocurre con el flujo estacionario, el rezago de llegada y la masa almacenada?"
        ),
        "choices": [
            {
                "id": "a",
                "en": "Flux and lag stay identical (1/10 and 6), while stored mass drops 9 to 1 (from 9 to 1).",
                "es": "Flujo y rezago siguen iguales (1/10 y 6), mientras la masa almacenada cae 9 a 1 (de 9 a 1).",
            },
            {
                "id": "b",
                "en": "Putting the tight skin first cuts steady flux in half and doubles the arrival time lag.",
                "es": "Poner la piel densa al frente reduce a la mitad el flujo estacionario y duplica el rezago.",
            },
            {
                "id": "c",
                "en": "Reversing a linear laminate leaves steady flux, time lag, and stored mass unchanged.",
                "es": "Invertir un laminado lineal deja sin cambio el flujo estacionario, el rezago y la masa almacenada.",
            },
        ],
        "answer": "a",
        "explain_en": (
            "In this 1D linear laminate model, total resistance R₁ + R₂ = 10 and the composite time lag "
            "t_L = 6 are symmetric under layer reversal. Steady stored mass is not: placing the sponge upstream "
            "holds it near unit source activity (M_eq = 9), whereas placing the tight skin first drops activity "
            "across the front face and leaves the sponge nearly drained (M_eq = 1)."
        ),
        "explain_es": (
            "En este modelo lineal 1D, la resistencia total R₁ + R₂ = 10 y el rezago compuesto t_L = 6 son "
            "simétricos al invertir capas. La masa almacenada no lo es: poner la esponja aguas arriba la mantiene "
            "cerca de actividad unitaria (M_eq = 9), mientras poner la piel densa primero hace caer la actividad "
            "en la cara frontal y deja la esponja casi vacía (M_eq = 1)."
        ),
    },
    "sections": [
        {
            "id": "why-steady-flow-misses-arrival-time",
            "h2_en": "I · Why Open Paths and Steady Resistance Still Miss Transient Arrival",
            "h2_es": "I · Por Qué las Rutas Abiertas y la Resistencia Estacionaria Omiten la Llegada Transitoria",
            "short_en": "I · Lag & Scaling",
            "short_es": "I · Rezago y Escala",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Essay ES.13 asked whether an object fits through a winding chamber without collision. Essay ES.14 "
                        "asked how much steady flux crosses a connected pore network once paths stay open. This essay asks "
                        "the third Movement V question: how long does a pulse of salt, pore pressure, moisture, or reactive "
                        "solute take to cross a slab, and does it survive to reach the far wall? This page is a mathematical "
                        "and physical explanation, not a concrete-cover code, slope-warning method, building-envelope "
                        "specification, or clinical dosing tool; none of its dimensionless numbers may be used on a real "
                        "structure or patient."
                    ),
                    "es": (
                        "El ensayo ES.13 preguntó si un cuerpo cabe por una cámara curva sin chocar. El ensayo ES.14 "
                        "preguntó cuánto flujo estacionario cruza una red porosa conectada. Este ensayo formula la tercera "
                        "pregunta del Movimiento V: ¿cuánto tarda un pulso de sal, presión de poro, humedad o soluto reactivo "
                        "en cruzar una capa, y logra sobrevivir hasta la pared lejana? Esta página es una explicación "
                        "matemática y física, no una norma de recubrimiento de concreto, método de alerta de laderas, "
                        "especificación de muros ni herramienta clínica; ninguno de sus números adimensionales debe usarse "
                        "en una estructura real o en un paciente."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In plain words",
                    "kicker_es": "En palabras simples",
                    "paras": [
                        (
                            "In plain words: steady flow tells you how fast water drips after a pipe is full. It does not "
                            "tell you how long the first drop takes to cross a dry wall. Diffusion spreads by random steps, "
                            "not straight marching. Doubling a slab's thickness doubles the distance and also doubles the "
                            "internal volume that must fill up. Together, those two factors multiply arrival lag by four.",
                            "En palabras simples: el flujo estacionario dice qué tan rápido gotea el agua cuando el tubo ya "
                            "está lleno. No dice cuánto tarda la primera gota en cruzar un muro seco. La difusión avanza por "
                            "pasos aleatorios, no en línea recta. Duplicar el espesor duplica la distancia y también duplica "
                            "el volumen interno que debe llenarse. Juntos, esos dos factores multiplican el rezago por cuatro.",
                        ),
                        (
                            "Cutting a barrier in half reverses that arithmetic harshly. Half the thickness leaves one "
                            "quarter of the diffusive lag, not one half. A linear rule of thumb overestimates the remaining "
                            "delay by a factor of two. Worse still, two stacked layers can share one steady resistance and "
                            "one arrival lag in both orders while holding nine times more stored substance when flipped.",
                            "Partir una barrera a la mitad invierte esa aritmética con dureza. La mitad del espesor deja un "
                            "cuarto del rezago difusivo, no la mitad. Una regla lineal sobreestima la demora restante por un "
                            "factor de dos. Más aún, dos capas apiladas pueden compartir resistencia y rezago en ambos órdenes "
                            "mientras retienen nueve veces más sustancia almacenada al voltearse.",
                        ),
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Consider a flat, rigid 1D Fickian slab of thickness L and constant diffusivity D, held at concentration "
                        "C₀ on its front face (x = 0), zero concentration on its back face (x = L), and empty at t = 0. "
                        "Once transients fade, cumulative downstream outflow Q(t) approaches a straight line whose horizontal "
                        "intercept is the textbook diffusive time lag t_L = L² / (6 D). That quadratic L² dependence drives "
                        "every scaling trap in this essay: for reference thickness L₀ = 2 and D = 1 (t_L = 2/3), halving to "
                        "L = 1 drops t_L to 1/6 (one quarter of reference), while a linear thickness proxy predicts 1/3 — a "
                        "2× overprediction for this canonical slab. Quartering to L = 1/2 drops t_L to 1/24 (4× linear "
                        "overprediction), whereas doubling to L = 4 raises t_L to 8/3 (2× linear underprediction)."
                    ),
                    "es": (
                        "Considere una placa fickiana 1D rígida de espesor L y difusividad constante D, con concentración "
                        "C₀ en la cara frontal (x = 0), concentración cero en la cara trasera (x = L) y vacía en t = 0. "
                        "Al disiparse el transitorio, el flujo acumulado de salida Q(t) tiende a una recta cuyo corte "
                        "horizontal es el rezago difusivo clásico t_L = L² / (6 D). Esa dependencia cuadrática en L² "
                        "produce cada trampa de escala de este ensayo: para espesor de referencia L₀ = 2 y D = 1 (t_L = 2/3), "
                        "bajar a L = 1 recorta t_L a 1/6 (un cuarto de la referencia), mientras una regla lineal predice "
                        "1/3 —una sobreestimación de 2× para esta placa canónica. Bajar a L = 1/2 reduce t_L a 1/24 "
                        "(sobreestimación lineal de 4×), mientras duplicar a L = 4 eleva t_L a 8/3 (subestimación de 2×)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "1D Parabolic Slab Time Lag & Fourier Cumulative Outflow",
                    "label_es": "Rezago Parabólico en Placa 1D y Flujo Acumulado de Fourier",
                    "formula": "t_L = L² / (6 D)   |   Q(Fo) / (C₀ L) = Fo − 1/6 − (2/π²) Σ_{n=1}^∞ ((−1)^n / n²) exp(−n² π² Fo),   Fo = D t / L²",
                    "note_en": (
                        "Assumed 1D model (DERIVED, NOT MEASURED): constant D, rigid slab, zero advection, step front C₀, "
                        "zero sink. At Fo = 1/6, the asymptote Fo − 1/6 equals zero while the full series yields Q/(C₀L) ≈ 0.0390; "
                        "by Fo = 1/2, the series tail falls below 0.0015 and Q/(C₀L) ≈ 0.3348."
                    ),
                    "note_es": (
                        "Modelo 1D supuesto (DERIVADO, NO MEDIDO): D constante, placa rígida, sin advección, escalón C₀ y "
                        "sumidero cero. En Fo = 1/6, la asíntota Fo − 1/6 vale cero mientras la serie completa da Q/(C₀L) ≈ 0.0390; "
                        "en Fo = 1/2, la cola de la serie cae bajo 0.0015 y Q/(C₀L) ≈ 0.3348."
                    ),
                },
            ],
        },
        {
            "id": "two-layer-laminate-and-storage-asymmetry",
            "h2_en": "II · Two-Layer Laminates: Super-Additive Lag and the 9-to-1 Inventory Flip",
            "h2_es": "II · Laminados de Dos Capas: Rezago Superaditivo e Inversión 9 a 1 de Inventario",
            "short_en": "II · Two-Layer Flip",
            "short_es": "II · Dos Capas",
            "blocks": [
                {
                    "type": "analogy",
                    "kicker_en": "Tactile analogy · Wet sponge and waxed parchment",
                    "kicker_es": "Analogía táctil · Esponja húmeda y papel encerado",
                    "title_en": "Same drip rate and same arrival delay, nine times the trapped water",
                    "title_es": "Mismo goteo y misma demora de llegada, nueve veces más agua atrapada",
                    "paras": [
                        (
                            "Press a thick kitchen sponge against a thin sheet of waxed parchment and hold water at one side "
                            "while keeping the far side dry. In steady dripping, the water crosses both layers in series, so "
                            "total flow resistance is the same whichever side faces the water. Put the sponge on the wet side "
                            "first, and the parchment holds pressure behind it: the whole sponge fills almost to the brim. "
                            "Flip the stack so the waxed parchment faces the water first, and pressure drops across the thin "
                            "skin before reaching the sponge, leaving the sponge nearly drained while the steady drip rate "
                            "and first-arrival lag remain identical.",
                            "Junta una esponja gruesa de cocina con una hoja delgada de papel encerado y mantén agua de un "
                            "lado mientras el otro permanece seco. En goteo estacionario, el agua cruza ambas capas en serie, "
                            "así que la resistencia total es la misma sin importar qué cara toque el agua. Si pones la esponja "
                            "del lado húmedo, el papel encerado retiene la presión detrás: toda la esponja se llena casi al "
                            "borde. Si volteas el par para que el papel encerado reciba el agua primero, la presión cae en "
                            "la piel frontal y la esponja queda casi vacía, aunque el goteo estacionario y el rezago de llegada "
                            "sigan idénticos.",
                        ),
                        (
                            "Where the picture stops: a real kitchen sponge swells, traps air bubbles, and wicks water by "
                            "capillary suction. The 1D laminate equations below assume rigid solid matrices, linear Henry "
                            "partitioning, continuous chemical activity at the interface, constant diffusivity inside each "
                            "layer, and zero convective flow.",
                            "Dónde se detiene la imagen: una esponja real se hincha, atrapa burbujas y absorbe agua por "
                            "succión capilar. Las ecuaciones 1D de laminado suponen matrices rígidas, partición lineal de Henry, "
                            "actividad química continua en la interfaz, difusividad constante en cada capa y cero flujo convectivo.",
                        ),
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "Let Layer 1 have thickness L₁, diffusivity D₁, and linear partition coefficient S₁, giving series "
                        "resistance R₁ = L₁ / (D₁ S₁) > 0 and storage capacity C₁ = L₁ S₁ > 0; similarly R₂, C₂ > 0 for Layer 2. "
                        "Under normalized unit boundary activity drop Δp = 1 (upstream p(0) = 1, downstream p(L) = 0, continuous "
                        "activity p = c / S and flux J = −D S ∂p/∂x across the interface), integrating the 1D conservation law "
                        "against cumulative resistance r(x) yields the textbook Frisch–laminate integral t_L = ∫₀^L r(x) c_eq(x) dx "
                        "(here Δp = 1; for general Δp, divide by Δp). Evaluating that integral in closed form yields two "
                        "surprising algebraic results that belong to this 1D linear model rather than any single cited paper."
                    ),
                    "es": (
                        "Sea la Capa 1 de espesor L₁, difusividad D₁ y coeficiente lineal de partición S₁, con resistencia en "
                        "serie R₁ = L₁ / (D₁ S₁) > 0 y capacidad de almacenamiento C₁ = L₁ S₁ > 0; de modo análogo R₂, C₂ > 0 "
                        "para la Capa 2. Bajo una caída unitaria normalizada de actividad Δp = 1 (p(0) = 1 aguas arriba, "
                        "p(L) = 0 aguas abajo, actividad continua p = c / S y flujo J = −D S ∂p/∂x en la interfaz), integrar "
                        "la ley de conservación 1D frente a la resistencia acumulada r(x) produce la integral clásica de "
                        "Frisch t_L = ∫₀^L r(x) c_eq(x) dx (con Δp = 1; en general se divide entre Δp). Evaluarla en forma "
                        "cerrada da dos resultados algebraicos propios de este modelo lineal 1D y no atribuidos a un solo "
                        "artículo citado."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Two-Layer Super-Additive Time Lag & Stored-Mass Reversal Identity (Δp = 1)",
                    "label_es": "Rezago Superaditivo en Dos Capas e Identidad de Inversión de Masa Almacenada (Δp = 1)",
                    "formula": "t_L(1,2) = t_L1 + t_L2 + R₁ R₂ (C₁ + C₂) / [3 (R₁ + R₂)] = t_L(2,1)   |   M_eq(1→2) − M_eq(2→1) = (C₁ R₂ − C₂ R₁) / (R₁ + R₂)",
                    "note_en": (
                        "Here t_L1 = R₁ C₁ / 6 and t_L2 = R₂ C₂ / 6. Because R₁, R₂, C₁, C₂ > 0, the coupling term "
                        "R₁ R₂ (C₁ + C₂) / [3 (R₁ + R₂)] is strictly positive and symmetric under 1 ↔ 2, while "
                        "M_eq(1→2) = [C₁ (R₁ + 2 R₂) + C₂ R₂] / [2 (R₁ + R₂)] flips when C₁ R₂ ≠ C₂ R₁."
                    ),
                    "note_es": (
                        "Aquí t_L1 = R₁ C₁ / 6 y t_L2 = R₂ C₂ / 6. Como R₁, R₂, C₁, C₂ > 0, el término de acoplamiento "
                        "R₁ R₂ (C₁ + C₂) / [3 (R₁ + R₂)] es estrictamente positivo y simétrico bajo 1 ↔ 2, mientras "
                        "M_eq(1→2) = [C₁ (R₁ + 2 R₂) + C₂ R₂] / [2 (R₁ + R₂)] cambia cuando C₁ R₂ ≠ C₂ R₁."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Plug in the canonical sponge–barrier witness (R₁, C₁) = (1, 9) and (R₂, C₂) = (9, 1). Each single "
                        "layer has lag 3/2, so a naive sum predicts 3. The coupled laminate lag is 6 — double the sum of "
                        "individual lags — in both orientations, with steady resistance R_tot = 10 and steady flux J_∞ = 1/10. "
                        "Yet steady stored mass flips from M_eq = 9 (sponge upstream) to M_eq = 1 (barrier upstream), a 9:1 "
                        "inventory contrast. An independent Crank–Nicolson finite-volume solver stepping S ∂p/∂t = ∂/∂x(D S ∂p/∂x) "
                        "in activity p with Rannacher startup damping matches both t_L = 6 and M_eq = 9 versus 1 directly from "
                        "the transient PDE."
                    ),
                    "es": (
                        "Evalúe el testigo canónico esponja–barrera (R₁, C₁) = (1, 9) y (R₂, C₂) = (9, 1). Cada capa por "
                        "separado tiene rezago 3/2, así que la suma ingenua predice 3. El rezago acoplado es 6 —el doble "
                        "de la suma individual— en ambas orientaciones, con resistencia total R_tot = 10 y flujo estacionario "
                        "J_∞ = 1/10. Sin embargo, la masa almacenada estacionaria cambia de M_eq = 9 (esponja aguas arriba) "
                        "a M_eq = 1 (barrera aguas arriba), un contraste de inventario de 9:1. Un solucionador independiente "
                        "de volúmenes finitos Crank–Nicolson en actividad p con amortiguación inicial de Rannacher reproduce "
                        "tanto t_L = 6 como M_eq = 9 frente a 1 directamente desde la EDP transitoria."
                    ),
                },
            ],
        },
        {
            "id": "thiele-reaction-diffusion-sieve",
            "h2_en": "III · Reaction–Diffusion Screening & Interactive Sieve Observatory",
            "h2_es": "III · Cribado de Reacción–Difusión y Observatorio Interactivo",
            "short_en": "III · Thiele Sieve",
            "short_es": "III · Criba Thiele",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Even when a pore network stays completely open and steady conductance is high, a diffusing solute that "
                        "undergoes first-order binding, decay, or biological consumption at rate k faces a second race: "
                        "crossing thickness L before uptake clears it out. In steady 1D reaction–diffusion "
                        "(D d²C/dx² − k C = 0 on [0, L] with C(0) = C₀ and zero-flux inner boundary C'(L) = 0), the "
                        "dimensionless Thiele modulus φ = L √(k / D) (whose square Da = φ² = k L² / D compares diffusion "
                        "time to reaction time) governs the entire concentration profile C(x)/C₀ = cosh(φ(1 − x/L)) / cosh(φ)."
                    ),
                    "es": (
                        "Incluso cuando una red porosa permanece abierta de extremo a extremo y la conductancia estacionaria "
                        "es alta, un soluto en difusión sujeto a unión, decaimiento o consumo de primer orden a tasa k enfrenta "
                        "una segunda carrera: cruzar el espesor L antes de agotarse. En reacción–difusión estacionaria 1D "
                        "(D d²C/dx² − k C = 0 en [0, L] con C(0) = C₀ y pared interna sin flujo C'(L) = 0), el módulo "
                        "adimensional de Thiele φ = L √(k / D) (cuyo cuadrado Da = φ² = k L² / D compara el tiempo de "
                        "difusión con el de reacción) fija el perfil completo C(x)/C₀ = cosh(φ(1 − x/L)) / cosh(φ)."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Steady 1D Thiele Survival, Effectiveness & 4th-Order Taylor Upper Bound",
                    "label_es": "Supervivencia 1D de Thiele, Efectividad y Cota Superior de Taylor de 4.º Orden",
                    "formula": "f_wall(φ) = 1 / cosh(φ) ≤ 24 / (24 + 12 φ² + φ⁴)   |   η(φ) = tanh(φ) / φ   (φ = L √(k/D) ≥ 0)",
                    "note_en": (
                        "The rational upper bound follows from truncating the positive-term Taylor series "
                        "cosh(φ) ≥ 1 + φ²/2 + φ⁴/24 for all φ ≥ 0 (equality holds at φ = 0). At φ = 4, f_wall(4) ≈ 0.0366 "
                        "and the rational bound 24/472 = 3/59 ≈ 0.0508 sits well below an illustrative 0.10 back-wall floor."
                    ),
                    "note_es": (
                        "La cota superior racional surge al truncar la serie de Taylor de términos positivos "
                        "cosh(φ) ≥ 1 + φ²/2 + φ⁴/24 para todo φ ≥ 0 (con igualdad en φ = 0). En φ = 4, f_wall(4) ≈ 0.0366 "
                        "y la cota racional 24/472 = 3/59 ≈ 0.0508 queda muy por debajo de un piso ilustrativo de 0.10."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Worked Reference Table · Rational Slab, Laminate & Thiele Sieve Witnesses (DERIVED, NOT MEASURED)",
                    "caption_es": "Tabla de Referencia · Testigos Racionales de Placa, Laminado y Criba de Thiele (DERIVADO, NO MEDIDO)",
                    "headers_en": ["Witness Regime", "Model Inputs", "Closed-Form Value", "Naive Proxy", "Sieve Status"],
                    "headers_es": ["Régimen Testigo", "Entradas del Modelo", "Valor Cerrado", "Proxy Ingenuo", "Estado Criba"],
                    "rows": [
                        [
                            ("Reference slab", "Placa de referencia"),
                            "L = 2, D = 1",
                            "t_L = 2/3 (0.667)",
                            "t_lin = 2/3 (1.00×)",
                            ("PARABOLIC_PASS", "PASA PARABÓLICO"),
                        ],
                        [
                            ("Half-thickness slab", "Placa a medio espesor"),
                            "L = 1, D = 1",
                            "t_L = 1/6 (0.167)",
                            ("t_lin = 1/3 (2.00× high)", "t_lin = 1/3 (2.00× alto)"),
                            ("THIN_COVER_BREACH", "BRECHA ESPESOR"),
                        ],
                        [
                            ("Quarter-thickness slab", "Placa a cuarto espesor"),
                            "L = 1/2, D = 1",
                            "t_L = 1/24 (0.042)",
                            ("t_lin = 1/6 (4.00× high)", "t_lin = 1/6 (4.00× alto)"),
                            ("THIN_COVER_BREACH", "BRECHA ESPESOR"),
                        ],
                        [
                            ("Double-thickness slab", "Placa a doble espesor"),
                            "L = 4, D = 1",
                            "t_L = 8/3 (2.667)",
                            ("t_lin = 4/3 (0.50× low)", "t_lin = 4/3 (0.50× bajo)"),
                            ("PARABOLIC_PASS", "PASA PARABÓLICO"),
                        ],
                        [
                            ("Barrier → Sponge", "Barrera → Esponja"),
                            "R = (9, 1), C = (1, 9)",
                            "t_L = 6, M_eq = 1",
                            ("t_sum = 3 (0.50× low)", "t_sum = 3 (0.50× bajo)"),
                            ("COUPLING_LAG_EXCESS", "EXCESO ACOPLADO"),
                        ],
                        [
                            ("Sponge → Barrier", "Esponja → Barrera"),
                            "R = (1, 9), C = (9, 1)",
                            "t_L = 6, M_eq = 9",
                            "M_flip = 9:1",
                            ("STORAGE_ASYMMETRY", "ASIMETRÍA INVENTARIO"),
                        ],
                        [
                            ("Thiele screening", "Cribado de Thiele"),
                            "φ = 4 (Da = 16)",
                            "f_wall = 0.0366 (≤ 3/59)",
                            "f_no_rxn = 1.000",
                            ("REACTION_SCREENED", "FRENADO REACCIÓN"),
                        ],
                    ],
                },
            ],
        },
        {
            "id": "cross-scale-primary-literature",
            "h2_en": "IV · Cross-Scale Literature: Capillaries, Concrete, Slopes, Hydrogels, and Biofilms",
            "h2_es": "IV · Literatura entre Escalas: Capilares, Concreto, Laderas, Hidrogeles y Biopelículas",
            "short_en": "IV · Cross-Scale",
            "short_es": "IV · Entre Escalas",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Across porous media and soft matter, square-root-of-time penetration (x² ∝ t) and diffusion–reaction "
                        "length scales recur under distinct physical mechanisms that must be kept separate. In capillary imbibition "
                        "(viscous drag balanced by meniscus tension rather than Fickian concentration gradients), Lucas (1918, "
                        "DOI 10.1007/bf01461107) and Washburn (1921, DOI 10.1103/physrev.17.273) formulated the classic time law "
                        "of capillary rise. In fluid-saturated elastic porous media, Biot (1941, DOI 10.1063/1.1712886) developed "
                        "three-dimensional consolidation theory, Rice and Cleary (1976, DOI 10.1029/rg014i002p00227) derived basic "
                        "stress-diffusion solutions for compressible constituents, and Iverson (2000, DOI 10.1029/2000wr900090) "
                        "analyzed landslide triggering by rainfall infiltration and pore-pressure diffusion."
                    ),
                    "es": (
                        "En medios porosos y materia blanda, la penetración con raíz cuadrada del tiempo (x² ∝ t) y las escalas "
                        "de difusión–reacción reaparecen bajo mecanismos físicos distintos que deben mantenerse separados. En "
                        "imbibición capilar (arrastre viscoso equilibrado por tensión de menisco, no gradientes fickianos), "
                        "Lucas (1918, DOI 10.1007/bf01461107) y Washburn (1921, DOI 10.1103/physrev.17.273) formularon la ley "
                        "temporal clásica del ascenso capilar. En medios porosos elásticos saturados, Biot (1941, "
                        "DOI 10.1063/1.1712886) desarrolló la teoría tridimensional de consolidación, Rice y Cleary (1976, "
                        "DOI 10.1029/rg014i002p00227) obtuvieron soluciones básicas de difusión de esfuerzos para constituyentes "
                        "compresibles, e Iverson (2000, DOI 10.1029/2000wr900090) analizó el disparo de deslizamientos por "
                        "infiltración de lluvia y difusión de presión de poro."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "In reinforced concrete durability research, Collepardi et al. (1972, DOI 10.1111/j.1151-2916.1972.tb13424.x) "
                        "measured chloride-ion penetration into cement pastes and concretes. Crucially, Tang Luping and Gulikers "
                        "(2007, DOI 10.1016/j.cemconres.2007.01.006) examined the mathematics of a time-dependent apparent chloride "
                        "diffusion coefficient, showing why a constant-D error-function fit can misread aging concrete whose "
                        "diffusivity changes over time. That caveat marks an explicit limit of the constant-D textbook slab "
                        "studied in Sections I and II."
                    ),
                    "es": (
                        "En investigación sobre durabilidad del concreto armado, Collepardi et al. (1972, "
                        "DOI 10.1111/j.1151-2916.1972.tb13424.x) midieron la penetración de iones cloruro en pastas de cemento "
                        "y concretos. De forma clave, Tang Luping y Gulikers (2007, DOI 10.1016/j.cemconres.2007.01.006) "
                        "analizaron la matemática del coeficiente aparente de difusión dependiente del tiempo, mostrando por qué "
                        "un ajuste con D constante puede malinterpretar concretos que envejecen. Esa advertencia fija un límite "
                        "explícito de la placa ideal con D constante estudiada en las Secciones I y II."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "At the micrometer and nanometer scales, soft-matter barriers couple steric obstruction with reaction "
                        "or clearance timescales. Amsden (1999, DOI 10.1021/ma980922a) formulated an obstruction-scaling model "
                        "for diffusion in homogeneous hydrogels. Stewart (2003, DOI 10.1128/jb.185.5.1485-1491.2003) reviewed "
                        "diffusion in biofilms, highlighting how reaction–diffusion competition limits solute penetration into "
                        "microbial layers. In mucosal delivery research, Lai et al. (2009, DOI 10.1016/j.addr.2008.11.002) "
                        "reviewed mucus-penetrating nanoparticles for drug and gene delivery across mucosal barriers. Across "
                        "civil covers, soils, gels, and biological layers, steady conductance by itself cannot settle whether a "
                        "front arrives in time or decays before reaching the back boundary."
                    ),
                    "es": (
                        "A escalas micrométrica y nanométrica, las barreras de materia blanda acoplan obstrucción estérica con "
                        "tiempos de reacción o depuración. Amsden (1999, DOI 10.1021/ma980922a) formuló un modelo de escala "
                        "por obstrucción para difusión en hidrogeles homogéneos. Stewart (2003, "
                        "DOI 10.1128/jb.185.5.1485-1491.2003) revisó la difusión en biopelículas, señalando cómo la competencia "
                        "reacción–difusión limita la penetración de solutos en capas microbianas. En entrega mucosal, Lai et al. "
                        "(2009, DOI 10.1016/j.addr.2008.11.002) revisaron nanopartículas capaces de atravesar barreras de moco. "
                        "Entre recubrimientos civiles, suelos, geles y capas biológicas, la conductancia estacionaria por sí "
                        "sola no decide si un frente llega a tiempo o decae antes de alcanzar la pared trasera."
                    ),
                },
            ],
        },
        {
            "id": "lean4-verification-and-boundary",
            "h2_en": "V · Machine-Checked Lean 4 Algebra & Falsification Boundary",
            "h2_es": "V · Álgebra Verificada en Lean 4 y Frontera de Falsación",
            "short_en": "V · Lean 4 & Boundary",
            "short_es": "V · Lean 4 y Frontera",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "To check every discrete integer and cleared-denominator identity without floating-point drift, "
                        "DiffusiveLagSieve.lean compiles 11 theorems in pure Lean 4 Prelude with zero external imports, zero "
                        "axioms, and no incomplete steps. Theorems (1)–(3) check SI dimensional homogeneity (L²/D has "
                        "dimension T; Fo and φ² are dimensionless), quadratic L² scaling, and the linear-proxy 2× and 4× "
                        "scaling ratios. Theorems (4)–(8) check the cleared-denominator two-layer coupling excess, layer-reversal "
                        "invariance of resistance and lag, strict super-additivity for positive inputs, the stored-mass "
                        "asymmetry identity 2(C₁ R₂ − C₂ R₁), and the 9:1 sponge–barrier witness."
                    ),
                    "es": (
                        "Para revisar cada identidad entera discreta y con denominadores despejados sin deriva de punto flotante, "
                        "DiffusiveLagSieve.lean compila 11 teoremas en Lean 4 Prelude puro con cero imports externos, cero "
                        "axiomas y sin pasos incompletos. Los teoremas (1)–(3) revisan la homogeneidad dimensional SI (L²/D "
                        "tiene dimensión T; Fo y φ² son adimensionales), la escala cuadrática L² y las razones lineales de "
                        "2× y 4×. Los teoremas (4)–(8) revisan el exceso acoplado en dos capas, la invariancia de resistencia y "
                        "rezago al invertir capas, la superaditividad estricta para entradas positivas, la identidad de asimetría "
                        "2(C₁ R₂ − C₂ R₁) y el testigo 9:1 esponja–barrera."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "The final three Lean 4 theorems (9)–(11) check monotonicity on non-negative integers and φ = 0 unity "
                        "of the 4th-order Taylor denominator 24 + 12 φ² + φ⁴, the rational screening witnesses at φ = 1, 2, 4 "
                        "(showing 24/472 = 3/59 < 1/10 at φ = 4), and the 5-regime arithmetic classifier. Lean Prelude does not "
                        "evaluate transcendental cosh, tanh, Fourier series, or PDE stepping; those are checked independently in "
                        "verify_essay_diffusive_lag.py via Rannacher-damped Crank–Nicolson finite volumes, 2nd-order ghost-point "
                        "Thomas finite differences, and --planted-defect fail-closed checks (including under python -O)."
                    ),
                    "es": (
                        "Los últimos tres teoremas en Lean 4 (9)–(11) revisan la monotonicidad en enteros no negativos y la "
                        "unidad en φ = 0 del denominador de Taylor de 4.º orden 24 + 12 φ² + φ⁴, los testigos racionales en φ = 1, 2, 4 "
                        "(mostrando 24/472 = 3/59 < 1/10 en φ = 4) y el clasificador aritmético de 5 regímenes. Lean Prelude "
                        "no evalúa cosh, tanh, series de Fourier ni pasos de EDP; esos cálculos se revisan de forma independiente "
                        "en verify_essay_diffusive_lag.py mediante volúmenes finitos Crank–Nicolson con amortiguación de "
                        "Rannacher, diferencias finitas de Thomas con nodo fantasma de 2.º orden y fallos en cerrado con "
                        "--planted-defect (incluso bajo python -O)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Hypothesis and falsification boundary (Tier T0/T1 mathematical and illustrative physical model; an "
                        "explanation, not a structural, geotechnical, thermal, or clinical design method): For 1D linear "
                        "Fickian barriers, steady resistance R_tot does not determine transient arrival lag, layer-sum "
                        "lag underestimates coupled two-layer lag, layer reversal can shift steady stored mass by C₁ R₂ − C₂ R₁ "
                        "at unchanged flux and lag, and open conductance cannot rule out Thiele reaction screening. Exhibiting "
                        "a positive two-layer linear Fickian laminate where t_L ≤ t_L1 + t_L2, a reversal that alters R_tot or "
                        "t_L under constant D_i and S_i, a non-negative φ ≥ 0 where 1/cosh(φ) > 24/(24 + 12 φ² + φ⁴), or a "
                        "refutation of DiffusiveLagSieve.lean would falsify this hypothesis."
                    ),
                    "es": (
                        "Hipótesis y frontera de falsación (modelo matemático y físico ilustrativo Nivel T0/T1; una explicación, "
                        "no un método de diseño estructural, geotécnico, térmico ni clínico): En barreras fickianas lineales 1D, "
                        "la resistencia estacionaria R_tot no fija el rezago transitorio, la suma de rezagos subestima el rezago "
                        "acoplado, invertir capas desplaza la masa almacenada en proporción a C₁ R₂ − C₂ R₁ con flujo y rezago "
                        "invariables, y una conductancia abierta no descarta el cribado reactivo de Thiele. Exhibir un laminado "
                        "fickiano lineal positivo con t_L ≤ t_L1 + t_L2, una inversión que altere R_tot o t_L con D_i y S_i "
                        "constantes, un φ ≥ 0 con 1/cosh(φ) > 24/(24 + 12 φ² + φ⁴) o una refutación de DiffusiveLagSieve.lean "
                        "falsaría esta hipótesis."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Parabolic vs. Linear Scaling",
            "label_es": "Nota al Margen 1 · Escala Parabólica frente a Lineal",
            "en": (
                "For a uniform 1D slab with constant D, t_L = L²/(6 D) scales quadratically with thickness. Halving L "
                "cuts t_L to 1/4, so a linear thickness estimate overpredicts delay by 2×."
            ),
            "es": (
                "En una placa 1D uniforme con D constante, t_L = L²/(6 D) escala cuadráticamente con el espesor. Reducir "
                "L a la mitad recorta t_L a 1/4, así que la regla lineal sobreestima la demora en 2×."
            ),
        },
        {
            "label_en": "Sidenote 2 · Normalized Potential (Δp = 1)",
            "label_es": "Nota al Margen 2 · Potencial Normalizado (Δp = 1)",
            "en": (
                "The Frisch integral t_L = ∫ r(x) c_eq(x) dx assumes unit activity drop Δp = 1 (general Δp divides by Δp). "
                "Both t_L and R_tot are symmetric under layer reversal, whereas M_eq shifts by (C₁ R₂ − C₂ R₁)/(R₁ + R₂)."
            ),
            "es": (
                "La integral de Frisch t_L = ∫ r(x) c_eq(x) dx supone caída unitaria Δp = 1 (para Δp general se divide "
                "entre Δp). Tanto t_L como R_tot son simétricos al invertir capas, mientras M_eq cambia en (C₁ R₂ − C₂ R₁)/(R₁ + R₂)."
            ),
        },
        {
            "label_en": "Sidenote 3 · Two-Mechanism Citation Boundary",
            "label_es": "Nota al Margen 3 · Frontera entre Mecanismos Citados",
            "en": (
                "Lucas (1918) and Washburn (1921) model capillary imbibition, not Fickian diffusion; Tang Luping and "
                "Gulikers (2007) warn that time-dependent apparent concrete diffusivity departs from constant-D fits."
            ),
            "es": (
                "Lucas (1918) y Washburn (1921) modelan imbibición capilar y no difusión fickiana; Tang Luping y Gulikers "
                "(2007) advierten que la difusividad aparente dependiente del tiempo en concreto se aparta de ajustes con D constante."
            ),
        },
        {
            "label_en": "Sidenote 4 · Assumed Inputs (Derived, Not Measured)",
            "label_es": "Nota al Margen 4 · Entradas Supuestas (Derivado, No Medido)",
            "en": (
                "Dimensionless lengths (L ∈ [0.5, 4]), resistances and capacities (1, 9), Thiele modulus (φ ∈ [0, 5]), and "
                "thresholds (0.25, 0.10) are illustrative inputs (DERIVED, NOT MEASURED), not engineering or clinical specs."
            ),
            "es": (
                "Las longitudes adimensionales (L ∈ [0.5, 4]), resistencias y capacidades (1, 9), módulo de Thiele "
                "(φ ∈ [0, 5]) y umbrales (0.25, 0.10) son entradas ilustrativas (DERIVADO, NO MEDIDO), no normas ni uso clínico."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES15-LUCAS1918",
            "citation": "Lucas, R. — Ueber das Zeitgesetz des kapillaren Aufstiegs von Flüssigkeiten, Kolloid-Zeitschrift 23, 15–22",
            "doi": "10.1007/bf01461107",
            "year": 1918,
            "role_en": "Foundational capillary-imbibition time law showing x² ∝ t scaling distinct from Fickian diffusion.",
            "role_es": "Ley temporal fundacional de imbibición capilar con escala x² ∝ t, distinta de la difusión fickiana.",
        },
        {
            "id": "ES15-WASHBURN1921",
            "citation": "Washburn, E. W. — The Dynamics of Capillary Flow, Physical Review 17(3), 273–283",
            "doi": "10.1103/physrev.17.273",
            "year": 1921,
            "role_en": "Reference for capillary-penetration dynamics balancing viscous drag against meniscus pressure.",
            "role_es": "Referencia sobre dinámica de penetración capilar entre arrastre viscoso y presión de menisco.",
        },
        {
            "id": "ES15-BIOT1941",
            "citation": "Biot, M. A. — General Theory of Three-Dimensional Consolidation, Journal of Applied Physics 12(2), 155–164",
            "doi": "10.1063/1.1712886",
            "year": 1941,
            "role_en": "Foundational theory coupling poroelastic deformation with diffusive pore-fluid consolidation.",
            "role_es": "Teoría fundacional que acopla deformación poroelástica con consolidación difusiva de fluido en poros.",
        },
        {
            "id": "ES15-COLLEPARDI1972",
            "citation": "Collepardi, M., Marcialis, A., & Turriziani, R. — Penetration of Chloride Ions into Cement Pastes and Concretes, Journal of the American Ceramic Society 55(10), 534–535",
            "doi": "10.1111/j.1151-2916.1972.tb13424.x",
            "year": 1972,
            "role_en": "Reference on chloride-ion ingress profiles in cement pastes and concretes.",
            "role_es": "Referencia sobre perfiles de penetración de iones cloruro en pastas de cemento y concretos.",
        },
        {
            "id": "ES15-RICE1976",
            "citation": "Rice, J. R., & Cleary, M. P. — Some basic stress diffusion solutions for fluid-saturated elastic porous media with compressible constituents, Reviews of Geophysics 14(2), 227–241",
            "doi": "10.1029/rg014i002p00227",
            "year": 1976,
            "role_en": "Reference for poroelastic stress-diffusion solutions in fluid-saturated porous media.",
            "role_es": "Referencia para soluciones de difusión de esfuerzos poroelásticos en medios porosos saturados.",
        },
        {
            "id": "ES15-AMSDEN1999",
            "citation": "Amsden, B. — An Obstruction-Scaling Model for Diffusion in Homogeneous Hydrogels, Macromolecules 32(3), 874–879",
            "doi": "10.1021/ma980922a",
            "year": 1999,
            "role_en": "Reference for steric obstruction-scaling diffusion in homogeneous polymer hydrogels.",
            "role_es": "Referencia para difusión con escala de obstrucción estérica en hidrogeles poliméricos homogéneos.",
        },
        {
            "id": "ES15-IVERSON2000",
            "citation": "Iverson, R. M. — Landslide triggering by rain infiltration, Water Resources Research 36(7), 1897–1910",
            "doi": "10.1029/2000wr900090",
            "year": 2000,
            "role_en": "Reference on rainfall infiltration and diffusive pore-pressure propagation in hillslopes.",
            "role_es": "Referencia sobre infiltración pluvial y propagación difusiva de presión de poro en laderas.",
        },
        {
            "id": "ES15-STEWART2003",
            "citation": "Stewart, P. S. — Diffusion in Biofilms, Journal of Bacteriology 185(5), 1485–1491",
            "doi": "10.1128/jb.185.5.1485-1491.2003",
            "year": 2003,
            "role_en": "Reference on diffusion timescales and reaction–diffusion penetration limits inside biofilms.",
            "role_es": "Referencia sobre escalas temporales de difusión y límites de penetración reacción–difusión en biopelículas.",
        },
        {
            "id": "ES15-LUPING2007",
            "citation": "Tang Luping, & Gulikers, J. — On the mathematics of time-dependent apparent chloride diffusion coefficient in concrete, Cement and Concrete Research 37(4), 589–595",
            "doi": "10.1016/j.cemconres.2007.01.006",
            "year": 2007,
            "role_en": "Reference analyzing time-dependent apparent chloride diffusivity and limits of constant-D fits in concrete.",
            "role_es": "Referencia sobre la difusividad aparente dependiente del tiempo y los límites de ajustes con D constante.",
        },
        {
            "id": "ES15-LAI2009",
            "citation": "Lai, S. K., Wang, Y.-Y., & Hanes, J. — Mucus-penetrating nanoparticles for drug and gene delivery to mucosal tissues, Advanced Drug Delivery Reviews 61(2), 158–171",
            "doi": "10.1016/j.addr.2008.11.002",
            "year": 2009,
            "role_en": "Reference on nanoparticle penetration across mucosal barriers in drug and gene delivery research.",
            "role_es": "Referencia sobre penetración de nanopartículas a través de barreras de moco en investigación biomédica.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_diffusive_lag.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational slab and "
        "two-layer laminate kernels, Crank–Nicolson and Thomas PDE cross-checks, 11-theorem Lean 4 Prelude companion, "
        "and Python verifier were drafted with AI assistance and checked against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los núcleos racionales "
        "de placa y laminado, las comprobaciones EDP de Crank–Nicolson y Thomas, los 11 teoremas en Lean 4 Prelude y el "
        "verificador en Python se redactaron con apoyo de IA y DOIs en caché."
    ),
}
