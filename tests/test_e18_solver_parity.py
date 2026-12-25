#!/usr/bin/env python3
"""Parity, entropy-ledger, repair-order, planted-defect and page-boundary tests for Engineering Folio E.18."""
from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import sys
import unittest
from itertools import combinations
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.folios.engineering import e18  # noqa: E402

VERIFIER = ROOT / "skills" / "engineering" / "e18" / "verify_e18_heat_pump_floor.py"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PLAYGROUNDS_JS = ROOT / "src" / "modules" / "playgrounds-engineering.mjs"
PAGES = (
    ROOT / "src" / "engineering" / "e18" / "index.html",
    ROOT / "src" / "es-mx" / "engineering" / "e18" / "index.html",
)
SKILL_MD = ROOT / "skills" / "engineering" / "e18" / "SKILL.md"


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_e18_heat_pump_floor", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _readouts(r: dict) -> tuple[str, str, str, str]:
    f, n = r["first_fix"], r["largest_in_orders"]
    sole = next((k for k, c in n.items() if c == 6), None)
    return (
        f"W = {r['drawn']:.2f} · Floor {r['floor']:.2f} ({r['times_floor']:.1f}× the floor, model)",
        f"COP = {r['heat_per_unit']:.2f} · Perfect machine, no gaps, at this water {10 / r['limit_at_this_water']:.2f} (model)",
        f"Water {f['water']:.2f} · Machine {f['machine']:.2f} · Gaps {f['gaps']:.2f} "
        f"(sum {sum(f.values()):.2f}, above the floor {r['drawn'] - r['floor']:.2f})",
        f"{sole.upper()} RANKS FIRST IN ALL 6 ORDERS" if sole
        else f"DEPENDS ON ORDER · WATER {n['water']}, MACHINE {n['machine']}, GAPS {n['gaps']} OF 6",
    )


class E18HeatPumpParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_default_readouts(self) -> None:
        self.assertEqual(tuple(x["value"] for x in e18.FOLIO["readouts"]), _readouts(self.v.evaluate(45, 5)))

    def test_average_over_orders_matches_subset_formula(self) -> None:
        """The six-order average must equal the Shapley formula, which sums over subsets and never walks an order."""
        L = self.v.LOSSES
        for tw, to in ((45, 5), (55, 5), (45, -7), (30, -15), (60, 15)):
            avg = self.v.evaluate(tw, to)["average"]
            for k in L:
                rest = [x for x in L if x != k]
                total = 0.0
                for size in range(3):
                    weight = factorial(size) * factorial(2 - size) / factorial(3)
                    for subset in combinations(rest, size):
                        total += weight * (self.v.electricity(tw, to, subset + (k,)) - self.v.electricity(tw, to, subset))
                self.assertAlmostEqual(avg[k], total, places=12)

    def test_numbers_printed_in_the_prose(self) -> None:
        r, cold = self.v.evaluate(45, 5), self.v.evaluate(45, -7)
        prose = " ".join(str(e18.LONGFORM_DATA[k]) for k in ("act1_stakes", "act2_deepening", "act4_human_ai", "act4_deepening"))
        prose += " ".join(e18.FOLIO["steps"]) + e18.FOLIO["sidenote_1"]["body"] + e18.FOLIO["sidenote_2"]["body"]
        want = [f"{r[g][k]:.3f}" for g in ("first_fix", "last_fix", "average", "ledger") for k in self.v.LOSSES]
        want += [f"{r['drawn']:.3f}", f"{r['floor']:.3f}", f"{r['drawn'] - r['floor']:.3f}"]
        want += [f"{sum(r[g].values()):.3f}" for g in ("first_fix", "last_fix")]
        want += [f"{cold['average']['machine']:.3f}", f"{cold['average']['water']:.3f}", f"{cold['floor']:.3f}"]
        want += [f"{self.v.electricity(self.v.water_for_radiator(s), 5):.3f}" for s in (2, 4, 8)]
        want += [f"{self.v.water_for_radiator(s):.1f} °C" for s in (2, 4, 8)]
        want += [f"{self.v.staged_desalination(n):.2f}" for n in (0, 1, 2, 4)]
        sweep = self.v.order_sweep()
        want += [f"{sweep['water_3_machine_3']} of {sweep['settings']:,}", f"At {sweep['machine_all_6']}, "]
        for number in want:
            self.assertIn(number, prose)
        t = e18.ES_TRANSLATION
        spanish = " ".join(t[k] for k in ("act1_stakes_es", "act2_deepening_es", "act4_human_ai_es", "act4_deepening_es"))
        spanish += " ".join(t["steps_es"]) + t["sidenote_1_es"]["body"] + t["sidenote_2_es"]["body"]
        for number in want[:-2]:
            self.assertIn(number, spanish)
        self.assertIn(f"En {sweep['water_3_machine_3']} de {sweep['settings']:,} ajustes", spanish)
        self.assertIn(f"En {sweep['machine_all_6']}, ", spanish)

    def test_which_fixes_shrink_each_other(self) -> None:
        """The text says only pairs that include the machine shrink each other; water and gaps do not."""
        w = lambda *on: self.v.electricity(45, 5, on)
        base = w("water", "machine", "gaps")
        self.assertLess(w("water", "gaps") - w("gaps"), base - w("machine", "gaps"))
        self.assertLess(w("water", "gaps") - w("water"), base - w("water", "machine"))
        self.assertGreater(w("water", "machine") - w("machine"), base - w("machine", "gaps"))

    def test_bad_inputs_raise(self) -> None:
        for args in ((15, 5), (45, 20), (True, 5), (45, float("nan")), (120, 5), (45, -80)):
            with self.assertRaises(ValueError, msg=str(args)):
                self.v.evaluate(*args)
        with self.assertRaises(ValueError):
            self.v.electricity(45, 5, ("friction",))
        with self.assertRaises(ValueError):
            self.v.water_for_radiator(0)
        with self.assertRaises(ValueError):
            self.v.staged_desalination(True)
        with self.assertRaises(ValueError):
            self.v.run_checks("unknown")

    def test_cli_and_planted_defects(self) -> None:
        def run(*flags: str) -> subprocess.CompletedProcess:
            return subprocess.run([sys.executable, "-X", "utf8", str(VERIFIER), *flags], capture_output=True, text=True,
                                  encoding="utf-8", timeout=60)

        ok = run()
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["status"], "PASS")
        for flag in ("--planted-defect", "--planted-defect=adds-up", "--planted-defect=source-side-swap"):
            bad = run(flag)
            self.assertNotEqual(bad.returncode, 0, flag)
            self.assertEqual(json.loads(bad.stdout)["status"], "FAIL", flag)

    def test_playground_uses_the_same_numbers(self) -> None:
        src = PLAYGROUNDS_JS.read_text(encoding="utf-8")
        body = src[src.index("function e18(pg)"):src.index("export const PLAYGROUNDS")]
        self.assertIn("ROOM + 25 * Math.pow(s, -1 / 1.3)", body)
        self.assertIn("(10 * (tw - OUTDOOR + 8)) / (tw + 275.15)", body)
        self.assertIn("floor 0.51", body)
        self.assertNotIn("innerHTML", body)

    def test_repair_order_buttons_match_the_checker(self) -> None:
        """The toy's own formula must give the checker's electricity for every set of losses still present."""
        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        sets = [list(c) for n in range(4) for c in combinations(self.v.LOSSES, n)]
        code = (f"const m = await import({json.dumps(PLAYGROUNDS_JS.resolve().as_uri())});"
                f"console.log(JSON.stringify({json.dumps(sets)}.map((s) => m.heatPumpUnits(s))));")
        out = subprocess.run([node, "--input-type=module", "-e", code], capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        for present, got in zip(sets, json.loads(out.stdout), strict=True):
            self.assertAlmostEqual(got, self.v.electricity(45, 5, tuple(present)), places=9, msg=str(present))

    def test_no_template_labels_that_do_not_fit_a_heat_pump(self) -> None:
        """This folio replaces the shared template's sentences; none of them may come back on either page."""
        spine = e18.LONGFORM_DATA["plain_spine"]
        old = [a for a, _ in spine["page"] + spine["en"]["labels"] + spine["es"]["labels"]]
        for page in PAGES:
            text = page.read_text(encoding="utf-8").split('id="tp-folio-mount"')[1].split("</main>")[0]
            for label in old + ["truncation error", "Operator Coupling", "structural phase boundary"]:
                self.assertNotIn(label, text, f"{page.parent}: {label}")

    def test_node_solver_parity(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("Node runtime not found on PATH")
        cases = [(45, 5), (35, 5), (45, -7), (30, -15), (25, 10), (60, 15), (60, -15), (55, 5)]
        ids = ["tp-eng-phi", "tp-eng-radius", "tp-eng-phi-val", "tp-eng-radius-val", "tp-inline-phi", "tp-readout-kappa",
               "tp-readout-deff", "tp-readout-eng-r2", "tp-readout-perc-box", "tp-readout-perc", "tp-svg-eng-point"]
        ids += re.findall(r'id="(tp-e18-[a-z-]+)"', e18.LONGFORM_DATA["svg"])
        harness = f"""
class El {{
  constructor(id) {{ this.id = id; this.value = ''; this.textContent = ''; this.dataset = {{}}; this.attrs = {{}}; this.listeners = {{}}; }}
  addEventListener(ev, fn) {{ this.listeners[ev] = fn; }}
  setAttribute(k, v) {{ this.attrs[k] = String(v); }}
  getAttribute(k) {{ return this.attrs[k] ?? null; }}
}}
const nodes = Object.fromEntries({json.dumps(ids)}.map((id) => [id, new El(id)]));
nodes['tp-eng-phi'].value = '45';
nodes['tp-eng-radius'].value = '5';
const liveBadge = new El('badge');
globalThis.window = {{ location: {{ pathname: '/engineering/e18/' }}, addEventListener() {{}} }};
globalThis.document = {{
  documentElement: {{ dataset: {{}}, getAttribute: () => 'en' }},
  body: {{ dataset: {{}}, getAttribute: (k) => (k === 'data-folio-slug' ? 'e18' : null) }},
  addEventListener() {{}},
  getElementById: (id) => nodes[id] || null,
  querySelector: (sel) => sel === '[data-folio-slug]' ? {{ getAttribute: () => 'e18' }} : sel.includes('data-svg-live-telemetry') ? liveBadge : null,
  querySelectorAll: () => [],
}};
const {{ initPlateSolvers }} = await import({json.dumps(SOLVERS_JS.resolve().as_uri())});
initPlateSolvers();
const snap = () => ({{ badge: liveBadge.textContent, ...Object.fromEntries(Object.values(nodes).map((n) => [n.id, {{ text: n.textContent, ...n.attrs }}])) }});
const out = {{ init: snap(), rows: [] }};
for (const [a, b] of {json.dumps(cases)}) {{
  nodes['tp-eng-phi'].value = String(a);
  nodes['tp-eng-radius'].value = String(b);
  nodes['tp-eng-phi'].listeners['input']();
  out.rows.push(snap());
}}
console.log(JSON.stringify(out));
"""
        proc = subprocess.run([node, "--input-type=module", "-e", harness], capture_output=True, text=True,
                              encoding="utf-8", timeout=20, check=True)
        payload = json.loads(proc.stdout)
        keys = ("tp-readout-kappa", "tp-readout-deff", "tp-readout-eng-r2", "tp-readout-perc")
        for (tw, to), got in zip(cases, payload["rows"]):
            r = self.v.evaluate(tw, to)
            want = _readouts(r)
            self.assertEqual(tuple(got[k]["text"] for k in keys), want, (tw, to))
            self.assertEqual(got["tp-readout-perc-box"]["data-alert"], "false" if "RANKS" in want[3] else "true")
            self.assertEqual(got["tp-eng-radius-val"]["text"], f"{'−' if to < 0 else ''}{abs(to)} °C")
            for k in self.v.LOSSES:
                self.assertEqual(got[f"tp-e18-{k}-lbl"]["text"], f"{r['first_fix'][k]:.2f} / {r['last_fix'][k]:.2f}")

        init, svg = payload["init"], e18.LONGFORM_DATA["svg"]
        self.assertEqual(init["badge"], f"[LIVE E18] {e18.FOLIO['readouts'][0]['value']}")
        for el_id, attrs in init.items():
            tag = re.search(rf'<[a-z]+ id="{el_id}"[^>]*>([^<]*)', svg) if el_id != "badge" else None
            if not tag:
                continue
            for key, val in attrs.items():
                if key == "text":
                    if val:
                        self.assertEqual(tag.group(1), val, el_id)
                else:
                    self.assertIn(f' {key}="{val}"', tag.group(0), el_id)

    def test_built_pages_and_boundaries(self) -> None:
        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        tally = cache["scite:10.1039/c2ee22653g"]
        for key in ("citing_publications", "supporting", "mentioning", "contrasting"):
            self.assertEqual(tally[key], e18.FOLIO["scite"][key])
        en, es = (p.read_text(encoding="utf-8") for p in PAGES)
        skill = SKILL_MD.read_text(encoding="utf-8")
        self.assertIn("An explanation of a simplified model, not a design method", en)
        self.assertIn("no un método de diseño", es)
        self.assertIn("do not size, buy, or adjust real equipment", skill)
        self.assertIn("Does any of this unite gravity with quantum physics? No.", en)
        self.assertIn("¿Algo de esto une la gravedad con la física cuántica? No.", es)
        for txt in (en, es):
            self.assertNotRegex(txt[txt.index("<main"):], r"(?i)the compressor (?:wastes|takes) the most\b(?!, )")


if __name__ == "__main__":
    unittest.main()
