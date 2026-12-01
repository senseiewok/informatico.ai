# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.14 · Porosity, Bottleneck Throats & Kirchhoff Resistance Sieves.

Pure-Python stdlib rational (fractions.Fraction) two-segment series-parallel (Wiener) bounds,
idealized Hagen-Poiseuille r^4 constriction solver, 4-node Kirchhoff graph Laplacian solver
(rational Gaussian elimination cross-checked against closed-form Wheatstone algebra), BFS
source-sink connectivity gate, symmetric Jacobi Fiedler eigenvalue (lambda_2), 1D parallel
thermal-bridge dual, Lean 4 Prelude audit harness, and bilingual (EN / es-MX) monograph data
for Informatico.ai's Cross-Scale Essay ES.14 (/essays/porosity-throat-conductance-sieve/).
"""
from __future__ import annotations

from collections import deque
from decimal import Decimal, InvalidOperation
from fractions import Fraction
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time

CODE = "ES.14"
SLUG = "porosity-throat-conductance-sieve"
PLATE_SLUG = "essay14"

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
# 1. Rational Two-Segment Series-Parallel (Wiener) & Poiseuille Neck Kernel
# ---------------------------------------------------------------------------

def wiener_two_segment_bounds(
    w1: Fraction | int,
    w2: Fraction | int,
    g1: Fraction | int,
    g2: Fraction | int,
) -> dict[str, Fraction]:
    """Compute rational arithmetic (parallel) and harmonic (series) bounds for two positive-weight segments.

    For 1D parallel and series layers these are the layer conductances; for 2D/3D heterogeneous
    networks they form rigorous upper and lower Wiener bounds (G_ser <= G_eff <= G_par).
    """
    fw1, fw2 = Fraction(w1), Fraction(w2)
    fg1, fg2 = Fraction(g1), Fraction(g2)
    if fw1 <= 0 or fw2 <= 0:
        raise ValueError("Segment weights w1 and w2 must be strictly positive")
    if fg1 < 0 or fg2 < 0:
        raise ValueError("Segment conductances g1 and g2 must be non-negative")

    wtot = fw1 + fw2
    g_par = (fw1 * fg1 + fw2 * fg2) / wtot
    den = fw1 * fg2 + fw2 * fg1
    if den == 0:
        # Both conductances are zero
        g_ser = Fraction(0)
        gap = Fraction(0)
    else:
        g_ser = (wtot * fg1 * fg2) / den
        gap = (fw1 * fw2 * (fg1 - fg2) * (fg1 - fg2)) / (wtot * den)

    if g_par - g_ser != gap:
        raise RuntimeError("Internal Wiener algebraic gap mismatch")

    return {
        "g_par": g_par,
        "g_ser": g_ser,
        "gap": gap,
        "ratio": (g_par / g_ser) if g_ser > 0 else Fraction(-1),
    }


def evaluate_poiseuille_series_neck(
    r1: Fraction | int = 2,
    r2: Fraction | int = 1,
    w1: int = 9,
    w2: int = 1,
    g_req: Fraction | int = 8,
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate idealized steady laminar circular-tube series constriction (normalized g = r^4, area = r^2).

    Assumes fully-developed laminar Newtonian flow in long straight circular segments, neglecting
    entrance, contraction, roughness, turbulence, and slip losses.
    """
    fr1, fr2 = Fraction(r1), Fraction(r2)
    fg_req = Fraction(g_req)
    if fr1 <= 0 or fr2 < 0 or fr2 > fr1:
        raise ValueError("Tube radii must satisfy r1 > 0 and 0 <= r2 <= r1")
    if w1 <= 0 or w2 <= 0:
        raise ValueError("Segment length weights w1 and w2 must be strictly positive")
    if fg_req <= 0:
        raise ValueError("Required conductance floor g_req must be strictly positive")

    g1 = fr1 ** 4
    g2 = fr2 ** 4
    wb = wiener_two_segment_bounds(w1, w2, g1, g2)
    wtot = Fraction(w1 + w2)
    void_frac = (Fraction(w1) * (fr1 ** 2) + Fraction(w2) * (fr2 ** 2)) / (wtot * (fr1 ** 2))
    st_connected = g2 > 0
    if planted_defect:
        # Defective proxy trusts positive void volume and arithmetic conductance G_par
        flow_pass = bool(void_frac > Fraction(1, 2) and wb["g_par"] >= fg_req)
    else:
        flow_pass = bool(st_connected and wb["g_ser"] >= fg_req)

    return {
        "r1": float(fr1),
        "r2": float(fr2),
        "r_ratio": float(fr2 / fr1),
        "void_frac_exact": f"{void_frac.numerator}/{void_frac.denominator}",
        "void_frac": float(void_frac),
        "g_uniform": float(g1),
        "g_par_exact": f"{wb['g_par'].numerator}/{wb['g_par'].denominator}",
        "g_par": float(wb["g_par"]),
        "g_ser_exact": f"{wb['g_ser'].numerator}/{wb['g_ser'].denominator}",
        "g_ser": float(wb["g_ser"]),
        "g_ser_fraction_of_uniform": float(wb["g_ser"] / g1),
        "overprediction_ratio": float(wb["ratio"]) if wb["g_ser"] > 0 else None,
        "st_connected": st_connected,
        "flow_pass": flow_pass,
    }


def evaluate_parallel_thermal_bridge(
    w1: int = 9,
    w2: int = 1,
    g1: Fraction | int = 1,
    g2: Fraction | int = 16,
    max_flux_budget: Fraction | int = Fraction(3, 2),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Evaluate 1D pure-conduction parallel thermal-bridge shunt vs. harmonic series proxy.

    Neglects lateral 2D/3D heat spreading and surface convection; isolates the algebraic
    duality where a small high-conductance parallel path drives actual flux above the
    harmonic average.
    """
    wb = wiener_two_segment_bounds(w1, w2, g1, g2)
    budget = Fraction(max_flux_budget)
    if budget <= 0:
        raise ValueError("Thermal flux budget must be strictly positive")

    if planted_defect:
        # Defective check evaluates harmonic series proxy instead of parallel sum
        within_budget = bool(wb["g_ser"] <= budget)
    else:
        within_budget = bool(wb["g_par"] <= budget)

    return {
        "g_par_exact": f"{wb['g_par'].numerator}/{wb['g_par'].denominator}",
        "g_par": float(wb["g_par"]),
        "g_ser_exact": f"{wb['g_ser'].numerator}/{wb['g_ser'].denominator}",
        "g_ser": float(wb["g_ser"]),
        "leakage_multiplier": float(wb["ratio"]) if wb["g_ser"] > 0 else None,
        "within_budget": within_budget,
    }


# ---------------------------------------------------------------------------
# 2. Exact 4-Node Kirchhoff Graph Laplacian, BFS Connectivity & Fiedler lambda_2
# ---------------------------------------------------------------------------

def _is_st_connected(n_nodes: int, edges: list[tuple[int, int, Fraction]], source: int, sink: int) -> bool:
    adj: list[list[int]] = [[] for _ in range(n_nodes)]
    for u, v, g in edges:
        if g > 0:
            adj[u].append(v)
            adj[v].append(u)
    seen = {source}
    q = deque([source])
    while q:
        cur = q.popleft()
        if cur == sink:
            return True
        for nxt in adj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return False


def _solve_rational_linear(mat: list[list[Fraction]], rhs: list[Fraction]) -> list[Fraction]:
    """Gaussian elimination with partial pivoting over exact fractions.Fraction."""
    n = len(rhs)
    aug = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("Singular linear system in Kirchhoff nodal elimination")
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        pval = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= pval
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] -= fac * aug[col][j]
    return [aug[i][n] for i in range(n)]


def _symmetric_eigenvalues_jacobi(mat_in: list[list[float]], max_iter: int = 80) -> list[float]:
    """Pure-stdlib scale-normalized Jacobi eigenvalue solver for small real symmetric matrices."""
    n = len(mat_in)
    if n == 0:
        return []
    scale = max((abs(float(v)) for row in mat_in for v in row), default=0.0)
    if scale == 0.0:
        return [0.0] * n
    a = [[float(v) / scale for v in row] for row in mat_in]
    for _ in range(max_iter):
        p, q, best = 0, 1, 0.0
        for i in range(n):
            for j in range(i + 1, n):
                val = abs(a[i][j])
                if val > best:
                    best = val
                    p, q = i, j
        if best < 1e-14:
            break
        diff = a[q][q] - a[p][p]
        if abs(diff) < 1e-15:
            theta = math.pi / 4.0
        else:
            theta = 0.5 * math.atan2(2.0 * a[p][q], diff)
        c = math.cos(theta)
        s = math.sin(theta)
        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        a[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
        a[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
        a[p][q] = 0.0
        a[q][p] = 0.0
        for k in range(n):
            if k != p and k != q:
                akp, akq = a[k][p], a[k][q]
                a[k][p] = c * akp - s * akq
                a[p][k] = a[k][p]
                a[k][q] = s * akp + c * akq
                a[q][k] = a[k][q]
    return sorted(a[i][i] * scale for i in range(n))


def solve_wheatstone_bridge_exact(
    g01: Fraction | int,
    g02: Fraction | int,
    g13: Fraction | int,
    g23: Fraction | int,
    g12: Fraction | int,
    g_req: Fraction | int = Fraction(3, 2),
    planted_defect: bool = False,
) -> dict[str, object]:
    """Solve the 4-node Kirchhoff pore-network bridge (source=0, sink=3, interior=1,2).

    Cross-checks rational Laplacian Gaussian elimination on the active s-t connected
    component against the closed-form Wheatstone rational quotient and computes the
    full 4x4 Laplacian Fiedler algebraic connectivity lambda_2(L).
    """
    a, b, c, d, e = Fraction(g01), Fraction(g02), Fraction(g13), Fraction(g23), Fraction(g12)
    fg_req = Fraction(g_req)
    if min(a, b, c, d, e) < 0:
        raise ValueError("All bridge edge conductances must be non-negative")
    if fg_req <= 0:
        raise ValueError("Required conductance floor g_req must be strictly positive")

    edges = [(0, 1, a), (0, 2, b), (1, 3, c), (2, 3, d), (1, 2, e)]
    mean_edge_g = (a + b + c + d + e) / Fraction(5)

    # Full 4x4 graph Laplacian L
    lap = [[Fraction(0) for _ in range(4)] for _ in range(4)]
    for u, v, g in edges:
        if g > 0:
            lap[u][u] += g
            lap[v][v] += g
            lap[u][v] -= g
            lap[v][u] -= g

    eigvals = _symmetric_eigenvalues_jacobi([[float(x) for x in row] for row in lap])
    max_diag = max((float(lap[i][i]) for i in range(4)), default=0.0)
    eig_tol = 1e-12 * max(max_diag, 1e-30)
    lambda2 = 0.0 if abs(eigvals[1]) <= eig_tol else eigvals[1]

    st_conn = _is_st_connected(4, edges, 0, 3)

    # Spanning s-t connected component nodes and Fiedler eigenvalue lambda_2 on that component
    spanning_lambda2 = 0.0
    if st_conn:
        comp_nodes = [u for u in range(4) if _is_st_connected(4, edges, u, 0)]
        idx_map = {u: idx for idx, u in enumerate(comp_nodes)}
        k = len(comp_nodes)
        comp_lap = [[0.0 for _ in range(k)] for _ in range(k)]
        for u, v, g in edges:
            if g > 0 and u in idx_map and v in idx_map:
                iu, iv = idx_map[u], idx_map[v]
                gf = float(g)
                comp_lap[iu][iu] += gf
                comp_lap[iv][iv] += gf
                comp_lap[iu][iv] -= gf
                comp_lap[iv][iu] -= gf
        comp_eigs = _symmetric_eigenvalues_jacobi(comp_lap)
        comp_max = max((comp_lap[i][i] for i in range(k)), default=0.0)
        comp_tol = 1e-12 * max(comp_max, 1e-30)
        spanning_lambda2 = 0.0 if len(comp_eigs) < 2 or abs(comp_eigs[1]) <= comp_tol else comp_eigs[1]

    # Closed-form Wheatstone numerator/denominator (handling single-branch 0/0 degeneracy cleanly)
    w_num = e * (a + b) * (c + d) + a * c * (b + d) + b * d * (a + c)
    w_den = e * (a + b + c + d) + (a + c) * (b + d)
    if not st_conn:
        g_formula = Fraction(0)
    elif w_den != 0:
        g_formula = w_num / w_den
    elif a > 0 and c > 0 and b == 0 and d == 0 and e == 0:
        g_formula = (a * c) / (a + c)
    elif b > 0 and d > 0 and a == 0 and c == 0 and e == 0:
        g_formula = (b * d) / (b + d)
    else:
        g_formula = Fraction(0)

    # Rational Kirchhoff nodal solve on interior nodes reachable from {0, 3}
    if not st_conn:
        g_lap = Fraction(0)
        v1, v2 = Fraction(0), Fraction(0)
    else:
        # Determine which interior nodes (1, 2) connect to source/sink boundary
        active_interior: list[int] = []
        for node in (1, 2):
            if _is_st_connected(4, edges, node, 0) or _is_st_connected(4, edges, node, 3):
                active_interior.append(node)
        potentials = {0: Fraction(1), 3: Fraction(0), 1: Fraction(0), 2: Fraction(0)}
        if active_interior:
            mat = [[lap[r][col] for col in active_interior] for r in active_interior]
            rhs = [-lap[r][0] * Fraction(1) for r in active_interior]
            sol = _solve_rational_linear(mat, rhs)
            for idx, node in enumerate(active_interior):
                potentials[node] = sol[idx]
        v1, v2 = potentials[1], potentials[2]
        # Total current leaving source node 0 at potential V_0 = 1, V_3 = 0
        g_lap = a * (Fraction(1) - v1) + b * (Fraction(1) - v2)

    if g_lap != g_formula:
        raise RuntimeError(f"Kirchhoff Laplacian ({g_lap}) != Wheatstone formula ({g_formula})")

    if planted_defect:
        # Defective proxy checks mean edge conductance and skips s-t connectivity
        bridge_pass = bool(mean_edge_g >= fg_req)
    else:
        bridge_pass = bool(st_conn and spanning_lambda2 > 0.0 and g_lap >= fg_req)

    return {
        "edges": [float(a), float(b), float(c), float(d), float(e)],
        "mean_edge_g": float(mean_edge_g),
        "st_connected": st_conn,
        "g_eff_exact": f"{g_lap.numerator}/{g_lap.denominator}",
        "g_eff": float(g_lap),
        "v1": float(v1),
        "v2": float(v2),
        "lambda2": lambda2,
        "spanning_lambda2": spanning_lambda2,
        "bridge_pass": bridge_pass,
    }


# ---------------------------------------------------------------------------
# 3. Lean 4 Prelude Verification Harness (Single-Pass Comment Stripper)
# ---------------------------------------------------------------------------

def _strip_lean_comments(src: str) -> str:
    """Single-pass Lean 4 comment stripper handling nested /- ... -/ blocks and -- line comments."""
    out: list[str] = []
    i = 0
    n = len(src)
    depth = 0
    while i < n:
        if depth == 0:
            if src[i : i + 2] == "--":
                while i < n and src[i] != "\n":
                    i += 1
                continue
            if src[i : i + 2] == "/-":
                depth = 1
                i += 2
                continue
            out.append(src[i])
            i += 1
        else:
            if src[i : i + 2] == "/-":
                depth += 1
                i += 2
            elif src[i : i + 2] == "-/":
                depth -= 1
                i += 2
            else:
                if src[i] == "\n":
                    out.append("\n")
                i += 1
    return "".join(out)


def verify_lean4_companion(planted_defect: bool = False) -> dict[str, object]:
    """Audit PorosityThroatSieve.lean for zero imports/sorry/axioms and compile with Lean 4 if installed."""
    root = Path(__file__).resolve().parents[3]
    lean_path = root / "skills" / "essays" / SLUG / "PorosityThroatSieve.lean"
    src = lean_path.read_text(encoding="utf-8")
    if planted_defect:
        src = src + "\ntheorem planted_defect_sorry : True := by sorry\n"

    code = _strip_lean_comments(src)
    imports = len(re.findall(r"^\s*import\s+", code, flags=re.M))
    forbidden = re.findall(r"\b(sorry|sorryAx|admit|axiom)\b", code)
    theorems = re.findall(r"^\s*theorem\s+([A-Za-z0-9_']+)", code, flags=re.M)

    # Independent rational check of the Wiener gap identity across representative tuples
    wiener_fraction_ok = True
    for (w1, w2, g1, g2) in ((9, 1, 16, 1), (9, 1, 256, 1), (9, 1, 16, 0), (9, 1, 1, 16), (3, 7, 5, 5)):
        res = wiener_two_segment_bounds(w1, w2, g1, g2)
        if res["g_ser"] > res["g_par"]:
            wiener_fraction_ok = False

    lean_bin = shutil.which("lean")
    compiled = False
    if lean_bin:
        t0 = time.perf_counter()
        with tempfile.TemporaryDirectory() as td:
            tmp_file = Path(td) / "PorosityThroatSieve.lean"
            tmp_file.write_text(src, encoding="utf-8")
            proc = subprocess.run(
                [lean_bin, str(tmp_file)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=30,
            )
            compiled = proc.returncode == 0
        _LEAN_SECONDS[0] += time.perf_counter() - t0

    return {
        "path": str(lean_path.relative_to(root)).replace("\\", "/"),
        "imports": imports,
        "forbidden_tokens": forbidden,
        "theorem_count": len(theorems),
        "theorem_names": theorems,
        "wiener_fraction_identity": wiener_fraction_ok,
        "lean_available": bool(lean_bin),
        "compiled": compiled,
    }


def evaluate_porosity_throat_sieve(planted_defect: bool = False) -> dict[str, object]:
    """Run the full ES.14 deterministic synthesis across series necks, Kirchhoff bridges, and thermal dual."""
    tube_uniform = evaluate_poiseuille_series_neck(r1=2, r2=2, w1=9, w2=1, g_req=8, planted_defect=planted_defect)
    tube_half = evaluate_poiseuille_series_neck(r1=2, r2=1, w1=9, w2=1, g_req=8, planted_defect=planted_defect)
    tube_quarter = evaluate_poiseuille_series_neck(
        r1=2, r2=Fraction(1, 2), w1=9, w2=1, g_req=8, planted_defect=planted_defect
    )
    tube_pinched = evaluate_poiseuille_series_neck(r1=2, r2=0, w1=9, w2=1, g_req=8, planted_defect=planted_defect)

    bridge_bal_0 = solve_wheatstone_bridge_exact(16, 16, 16, 16, 0, g_req=Fraction(3, 2), planted_defect=planted_defect)
    bridge_bal_16 = solve_wheatstone_bridge_exact(16, 16, 16, 16, 16, g_req=Fraction(3, 2), planted_defect=planted_defect)
    bridge_asym_0 = solve_wheatstone_bridge_exact(16, 1, 1, 16, 0, g_req=Fraction(3, 2), planted_defect=planted_defect)
    bridge_asym_16 = solve_wheatstone_bridge_exact(16, 1, 1, 16, 16, g_req=Fraction(3, 2), planted_defect=planted_defect)
    bridge_isolated = solve_wheatstone_bridge_exact(16, 16, 0, 0, 16, g_req=Fraction(3, 2), planted_defect=planted_defect)

    thermal_shunt = evaluate_parallel_thermal_bridge(
        w1=9, w2=1, g1=1, g2=16, max_flux_budget=Fraction(3, 2), planted_defect=planted_defect
    )

    lean_info = verify_lean4_companion(planted_defect=planted_defect)

    return {
        "tube_uniform": tube_uniform,
        "tube_half": tube_half,
        "tube_quarter": tube_quarter,
        "tube_pinched": tube_pinched,
        "bridge_bal_0": bridge_bal_0,
        "bridge_bal_16": bridge_bal_16,
        "bridge_asym_0": bridge_asym_0,
        "bridge_asym_16": bridge_asym_16,
        "bridge_isolated": bridge_isolated,
        "thermal_shunt": thermal_shunt,
        "lean": lean_info,
    }


# ---------------------------------------------------------------------------
# 4. Bilingual ES.14 Monograph Data (EN / es-MX)
# ---------------------------------------------------------------------------

ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_porosity_throat.py",
    "plate_slug": PLATE_SLUG,
    "plate": PLATE_SLUG,
    "date": "2026-12-01",
    "published": "2026-12-01",
    "seo": (
        "Porosity, Bottleneck Throats and Flow Bounds",
        "Rational series-parallel bounds and Kirchhoff pore networks show why average porosity hides narrow throats, isolated sinks, and parallel bypass leaks.",
        "Porosidad, Gargantas y Cotas de Conductancia",
        "Cotas racionales serie-paralelo y redes de Kirchhoff muestran por qué la porosidad promedio oculta gargantas, sumideros aislados y fugas paralelas.",
    ),
    "kicker_en": "Cross-Scale Essay · ES.14 · Movement V · Conductance Bounds & Spanning Throats",
    "kicker_es": "Ensayo entre Escalas · ES.14 · Movimiento V · Cotas de Conductancia y Gargantas",
    "reading_time_en": "14 min read",
    "reading_time_es": "14 min de lectura",
    "title_en": "Average Porosity Is Not Flow: Bottleneck Throats, Series–Parallel Bounds, and Kirchhoff Resistance Sieves",
    "title_es": "Porosidad Promedio No Es Flujo: Gargantas Cuello de Botella, Cotas Serie–Paralelo y Cribas de Resistencia de Kirchhoff",
    "standfirst_en": (
        "Shrink the radius of a circular pipe by half across just one tenth of its length: 92.5% of the open volume remains, "
        "yet idealized steady laminar flow drops by 60.0% from its uniform baseline. Using rational arithmetic, 4-node Kirchhoff "
        "Laplacians, and 11 machine-checked Lean 4 theorems, this essay shows why bulk porosity and arithmetic averages miss "
        "choked series throats, disconnected sinks, and parallel thermal-bridge shunts."
    ),
    "standfirst_es": (
        "Reduzca a la mitad el radio de un tubo circular en apenas una décima parte de su longitud: queda abierto el 92.5% del "
        "volumen, pero el flujo laminar estacionario idealizado cae un 60.0% respecto a la línea base uniforme. Con aritmética "
        "racional, laplacianos de Kirchhoff de 4 nodos y 11 teoremas en Lean 4, este ensayo muestra por qué la porosidad global "
        "oculta gargantas en serie, sumideros aislados y derivaciones térmicas en paralelo."
    ),
    "card_dek_en": (
        "Series–parallel Wiener gap, r⁴ throat collapse (92.5% void yet 60.0% flow loss), Kirchhoff Rayleigh jump, and 11 Lean 4 theorems."
    ),
    "card_dek_es": (
        "Brecha serie–paralelo de Wiener, colapso r⁴ (92.5% de vacío con 60.0% de caída), salto de Rayleigh en Kirchhoff y 11 teoremas en Lean 4."
    ),
    "instrument_kind": "conductance_sieve",
    "instrument": {"kind": "conductance_sieve"},
    "predict": {
        "question_en": (
            "Consider an idealized laminar circular pipe of length 10 units and baseline radius r₁ = 2 (normalized conductance "
            "g₁ = r₁⁴ = 16). Narrow a 1-unit segment (10% of the length) to half radius r₂ = 1 (g₂ = 1). What happens to total "
            "open volume versus steady series conductance G_ser?"
        ),
        "question_es": (
            "Considere un tubo circular laminar idealizado de longitud 10 unidades y radio base r₁ = 2 (conductancia normalizada "
            "g₁ = r₁⁴ = 16). Estreche un tramo de 1 unidad (10% del largo) a la mitad del radio r₂ = 1 (g₂ = 1). ¿Qué ocurre con "
            "el volumen abierto total frente a la conductancia en serie G_ser?"
        ),
        "choices": [
            {
                "id": "a",
                "en": "Flow drops by roughly 7.5%, tracking the 7.5% drop in open void volume (from 1.000 to 0.925).",
                "es": "El flujo cae cerca de 7.5%, siguiendo la baja de 7.5% en el volumen vacío abierto (de 1.000 a 0.925).",
            },
            {
                "id": "b",
                "en": "Flow drops by 9.4% to the arithmetic mean G_par = 14.5 (from 16.0), because 90% of the pipe stays wide.",
                "es": "El flujo cae un 9.4% hasta el promedio aritmético G_par = 14.5 (desde 16.0), pues 90% del tubo sigue ancho.",
            },
            {
                "id": "c",
                "en": "Open void volume stays 37/40 (92.5%), yet steady series conductance falls by 60.0% from 16.0 to 32/5 = 6.4 because harmonic resistance weights the 16-fold constriction.",
                "es": "El volumen vacío sigue en 37/40 (92.5%), pero la conductancia en serie cae un 60.0% de 16.0 a 32/5 = 6.4 porque la resistencia armónica pesa el estrangulamiento de 16 veces.",
            },
        ],
        "answer": "c",
        "explain_en": (
            "Because cross-sectional area scales as r² while idealized laminar conductance scales as r⁴, halving the radius over "
            "10% of the tube removes only 3/40 (7.5%) of the void volume yet multiplies local resistance by 16. The harmonic "
            "series conductance becomes (9/160 + 1/10)⁻¹ = 32/5 = 6.4, a 60.0% drop from 16.0 and 2.266× lower than G_par = 14.5."
        ),
        "explain_es": (
            "Como el área transversal escala con r² mientras la conductancia laminar idealizada escala con r⁴, partir el radio a "
            "la mitad en 10% del tubo quita solo 3/40 (7.5%) del volumen pero multiplica la resistencia local por 16. La "
            "conductancia armónica en serie da (9/160 + 1/10)⁻¹ = 32/5 = 6.4, una caída de 60.0% frente a 16.0 y 2.266× menor que G_par = 14.5."
        ),
    },
    "sections": [
        {
            "id": "why-porosity-is-not-flow",
            "h2_en": "I · Why Bulk Porosity Misreads a Bottleneck",
            "h2_es": "I · Por Qué la Porosidad Global Malinterpreta un Cuello de Botella",
            "short_en": "I · Porosity vs. Flow",
            "short_es": "I · Porosidad y Flujo",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "A limestone core taken from a damp cellar wall can hold nearly a quarter of its volume as open space and "
                        "still pass water slowly, while a neighboring mortar sample with the same open fraction drains briskly. "
                        "A single summary number—bulk porosity, average cross-sectional area, or mean edge conductance—counts how "
                        "much room sits inside a material without asking whether those pockets connect or where the narrowest waist "
                        "pinches shut. This essay is a mathematical and physical explanation, not a hydraulic, structural, thermal, "
                        "or clinical design method; none of its illustrative numbers may be used on a real pipe, wall, soil slope, "
                        "or medical care decision."
                    ),
                    "es": (
                        "Un núcleo de piedra caliza extraído de un muro húmedo puede guardar casi una cuarta parte de su volumen como "
                        "espacio abierto y aun así dejar pasar el agua despacio, mientras un mortero vecino con la misma fracción vacía "
                        "drena con rapidez. Un número resumen —porosidad global, área media o conductancia promedio— cuenta cuánto "
                        "espacio cabe dentro de un material sin preguntar si esos huecos se conectan ni dónde se estrecha la cintura "
                        "mínima. Este ensayo es una explicación matemática y física, no un método de diseño hidráulico, estructural, "
                        "térmico ni clínico; ninguno de sus números ilustrativos puede usarse en tuberías, muros, laderas ni decisiones médicas."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "In Plain Words · Series Chokes vs. Parallel Bypasses",
                    "kicker_es": "En Palabras Sencillas · Gargantas en Serie frente a Derivaciones en Paralelo",
                    "title_en": "In series, the narrowest throat sets the pace; in parallel, the widest shortcut sets the leak",
                    "title_es": "En serie manda la garganta más angosta; en paralelo manda el atajo más ancho",
                    "paras": [
                        (
                            "In plain words: how a fluid, heat flux, or electric current crosses a mixed material depends on whether "
                            "the easy and hard regions sit one after another or side by side. When flow must pass through regions in "
                            "series, resistances add together. One short tight section can choke the whole path even when nine tenths "
                            "of the route stays wide open. When flow can split across paths in parallel, conductances add together "
                            "instead. One thin conductive bridge across an insulated wall can carry more heat than the surrounding "
                            "nine tenths of insulation. An ordinary arithmetic average blends both layouts into one number and hides "
                            "the difference. The interactive observatory above lets you test both layouts with two sliders: the throat "
                            "radius ratio r₂ / r₁ on a ten-percent constriction, and a side cross-throat conductance g₁₂ inside a "
                            "four-node pore bridge.",
                            "En palabras sencillas: la forma en que un fluido, un flujo de calor o una corriente cruzan un material "
                            "mixto depende de si las zonas fáciles y difíciles están una tras otra o lado a lado. Cuando el flujo pasa "
                            "en serie, las resistencias se suman. Un tramo corto y estrecho puede frenar toda la ruta aunque nueve "
                            "décimas partes sigan anchas. Cuando el flujo se reparte en paralelo, las conductancias se suman. Un solo "
                            "puente delgado a través de un muro aislado puede dejar escapar más calor que las otras nueve décimas "
                            "aisladas. Un promedio aritmético ordinario mezcla ambos arreglos en un mismo número y oculta el contraste. "
                            "El observatorio interactivo superior permite probar ambos con dos controles: la razón de radios r₂ / r₁ "
                            "en un estrechamiento del diez por ciento, y la conductancia cruzada g₁₂ en un puente de cuatro nodos.",
                        ),
                    ],
                },
                {
                    "type": "analogy",
                    "kicker_en": "Everyday Analogy · The Wide Corridor and the Partly Open Door",
                    "kicker_es": "Analogía Cotidiana · El Pasillo Ancho y la Puerta Entreabierta",
                    "title_en": "A wide hallway ending in a narrow doorway—and where that picture stops",
                    "title_es": "Un pasillo ancho que termina en una puerta angosta — y dónde se detiene la analogía",
                    "paras": [
                        (
                            "Walk down a wide nine-meter hall that ends at a one-meter doorway opened only halfway. Measuring the "
                            "average floor width over all ten meters gives a roomy number, yet the crowd clears the building only as "
                            "fast as people file through the doorway. Add a side cross-hallway linking two unequal corridors—each "
                            "wide on one half and tight on the other—and walkers can switch from the first wide half to the second "
                            "wide half, lifting total throughput without enlarging the outer walls. Where the picture stops: a doorway "
                            "lets people through roughly in proportion to its open width, and human crowds can jam or suffer "
                            "Braess-type slowdowns when a shortcut creates merging conflicts. Idealized steady laminar flow in a "
                            "circular pipe scales much faster—with the fourth power of radius (r⁴)—and passive linear resistor "
                            "networks obey Rayleigh monotonicity, meaning adding a positive conducting edge cannot reduce steady "
                            "source-to-sink conductance.",
                            "Camine por un pasillo ancho de nueve metros que termina en una puerta de un metro abierta solo a la mitad. "
                            "Medir el ancho promedio del piso a lo largo de los diez metros arroja una cifra holgada, pero el grupo "
                            "sale tan rápido como logra cruzar esa puerta. Si abre un pasillo transversal entre dos corredores "
                            "desiguales —cada uno ancho en una mitad y estrecho en la otra—, las personas pueden cruzar de la primera "
                            "mitad ancha a la segunda mitad ancha y aumentar el paso sin ensanchar los muros exteriores. Dónde se "
                            "detiene la imagen: una puerta deja pasar personas casi en proporción a su ancho abierto, y las multitudes "
                            "pueden atascarse o sufrir frenos tipo Braess al abrir un atajo. En cambio, el flujo laminar estacionario "
                            "en un tubo circular idealizado escala con la cuarta potencia del radio (r⁴), y las redes pasivas lineales "
                            "cumplen la monotonicidad de Rayleigh: añadir una arista conductora positiva no reduce la conductancia.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "series-parallel-wiener-bounds",
            "h2_en": "II · Series–Parallel Wiener Bounds & the Fourth-Power Throat",
            "h2_es": "II · Cotas Serie–Paralelo de Wiener y la Garganta a la Cuarta Potencia",
            "short_en": "II · Wiener & r⁴ Throat",
            "short_es": "II · Wiener y Garganta r⁴",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Consider two material fractions with positive weights w₁, w₂ > 0 and local non-negative conductances "
                        "g₁, g₂ ≥ 0 (not both zero). If those fractions run side by side in a 1D parallel slab, their combined "
                        "conductance is the weighted arithmetic mean G_par = (w₁ g₁ + w₂ g₂) / (w₁ + w₂). If the same fractions "
                        "sit end to end in a 1D series stack, their resistances add, giving the weighted harmonic mean "
                        "G_ser = (w₁ + w₂) g₁ g₂ / (w₁ g₂ + w₂ g₁). For 1D slabs these formulas give the layer conductances "
                        "directly; for 2D and 3D heterogeneous porous or composite networks, they serve as rigorous two-sided "
                        "Wiener bounds (G_ser ≤ G_eff ≤ G_par) rather than the network's single effective value."
                    ),
                    "es": (
                        "Considere dos fracciones de material con pesos positivos w₁, w₂ > 0 y conductancias locales no negativas "
                        "g₁, g₂ ≥ 0 (no ambas nulas). Si esas fracciones corren lado a lado en una lámina paralela 1D, su "
                        "conductancia combinada es la media aritmética ponderada G_par = (w₁ g₁ + w₂ g₂) / (w₁ + w₂). Si las "
                        "mismas fracciones se colocan una tras otra en serie 1D, las resistencias se suman y dan la media armónica "
                        "ponderada G_ser = (w₁ + w₂) g₁ g₂ / (w₁ g₂ + w₂ g₁). En láminas 1D estas fórmulas dan la conductancia de "
                        "la capa; en redes porosas o compuestas 2D y 3D actúan como cotas bilaterales de Wiener "
                        "(G_ser ≤ G_eff ≤ G_par) y no como el valor único de la red."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "Cleared-Denominator Wiener Series–Parallel Gap Identity (Lean 4 Theorem 2)",
                    "label_es": "Identidad de Brecha Serie–Paralelo de Wiener con Denominador Despejado (Teorema 2 en Lean 4)",
                    "formula": "G_par − G_ser = w₁ w₂ (g₁ − g₂)² / [(w₁ + w₂)(w₁ g₂ + w₂ g₁)] ≥ 0",
                    "note_en": (
                        "With w₁, w₂ > 0 and w₁ g₂ + w₂ g₁ > 0, the gap vanishes if and only if g₁ = g₂. When local "
                        "conductances differ, G_ser sits strictly below G_par."
                    ),
                    "note_es": (
                        "Con w₁, w₂ > 0 y w₁ g₂ + w₂ g₁ > 0, la brecha se anula si y solo si g₁ = g₂. Cuando las conductancias "
                        "locales difieren, G_ser queda estrictamente por debajo de G_par."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Now apply that algebra to an idealized steady, fully-developed laminar Newtonian flow through a straight "
                        "circular tube of total length 10 units (w₁ = 9, w₂ = 1) and baseline radius r₁ = 2 (model units, "
                        "normalized cross-sectional area A₁ = r₁² = 4 and normalized hydraulic conductance g₁ = r₁⁴ = 16). "
                        "Because this 1D Poiseuille model neglects entrance, contraction, Sampson, roughness, turbulence, and "
                        "nanoscale slip losses, any real abrupt throat incurs additional pressure drop beyond the idealized r⁴ "
                        "baseline computed here. Halving the throat radius to r₂ = 1 over just 1 unit of length reduces local "
                        "conductance 16-fold to g₂ = 1 while leaving 37/40 (92.5%) of the void volume open. The arithmetic mean "
                        "barely shifts from 16.0 to G_par = 145/10 = 14.5 (90.625% of uniform), yet the series conductance drops "
                        "by 60.0% from the uniform 16.0 pipe down to G_ser = 32/5 = 6.4 (a 2.266× overprediction by G_par)."
                    ),
                    "es": (
                        "Aplique ahora esa álgebra a un flujo laminar newtoniano estacionario e idealizado en un tubo circular "
                        "recto de longitud 10 unidades (w₁ = 9, w₂ = 1) y radio base r₁ = 2 (unidades de modelo, área normalizada "
                        "A₁ = r₁² = 4 y conductancia hidráulica normalizada g₁ = r₁⁴ = 16). Como este modelo 1D de Poiseuille omite "
                        "pérdidas de entrada, contracción, Sampson, rugosidad, turbulencia y deslizamiento nanométrico, cualquier "
                        "garganta abrupta real añade caída de presión extra sobre la base r⁴ calculada aquí. Partir el radio de la "
                        "garganta a r₂ = 1 en apenas 1 unidad reduce 16 veces la conductancia local a g₂ = 1 mientras deja abierto "
                        "37/40 (92.5%) del volumen vacío. La media aritmética apenas baja de 16.0 a G_par = 145/10 = 14.5 (90.625% "
                        "del uniforme), pero la conductancia en serie cae un 60.0% respecto al tubo uniforme 16.0 hasta "
                        "G_ser = 32/5 = 6.4 (una sobreestimación de 2.266× por G_par)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Narrowing that same 10% neck further exposes how sharply volume and flow diverge. At quarter radius "
                        "(r₂ = 1/2, r₂/r₁ = 0.25, g₂ = 1/16), open void volume is still 145/160 (90.625%) and G_par stays 14.406, "
                        "yet G_ser plunges to 32/53 ≈ 0.6038—just 3.77% of the uniform pipe, a 23.86× overprediction by the "
                        "arithmetic average. At complete pinch-off (r₂ = 0, g₂ = 0), nine tenths of the channel remains hollow "
                        "(void fraction 9/10 = 0.900, G_par = 14.4), while steady series conductance collapses to 0. Checking "
                        "only void fraction or G_par against an illustrative threshold of 8.0 false-passes the closed tube."
                    ),
                    "es": (
                        "Estrechar más ese mismo cuello de 10% expone cuán rápido divergen volumen y flujo. A un cuarto de radio "
                        "(r₂ = 1/2, r₂/r₁ = 0.25, g₂ = 1/16), el volumen vacío sigue en 145/160 (90.625%) y G_par permanece en "
                        "14.406, pero G_ser cae a 32/53 ≈ 0.6038 —apenas 3.77% del tubo uniforme, una sobreestimación de 23.86× "
                        "por el promedio aritmético. Al cierre completo (r₂ = 0, g₂ = 0), nueve décimas del canal siguen huecas "
                        "(fracción vacía 9/10 = 0.900, G_par = 14.4), mientras la conductancia en serie colapsa a 0. Revisar "
                        "solo la fracción vacía o G_par frente a un umbral ilustrativo de 8.0 da un falso pase al tubo cerrado."
                    ),
                },
            ],
        },
        {
            "id": "kirchhoff-laplacian-wheatstone",
            "h2_en": "III · Kirchhoff Graph Laplacians, Cross-Throats & Fiedler Connectivity",
            "h2_es": "III · Laplacianos de Kirchhoff, Gargantas Cruzadas y Conectividad de Fiedler",
            "short_en": "III · Kirchhoff Bridge",
            "short_es": "III · Puente Kirchhoff",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Real pore spaces are neither single 1D series tubes nor decoupled parallel bundles; they are graphs of "
                        "junctions linked by throats of unequal conductance. The smallest non-series-parallel network that tests "
                        "how cross-connections alter flow is the 4-node Wheatstone pore bridge: source node 0 at potential V₀ = 1, "
                        "sink node 3 at V₃ = 0, interior junctions 1 and 2, four outer throats (a = g₀₁, b = g₀₂, c = g₁₃, d = g₂₃), "
                        "and one internal cross-throat e = g₁₂. Applying Kirchhoff's current law L v = I over rational numbers yields "
                        "a single closed-form quotient G_eff(e) = N(e) / D(e) when source and sink are connected."
                    ),
                    "es": (
                        "Los espacios porosos reales no son ni tubos simples en serie 1D ni haces paralelos aislados; son grafos de "
                        "nodos unidos por gargantas de distinta conductancia. La red no serie-paralelo más pequeña que muestra cómo "
                        "las conexiones cruzadas alteran el flujo es el puente de Wheatstone de 4 nodos: fuente 0 con potencial "
                        "V₀ = 1, sumidero 3 en V₃ = 0, uniones interiores 1 y 2, cuatro gargantas exteriores (a = g₀₁, b = g₀₂, "
                        "c = g₁₃, d = g₂₃) y una garganta cruzada interna e = g₁₂. Aplicar la ley de corrientes de Kirchhoff L v = I "
                        "en números racionales produce un cociente cerrado G_eff(e) = N(e) / D(e) cuando fuente y sumidero se conectan."
                    ),
                },
                {
                    "type": "equation",
                    "label_en": "4-Node Wheatstone Effective Conductance & Rayleigh Cross-Throat Identity (Lean 4 Theorem 8)",
                    "label_es": "Conductancia Efectiva de Wheatstone de 4 Nodos e Identidad de Rayleigh (Teorema 8 en Lean 4)",
                    "formula": "N(e₂) D(e₁) − N(e₁) D(e₂) = (e₂ − e₁) (a d − b c)² ≥ 0   for e₂ ≥ e₁",
                    "note_en": (
                        "Here N(e) = e(a+b)(c+d) + a c(b+d) + b d(a+c) and D(e) = e(a+b+c+d) + (a+c)(b+d). The square "
                        "(a d − b c)² separates balanced invariance (a d = b c) from strict Rayleigh gain (a d ≠ b c)."
                    ),
                    "note_es": (
                        "Aquí N(e) = e(a+b)(c+d) + a c(b+d) + b d(a+c) y D(e) = e(a+b+c+d) + (a+c)(b+d). El cuadrado "
                        "(a d − b c)² separa la invariancia equilibrada (a d = b c) de la ganancia estricta de Rayleigh (a d ≠ b c)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "That single polynomial factorization splits bridge behavior into three distinct regimes. First, on a "
                        "balanced bridge where a d = b c—for example the uniform bridge (16, 16, 16, 16)—the interior nodes sit at "
                        "equal potential V₁ = V₂ = 0.5, so opening e from 0 to 16 moves zero current across the diagonal and leaves "
                        "G_eff = 16.0 unchanged. Second, on an asymmetric bridge (a, b, c, d) = (16, 1, 1, 16) where each outer "
                        "branch is choked on opposite halves, closing the diagonal (e = 0) yields two narrow series paths in "
                        "parallel with G_eff = 32/17 ≈ 1.8824. Opening the cross-throat to e = 16 lets flow hop from the wide upper "
                        "inlet to the wide lower outlet, lifting G_eff to 304/49 ≈ 6.2041—a 323/98 (3.296×) throughput jump driven "
                        "by changing connectivity across the bridge."
                    ),
                    "es": (
                        "Esa factorización polinomial divide el comportamiento del puente en tres regímenes distintos. Primero, en "
                        "un puente equilibrado con a d = b c —por ejemplo el uniforme (16, 16, 16, 16)— los nodos interiores quedan "
                        "al mismo potencial V₁ = V₂ = 0.5, de modo que abrir e de 0 a 16 no mueve corriente por la diagonal y deja "
                        "G_eff = 16.0 intacta. Segundo, en un puente asimétrico (a, b, c, d) = (16, 1, 1, 16) donde cada rama "
                        "exterior está estrangulada en mitades opuestas, cerrar la diagonal (e = 0) da dos rutas en serie en "
                        "paralelo con G_eff = 32/17 ≈ 1.8824. Abrir la garganta cruzada a e = 16 permite pasar de la entrada "
                        "superior ancha a la salida inferior ancha, elevando G_eff a 304/49 ≈ 6.2041 —un salto de 323/98 (3.296×) "
                        "por el cambio de conectividad."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Third, zero-conductance edges introduce a topological singularity that arithmetic edge averages miss. "
                        "Take the isolated-sink tuple (a, b, c, d, e) = (16, 16, 0, 0, 16): three wide links connect nodes 0, 1, "
                        "and 2, so the mean edge conductance over all 5 edges is 48/5 = 9.6 (far above an illustrative threshold "
                        "of 1.5). Yet sink node 3 has degree 0, no spanning path reaches node 3, G_eff = 0, and the second-smallest "
                        "eigenvalue of the 4×4 graph Laplacian (the Fiedler algebraic connectivity) is λ₂(L) = 0. In spectral graph "
                        "terms, λ₂(L) = 0 signals a disconnected-component null mode rather than a steady balance—just as a "
                        "floating interior component (0, 0, 0, 0, 16) makes the interior Laplacian subblock singular unless "
                        "source-to-sink connectivity is checked before solving."
                    ),
                    "es": (
                        "Tercero, las aristas de conductancia nula introducen una singularidad topológica que los promedios "
                        "aritméticos pasan por alto. Tome la tupla de sumidero aislado (a, b, c, d, e) = (16, 16, 0, 0, 16): tres "
                        "enlaces anchos unen los nodos 0, 1 y 2, así que la conductancia media sobre las 5 aristas es 48/5 = 9.6 "
                        "(muy por encima de un umbral ilustrativo de 1.5). Sin embargo, el sumidero 3 tiene grado 0, ninguna ruta "
                        "alcanza el nodo 3, G_eff = 0 y el segundo menor valor propio del laplaciano 4×4 (conectividad algebraica "
                        "de Fiedler) es λ₂(L) = 0. Espectralmente, λ₂(L) = 0 indica un modo nulo por componente desconexa y no un "
                        "equilibrio —tal como un interior flotante (0, 0, 0, 0, 16) vuelve singular el subbloque interno si no se "
                        "verifica primero la conectividad entre fuente y sumidero."
                    ),
                },
            ],
        },
        {
            "id": "cross-scale-porous-thermal-fibrous",
            "h2_en": "IV · Across Scales: Porous Mortars, Thermal Bridges & Fibrous Gels",
            "h2_es": "IV · Entre Escalas: Morteros Porosos, Puentes Térmicos y Geles Fibrosos",
            "short_en": "IV · Across Scales",
            "short_es": "IV · Entre Escalas",
            "blocks": [
                {
                    "type": "table",
                    "caption_en": "Five Transport Regimes Computed in Python (Rational Fraction Solver & Jacobi Laplacian, Assumed Model Units)",
                    "caption_es": "Cinco Regímenes de Transporte Calculados en Python (Fracciones Racionales y Laplaciano Jacobi, Unidades de Modelo)",
                    "headers_en": ["Regime", "Open / Mean Proxy", "Rational G_eff", "Connectivity / λ₂", "Sieve Verdict"],
                    "headers_es": ["Régimen", "Indicador Medio", "G_eff Racional", "Conectividad / λ₂", "Veredicto"],
                    "rows": [
                        [("Uniform circular tube (r₂ = 2)", "Tubo circular uniforme (r₂ = 2)"), ("Void 1.000 · G_par 16.0", "Vacío 1.000 · G_par 16.0"), "16.0 (16/1)", ("Connected (g₂ = 16)", "Conectado (g₂ = 16)"), ("Pass (≥ 8.0)", "Pasa (≥ 8.0)")],
                        [("Half-radius series neck (r₂ = 1)", "Cuello en serie r₂ = 1"), ("Void 0.925 · G_par 14.5", "Vacío 0.925 · G_par 14.5"), "6.4 (32/5)", ("Connected (g₂ = 1)", "Conectado (g₂ = 1)"), ("Fail (< 8.0; −60.0%)", "Falla (< 8.0; −60.0%)")],
                        [("Pinched series tube (r₂ = 0)", "Tubo en serie cerrado (r₂ = 0)"), ("Void 0.900 · G_par 14.4", "Vacío 0.900 · G_par 14.4"), "0.0 (0/1)", ("Blocked (g₂ = 0)", "Bloqueado (g₂ = 0)"), ("Reject (choked)", "Rechazar (cerrado)")],
                        [("Isolated-sink bridge (16, 16, 0, 0, 16)", "Puente sumidero aislado (16, 16, 0, 0, 16)"), ("Mean edge g = 9.6", "Media de aristas g = 9.6"), "0.0 (0/1)", ("Disconnected (λ₂ = 0)", "Desconectado (λ₂ = 0)"), ("Reject (no path)", "Rechazar (sin ruta)")],
                        [("1D parallel thermal bridge (9:1)", "Puente térmico paralelo 1D (9:1)"), ("Harmonic proxy 1.103", "Media armónica 1.103"), "2.50 (5/2)", ("Parallel shunt (2.266×)", "Derivación paralela (2.266×)"), ("Fail (> 1.50 budget)", "Falla (> 1.50 límite)")],
                    ],
                },
                {
                    "type": "bridge",
                    "kicker_en": "Cross-Scale Pairing with ES.13 · Static Shape vs. Spanning Transport",
                    "kicker_es": "Par entre Escalas con ES.13 · Forma Estática frente a Transporte Continuo",
                    "title_en": "ES.13 audits whether a surface embeds cleanly; ES.14 audits whether a spanning pathway conducts",
                    "title_es": "ES.13 audita si una superficie se sumerge sin cruces; ES.14 audita si una ruta continua conduce",
                    "paras": [
                        (
                            "In Movement V, Essay ES.13 examined static spatial embedding and local wall clearance, whereas ES.14 "
                            "examines how connectivity and series-versus-parallel arrangement govern steady transport. Both reveal "
                            "the same structural blind spot: global volume integrals and arithmetic averages smear out a local "
                            "pinch or a thin bypass.",
                            "En el Movimiento V, el Ensayo ES.13 examinó la inmersión espacial estática y la holgura local, mientras "
                            "que ES.14 examina cómo la conectividad y el arreglo en serie o en paralelo gobiernan el transporte "
                            "estacionario. Ambos revelan el mismo punto ciego: las integrales globales y los promedios aritméticos "
                            "diluyen un estrangulamiento local o una derivación delgada.",
                        ),
                    ],
                },
                {
                    "type": "p",
                    "en": (
                        "In porous civil materials and soils, primary literature across seven decades separates bulk porosity from "
                        "permeability and spanning pore connectivity. Brinkman (1949, DOI 10.1007/bf02120313) formulated the "
                        "viscous force balance on fluid moving through dense particle swarms; Broadbent and Hammersley (1957, "
                        "DOI 10.1017/s0305004100032680) introduced percolation processes for spanning connectivity in random "
                        "media, later measured to high numerical precision by Newman and Ziff (2000, DOI 10.1103/physrevlett.85.4104) "
                        "and Wang et al. (2013, DOI 10.1103/physreve.87.052107). For unsaturated soils, Mualem (1976, "
                        "DOI 10.1029/wr012i003p00513) and van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) "
                        "developed hydraulic conductivity models built on pore-size distributions and connectivity rather than total "
                        "void fraction. At the 3D imaging scale, Robins et al. (2016, DOI 10.1002/2015wr017937) extracted "
                        "percolating length scales from micro-CT images of porous materials via topological persistence, and "
                        "Isebaert et al. (2016, DOI 10.1617/s11527-016-0829-1) examined permeability estimation in natural "
                        "hydraulic lime mortars."
                    ),
                    "es": (
                        "En materiales civiles porosos y suelos, siete décadas de literatura primaria separan la porosidad global "
                        "de la permeabilidad y la conectividad de poros. Brinkman (1949, DOI 10.1007/bf02120313) formuló el "
                        "balance viscoso del fluido a través de enjambres densos de partículas; Broadbent y Hammersley (1957, "
                        "DOI 10.1017/s0305004100032680) introdujeron los procesos de percolación para la conectividad continua en "
                        "medios aleatorios, calculados con alta precisión numérica por Newman y Ziff (2000, "
                        "DOI 10.1103/physrevlett.85.4104) y Wang et al. (2013, DOI 10.1103/physreve.87.052107). En suelos no "
                        "saturados, Mualem (1976, DOI 10.1029/wr012i003p00513) y van Genuchten (1980, "
                        "DOI 10.2136/sssaj1980.03615995004400050002x) construyeron modelos de conductividad hidráulica a partir "
                        "de distribuciones de poros y conectividad más que de la fracción vacía total. A escala de micro-TC 3D, "
                        "Robins et al. (2016, DOI 10.1002/2015wr017937) extrajeron escalas percolantes mediante persistencia "
                        "topológica, e Isebaert et al. (2016, DOI 10.1617/s11527-016-0829-1) estudiaron la permeabilidad en "
                        "morteros de cal hidráulica natural."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Flipping from series to parallel reverses which average fails. Consider a 1D pure-conduction wall model "
                        "(neglecting lateral spreading and surface convection) where 90% of the facade width is insulated (g₁ = 1) "
                        "and a 10% structural slab edge acts as a conductive bridge (g₂ = 16). Misapplying the harmonic series "
                        "formula predicts G_ser = 32/29 ≈ 1.103 (below an illustrative flux budget of 1.50), whereas the actual 1D "
                        "parallel sum is G_par = 5/2 = 2.50—2.266× higher heat loss. Although no-slip fluid boundary conditions "
                        "differ physically from Dirichlet or Neumann thermal boundaries, both 1D linear-response models share the "
                        "same arithmetic–harmonic bound gap."
                    ),
                    "es": (
                        "Cambiar de serie a paralelo invierte qué promedio falla. Considere un modelo 1D de conducción pura en un "
                        "muro (omitiendo dispersión lateral y convección superficial) donde el 90% del ancho está aislado (g₁ = 1) "
                        "y un borde estructural del 10% actúa como puente conductor (g₂ = 16). Aplicar mal la fórmula armónica "
                        "en serie predice G_ser = 32/29 ≈ 1.103 (por debajo de un límite ilustrativo de 1.50), mientras la suma "
                        "paralela 1D real es G_par = 5/2 = 2.50 —una pérdida térmica 2.266× mayor. Aunque las condiciones de "
                        "contorno sin deslizamiento en fluidos difieren físicamente de las fronteras térmicas de Dirichlet o "
                        "Neumann, ambos modelos 1D de respuesta lineal comparten la misma brecha entre cotas aritmética y armónica."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "At the micrometer and nanometer scales, fibrous porous media show the same sensitivity to spanning open "
                        "pathways versus dead-end pockets. Jackson and James (1986, DOI 10.1002/cjce.5450640302) analyzed the "
                        "permeability of fibrous porous media as a function of fiber geometry and solid volume fraction, and "
                        "Button et al. (2012, DOI 10.1126/science.1223012) described how the airway periciliary brush separates "
                        "the overlying mucus layer from airway epithelia in cystic fibrosis research. Across porous stone, "
                        "building envelopes, and fibrous gels, bulk void content is only a starting inventory; assessing steady "
                        "transport requires knowing whether pathways span the domain and whether local constrictions sit in series "
                        "or in parallel."
                    ),
                    "es": (
                        "A escalas micrométrica y nanométrica, los medios fibrosos porosos muestran la misma sensibilidad frente a "
                        "rutas abiertas continuas versus bolsas sin salida. Jackson y James (1986, DOI 10.1002/cjce.5450640302) "
                        "analizaron la permeabilidad de medios porosos fibrosos en función de la geometría de fibras y la fracción "
                        "sólida, y Button et al. (2012, DOI 10.1126/science.1223012) describieron cómo el cepillo periciliar "
                        "separa la capa de moco del epitelio respiratorio en la investigación de fibrosis quística. Entre piedra "
                        "porosa, envolventes y geles fibrosos, el contenido vacío global es solo un inventario inicial; evaluar el "
                        "transporte estacionario exige saber si existen rutas continuas y si las constricciones están en serie o en paralelo."
                    ),
                },
            ],
        },
        {
            "id": "lean4-verification-and-boundary",
            "h2_en": "V · Machine-Checked Lean 4 Algebra & Falsifiable Boundary",
            "h2_es": "V · Álgebra Verificada en Lean 4 y Frontera de Falsación",
            "short_en": "V · Lean 4 & Boundary",
            "short_es": "V · Lean 4 y Frontera",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "To check every discrete integer inequality without floating-point rounding or silent division by zero, "
                        "PorosityThroatSieve.lean compiles 11 theorems in pure Lean 4 Prelude with zero external imports, zero "
                        "axioms, and no incomplete steps. Theorems (1)–(4) check SI dimensional homogeneity across L, L², L³, "
                        "dimensionless porosity, and L⁴, the cleared-denominator Wiener gap identity w₁ w₂ (g₁ − g₂)², the strict "
                        "series-below-parallel inequality for w₁, w₂ > 0 and g₁ ≠ g₂, and the equality equivalence "
                        "G_par = G_ser ↔ g₁ = g₂. Theorems (5)–(7) check the half-radius (37/40 void, 32/5 conductance), "
                        "quarter-radius (> 23× ratio), and pinched-throat (9/10 void, zero series numerator) witnesses."
                    ),
                    "es": (
                        "Para revisar cada desigualdad entera discreta sin redondeo flotante ni divisiones silenciosas entre cero, "
                        "PorosityThroatSieve.lean compila 11 teoremas en Lean 4 Prelude puro con cero imports externos, cero "
                        "axiomas y sin pasos incompletos. Los teoremas (1)–(4) revisan la homogeneidad dimensional SI en L, L², "
                        "L³, porosidad adimensional y L⁴, la identidad de brecha de Wiener w₁ w₂ (g₁ − g₂)², la desigualdad "
                        "estricta serie menor que paralelo para w₁, w₂ > 0 y g₁ ≠ g₂, y la equivalencia G_par = G_ser ↔ g₁ = g₂. "
                        "Los teoremas (5)–(7) verifican los testigos de medio radio (37/40 vacío, conductancia 32/5), cuarto de "
                        "radio (razón > 23×) y garganta cerrada (9/10 vacío, numerador serie nulo)."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "The remaining four Lean 4 theorems (8)–(11) check the unconditional Wheatstone cross-throat identity "
                        "N(e₂) D(e₁) − N(e₁) D(e₂) = (e₂ − e₁)(a d − b c)² and deduce balanced-bridge invariance (a d = b c) and "
                        "cross-throat Rayleigh monotonicity (e₁ ≤ e₂ with positive denominators) as corollaries. They also check "
                        "the asymmetric (16, 1, 1, 16) jump (32/17 to 304/49), the isolated-sink witness (16, 16, 0, 0, 16), the "
                        "1D thermal-bridge ratio (145/64 > 2), and the 5-regime classifier table. What Lean does not "
                        "cover—floating-point Jacobi eigenvalues λ₂(L), rational pivoted row reduction in Python, and browser DOM "
                        "parity—is checked by verify_essay_porosity_throat.py, which exits non-zero under --planted-defect."
                    ),
                    "es": (
                        "Los cuatro teoremas restantes en Lean 4 (8)–(11) verifican la identidad incondicional del puente "
                        "N(e₂) D(e₁) − N(e₁) D(e₂) = (e₂ − e₁)(a d − b c)² y deducen la invariancia equilibrada (a d = b c) y la "
                        "monotonicidad de Rayleigh en la garganta cruzada (e₁ ≤ e₂ con denominadores positivos) como corolarios. "
                        "También revisan el salto asimétrico (16, 1, 1, 16) (de 32/17 a 304/49), el testigo de sumidero aislado "
                        "(16, 16, 0, 0, 16), la razón del puente térmico 1D (145/64 > 2) y el clasificador de 5 regímenes. Lo que "
                        "Lean no cubre —valores propios λ₂(L) por Jacobi, reducción racional por filas en Python y paridad DOM— lo "
                        "revisa verify_essay_porosity_throat.py, que falla en cerrado bajo --planted-defect."
                    ),
                },
                {
                    "type": "p",
                    "en": (
                        "Hypothesis and falsification boundary (Tier T0/T1 mathematical and illustrative physical model; an "
                        "explanation, not a hydraulic, structural, thermal, or clinical design method): Bulk void fraction or "
                        "arithmetic-mean conductance does not separate a conducting pathway from a choked series constriction or an "
                        "isolated-sink graph. Likewise, harmonic averaging underestimates parallel conductive shunts. Finite "
                        "admissibility checks for passive linear networks require source-to-sink connectivity (λ₂ > 0 on the "
                        "spanning component) plus rational or bounded nodal effective conductance G_eff. Exhibiting a passive "
                        "non-negative 4-node resistor bridge where increasing an edge conductance strictly lowers G_eff, a "
                        "two-segment positive-weight stack where G_ser > G_par, or a refutation of PorosityThroatSieve.lean "
                        "would falsify this hypothesis."
                    ),
                    "es": (
                        "Hipótesis y frontera de falsación (modelo matemático y físico ilustrativo Nivel T0/T1; una explicación, "
                        "no un método de diseño hidráulico, estructural, térmico ni clínico): La fracción vacía global o la "
                        "conductancia aritmética media no separan una ruta conductora de una constricción en serie cerrada ni de "
                        "un grafo con sumidero aislado. Del mismo modo, el promedio armónico subestima las derivaciones paralelas. "
                        "Verificar admisibilidad en redes pasivas lineales exige conectividad fuente-sumidero (λ₂ > 0 en la "
                        "componente conexa) más conductancia nodal efectiva G_eff. Exhibir un puente resistivo pasivo no negativo "
                        "de 4 nodos donde aumentar una arista reduzca estrictamente G_eff, un par positivo donde G_ser > G_par, o "
                        "una refutación de PorosityThroatSieve.lean falsaría esta hipótesis."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Bounds vs. 3D Network Values",
            "label_es": "Nota al Margen 1 · Cotas frente a Valores 3D",
            "en": (
                "G_ser and G_par equal the layer conductance only for 1D stacks; in 2D/3D porous media they serve as "
                "two-sided Wiener bounds (G_ser ≤ G_eff ≤ G_par), with G_eff set by spanning geometry."
            ),
            "es": (
                "G_ser y G_par igualan la conductancia solo en capas 1D; en medios porosos 2D/3D actúan como cotas "
                "bilaterales de Wiener (G_ser ≤ G_eff ≤ G_par), con G_eff fijada por la geometría continua."
            ),
        },
        {
            "label_en": "Sidenote 2 · Idealized Poiseuille Scope",
            "label_es": "Nota al Margen 2 · Alcance Idealizado de Poiseuille",
            "en": (
                "Normalized g = r⁴ assumes steady, fully-developed laminar Newtonian flow in long circular tubes; "
                "contraction, Sampson, roughness, turbulent, and nanoscale slip losses are excluded from the 1D witness."
            ),
            "es": (
                "La normalización g = r⁴ supone flujo laminar newtoniano estacionario en tubos circulares largos; las "
                "pérdidas por contracción, Sampson, rugosidad, turbulencia y deslizamiento quedan fuera del testigo 1D."
            ),
        },
        {
            "label_en": "Sidenote 3 · Singularity & Null Modes",
            "label_es": "Nota al Margen 3 · Singularidad y Modos Nulos",
            "en": (
                "At (16, 16, 0, 0, 16), λ₂(L) = 0 marks a disconnected component rather than equilibrium; BFS connectivity "
                "guards the rational nodal solver against singular floating interior subblocks such as (0, 0, 0, 0, 16)."
            ),
            "es": (
                "En (16, 16, 0, 0, 16), λ₂(L) = 0 señala una componente desconexa y no equilibrio; la conectividad BFS "
                "protege al solucionador racional frente a subbloques flotantes singulares como (0, 0, 0, 0, 16)."
            ),
        },
        {
            "label_en": "Sidenote 4 · Assumed Model Inputs (Derived, Not Measured)",
            "label_es": "Nota al Margen 4 · Entradas Supuestas (Derivado, No Medido)",
            "en": (
                "Dimensionless tube radii (r₁ = 2, r₂ ∈ [0, 2]), bridge conductances (1, 16), and illustrative thresholds "
                "(8.0, 1.50) are model inputs (DERIVED, NOT MEASURED), not engineering codes or clinical specifications."
            ),
            "es": (
                "Los radios adimensionales (r₁ = 2, r₂ ∈ [0, 2]), conductancias (1, 16) y umbrales ilustrativos (8.0, 1.50) "
                "son entradas de modelo (DERIVADO, NO MEDIDO), no normas de ingeniería ni especificaciones clínicas."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES14-BRINKMAN1949",
            "citation": "Brinkman, H. C. — A calculation of the viscous force exerted by a flowing fluid on a dense swarm of particles, Flow, Turbulence and Combustion 1, 27–34",
            "doi": "10.1007/bf02120313",
            "year": 1949,
            "role_en": "Reference for viscous force balance of fluid flowing through dense porous particle swarms.",
            "role_es": "Referencia para el balance de fuerza viscosa de un fluido en enjambres porosos densos.",
        },
        {
            "id": "ES14-BROADBENT1957",
            "citation": "Broadbent, S. R., & Hammersley, J. M. — Percolation processes, Mathematical Proceedings of the Cambridge Philosophical Society 53(3), 629–641",
            "doi": "10.1017/s0305004100032680",
            "year": 1957,
            "role_en": "Foundational reference introducing percolation processes and spanning connectivity in random media.",
            "role_es": "Referencia fundacional sobre procesos de percolación y conectividad continua en medios aleatorios.",
        },
        {
            "id": "ES14-MUALEM1976",
            "citation": "Mualem, Y. — A new model for predicting the hydraulic conductivity of unsaturated porous media, Water Resources Research 12(3), 513–522",
            "doi": "10.1029/wr012i003p00513",
            "year": 1976,
            "role_en": "Reference for hydraulic conductivity modeling of unsaturated porous media from pore connectivity.",
            "role_es": "Referencia para el modelado de conductividad hidráulica en medios porosos no saturados.",
        },
        {
            "id": "ES14-VANGENUCHTEN1980",
            "citation": "van Genuchten, M. Th. — A Closed-form Equation for Predicting the Hydraulic Conductivity of Unsaturated Soils, Soil Science Society of America Journal 44(5), 892–898",
            "doi": "10.2136/sssaj1980.03615995004400050002x",
            "year": 1980,
            "role_en": "Reference for closed-form hydraulic conductivity relations in unsaturated soils.",
            "role_es": "Referencia para ecuaciones cerradas de conductividad hidráulica en suelos no saturados.",
        },
        {
            "id": "ES14-JACKSON1986",
            "citation": "Jackson, G. W., & James, D. F. — The permeability of fibrous porous media, The Canadian Journal of Chemical Engineering 64(3), 364–374",
            "doi": "10.1002/cjce.5450640302",
            "year": 1986,
            "role_en": "Reference on permeability scaling in fibrous porous media.",
            "role_es": "Referencia sobre la escala de permeabilidad en medios porosos fibrosos.",
        },
        {
            "id": "ES14-NEWMAN2000",
            "citation": "Newman, M. E. J., & Ziff, R. M. — Efficient Monte Carlo Algorithm and High-Precision Results for Percolation, Physical Review Letters 85(19), 4104–4107",
            "doi": "10.1103/physrevlett.85.4104",
            "year": 2000,
            "role_en": "Reference for high-precision percolation threshold computation on discrete networks.",
            "role_es": "Referencia para el cálculo de alta precisión de umbrales de percolación en redes discretas.",
        },
        {
            "id": "ES14-BUTTON2012",
            "citation": "Button, B., Cai, L.-H., Ehre, C., Kesimer, M., Hill, D. B., Sheehan, J. K., Boucher, R. C., & Rubinstein, M. — A Periciliary Brush Promotes the Lung Health by Separating the Mucus Layer from Airway Epithelia, Science 337(6097), 937–941",
            "doi": "10.1126/science.1223012",
            "year": 2012,
            "role_en": "Reference on how the airway periciliary brush separates the mucus layer from airway epithelia.",
            "role_es": "Referencia sobre cómo el cepillo periciliar separa la capa de moco del epitelio respiratorio.",
        },
        {
            "id": "ES14-WANG2013",
            "citation": "Wang, J., Zhou, Z., Zhang, W., Garoni, T. M., & Deng, Y. — Bond and site percolation in three dimensions, Physical Review E 87(5), 052107",
            "doi": "10.1103/physreve.87.052107",
            "year": 2013,
            "role_en": "Reference for three-dimensional bond and site percolation thresholds.",
            "role_es": "Referencia para umbrales de percolación de enlaces y sitios en tres dimensiones.",
        },
        {
            "id": "ES14-ROBINS2016",
            "citation": "Robins, V., Saadatfar, M., Delgado-Friedrichs, O., & Sheppard, A. P. — Percolating length scales from topological persistence analysis of micro-CT images of porous materials, Water Resources Research 52(1), 315–329",
            "doi": "10.1002/2015wr017937",
            "year": 2016,
            "role_en": "Reference for extracting percolating critical throat length scales from 3D micro-CT images of porous materials.",
            "role_es": "Referencia para extraer escalas críticas de gargantas percolantes en imágenes micro-TC 3D de materiales porosos.",
        },
        {
            "id": "ES14-ISEBAERT2016",
            "citation": "Isebaert, A., Van Parys, L., & Cnudde, V. — An empirical method for the estimation of permeability in natural hydraulic lime mortars, Materials and Structures 49, 4399–4410",
            "doi": "10.1617/s11527-016-0829-1",
            "year": 2016,
            "role_en": "Reference on permeability estimation in natural hydraulic lime mortars.",
            "role_es": "Referencia sobre la estimación de permeabilidad en morteros de cal hidráulica natural.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_porosity_throat.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, rational Wiener and "
        "Kirchhoff bridge solvers, 11-theorem Lean 4 Prelude companion, and Python verifier were drafted with AI "
        "assistance and checked against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los núcleos racionales "
        "de Wiener y Kirchhoff, los 11 teoremas en Lean 4 Prelude y el verificador en Python se redactaron con apoyo de "
        "IA y DOIs en caché."
    ),
}
