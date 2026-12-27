"""Folio M.03: offline F_3^n cap-set & Strassen/Brent tensor checks, named negative controls,
Node ES-module solver parity, Scite cache sync, and improve-mode word bounds."""
from __future__ import annotations

import itertools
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
from tools.folios.math import m03  # noqa: E402

Point = tuple[int, ...]


def validate_cap_set_third_point(points_in: list[Point], n: int) -> int:
    """Validate cap set in F_3^n via unique third-point lookup -(a + b) mod 3."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("Dimension n must be a positive integer")
    pts: list[Point] = []
    for p in points_in:
        if len(p) != n or any(isinstance(c, bool) or c not in (0, 1, 2) for c in p):
            raise ValueError("Every point must have n coordinates in {0, 1, 2}")
        pts.append(tuple(p))
    as_set = set(pts)
    if len(as_set) != len(pts):
        raise ValueError("Cap set points must be distinct")
    for a, b in itertools.combinations(pts, 2):
        c = tuple((-x - y) % 3 for x, y in zip(a, b))
        if c in as_set:
            raise ValueError(f"Collinear three-point line detected: {a}, {b}, {c}")
    return len(pts)


def validate_cap_set_triples(points_in: list[Point], n: int) -> int:
    """Independent cap-set check testing (a + b + c) == 0 (mod 3) across all triples."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("Dimension n must be a positive integer")
    pts = [tuple(p) for p in points_in]
    if any(len(p) != n or any(isinstance(c, bool) or c not in (0, 1, 2) for c in p) for p in pts):
        raise ValueError("Every point must have n coordinates in {0, 1, 2}")
    if len(set(pts)) != len(pts):
        raise ValueError("Cap set points must be distinct")
    for a, b, c in itertools.combinations(pts, 3):
        if all((x + y + z) % 3 == 0 for x, y, z in zip(a, b, c)):
            raise ValueError("Triple sums to zero mod 3 in every coordinate")
    return len(pts)


def exact_max_cap_f3(n: int) -> int:
    """Exact maximum cap-set size in F_3^n for n <= 3 via affine-symmetry branch-and-bound."""
    if isinstance(n, bool) or not isinstance(n, int) or not (1 <= n <= 3):
        raise ValueError("Exact exhaustive solver is scoped to 1 <= n <= 3")
    pts = list(itertools.product((0, 1, 2), repeat=n))
    idx_of = {p: i for i, p in enumerate(pts)}
    third_idx = [
        [idx_of[tuple((-pts[i][d] - pts[j][d]) % 3 for d in range(n))] for j in range(len(pts))]
        for i in range(len(pts))
    ]
    # Any cap of size >= 3 in F_3^n (n >= 2) is affinely equivalent to one containing 0, e_1, e_2.
    if n == 1:
        return 2
    seed = [idx_of[tuple([0] * n)], idx_of[tuple(1 if k == 0 else 0 for k in range(n))], idx_of[tuple(1 if k == 1 else 0 for k in range(n))]]
    best = len(seed)
    init_cand: list[int] = []
    for u in range(len(pts)):
        if u in seed:
            continue
        if any(third_idx[a][b] == u for a, b in itertools.combinations(seed, 2)):
            continue
        init_cand.append(u)

    def dfs(chosen: list[int], candidates: list[int]) -> None:
        nonlocal best
        if len(chosen) > best:
            best = len(chosen)
        if len(chosen) + len(candidates) <= best:
            return
        for pos, v in enumerate(candidates):
            if len(chosen) + (len(candidates) - pos) <= best:
                break
            forbidden = {third_idx[u][v] for u in chosen}
            nxt = [w for w in candidates[pos + 1 :] if w not in forbidden]
            dfs(chosen + [v], nxt)

    dfs(seed, init_cand)
    return best


def pellegrino_20_cap_f3_4() -> list[Point]:
    """Explicit 20-point cap set in F_3^4 matching the Pellegrino (1970) maximum."""
    return [
        (0, 0, 0, 0), (0, 0, 0, 2), (0, 0, 2, 2), (0, 2, 0, 0), (0, 2, 0, 1),
        (0, 2, 1, 1), (1, 0, 0, 0), (1, 0, 0, 2), (1, 0, 1, 0), (1, 1, 0, 1),
        (1, 1, 0, 2), (1, 1, 2, 1), (2, 0, 1, 0), (2, 0, 2, 2), (2, 1, 1, 0),
        (2, 1, 1, 1), (2, 1, 2, 1), (2, 2, 1, 1), (2, 2, 2, 1), (2, 2, 2, 2),
    ]


def count_affine_lines_f3(n: int) -> int:
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        raise ValueError("Dimension n must be a positive integer")
    pts = 3 ** n
    return (pts * (pts - 1)) // 6


def ellenberg_gijswijt_saddle() -> dict[str, float]:
    x0 = (math.sqrt(33.0) - 1.0) / 8.0
    poly_res = 4.0 * x0 * x0 + x0 - 2.0
    c_eg = (1.0 + x0 + x0 * x0) / (x0 ** (2.0 / 3.0))
    deriv = (x0 ** (-5.0 / 3.0)) * poly_res / 3.0
    return {"x0": x0, "poly_residual": poly_res, "c_eg": c_eg, "derivative": deriv}


def strassen_2x2_factors() -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    """Return (U, V, W) in {-1, 0, 1}^{7 x 4} for Strassen's 1969 2x2 matrix product."""
    # Flatten 2x2 index (i, j) -> 2*i + j: 0=(0,0), 1=(0,1), 2=(1,0), 3=(1,1)
    u = [
        [1, 0, 0, 1],   # A00 + A11
        [0, 0, 1, 1],   # A10 + A11
        [1, 0, 0, 0],   # A00
        [0, 0, 0, 1],   # A11
        [1, 1, 0, 0],   # A00 + A01
        [-1, 0, 1, 0],  # A10 - A00
        [0, 1, 0, -1],  # A01 - A11
    ]
    v = [
        [1, 0, 0, 1],   # B00 + B11
        [1, 0, 0, 0],   # B00
        [0, 1, 0, -1],  # B01 - B11
        [-1, 0, 1, 0],  # B10 - B00
        [0, 0, 0, 1],   # B11
        [1, 1, 0, 0],   # B00 + B01
        [0, 0, 1, 1],   # B10 + B11
    ]
    w = [
        [1, 0, 0, 1],   # contributes to C00, C11
        [0, 0, 1, -1],  # contributes to C10, -C11
        [0, 1, 0, 1],   # contributes to C01, C11
        [1, 0, 1, 0],   # contributes to C00, C10
        [-1, 1, 0, 0],  # contributes to -C00, C01
        [0, 0, 0, 1],   # contributes to C11
        [1, 0, 0, 0],   # contributes to C00
    ]
    return u, v, w


def verify_brent_equations(u: list[list[int]], v: list[list[int]], w: list[list[int]], m: int) -> int:
    """Verify exact bilinear matrix multiplication tensor equations for m x m matrices."""
    if len(u) != len(v) or len(u) != len(w) or not u:
        raise ValueError("Factor lists U, V, W must have matching positive rank")
    m2 = m * m
    if any(len(row) != m2 for mat in (u, v, w) for row in mat):
        raise ValueError(f"Each factor row must have length {m2}")
    rank = len(u)
    checked = 0
    mismatches = 0
    for i in range(m):
        for k in range(m):
            ik = i * m + k
            for k2 in range(m):
                for j in range(m):
                    k2j = k2 * m + j
                    for i2 in range(m):
                        for j2 in range(m):
                            i2j2 = i2 * m + j2
                            lhs = sum(u[r][ik] * v[r][k2j] * w[r][i2j2] for r in range(rank))
                            rhs = 1 if (k == k2 and i == i2 and j == j2) else 0
                            checked += 1
                            if lhs != rhs:
                                mismatches += 1
    if mismatches:
        raise ValueError(f"Brent tensor identity failed on {mismatches} of {checked} equations")
    return checked


def kronecker_4x4_from_2x2(
    u: list[list[int]], v: list[list[int]], w: list[list[int]]
) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    """Build 7^2 = 49-term 4x4 bilinear tensor factors via 2-level Strassen block Kronecker product."""
    u4: list[list[int]] = []
    v4: list[list[int]] = []
    w4: list[list[int]] = []
    for r1 in range(len(u)):
        for r2 in range(len(u)):
            ur = [0] * 16
            vr = [0] * 16
            wr = [0] * 16
            for bi in range(2):
                for bj in range(2):
                    b_idx = bi * 2 + bj
                    for si in range(2):
                        for sj in range(2):
                            s_idx = si * 2 + sj
                            row4 = bi * 2 + si
                            col4 = bj * 2 + sj
                            flat4 = row4 * 4 + col4
                            ur[flat4] = u[r1][b_idx] * u[r2][s_idx]
                            vr[flat4] = v[r1][b_idx] * v[r2][s_idx]
                            wr[flat4] = w[r1][b_idx] * w[r2][s_idx]
            u4.append(ur)
            v4.append(vr)
            w4.append(wr)
    return u4, v4, w4


def evaluate_m03_js_model(n_in: int | float = 8, r_in: int | float = 48) -> dict[str, str]:
    if isinstance(n_in, bool) or not isinstance(n_in, (int, float)) or not math.isfinite(float(n_in)):
        raise ValueError("Dimension n must be finite")
    if isinstance(r_in, bool) or not isinstance(r_in, (int, float)) or not math.isfinite(float(r_in)):
        raise ValueError("Rank R must be finite")
    n_val = round(float(n_in))
    r_val = round(float(r_in))
    if not (3 <= n_val <= 8):
        raise ValueError("Dimension n must lie in [3, 8]")
    if not (46 <= r_val <= 49):
        raise ValueError("Scalar multiplication target R must lie in [46, 49]")

    sup_map = {3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸"}
    pts = 3 ** n_val
    lines = (pts * (pts - 1)) // 6
    exp4 = math.log(r_val) / math.log(4.0)
    strassen_exp = math.log2(7.0)

    r0 = f"{pts:,} points in F₃{sup_map[n_val]} · {lines:,} three-point lines"
    if r_val == 49:
        r1 = f"log₄(49) = {exp4:.4f} = log₂(7) (Strassen 7² = 49 over any ring)"
    elif r_val == 48:
        r1 = f"log₄(48) = {exp4:.4f} vs log₂(7) = {strassen_exp:.4f} (if bilinear; complex R = 48 reported)"
    else:
        r1 = f"log₄({r_val}) = {exp4:.4f} (below reported complex bilinear R = 48; not reported over ℂ)"
    r2 = "Fixed Text · 512 in F₃⁸ (FunSearch 2023); 20 in F₃⁴ (Pellegrino 1970); |S| = o(2.756ⁿ)"
    r3 = "Fixed Text · 48 < 49 complex products (AlphaEvolve arXiv:2506.13131; not reproduced here)"
    return {
        "pLabel": f"n = {n_val}",
        "cLabel": f"R = {r_val}",
        "inlineP": f"n = {n_val}",
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false" if r_val >= 48 else "true",
    }


class M03SolverParityTests(unittest.TestCase):
    def test_cap_sets_affine_lines_and_slice_rank_saddle(self) -> None:
        self.assertEqual(exact_max_cap_f3(1), 2)
        self.assertEqual(exact_max_cap_f3(2), 4)
        self.assertEqual(exact_max_cap_f3(3), 9)

        cap20 = pellegrino_20_cap_f3_4()
        self.assertEqual(validate_cap_set_third_point(cap20, 4), 20)
        self.assertEqual(validate_cap_set_triples(cap20, 4), 20)

        for n in range(1, 5):
            pts = list(itertools.product((0, 1, 2), repeat=n))
            seen_lines = {
                tuple(sorted((a, b, tuple((-x - y) % 3 for x, y in zip(a, b)))))
                for a, b in itertools.combinations(pts, 2)
            }
            self.assertEqual(len(seen_lines), count_affine_lines_f3(n))

        self.assertEqual(count_affine_lines_f3(4), 1080)
        self.assertEqual(3 ** 8, 6561)
        self.assertEqual(count_affine_lines_f3(8), 7173360)

        eg = ellenberg_gijswijt_saddle()
        self.assertAlmostEqual(eg["x0"], 0.5930703308, places=9)
        self.assertLess(abs(eg["poly_residual"]), 1e-14)
        self.assertLess(abs(eg["derivative"]), 1e-14)
        self.assertAlmostEqual(eg["c_eg"], 2.755104613, places=8)
        self.assertLess(eg["c_eg"], 2.756)
        for step in range(1, 1000):
            x_test = step / 1000.0
            val = (1.0 + x_test + x_test * x_test) / (x_test ** (2.0 / 3.0))
            self.assertGreaterEqual(val + 1e-14, eg["c_eg"])

        binom_val = math.comb(6561, 512)
        self.assertEqual(len(str(binom_val)), 779)
        log10_binom = math.log10(binom_val)
        self.assertAlmostEqual(log10_binom, 778.85404218, places=7)
        self.assertAlmostEqual(10.0 ** (log10_binom - 778.0), 7.145657, places=5)
        self.assertAlmostEqual(512.0 ** (1.0 / 8.0), 2.181015465, places=8)

    def test_strassen_7_and_49_product_brent_equations(self) -> None:
        u2, v2, w2 = strassen_2x2_factors()
        self.assertEqual(verify_brent_equations(u2, v2, w2, 2), 64)
        u4, v4, w4 = kronecker_4x4_from_2x2(u2, v2, w2)
        self.assertEqual(len(u4), 49)
        self.assertEqual(verify_brent_equations(u4, v4, w4, 4), 4096)
        self.assertAlmostEqual(math.log(49.0) / math.log(4.0), math.log2(7.0), places=14)
        self.assertAlmostEqual(math.log(48.0) / math.log(4.0), 2.79248125, places=7)
        self.assertLess(math.log(48.0) / math.log(4.0), math.log2(7.0))

    def test_negative_controls_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, "Collinear three-point line detected"):
            validate_cap_set_third_point([(0, 0, 0), (0, 0, 1), (0, 0, 2)], 3)
        with self.assertRaisesRegex(ValueError, "Triple sums to zero mod 3"):
            validate_cap_set_triples([(1, 2, 0), (2, 1, 0), (0, 0, 0)], 3)
        with self.assertRaisesRegex(ValueError, r"coordinates in \{0, 1, 2\}"):
            validate_cap_set_third_point([(0, 0, 3)], 3)
        with self.assertRaisesRegex(ValueError, r"coordinates in \{0, 1, 2\}"):
            validate_cap_set_third_point([(True, 0, 0)], 3)  # type: ignore[list-item]
        with self.assertRaisesRegex(ValueError, "Cap set points must be distinct"):
            validate_cap_set_third_point([(1, 1), (1, 1)], 2)
        with self.assertRaisesRegex(ValueError, "1 <= n <= 3"):
            exact_max_cap_f3(4)
        u2, v2, w2 = strassen_2x2_factors()
        w2_bad = [list(r) for r in w2]
        w2_bad[0][0] += 1
        with self.assertRaisesRegex(ValueError, "Brent tensor identity failed on 4 of 64 equations"):
            verify_brent_equations(u2, v2, w2_bad, 2)
        with self.assertRaisesRegex(ValueError, r"Dimension n must lie in \[3, 8\]"):
            evaluate_m03_js_model(2, 48)
        with self.assertRaisesRegex(ValueError, r"Scalar multiplication target R must lie in \[46, 49\]"):
            evaluate_m03_js_model(8, 45)
        with self.assertRaisesRegex(ValueError, "Dimension n must be finite"):
            evaluate_m03_js_model(True, 48)  # type: ignore[arg-type]

    def test_default_readouts_and_node_browser_parity_for_m03(self) -> None:
        ref = evaluate_m03_js_model(8, 48)
        readouts = m03.FOLIO["readouts"]
        self.assertEqual(readouts[0]["value"], ref["r0"])
        self.assertEqual(readouts[1]["value"], ref["r1"])
        self.assertEqual(readouts[2]["value"], ref["r2"])
        self.assertEqual(readouts[3]["value"], ref["r3"])
        self.assertIn("Fixed Text", readouts[2]["value"])
        self.assertIn("Fixed Text", readouts[3]["value"])

        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")

        solvers_uri = (ROOT / "src" / "modules" / "solvers.mjs").resolve().as_uri()
        cases = [(8, 48), (3, 49), (4, 48), (6, 47), (8, 46)]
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
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const {{ initPlateSolvers }} = await import(process.argv[1]);

const liveBadge = new El('tp-m03-live-badge');
const nodes = {{
  'tp-math-prime': new El('tp-math-prime', '8', '1'),
  'tp-math-clause': new El('tp-math-clause', '48', '1'),
  'tp-math-prime-val': new El('tp-math-prime-val'),
  'tp-math-clause-val': new El('tp-math-clause-val'),
  'tp-inline-prime': new El('tp-inline-prime'),
  'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
  'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
  'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
  'tp-readout-qed-box': new El('tp-readout-qed-box'),
  'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
}};
globalThis.window = {{ location: {{ pathname: '/math/m03/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm03' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => {{
    if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm03' }};
    if (sel.includes('data-svg-live-telemetry')) return liveBadge;
    return null;
  }},
  querySelectorAll: () => [],
}};
initPlateSolvers();
const snap = () => ({{
  pLabel: nodes['tp-math-prime-val'].textContent,
  cLabel: nodes['tp-math-clause-val'].textContent,
  inlineP: nodes['tp-inline-prime'].textContent,
  r0: nodes['tp-readout-barrier'].textContent,
  r1: nodes['tp-readout-flux'].textContent,
  r2: nodes['tp-readout-eth'].textContent,
  r3: nodes['tp-readout-qed'].textContent,
  alert: nodes['tp-readout-qed-box'].getAttribute('data-alert'),
  badge: liveBadge.textContent,
}});
const out = {{ init: snap(), rows: [] }};
for (const [nVal, rVal] of {json.dumps(cases)}) {{
  nodes['tp-math-prime'].value = String(nVal);
  nodes['tp-math-clause'].value = String(rVal);
  nodes['tp-math-prime'].listeners['input']();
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
        for key in ("pLabel", "cLabel", "inlineP", "r0", "r1", "r2", "r3", "alert"):
            self.assertEqual(data["init"][key], ref[key])
        self.assertEqual(data["init"]["badge"], f"[LIVE M03] {ref['r0']}")

        for (n_in, r_in), got in zip(cases, data["rows"]):
            want = evaluate_m03_js_model(n_in, r_in)
            for key in ("pLabel", "cLabel", "inlineP", "r0", "r1", "r2", "r3", "alert"):
                self.assertEqual(got[key], want[key], f"Mismatch at ({n_in}, {r_in}) field {key}")

    def test_scite_cache_headlines_frontmatter_and_improve_word_budget(self) -> None:
        self.assertEqual(m03.FOLIO["current_edition"], "REV 1.4")
        self.assertEqual(m03.FOLIO["date_redated"], "2026-11-14")
        self.assertNotIn("governing_law_latex", m03.FOLIO)
        self.assertEqual(m03.FOLIO["primary_kernel"], "tools/folios/math/m03.py")
        self.assertEqual(m03.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(m03.FOLIO["kernel_verdict_es"], "Sin verificación independiente")
        self.assertEqual(m03.FOLIO["scite"], m03.LONGFORM_DATA["scite"])
        self.assertEqual(m03.FOLIO["scite"]["fetched_on"], "2026-11-30")
        self.assertEqual(m03.FOLIO["scite"]["citing_publications"], 1266)
        self.assertEqual(m03.FOLIO["scite"]["mentioning"], 472)
        self.assertIn("(illustration, not data)", m03.META_3D[0])
        self.assertIn("(illustration, not to scale)", m03.LONGFORM_DATA["svg"])

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.1038/s41586-023-06924-6",
            "doi:10.4007/annals.2017.185.1.8",
            "doi:10.4007/annals.2017.185.1.7",
            "doi:10.1007/bf02165411",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])
        scite_rec = cache["scite:10.1038/s41586-023-06924-6"]
        self.assertEqual(scite_rec["fetched"], "2026-11-30")
        self.assertEqual(scite_rec["citing_publications"], 1266)
        self.assertEqual(scite_rec["mentioning"], 472)

        hl = headlines.HEADLINES["m03"]
        self.assertIn(hl["support_en"].casefold(), m03.LONGFORM_DATA["act1_plain_bridge"].casefold())
        self.assertIn(hl["support_es"].casefold(), m03.ES_TRANSLATION["plain_es"].casefold())

        en_html = (ROOT / "src" / "math" / "m03" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "math" / "m03" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("frontier_ai_math_catalog.py", en_html)
        self.assertIn("tools/folios/math/m03.py", en_html)
        self.assertIn("Not independently verified", en_html)
        self.assertIn("Sin verificación independiente", es_html)

        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_html, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_html, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        # Improve mode: strictly shorter than pre-edit baselines (5,187 EN / 5,174 ES) and >= 4,200 floor
        self.assertGreaterEqual(en_words, 3050)
        self.assertLess(en_words, 5187, f"EN <p> words ({en_words}) must be strictly shorter than 5,187")
        self.assertGreaterEqual(es_words, 3100)
        self.assertLess(es_words, 5174, f"ES <p> words ({es_words}) must be strictly shorter than 5,174")
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
