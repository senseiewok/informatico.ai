"""Folio M.01: independent Shimura genus vs P^1(Z/NZ) coset-cycle verification, Fermat
exponent reduction, named negative controls, Node ES-module solver parity, Scite cache
sync, and improve-mode word-count reduction bounds."""
from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.folios import headlines  # noqa: E402
from tools.folios.math import m01  # noqa: E402


def _js_round_half_up(val: float) -> int:
    return math.floor(val + 0.5)


def euler_phi(m: int) -> int:
    if isinstance(m, bool) or not isinstance(m, int) or m < 1:
        raise ValueError("Totient input must be a positive integer")
    res = m
    rem = m
    f = 2
    while f * f <= rem:
        if rem % f == 0:
            while rem % f == 0:
                rem //= f
            res -= res // f
        f += 1
    if rem > 1:
        res -= res // rem
    return res


def prime_factorization(n: int) -> list[tuple[int, int]]:
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError("Modular level N must be an integer >= 2")
    factors: list[tuple[int, int]] = []
    rem = n
    q = 2
    while q * q <= rem:
        if rem % q == 0:
            exp = 0
            while rem % q == 0:
                rem //= q
                exp += 1
            factors.append((q, exp))
        q += 1
    if rem > 1:
        factors.append((rem, 1))
    return factors


def shimura_cusp_dim_method_a(n: int, *, use_naive_squarefree_cusps: bool = False) -> dict[str, int]:
    """Method A: Classical Shimura (1971) multiplicative arithmetic genus formula for X_0(N)."""
    factors = prime_factorization(n)
    mu = 1
    nu2 = 0 if (n % 4 == 0) else 1
    nu3 = 0 if (n % 9 == 0) else 1
    for q, exp in factors:
        mu *= (q ** (exp - 1)) * (q + 1)
        if nu2 != 0:
            chi4 = 0 if q == 2 else (1 if q % 4 == 1 else -1)
            nu2 *= 1 + chi4
        if nu3 != 0:
            chi3 = 0 if q == 3 else (1 if q % 3 == 1 else -1)
            nu3 *= 1 + chi3

    if use_naive_squarefree_cusps:
        nu_inf = 2 ** len(factors)
        true_nu_inf = sum(euler_phi(math.gcd(d, n // d)) for d in range(1, n + 1) if n % d == 0)
        if nu_inf != true_nu_inf:
            raise ValueError(
                f"Naive 2^omega cusp count fails at non-squarefree N={n}: got {nu_inf}, expected {true_nu_inf}"
            )
    else:
        nu_inf = sum(euler_phi(math.gcd(d, n // d)) for d in range(1, n + 1) if n % d == 0)

    numerator = 12 + mu - 3 * nu2 - 4 * nu3 - 6 * nu_inf
    if numerator < 0 or numerator % 12 != 0:
        raise ValueError(f"Non-integral Shimura genus numerator {numerator} at N={n}")
    return {
        "N": n,
        "mu": mu,
        "nu2": nu2,
        "nu3": nu3,
        "nu_inf": nu_inf,
        "dim": numerator // 12,
    }


def projective_line_cosets_method_b(n: int) -> dict[str, int]:
    """Method B (independent): Enumerate P^1(Z/NZ) and PSL_2(Z) generator cycles via Riemann-Hurwitz."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 2:
        raise ValueError("Modular level N must be an integer >= 2")

    units = [u for u in range(1, n) if math.gcd(u, n) == 1]

    def canon(c: int, d: int) -> tuple[int, int]:
        c_mod = c % n
        d_mod = d % n
        return min(((u * c_mod) % n, (u * d_mod) % n) for u in units)

    cosets_set: set[tuple[int, int]] = set()
    for c in range(n):
        for d in range(n):
            if math.gcd(math.gcd(c, d), n) == 1:
                cosets_set.add(canon(c, d))
    cosets = sorted(cosets_set)
    idx_of = {pt: i for i, pt in enumerate(cosets)}

    perm_s = [idx_of[canon(d, -c)] for c, d in cosets]
    perm_r = [idx_of[canon(d, d - c)] for c, d in cosets]
    perm_t = [idx_of[canon(c, c + d)] for c, d in cosets]

    def count_cycles_and_fixed(perm: list[int]) -> tuple[int, int]:
        seen = [False] * len(perm)
        cycles = 0
        fixed = 0
        for i in range(len(perm)):
            if perm[i] == i:
                fixed += 1
            if not seen[i]:
                cycles += 1
                cur = i
                while not seen[cur]:
                    seen[cur] = True
                    cur = perm[cur]
        return cycles, fixed

    c_s, fix_s = count_cycles_and_fixed(perm_s)
    c_r, fix_r = count_cycles_and_fixed(perm_r)
    c_t, _ = count_cycles_and_fixed(perm_t)
    mu = len(cosets)
    two_minus_2g = c_s + c_r + c_t - mu
    if (2 - two_minus_2g) % 2 != 0 or (2 - two_minus_2g) < 0:
        raise ValueError(f"Invalid topological Euler characteristic {two_minus_2g} at N={n}")
    genus = (2 - two_minus_2g) // 2
    return {
        "N": n,
        "mu": mu,
        "nu2": fix_s,
        "nu3": fix_r,
        "nu_inf": c_t,
        "dim": genus,
    }


def check_frey_2adic_semistability(p: int, a: int = -1, b: int = 2, c: int = 1) -> int:
    """Verify 2-adic valuation of 2^(-8)(abc)^(2p) under Frey normalization gcd(a,b,c)=1, 2|b, a==-1 (mod 4)."""
    if isinstance(p, bool) or not isinstance(p, int):
        raise ValueError("Exponent p must be an integer")
    if p == 2 and 3 * 3 + 4 * 4 == 5 * 5:
        raise ValueError("Pythagorean counterexample 3^2 + 4^2 = 5^2 at p=2")
    if p < 3:
        raise ValueError("Fermat exponent p must be >= 3")
    if a == 0 or b == 0 or c == 0:
        raise ValueError("Nonzero triple required")
    if math.gcd(math.gcd(abs(a), abs(b)), abs(c)) != 1 or (b % 2 != 0) or (a % 4 != 3):
        raise ValueError("Frey normalization requires gcd(a,b,c)=1, 2|b, and a == -1 (mod 4)")
    prod = abs(a * b * c)
    v2_abc = 0
    while prod % 2 == 0:
        prod //= 2
        v2_abc += 1
    v2_disc = 2 * p * v2_abc - 8
    if v2_disc < 0:
        raise ValueError(f"Negative 2-adic valuation {v2_disc} at p={p} blocks Frey 2^(-8) scaling")
    return v2_disc


def _to_sup(num: int) -> str:
    sup_map = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    return str(num).translate(sup_map)


def evaluate_m01_js_model(p_in: int | float = 5, n_in: int | float = 2) -> dict[str, str]:
    if isinstance(p_in, bool) or not isinstance(p_in, (int, float)) or not math.isfinite(float(p_in)):
        raise ValueError("Exponent p must be finite")
    if isinstance(n_in, bool) or not isinstance(n_in, (int, float)) or not math.isfinite(float(n_in)):
        raise ValueError("Modular level N must be finite")
    p_val = max(2, min(11, _js_round_half_up(float(p_in))))
    n_val = max(2, min(37, _js_round_half_up(float(n_in))))
    if not (2 <= _js_round_half_up(float(p_in)) <= 11):
        raise ValueError("Exponent p must lie in [2, 11]")
    if not (2 <= _js_round_half_up(float(n_in)) <= 37):
        raise ValueError("Modular level N must lie in [2, 37]")

    if p_val == 2:
        r0 = "p = 2: 3² + 4² = 5² exists (Pythagorean; Fermat claim starts at p ≥ 3)"
    elif p_val == 3:
        r0 = "p = 3: Euler 1770 descent (16 ∤ 2³ blocks Frey 2⁻⁸ scaling; prime p ≥ 5 needed)"
    elif p_val in (5, 7, 11):
        r0 = f"p = {p_val} (odd prime ≥ 5): Frey Δ_E = 2⁻⁸(abc){_to_sup(2 * p_val)} · Ribet level N = 2"
    elif p_val == 4:
        r0 = "p = 4: Fermat infinite descent on x⁴ + y⁴ = z² (base case d = 4)"
    elif p_val % 4 == 0:
        r0 = f"p = {p_val}: reduces via (a{_to_sup(p_val // 4)})⁴ to d = 4 (Fermat infinite descent)"
    else:
        odd_q = next(q for q in (3, 5, 7, 11) if p_val % q == 0)
        k_quot = p_val // odd_q
        tail = "Euler 1770 case" if odd_q == 3 else "Frey–Ribet–Wiles case"
        r0 = f"p = {p_val}: reduces via (a{_to_sup(k_quot)}){_to_sup(odd_q)} to odd prime q = {odd_q} ({tail})"

    sh = shimura_cusp_dim_method_a(n_val)
    cusp_note = "zero cusp space" if sh["dim"] == 0 else "nonzero cusp forms"
    r1 = (
        f"dim S₂(Γ₀({n_val})) = {sh['dim']} "
        f"(μ = {sh['mu']}, ν₂ = {sh['nu2']}, ν₃ = {sh['nu3']}, ν_∞ = {sh['nu_inf']}; {cusp_note})"
    )
    r2 = "Fixed Text · 2^o(n) stated by its README (not checked here)"
    r3 = "Fixed Text · 29,511 theorems per README (not built here)"
    closes_zero = p_val >= 3 and sh["dim"] == 0
    return {
        "pLabel": f"p = {p_val}",
        "cLabel": f"N = {n_val}",
        "inlineP": f"p = {p_val}",
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false",
        "stage5Fill": "var(--tp-verdigris)" if closes_zero else "var(--tp-minium)",
        "badge": f"[LIVE M01] {r0} · dim S₂(Γ₀({n_val})) = {sh['dim']}",
    }


class M01SolverParityTests(unittest.TestCase):
    def test_shimura_genus_matches_projective_line_cosets_across_all_levels(self) -> None:
        zero_levels: list[int] = []
        for n_val in range(2, 38):
            m_a = shimura_cusp_dim_method_a(n_val)
            m_b = projective_line_cosets_method_b(n_val)
            self.assertEqual(m_a, m_b, f"Method A vs Method B mismatch at N={n_val}")
            if m_a["dim"] == 0:
                zero_levels.append(n_val)

        self.assertEqual(zero_levels, [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 18, 25])
        self.assertEqual(shimura_cusp_dim_method_a(2)["dim"], 0)
        self.assertEqual(shimura_cusp_dim_method_a(11)["dim"], 1)
        self.assertEqual(shimura_cusp_dim_method_a(12)["dim"], 0)
        self.assertEqual(shimura_cusp_dim_method_a(23)["dim"], 2)
        self.assertEqual(shimura_cusp_dim_method_a(30)["dim"], 3)
        self.assertEqual(shimura_cusp_dim_method_a(37)["dim"], 2)

        self.assertEqual(check_frey_2adic_semistability(5), 2)
        self.assertEqual(check_frey_2adic_semistability(7), 6)
        self.assertEqual(check_frey_2adic_semistability(11), 14)

    def test_negative_controls_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, r"Pythagorean counterexample 3\^2 \+ 4\^2 = 5\^2 at p=2"):
            check_frey_2adic_semistability(2)
        with self.assertRaisesRegex(ValueError, r"Negative 2-adic valuation -2 at p=3"):
            check_frey_2adic_semistability(3)
        with self.assertRaisesRegex(ValueError, r"Frey normalization requires gcd\(a,b,c\)=1, 2\|b, and a == -1 \(mod 4\)"):
            check_frey_2adic_semistability(5, a=2, b=-1, c=1)
        with self.assertRaisesRegex(ValueError, r"Naive 2\^omega cusp count fails at non-squarefree N=4"):
            shimura_cusp_dim_method_a(4, use_naive_squarefree_cusps=True)
        with self.assertRaisesRegex(ValueError, r"Naive 2\^omega cusp count fails at non-squarefree N=9"):
            shimura_cusp_dim_method_a(9, use_naive_squarefree_cusps=True)
        with self.assertRaisesRegex(ValueError, r"Naive 2\^omega cusp count fails at non-squarefree N=36"):
            shimura_cusp_dim_method_a(36, use_naive_squarefree_cusps=True)
        with self.assertRaisesRegex(ValueError, r"Exponent p must lie in \[2, 11\]"):
            evaluate_m01_js_model(12, 2)
        with self.assertRaisesRegex(ValueError, r"Modular level N must lie in \[2, 37\]"):
            evaluate_m01_js_model(5, 38)
        with self.assertRaisesRegex(ValueError, "Exponent p must be finite"):
            evaluate_m01_js_model(True, 2)  # type: ignore[arg-type]

    def test_default_readouts_and_node_browser_parity_for_m01(self) -> None:
        ref = evaluate_m01_js_model(5, 2)
        readouts = m01.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], ref["r0"])
        self.assertEqual(readouts[1]["value"], ref["r1"])
        self.assertEqual(readouts[2]["value"], ref["r2"])
        self.assertEqual(readouts[3]["value"], ref["r3"])
        self.assertIn("Fixed Text", readouts[2]["value"])
        self.assertIn("Fixed Text", readouts[3]["value"])
        self.assertEqual(len(m01.LONGFORM_DATA["walkthrough"]), 3)
        self.assertIn("why_it_matters", m01.LONGFORM_DATA)

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        cases = [
            (5, 2),
            (2, 2),
            (2.5, 10.5),
            (3, 2),
            (4, 4),
            (6, 9),
            (7, 11),
            (8, 12),
            (9, 25),
            (10, 36),
            (11, 37),
        ]
        harness = f"""
class El {{
  constructor(id, val = '', step = '1') {{
    this.id = id;
    this.value = String(val);
    this.step = String(step);
    this.textContent = String(val);
    this.dataset = {{}};
    this.attrs = {{}};
    this.listeners = {{}};
  }}
  addEventListener(ev, fn) {{
    if (!this.listeners[ev]) this.listeners[ev] = [];
    this.listeners[ev].push(fn);
  }}
  fire(ev) {{
    for (const fn of (this.listeners[ev] || [])) fn();
  }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const {{ initPlateSolvers }} = await import(process.argv[1]);

const liveBadge = new El('tp-m01-live-badge');
const nodes = {{
  'tp-math-prime': new El('tp-math-prime', '5', '1'),
  'tp-math-clause': new El('tp-math-clause', '2', '1'),
  'tp-math-prime-val': new El('tp-math-prime-val'),
  'tp-math-clause-val': new El('tp-math-clause-val'),
  'tp-inline-prime': new El('tp-inline-prime'),
  'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
  'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
  'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
  'tp-readout-qed-box': new El('tp-readout-qed-box'),
  'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
  'tp-svg-stage-4': new El('tp-svg-stage-4'),
  'tp-svg-stage-5': new El('tp-svg-stage-5'),
}};
globalThis.window = {{ location: {{ pathname: '/math/m01/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm01' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm01' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
initPlateSolvers();
if (!(nodes['tp-math-clause'].listeners['input'] || []).length) {{
  throw new Error('tp-math-clause missing input listener');
}}
const snap = () => ({{
  pLabel: nodes['tp-math-prime-val'].textContent,
  cLabel: nodes['tp-math-clause-val'].textContent,
  inlineP: nodes['tp-inline-prime'].textContent,
  r0: nodes['tp-readout-barrier'].textContent,
  r1: nodes['tp-readout-flux'].textContent,
  r2: nodes['tp-readout-eth'].textContent,
  r3: nodes['tp-readout-qed'].textContent,
  alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
  stage5Fill: nodes['tp-svg-stage-5'].getAttribute('fill'),
  badge: liveBadge.textContent,
}});
const out = {{ init: snap(), rows: [] }};
const pairs = {json.dumps(cases)};
for (let idx = 0; idx < pairs.length; idx += 1) {{
  const [pVal, nVal] = pairs[idx];
  nodes['tp-math-prime'].value = String(pVal);
  nodes['tp-math-clause'].value = String(nVal);
  if (idx % 2 === 0) nodes['tp-math-prime'].fire('input');
  else nodes['tp-math-clause'].fire('input');
  out.rows.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run(
            [node, "--input-type=module", "-e", harness, solvers_uri],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        for key in ("pLabel", "cLabel", "inlineP", "r0", "r1", "r2", "r3", "alert", "stage5Fill", "badge"):
            self.assertEqual(data["init"][key], ref[key])

        for (p_in, n_in), got in zip(cases, data["rows"]):
            want = evaluate_m01_js_model(p_in, n_in)
            for key in ("pLabel", "cLabel", "inlineP", "r0", "r1", "r2", "r3", "alert", "stage5Fill", "badge"):
                self.assertEqual(got[key], want[key], f"Mismatch at ({p_in}, {n_in}) field {key}")

    def test_scite_cache_headlines_and_improve_word_budget(self) -> None:
        self.assertEqual(m01.FOLIO["current_edition"], "REV 1.5")
        self.assertEqual(m01.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m01.FOLIO["primary_kernel"], "tools/folios/math/m01.py")
        self.assertEqual(m01.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(m01.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(m01.FOLIO["scite"], m01.LONGFORM_DATA["scite"])
        self.assertEqual(m01.FOLIO["scite"]["fetched_on"], "2026-11-30")
        self.assertEqual(m01.FOLIO["scite"]["citing_publications"], 2279)
        self.assertEqual(m01.FOLIO["scite"]["mentioning"], 1306)
        self.assertIn("(illustration, not data)", m01.META_3D[0])
        self.assertNotIn("Frey → QED", m01.META_3D[1])
        self.assertIn("(illustration, not data)", m01.LONGFORM_DATA["svg"])

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.2307/2118559",
            "doi:10.2307/2118560",
            "doi:10.1006/jcss.2001.1774",
            "doi:10.1145/3372885.3373824",
            "doi:10.1126/science.ade2216",
            "doi:10.1162/qss_a_00146",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])
        scite_rec = cache["scite:10.2307/2118559"]
        self.assertEqual(scite_rec["fetched"], "2026-11-30")
        self.assertEqual(scite_rec["citing_publications"], 2279)
        self.assertEqual(scite_rec["mentioning"], 1306)

        hl = headlines.HEADLINES["m01"]
        self.assertIn(hl["support_en"], m01.LONGFORM_DATA["act1_plain_bridge"])
        self.assertIn(hl["support_es"], m01.ES_TRANSLATION["plain_es"])

        en_html = (ROOT / "src" / "math" / "m01" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "math" / "m01" / "index.html").read_text(encoding="utf-8")
        self.assertIn("tools/folios/math/m01.py", en_html)
        self.assertIn("Not independently verified", en_html)
        self.assertIn("Sin verificación independiente", es_html)
        self.assertIn("(illustration, not data)", en_html)
        self.assertIn("(illustration, not data)", es_html)

        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_html, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_html, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        # Improve mode: strictly shorter than pre-edit baselines (6,248 EN / 6,291 ES) and >= 4,200 floor
        self.assertGreaterEqual(en_words, 4200)
        self.assertLess(en_words, 6248, f"EN <p> words ({en_words}) must be strictly shorter than 6,248")
        self.assertGreaterEqual(es_words, 4200)
        self.assertLess(es_words, 6291, f"ES <p> words ({es_words}) must be strictly shorter than 6,291")
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
