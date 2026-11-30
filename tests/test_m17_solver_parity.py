#!/usr/bin/env python3
"""Parity, planted-defect, and negative-control tests for Mathematics Folio M.17."""
from __future__ import annotations

import importlib.util
import json
import math
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIER = ROOT / "skills" / "math" / "m17" / "verify_m17_plane_chromatic.py"
SOLVERS_JS = ROOT / "src" / "modules" / "solvers.mjs"
PAGES = (
    ROOT / "src" / "math" / "m17" / "index.html",
    ROOT / "src" / "es-mx" / "math" / "m17" / "index.html",
)


def _load_verifier():
    spec = importlib.util.spec_from_file_location("verify_m17_plane_chromatic", VERIFIER)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class M17PlaneChromaticParityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.v = _load_verifier()

    def test_moser_spindle_and_open_negative_control(self) -> None:
        moser = self.v.build_moser_spindle(drop_tip_edge=False)
        self.assertEqual(len(moser["points"]), 7)
        self.assertEqual(len(moser["edges"]), 11)
        self.assertLess(moser["max_edge_error"], 1e-13)
        self.assertAlmostEqual(moser["theta_star_deg"], 33.557310, places=5)
        self.assertEqual(self.v.count_proper_colorings(7, moser["edges"], 3), 0)
        self.assertEqual(self.v.count_proper_colorings(7, moser["edges"], 4), 384)
        alpha, _ = self.v.independence_number(7, moser["edges"])
        self.assertEqual(alpha, 2)

        open_spindle = self.v.build_moser_spindle(drop_tip_edge=True)
        self.assertEqual(len(open_spindle["edges"]), 10)
        self.assertEqual(self.v.count_proper_colorings(7, open_spindle["edges"], 3), 12)

    def test_golomb_graph_counts_and_alpha(self) -> None:
        golomb = self.v.build_golomb_graph()
        self.assertEqual(len(golomb["points"]), 10)
        self.assertEqual(len(golomb["edges"]), 18)
        self.assertLess(golomb["max_edge_error"], 1e-13)
        self.assertAlmostEqual(golomb["psi_deg"], 73.221345, places=5)
        self.assertEqual(self.v.count_proper_colorings(10, golomb["edges"], 3), 0)
        self.assertEqual(self.v.count_proper_colorings(10, golomb["edges"], 4), 2280)
        alpha, _ = self.v.independence_number(10, golomb["edges"])
        self.assertEqual(alpha, 4)

    def test_hexagonal_7_coloring_window_and_lower_k_failures(self) -> None:
        ref = self.v.hex_tiling_7color(0.88, rule_b=-2)
        self.assertTrue(ref["valid_unit_avoiding"])
        self.assertAlmostEqual(ref["same_color_gap"], 1.164131, places=5)
        self.assertAlmostEqual(ref["margin"], 0.120000, places=5)

        too_small = self.v.hex_tiling_7color(0.72, rule_b=-2)
        self.assertFalse(too_small["valid_unit_avoiding"])
        self.assertAlmostEqual(too_small["same_color_gap"], 0.952470, places=5)

        too_large = self.v.hex_tiling_7color(1.04, rule_b=-2)
        self.assertFalse(too_large["valid_unit_avoiding"])
        self.assertAlmostEqual(too_large["margin"], -0.040000, places=5)

        wrong_sign = self.v.hex_tiling_7color(0.88, rule_b=2)
        self.assertFalse(wrong_sign["valid_unit_avoiding"])
        self.assertAlmostEqual(wrong_sign["same_color_gap"], 0.440000, places=5)

        self.assertAlmostEqual(self.v.best_lattice_hex_ratio(4), 0.5, places=9)
        self.assertAlmostEqual(self.v.best_lattice_hex_ratio(5), 0.5, places=9)
        self.assertAlmostEqual(self.v.best_lattice_hex_ratio(6), math.sqrt(3.0) / 2.0, places=9)
        self.assertAlmostEqual(self.v.best_lattice_hex_ratio(7), math.sqrt(7.0) / 2.0, places=9)

    def test_negative_inputs_raise_expected_messages(self) -> None:
        with self.assertRaisesRegex(ValueError, r"Hexagon diameter must be positive"):
            self.v.hex_tiling_7color(0.0)
        with self.assertRaisesRegex(ValueError, r"Spindle angle must lie in \[0, 180\] degrees"):
            self.v.spindle_tip_chord(-5.0)
        with self.assertRaisesRegex(ValueError, r"Number of colors k must be at least 1"):
            self.v.count_proper_colorings(3, [(0, 1)], 0)
        with self.assertRaisesRegex(ValueError, r"Lattice color count k must be at least 2"):
            self.v.best_lattice_hex_ratio(1)

    def test_cli_verifier_and_all_planted_defects(self) -> None:
        ok = subprocess.run(
            [sys.executable, "-X", "utf8", str(VERIFIER)],
            capture_output=True, text=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["status"], "PASS")

        for flag in ("--planted-defect", "--planted-defect=wrong-tiling-rule", "--planted-defect=bad-diameter"):
            bad = subprocess.run(
                [sys.executable, "-X", "utf8", str(VERIFIER), flag],
                capture_output=True, text=True, encoding="utf-8", timeout=30,
            )
            self.assertNotEqual(bad.returncode, 0, flag)
            self.assertEqual(json.loads(bad.stdout)["status"], "FAIL", flag)

    def test_solvers_js_constants_and_pages_match(self) -> None:
        js = SOLVERS_JS.read_text(encoding="utf-8")
        self.assertIn('slug === "m17"', js)
        mg = re.search(r"M17_HEX_GAP_RATIO\s*=\s*([0-9.]+)", js)
        md = re.search(r"M17_D_MIN\s*=\s*([0-9.]+)", js)
        mt = re.search(r"M17_THETA_STAR_DEG\s*=\s*([0-9.]+)", js)
        self.assertIsNotNone(mg)
        self.assertIsNotNone(md)
        self.assertIsNotNone(mt)
        self.assertAlmostEqual(float(mg.group(1)), math.sqrt(7.0) / 2.0, places=5)
        self.assertAlmostEqual(float(md.group(1)), 2.0 / math.sqrt(7.0), places=5)
        self.assertAlmostEqual(float(mt.group(1)), 2.0 * math.degrees(math.asin(1.0 / (2.0 * math.sqrt(3.0)))), places=4)

        for page in PAGES:
            self.assertTrue(page.is_file(), page)
            txt = page.read_text(encoding="utf-8")
            self.assertIn("Fixed Text", txt, page)
            self.assertIn("1.1641", txt, page)
            self.assertIn("0.7559", txt, page)
            self.assertIn("33.5573", txt, page)
            self.assertIn("1.4640", txt, page)
            edge_re = re.compile(
                r'<line\b[^>]*data-spindle-edge="1"[^>]*x1="([0-9.]+)"[^>]*y1="([0-9.]+)"[^>]*x2="([0-9.]+)"[^>]*y2="([0-9.]+)"'
            )
            edges = edge_re.findall(txt)
            self.assertEqual(len(edges), 11, page)
            lens = [math.hypot(float(x2) - float(x1), float(y2) - float(y1)) for x1, y1, x2, y2 in edges]
            self.assertLessEqual(max(lens) - min(lens), 0.5, page)

    def test_open_spindle_at_50_deg_stays_distinct_with_10_edges(self) -> None:
        self.assertAlmostEqual(self.v.spindle_tip_chord(50.0), 1.463993, places=5)


if __name__ == "__main__":
    unittest.main()
