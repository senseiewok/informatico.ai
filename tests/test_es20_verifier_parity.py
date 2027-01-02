"""ES.20 (`bigger-cooler-cools-less`): verifier, negative control, and agreement between the Python and browser solvers."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "essays" / "bigger-cooler-cools-less"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(SKILL))

from folios.essays.e20_bigger_cooler_cools_less import effectiveness, solve_rows, xi_corrected, xi_package  # noqa: E402
from verify_essay_bigger_cooler import run_verification  # noqa: E402


class ES20VerifierParityTests(unittest.TestCase):
    def test_verifier_passes_and_fails_on_the_package_formula(self) -> None:
        self.assertEqual(run_verification()["status"], "PASS")
        with self.assertRaisesRegex(AssertionError, "formula_disagrees_with_row_by_row_solution"):
            run_verification(planted_defect=True)
        bad = subprocess.run([sys.executable, "-O", "-X", "utf8", str(SKILL / "verify_essay_bigger_cooler.py"), "--planted-defect"],
                             capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)

    def test_bad_inputs_are_refused(self) -> None:
        for n, r in ((0, 1), (1, 0), (-1, 1), (float("nan"), 1), (1, float("inf"))):
            for fn in (xi_corrected, xi_package, solve_rows):
                with self.assertRaises(ValueError):
                    fn(n, r)

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_browser_module_gives_the_same_numbers(self) -> None:
        cases = [(0.5, 0.05), (2, 0.2), (4, 0.2), (8, 0.2), (8, 1.5)]
        uri = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").as_uri()
        play = (ROOT / "src" / "modules" / "playgrounds-essays.mjs").as_uri()
        code = (f"const m = await import({json.dumps(uri)}); const p = await import({json.dumps(play)});"
                f"console.log(JSON.stringify({json.dumps(cases)}.map(([n, r]) => ["
                "m.solveCoolerRows(n, r).share, m.coolerFormulaShare(n, r), m.coolerFormulaShare(n, r, true),"
                "p.coolerSolve(n, r), p.coolerShare(p.coolerXi(n, r, false), r), p.coolerShare(p.coolerXi(n, r, true), r)])));")
        res = subprocess.run(["node", "--input-type=module", "-e", code], capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        for (n, r), got in zip(cases, json.loads(res.stdout)):
            want = (solve_rows(n, r), effectiveness(xi_corrected(n, r), r), effectiveness(xi_package(n, r), r))
            self.assertEqual(len(got), 6)
            for g, w in zip(got, want * 2):
                self.assertAlmostEqual(g, w, places=4, msg=f"NTU={n} R={r}")


if __name__ == "__main__":
    unittest.main()
