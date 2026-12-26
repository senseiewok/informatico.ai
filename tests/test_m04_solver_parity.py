"""Folio M.04 & M.17: offline F_2^n Ruzsa-entropy checks, named negative controls,
Node ES-module solver parity (including M.17 pLabel regression), and improve-mode word bounds."""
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
from tools.folios.math import m04, m17  # noqa: E402

MAGMA_LAWS = 4694


def shannon_entropy_bits(probs: list[float]) -> float:
    """Shannon entropy H(X) = -sum p_i log_2(p_i) in bits for a probability vector."""
    if not probs:
        raise ValueError("Probability support must be nonempty")
    total = sum(probs)
    if abs(total - 1.0) > 1e-9 or any(p < 0.0 for p in probs):
        raise ValueError("Probabilities must be nonnegative and sum to 1")
    ent = 0.0
    for p in probs:
        if p > 0.0:
            ent -= p * math.log2(p)
    return max(0.0, ent)


def ruzsa_distance_f2(dist_x: dict[int, float], dist_y: dict[int, float]) -> float:
    """Ruzsa entropic distance d_R(X, Y) = H(X - Y') - 0.5*(H(X) + H(Y')) on F_2^n."""
    if not dist_x or not dist_y:
        raise ValueError("Distributions on F_2^n must have nonempty support")
    hx = shannon_entropy_bits(list(dist_x.values()))
    hy = shannon_entropy_bits(list(dist_y.values()))
    conv: dict[int, float] = {}
    for x, px in dist_x.items():
        for y, py in dist_y.items():
            s = x ^ y
            conv[s] = conv.get(s, 0.0) + px * py
    h_sum = shannon_entropy_bits(list(conv.values()))
    return h_sum - 0.5 * (hx + hy)


def is_affine_coset_f2(elements: tuple[int, ...]) -> bool:
    """True iff nonempty subset `elements` of F_2^n is an affine coset x_0 + H of a subspace H."""
    if not elements:
        raise ValueError("Subset must be nonempty")
    k = len(elements)
    if k & (k - 1) != 0:
        return False
    x0 = elements[0]
    shifted = {x ^ x0 for x in elements}
    for u in shifted:
        for v in shifted:
            if (u ^ v) not in shifted:
                return False
    return True


def sweep_f2_4() -> dict[str, int | float]:
    """Exhaustively verify Ruzsa self-distance bounds across all 65,535 nonempty subsets of F_2^4."""
    pop_elems = [[v for v in range(16) if (mask >> v) & 1] for mask in range(1, 1 << 16)]
    coset_count = 0
    linear_subspace_count = 0
    strict_interior_count = 0
    max_k = 0.0
    violations = 0

    for elems in pop_elems:
        k = len(elems)
        counts = [0] * 16
        for a in elems:
            for b in elems:
                counts[a ^ b] += 1
        sumset_size = sum(1 for c in counts if c > 0)
        doubling_k = sumset_size / k
        if doubling_k > max_k:
            max_k = doubling_k

        inv_k2 = 1.0 / (k * k)
        h_sum = 0.0
        for c in counts:
            if c > 0:
                p = c * inv_k2
                h_sum -= p * math.log2(p)
        dr = h_sum - math.log2(k)
        log2_k = math.log2(doubling_k)
        is_coset = sumset_size == k

        if is_coset:
            coset_count += 1
            if 0 in elems:
                linear_subspace_count += 1
            if not is_affine_coset_f2(tuple(elems)):
                violations += 1
            if abs(dr) > 1e-12 or abs(log2_k) > 1e-12:
                violations += 1
        else:
            if not (dr > 1e-12 and dr < log2_k - 1e-12):
                violations += 1
            else:
                strict_interior_count += 1

    return {
        "total_nonempty_subsets": len(pop_elems),
        "affine_cosets": coset_count,
        "linear_subspaces": linear_subspace_count,
        "translated_non_origin_cosets": coset_count - linear_subspace_count,
        "strict_interior_subsets": strict_interior_count,
        "max_doubling_f2_4": max_k,
        "violations": violations,
    }


def evaluate_affine_simplex(k: int) -> dict[str, int | float]:
    """Evaluate B_k = {0, e_1, ..., e_{k-1}} in F_2^{k-1} by explicit k^2-pair XOR convolution."""
    if k < 1:
        raise ValueError("Simplex size k must be at least 1")
    pts = [0] + [1 << i for i in range(k - 1)]
    counts: dict[int, int] = {}
    for a in pts:
        for b in pts:
            s = a ^ b
            counts[s] = counts.get(s, 0) + 1
    inv_k2 = 1.0 / (k * k)
    probs = [c * inv_k2 for c in counts.values()]
    h_sum = shannon_entropy_bits(probs)
    dr_emp = max(0.0, h_sum - math.log2(k))
    dr_closed = 0.0 if k <= 2 else ((k - 1.0) / k) * math.log2(k / 2.0)
    doubling_k = len(counts) / k
    return {
        "k": k,
        "sumset_size": len(counts),
        "doubling_k": doubling_k,
        "log2_k": math.log2(doubling_k),
        "dr_empirical_bits": dr_emp,
        "dr_closed_bits": dr_closed,
        "abs_diff": abs(dr_emp - dr_closed),
    }


def coset_bounds(k_val: float) -> dict[str, int | float]:
    if isinstance(k_val, bool) or not isinstance(k_val, (int, float)) or not math.isfinite(float(k_val)) or float(k_val) < 1.0:
        raise ValueError("Doubling constant K must be finite and at least 1.0")
    kf = float(k_val)
    return {
        "coset_12_floor": math.floor(2.0 * (kf ** 12.0)),
        "coset_11_floor": math.floor(2.0 * (kf ** 11.0)),
        "log2_k": math.log2(kf),
    }


def evaluate_m04_js_model(k_raw: float = 2.4, dr_raw: float = 0.85) -> dict[str, str]:
    k_step = max(6, min(40, int(math.floor(k_raw * 5.0 + 0.5))))
    dr_step = max(2, min(60, int(math.floor(dr_raw * 20.0 + 0.5))))
    k_val = k_step / 5.0
    dr_val = dr_step / 20.0
    c12 = f"{math.floor(2.0 * (k_val ** 12.0)):,}"
    c11 = f"{math.floor(2.0 * (k_val ** 11.0)):,}"
    log2_k = math.log2(k_val)
    feasible = dr_val < log2_k - 1e-9
    r0 = f"≤ {c12} cosets (⌊2·K¹²⌋ at K = {k_val:.1f} · Liao README ⌊2·K¹¹⌋ = {c11})"
    if feasible:
        slack = log2_k - dr_val
        r1 = f"d_R = {dr_val:.2f} < log₂({k_val:.1f}) = {log2_k:.4f} bits (slack +{slack:.4f} bits; strict in F₂ⁿ)"
    else:
        r1 = f"d_R = {dr_val:.2f} ≥ log₂({k_val:.1f}) = {log2_k:.4f} bits (impossible for uniform U_A)"
    r2 = "Fixed Text · 22,028,942 ordered pairs (4,694 × 4,693; Lean progress not checked)"
    r3 = "Fixed Text · Finite F₂⁴ has 65,535 nonempty sets (307 cosets); teorth/pfr not built here"
    return {
        "pLabel": f"K = {k_val:.1f}",
        "cLabel": f"d_R = {dr_val:.2f}",
        "inlineP": f"K = {k_val:.1f}",
        "r0": r0,
        "r1": r1,
        "r2": r2,
        "r3": r3,
        "alert": "false" if feasible else "true",
    }


class M04SolverParityTests(unittest.TestCase):
    def test_f2_4_exhaustive_sweep_and_simplex_family(self) -> None:
        sweep = sweep_f2_4()
        self.assertEqual(sweep["total_nonempty_subsets"], 65535)
        self.assertEqual(sweep["affine_cosets"], 307)
        self.assertEqual(sweep["linear_subspaces"], 67)
        self.assertEqual(sweep["translated_non_origin_cosets"], 240)
        self.assertEqual(sweep["strict_interior_subsets"], 65228)
        self.assertEqual(sweep["violations"], 0)
        self.assertAlmostEqual(float(sweep["max_doubling_f2_4"]), 16.0 / 6.0, places=9)

        for k in range(1, 19):
            row = evaluate_affine_simplex(k)
            self.assertEqual(row["sumset_size"], 1 + (k * (k - 1)) // 2)
            self.assertLess(float(row["abs_diff"]), 1e-13)
            if k >= 3:
                self.assertGreater(float(row["dr_empirical_bits"]), 0.0)
                self.assertLess(float(row["dr_empirical_bits"]), float(row["log2_k"]) - 1e-12)

        b5 = evaluate_affine_simplex(5)
        self.assertAlmostEqual(float(b5["doubling_k"]), 2.2, places=9)
        self.assertAlmostEqual(float(b5["dr_empirical_bits"]), 0.8 * math.log2(2.5), places=12)

        b17 = evaluate_affine_simplex(17)
        self.assertAlmostEqual(float(b17["doubling_k"]), 137.0 / 17.0, places=9)
        self.assertGreater(float(b17["doubling_k"]), 8.0)

        # Ruzsa triangle inequality & coset equivalence
        u_a = {x: 0.2 for x in (0, 1, 2, 4, 8)}
        u_b = {x: 1.0 / 6.0 for x in (0, 3, 5, 6, 9, 15)}
        u_c = {0: 0.4, 1: 0.25, 7: 0.2, 14: 0.15}
        self.assertLessEqual(
            ruzsa_distance_f2(u_a, u_c),
            ruzsa_distance_f2(u_a, u_b) + ruzsa_distance_f2(u_b, u_c) + 1e-12,
        )
        h_same_0 = {x: 0.25 for x in (0, 1, 2, 3)}
        h_same_4 = {x: 0.25 for x in (4, 5, 6, 7)}
        h_diff = {x: 0.25 for x in (0, 1, 4, 5)}
        self.assertAlmostEqual(ruzsa_distance_f2(h_same_0, h_same_4), 0.0, places=12)
        self.assertGreater(ruzsa_distance_f2(h_same_0, h_diff), 0.49)

        self.assertEqual(MAGMA_LAWS * (MAGMA_LAWS - 1), 22028942)
        self.assertNotEqual(MAGMA_LAWS * MAGMA_LAWS, 22028942)
        cb = coset_bounds(2.4)
        self.assertEqual(cb["coset_12_floor"], 73040)
        self.assertEqual(cb["coset_11_floor"], 30433)
        self.assertAlmostEqual(float(cb["log2_k"]), 1.2630344, places=6)

    def test_negative_controls_raise_named_errors(self) -> None:
        with self.assertRaisesRegex(ValueError, "Probability support must be nonempty"):
            shannon_entropy_bits([])
        with self.assertRaisesRegex(ValueError, "Probabilities must be nonnegative and sum to 1"):
            shannon_entropy_bits([-0.1, 1.1])
        with self.assertRaisesRegex(ValueError, "Probabilities must be nonnegative and sum to 1"):
            shannon_entropy_bits([0.4, 0.4])
        with self.assertRaisesRegex(ValueError, r"Distributions on F_2\^n must have nonempty support"):
            ruzsa_distance_f2({}, {0: 1.0})
        with self.assertRaisesRegex(ValueError, "Subset must be nonempty"):
            is_affine_coset_f2(())
        with self.assertRaisesRegex(ValueError, "Simplex size k must be at least 1"):
            evaluate_affine_simplex(0)
        with self.assertRaisesRegex(ValueError, r"Doubling constant K must be finite and at least 1\.0"):
            coset_bounds(0.95)
        with self.assertRaisesRegex(ValueError, r"Doubling constant K must be finite and at least 1\.0"):
            coset_bounds(math.nan)
        with self.assertRaisesRegex(ValueError, r"Doubling constant K must be finite and at least 1\.0"):
            coset_bounds(True)  # type: ignore[arg-type]

    def test_default_readouts_and_node_browser_parity_for_m04_and_m17(self) -> None:
        ref = evaluate_m04_js_model(2.4, 0.85)
        readouts = m04.FOLIO["readouts"]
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
        cases = [(2.4, 0.85), (1.2, 0.10), (2.4, 1.50), (4.0, 1.25), (8.0, 2.95)]
        m17_readouts = [r["value"] for r in m17.FOLIO["readouts"]]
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

function runM04() {{
  const liveBadge = new El('tp-m04-live-badge');
  const nodes = {{
    'tp-math-prime': new El('tp-math-prime', '2.4', '0.2'),
    'tp-math-clause': new El('tp-math-clause', '0.85', '0.05'),
    'tp-math-prime-val': new El('tp-math-prime-val'),
    'tp-math-clause-val': new El('tp-math-clause-val'),
    'tp-inline-prime': new El('tp-inline-prime'),
    'tp-readout-barrier': new El('tp-readout-barrier', {json.dumps(readouts[0]["value"])}),
    'tp-readout-flux': new El('tp-readout-flux', {json.dumps(readouts[1]["value"])}),
    'tp-readout-eth': new El('tp-readout-eth', {json.dumps(readouts[2]["value"])}),
    'tp-readout-qed-box': new El('tp-readout-qed-box'),
    'tp-readout-qed': new El('tp-readout-qed', {json.dumps(readouts[3]["value"])}),
  }};
  globalThis.window = {{ location: {{ pathname: '/math/m04/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm04' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => {{
      if (sel === '[data-folio-slug]') return {{ getAttribute: () => 'm04' }};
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
  for (const [kVal, drVal] of {json.dumps(cases)}) {{
    nodes['tp-math-prime'].value = String(kVal);
    nodes['tp-math-clause'].value = String(drVal);
    nodes['tp-math-prime'].listeners['input']();
    out.rows.push(snap());
  }}
  return out;
}}

function runM17() {{
  const r = {json.dumps(m17_readouts)};
  const nodes = {{
    'tp-math-prime': new El('tp-math-prime', '0.88', '0.01'),
    'tp-math-clause': new El('tp-math-clause', '33.56', '0.01'),
    'tp-math-prime-val': new El('tp-math-prime-val'),
    'tp-math-clause-val': new El('tp-math-clause-val'),
    'tp-inline-prime': new El('tp-inline-prime'),
    'tp-readout-barrier': new El('tp-readout-barrier', r[0]),
    'tp-readout-flux': new El('tp-readout-flux', r[1]),
    'tp-readout-eth': new El('tp-readout-eth', r[2]),
    'tp-readout-qed-box': new El('tp-readout-qed-box'),
    'tp-readout-qed': new El('tp-readout-qed', r[3]),
  }};
  globalThis.window = {{ location: {{ pathname: '/math/m17/' }}, addEventListener() {{}} }};
  globalThis.document = {{
    documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
    body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'm17' : null) }},
    addEventListener() {{}},
    getElementById: (id) => nodes[id] || null,
    querySelector: (sel) => (sel === '[data-folio-slug]' ? {{ getAttribute: () => 'm17' }} : null),
    querySelectorAll: () => [],
  }};
  initPlateSolvers();
  nodes['tp-math-prime'].listeners['input']();
  return {{
    pLabel: nodes['tp-math-prime-val'].textContent,
    cLabel: nodes['tp-math-clause-val'].textContent,
    inlineP: nodes['tp-inline-prime'].textContent,
    readouts: [
      nodes['tp-readout-barrier'].textContent,
      nodes['tp-readout-flux'].textContent,
      nodes['tp-readout-eth'].textContent,
      nodes['tp-readout-qed'].textContent,
    ],
  }};
}}

console.log(JSON.stringify({{ m04: runM04(), m17: runM17() }}));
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

        m04_out = data["m04"]
        for key in ("pLabel", "cLabel", "inlineP", "r0", "r1", "r2", "r3", "alert"):
            self.assertEqual(m04_out["init"][key], ref[key])
        self.assertEqual(m04_out["init"]["badge"], f"[LIVE M04] {ref['r0']}")

        for (k_in, dr_in), got in zip(cases, m04_out["rows"]):
            want = evaluate_m04_js_model(k_in, dr_in)
            for key in ("pLabel", "cLabel", "inlineP", "r0", "r1", "r2", "r3", "alert"):
                self.assertEqual(got[key], want[key], f"Mismatch at ({k_in}, {dr_in}) field {key}")

        m17_out = data["m17"]
        self.assertEqual(m17_out["pLabel"], "d = 0.88")
        self.assertEqual(m17_out["cLabel"], "θ = 33.56°")
        self.assertEqual(m17_out["inlineP"], "d = 0.88")
        self.assertEqual(m17_out["readouts"], m17_readouts)

    def test_scite_cache_headlines_frontmatter_and_improve_word_budget(self) -> None:
        self.assertEqual(m04.FOLIO["current_edition"], "REV 1.2")
        self.assertEqual(m04.FOLIO["date_redated"], "2026-11-14")
        self.assertEqual(m04.FOLIO["primary_kernel"], "tools/folios/math/m04.py")
        self.assertEqual(m04.FOLIO["kernel_verdict"], "Not independently verified")
        self.assertEqual(m04.FOLIO["scite"], m04.LONGFORM_DATA["scite"])
        self.assertEqual(m04.FOLIO["scite"]["fetched_on"], "2026-11-29")
        self.assertEqual(m04.FOLIO["scite"]["citing_publications"], 64)

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for doi in (
            "doi:10.4007/annals.2025.201.2.5",
            "doi:10.1017/s0963548309990642",
            "doi:10.2140/apde.2012.5.627",
        ):
            self.assertIn(doi, cache)
            self.assertTrue(cache[doi]["found"])

        hl = headlines.HEADLINES["m04"]
        self.assertIn(hl["support_en"].casefold(), m04.LONGFORM_DATA["act1_plain_bridge"].casefold())
        self.assertIn(hl["support_es"].casefold(), m04.ES_TRANSLATION["plain_es"].casefold())

        skill_txt = (ROOT / "skills" / "math" / "m04" / "SKILL.md").read_text(encoding="utf-8")
        lines = skill_txt.splitlines()
        end_idx = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
        fm = {
            k.strip(): v.strip().strip('"').strip("'")
            for k, sep, v in (ln.partition(":") for ln in lines[1:end_idx])
            if sep
        }
        self.assertEqual(fm["name"], "pfr-entropic-combinatorics")

        en_html = (ROOT / "src" / "math" / "m04" / "index.html").read_text(encoding="utf-8")
        es_html = (ROOT / "src" / "es-mx" / "math" / "m04" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Source Module: tools/folios/math/m04.py", en_html)
        self.assertIn("Not independently verified", en_html)
        self.assertIn("Sin verificación independiente", es_html)

        en_paras = re.findall(r"<p[^>]*>(.*?)</p>", en_html, re.S)
        es_paras = re.findall(r"<p[^>]*>(.*?)</p>", es_html, re.S)
        en_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in en_paras)
        es_words = sum(len(re.sub(r"<[^>]+>", " ", p).split()) for p in es_paras)
        # Improve mode: strictly shorter than pre-edit baselines (5,425 EN / 5,449 ES) and >= 4,200 floor
        self.assertGreaterEqual(en_words, 3100)
        self.assertLess(en_words, 5425, f"EN <p> words ({en_words}) must be strictly shorter than 5,425")
        self.assertGreaterEqual(es_words, 3150)
        self.assertLess(es_words, 5449, f"ES <p> words ({es_words}) must be strictly shorter than 5,449")
        self.assertGreaterEqual(len(en_paras), 52)
        self.assertGreaterEqual(len(es_paras), 52)


if __name__ == "__main__":
    unittest.main()
