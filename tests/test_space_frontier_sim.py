"""Unit tests for the zero-dependency runnable Frontier Space simulation & 3-way breadcrumbs."""
from __future__ import annotations

import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
SIM_SRC = ROOT / "simulations" / "space_frontier_sim.py"
SIM_MIRROR = ROOT / "src" / "space" / "files" / "space_frontier_sim.py.txt"
SRC = ROOT / "src"


class SpaceFrontierSimTests(unittest.TestCase):
    def test_mirror_matches_source_byte_for_byte(self) -> None:
        self.assertTrue(SIM_SRC.is_file(), SIM_SRC)
        self.assertTrue(SIM_MIRROR.is_file(), SIM_MIRROR)
        self.assertEqual(SIM_SRC.read_bytes(), SIM_MIRROR.read_bytes())
        self.assertTrue((ROOT / "simulations" / "README.md").is_file())
        self.assertTrue((ROOT / "simulations" / "YOUTUBE_DESCRIPTION.md").is_file())

    def test_mode_all_json_and_invariants(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(SIM_SRC), "--mode", "all", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertEqual(data["failures"], [])
        self.assertLess(data["elapsed_s"], 10.0)
        self.assertIn("https://informatico.ai/space/#space-film", data["breadcrumbs"]["film_stage"])
        self.assertIn("https://informatico.ai/space/radiation-collapse-spiral-ladder/", data["breadcrumbs"]["s01"])
        self.assertIn("https://informatico.ai/space/lunar-base-oxygen-vaults-mobility/", data["breadcrumbs"]["s02"])
        self.assertIn("https://informatico.ai/space/relativistic-starflight-starbow-metric-shells/", data["breadcrumbs"]["s03"])

        st = data["starbow"]
        self.assertEqual((st["gamma"], st["delta_forward"], st["cone_90deg_star_deg"]), (9.1424, 18.23, 6.28))
        self.assertAlmostEqual(st["light_rocket_mass_ratio"], st["delta_forward"], places=2)
        self.assertIn("does not appear", st["note"])
        beta, kt = 0.994, 26160.0  # h c / (k 550 nm), kelvin
        fwd = math.sqrt((1 + beta) / (1 - beta))
        for temp, want in (("3000", 30.04), ("5800", 0.964), ("9500", 0.271)):
            got = math.expm1(kt / float(temp)) / math.expm1(kt / (fwd * float(temp))) / fwd**2
            self.assertAlmostEqual(got / want, 1, delta=0.002)
            self.assertAlmostEqual(st["visible_gain_550nm"][temp]["ahead"] / want, 1, delta=0.002)
        for row, exhaust in zip(st["rockets"], (450 * 9.80665 / 299792458, 0.03, 0.08, 1.0)):
            for key, b in (("log10_ratio_0.1c", 0.1), ("log10_ratio_0.994c", beta)):
                self.assertAlmostEqual(row[key], math.log10((1 + b) / (1 - b)) / (2 * exhaust), places=5)
        self.assertAlmostEqual(st["moon_trip_mass_ratio"], math.exp(5900 / (450 * 9.80665)), places=2)
        self.assertAlmostEqual(st["light_sail_mw_per_newton"], 149.9, places=1)
        self.assertAlmostEqual(st["beam_weakening"], 332.3, places=1)
        for ray in st["bubble"]:
            thick, thin = abs(ray["seen_deg"] - ray["star_deg"]), abs(ray["seen_deg"] - ray["star_deg_thin_wall"])
            self.assertLessEqual(thin, 0.5 * thick + 0.01, ray)  # a thinner wall moves the star less

        sp = data["spiral"]
        self.assertAlmostEqual(sp["compactness_2Gm_over_r"], 3.0 / 7.0, places=10)
        self.assertAlmostEqual(sp["half_turn_zoom"], 6.252576, places=4)
        self.assertAlmostEqual(sp["full_turn_zoom"], 39.094709, places=4)
        self.assertAlmostEqual(sp["twin_k_05_partner"], 0.8, places=6)
        self.assertLess(sp["twin_k_05_zoom_diff"], 1.0e-12)
        self.assertLess(sp["sonic_residual"], 1.0e-10)
        self.assertAlmostEqual(sp["skyrmion_scale_break"]["derrick_lambda_star"], 1.0, places=6)

        hd = data["halo"]
        self.assertEqual(hd["particles"], 2400)
        self.assertAlmostEqual(hd["r_max_kpc"], 1.7357, places=3)
        self.assertAlmostEqual(hd["r_scale_kpc"], 0.8026, places=3)
        self.assertGreaterEqual(hd["control"]["bound_frac_final"], 0.85)
        self.assertLess(hd["recoil"]["bound_frac_final"], hd["control"]["bound_frac_final"] - 0.15)

        nd = data["neutron"]
        self.assertLess(nd["spacing_2n0_fm"], nd["two_rp_overlap_fm"])
        self.assertLessEqual(nd["stiffened_branch"]["max_cs2"], 1.0)
        self.assertGreaterEqual(nd["stiffened_branch"]["m_max_msun"], 2.0)

        lu = data["lunar"]
        self.assertEqual(lu["hours"], 720)
        self.assertGreaterEqual(lu["min_soc_frac"], 0.0)
        self.assertAlmostEqual(lu["f_o_ilmenite"], 15.999 / 151.709, places=6)
        self.assertAlmostEqual(lu["shield_g_cm2"], 450.0, places=2)
        self.assertTrue(lu["middle_third_ok"])
        self.assertAlmostEqual(lu["sinkage_mm"], 17.39, places=1)
        self.assertAlmostEqual(lu["v_crit_m_s"], 6.6939, places=3)

    def test_shot_aliases_1_to_4_and_exporters(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            ply1 = Path(td) / "dwarf_halo_recoil.ply"
            ply2 = Path(td) / "neutron_star_shell.ply"
            ply4 = Path(td) / "sqrt47_spiral.ply"
            svg = Path(td) / "space_results.svg"

            for cmd, expect_key in (
                (["--shot", "1", "--particles", "400", "--export-ply", str(ply1), "--json"], "halo"),
                (["--shot", "2", "--export-ply", str(ply2), "--json"], "neutron"),
                (["--shot", "3", "--json"], "spiral"),
                (["--shot", "4", "--export-ply", str(ply4), "--export-svg", str(svg), "--json"], "spiral"),
            ):
                p = subprocess.run([sys.executable, "-X", "utf8", str(SIM_SRC), *cmd], capture_output=True, text=True, encoding="utf-8", timeout=20)
                self.assertEqual(p.returncode, 0, f"{cmd}: {p.stdout}{p.stderr}")
                d = json.loads(p.stdout)
                self.assertEqual(d["status"], "PASS")
                self.assertIn(expect_key, d)

            # Check PLY headers, breadcrumb comments, vertex counts, and RGB ranges
            for p_path, min_verts in ((ply1, 400), (ply2, 600), (ply4, 480)):
                lines = p_path.read_text(encoding="utf-8").splitlines()
                self.assertEqual(lines[0], "ply")
                self.assertTrue(any(ln.startswith("comment Breadcrumb: https://informatico.ai/space/") for ln in lines), p_path)
                hdr_end = lines.index("end_header")
                self.assertEqual(len(lines) - hdr_end - 1, min_verts)
                parts = lines[hdr_end + 1].split()
                self.assertEqual(len(parts), 6)
                for rgb in parts[3:]:
                    self.assertTrue(0 <= int(rgb) <= 255)

            # Standalone SVG XML & breadcrumb footer
            svg_txt = svg.read_text(encoding="utf-8")
            self.assertNotIn("<script", svg_txt.lower())
            self.assertIn("https://informatico.ai/space/#space-sim-lab", svg_txt)
            root = ET.fromstring(svg_txt)
            self.assertTrue(root.tag.endswith("svg"))

            # Dedicated --mode lunar --export-svg renders both Shackleton SoC & 1/6-g traction curves
            lunar_svg = Path(td) / "lunar_synodic_month.svg"
            pl = subprocess.run(
                [sys.executable, "-X", "utf8", str(SIM_SRC), "--mode", "lunar", "--export-svg", str(lunar_svg), "--json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=20,
            )
            self.assertEqual(pl.returncode, 0, pl.stdout + pl.stderr)
            l_txt = lunar_svg.read_text(encoding="utf-8")
            self.assertNotIn("<script", l_txt.lower())
            self.assertNotIn("Run with --mode halo", l_txt)
            self.assertIn("720", l_txt)
            self.assertIn("SHACKLETON", l_txt.upper())
            l_root = ET.fromstring(l_txt)
            paths = [el for el in l_root.iter() if el.tag.endswith("path") and el.attrib.get("d", "").strip()]
            self.assertGreaterEqual(len(paths), 2, "expected >= 2 non-empty SVG <path> curves for lunar SVG")

            # Verify CODATA 0.841 fm attribution (not misattributed to Kelly 2004)
            src_txt = SIM_SRC.read_text(encoding="utf-8")
            self.assertNotIn("Kelly", src_txt)
            self.assertIn("CODATA 0.841 fm", src_txt)

    def test_falsify_is_the_planted_defect_and_starbow_fails_closed(self) -> None:
        def run(*args: str) -> tuple[int, dict]:
            p = subprocess.run([sys.executable, "-X", "utf8", str(SIM_SRC), "--mode", "starbow", "--json", *args], capture_output=True, text=True, encoding="utf-8", timeout=30)
            return p.returncode, json.loads(p.stdout)

        self.assertEqual(run()[0], 0)
        (c1, d1), (c2, d2) = run("--falsify"), run("--planted-defect")
        self.assertEqual((c1, d1["status"], d1["planted_defect"]), (c2, d2["status"], d2["planted_defect"]))
        self.assertEqual((d1["status"], c1 != 0), ("FAIL", True))
        self.assertEqual(d1["failures"], d2["failures"])
        self.assertTrue(d1["failures"] and all(f.startswith("starbow:") for f in d1["failures"]))

    def test_planted_defect_fails_all_five_physics_blocks(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(SIM_SRC), "--mode", "all", "--particles", "400", "--planted-defect", "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=20,
        )
        self.assertNotEqual(proc.returncode, 0, proc.stdout)
        data = json.loads(proc.stdout)
        self.assertEqual(data["status"], "FAIL")
        joined = "\n".join(data["failures"])
        for prefix in ("halo:", "neutron:", "spiral:", "lunar:", "starbow:"):
            self.assertIn(prefix, joined, joined)

    def test_three_way_breadcrumbs_across_all_space_pages(self) -> None:
        hub_en = (SRC / "space" / "index.html").read_text(encoding="utf-8")
        hub_es = (SRC / "es-mx" / "space" / "index.html").read_text(encoding="utf-8")
        s01_en = (SRC / "space" / "radiation-collapse-spiral-ladder" / "index.html").read_text(encoding="utf-8")
        s01_es = (SRC / "es-mx" / "space" / "radiation-collapse-spiral-ladder" / "index.html").read_text(encoding="utf-8")
        s02_en = (SRC / "space" / "lunar-base-oxygen-vaults-mobility" / "index.html").read_text(encoding="utf-8")
        s02_es = (SRC / "es-mx" / "space" / "lunar-base-oxygen-vaults-mobility" / "index.html").read_text(encoding="utf-8")

        s03_en = (SRC / "space" / "relativistic-starflight-starbow-metric-shells" / "index.html").read_text(encoding="utf-8")
        s03_es = (SRC / "es-mx" / "space" / "relativistic-starflight-starbow-metric-shells" / "index.html").read_text(encoding="utf-8")
        for doc in (hub_en, hub_es):
            self.assertIn('id="space-falsification-ledger"', doc)
            self.assertIn('href="relativistic-starflight-starbow-metric-shells/"', doc)
        for doc in (s01_en, s01_es, s02_en, s02_es):
            self.assertIn('href="../relativistic-starflight-starbow-metric-shells/"', doc)

        for doc in (hub_en, hub_es):
            self.assertIn('id="space-film"', doc)
            self.assertIn('id="space-sim-lab"', doc)
            self.assertIn('href="#space-sim-lab"', doc)
            self.assertIn('href="https://github.com/senseiewok/informatico.ai/blob/main/simulations/space_frontier_sim.py"', doc)
        self.assertIn('href="./files/space_frontier_sim.py.txt" download="space_frontier_sim.py"', hub_en)
        self.assertIn('href="../../space/files/space_frontier_sim.py.txt" download="space_frontier_sim.py"', hub_es)

        for doc in (s01_en, s02_en, s03_en):
            self.assertIn('href="../files/space_frontier_sim.py.txt" download="space_frontier_sim.py"', doc)
            self.assertIn('href="../#space-sim-lab"', doc)
        for doc in (s01_es, s02_es, s03_es):
            self.assertIn('href="../../../space/files/space_frontier_sim.py.txt" download="space_frontier_sim.py"', doc)
            self.assertIn('href="../#space-sim-lab"', doc)
        self.assertIn('href="../#space-film"', s01_en)
        self.assertIn('href="../#space-film"', s01_es)
        self.assertIn('href="../#space-film"', s03_en)
        self.assertIn('href="../#space-film"', s03_es)


if __name__ == "__main__":
    unittest.main()
