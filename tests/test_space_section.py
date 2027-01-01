"""Verification tests for the Informatico.ai Space & Cosmos section (/space/ and S.01)."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tests"))

import build_longform_folios as builder  # noqa: E402
import build_space_section as space_builder  # noqa: E402
from test_informatico_seo import DANGLING, FORMULA, SITE, parse, url_to_file  # noqa: E402


class SpaceSectionTests(unittest.TestCase):
    def test_bilingual_routes_seo_canonical_hreflang_and_csp(self) -> None:
        routes = [
            ("space/", SRC / "space" / "index.html", SRC / "es-mx" / "space" / "index.html", "CollectionPage"),
            (
                space_builder.MONOGRAPH_PATH,
                SRC / "space" / space_builder.MONOGRAPH_SLUG / "index.html",
                SRC / "es-mx" / "space" / space_builder.MONOGRAPH_SLUG / "index.html",
                "ScholarlyArticle",
            ),
        ]
        raw_latex = re.compile(r"\\(?:frac|sqrt|partial|kappa|alpha|beta|gamma|pi)\b")
        forbidden_dom = re.compile(r"\.innerHTML\b|\.outerHTML\b|insertAdjacentHTML|\.style\.|\beval\s*\(|new\s+Function\b")

        for rel, en_file, es_file, ld_type in routes:
            self.assertTrue(en_file.is_file(), en_file)
            self.assertTrue(es_file.is_file(), es_file)
            en, es = parse(en_file), parse(es_file)
            en_url, es_url = SITE + rel, SITE + "es-mx/" + rel
            self.assertEqual(en.html_lang, "en", rel)
            self.assertEqual(es.html_lang, "es-MX", rel)
            self.assertNotEqual(en.title, es.title, rel)
            self.assertNotEqual(en.h1, es.h1, rel)

            for doc, canon, lang_code in ((en, en_url, "en"), (es, es_url, "es-MX")):
                self.assertTrue(20 <= len(doc.title) <= 70, f"{rel}: {doc.title!r}")
                desc = doc.meta["description"]
                self.assertTrue(110 <= len(desc) <= 158 and desc.endswith("."), f"{rel}: {len(desc)} {desc!r}")
                self.assertIsNone(FORMULA.search(desc), desc)
                self.assertNotIn("medical", desc.lower())
                self.assertNotIn("médic", desc.lower())
                last = re.findall(r"[\wÀ-ÿ]+", desc)[-1].lower()
                self.assertNotIn(last, DANGLING, desc)

                links = {(l.get("rel"), l.get("hreflang")): l.get("href") for l in doc.links}
                self.assertEqual(links[("canonical", None)], canon, rel)
                self.assertEqual(links[("alternate", "en")], en_url, rel)
                self.assertEqual(links[("alternate", "es-MX")], es_url, rel)
                self.assertEqual(links[("alternate", "es")], es_url, rel)
                self.assertEqual(links[("alternate", "x-default")], en_url, rel)
                self.assertEqual(doc.meta.get("og:url"), canon, rel)
                self.assertEqual(doc.meta.get("twitter:card"), "summary_large_image", rel)
                self.assertEqual(len(doc.ld), 1, rel)
                data = json.loads(doc.ld[0])
                self.assertEqual(data["@graph"][0]["@type"], ld_type, rel)
                self.assertEqual(data["@graph"][0]["inLanguage"], lang_code, rel)

            en_raw = en_file.read_text(encoding="utf-8")
            es_raw = es_file.read_text(encoding="utf-8")
            for raw in (en_raw, es_raw):
                self.assertNotIn('style="', raw, rel)
                self.assertIsNone(raw_latex.search(raw), rel)
                self.assertNotIn("senseiewok" + ".ai", raw.lower(), rel)
            self.assertEqual(builder.to_spanish_static(en_raw, swap=False, shift=False), en_raw, rel)

            base = SITE + "es-mx/" + rel
            for attr, value in es.refs:
                if value.startswith(("#", "mailto:", "data:")) or (value.startswith("http") and not value.startswith(SITE)):
                    continue
                target = url_to_file(urljoin(base, value))
                if target is None:
                    continue
                self.assertTrue(target.exists(), f"/es-mx/{rel}: {attr}={value!r} -> {target} missing")
                if attr == "href" and target.name == "index.html" and "/es-mx/" not in urljoin(base, value) and not value.startswith("http"):
                    self.fail(f"/es-mx/{rel}: link {value!r} leaves /es-mx/")

        js_txt = (SRC / "modules" / "playgrounds-space.mjs").read_text(encoding="utf-8")
        self.assertIsNone(forbidden_dom.search(js_txt))

    def test_curated_in_place_links_present(self) -> None:
        hub_en = (SRC / "space" / "index.html").read_text(encoding="utf-8")
        hub_es = (SRC / "es-mx" / "space" / "index.html").read_text(encoding="utf-8")
        for item in space_builder.CURATED_ITEMS:
            target = f"../{item['path']}"
            self.assertIn(f'href="{target}"', hub_en)
            self.assertIn(f'href="{target}"', hub_es)
            self.assertTrue((SRC / item["path"] / "index.html").is_file(), item["path"])
            self.assertTrue((SRC / "es-mx" / item["path"] / "index.html").is_file(), item["path"])

    def test_verifier_passes_and_fails_on_planted_defect(self) -> None:
        verifier = ROOT / "skills" / "space" / space_builder.MONOGRAPH_SLUG / "verify_space_radiation_collapse_spiral_ladder.py"
        clean = subprocess.run([sys.executable, "-X", "utf8", str(verifier)], capture_output=True, text=True, encoding="utf-8", timeout=30)
        self.assertEqual(clean.returncode, 0, clean.stdout + clean.stderr)
        data = json.loads(clean.stdout)
        self.assertEqual(data["status"], "PASS")
        self.assertLess(data["sonic_tangent_diff"], 1.0e-8)

        defect = subprocess.run(
            [sys.executable, "-X", "utf8", str(verifier), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertNotEqual(defect.returncode, 0, defect.stdout)
        self.assertEqual(json.loads(defect.stdout)["status"], "FAIL")

    @unittest.skipIf(shutil.which("node") is None, "Node.js is not installed")
    def test_js_playground_matches_python_verifier(self) -> None:
        verifier = ROOT / "skills" / "space" / space_builder.MONOGRAPH_SLUG / "verify_space_radiation_collapse_spiral_ladder.py"
        py_data = json.loads(
            subprocess.run([sys.executable, "-X", "utf8", str(verifier)], capture_output=True, text=True, encoding="utf-8", check=True).stdout
        )
        py_def_proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(verifier), "--planted-defect"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertNotEqual(py_def_proc.returncode, 0)
        py_def = json.loads(py_def_proc.stdout)
        mod_uri = (SRC / "modules" / "playgrounds-space.mjs").resolve().as_uri()
        script = (
            f'import * as sp from {json.dumps(mod_uri)};'
            'const good = sp.integrateOuterOde(0.0, 9.0, 1600);'
            'const bad = sp.integrateOuterOde(0.05, 9.0, 1600);'
            'console.log(JSON.stringify({'
            'half: sp.HALF_TURN,'
            'full: sp.FULL_TURN,'
            'minZoom: sp.zoomStep(sp.K_MIN_EXACT),'
            'tanGood: good[good.length - 1].vOverQ,'
            'tanBad: bad[bad.length - 1].vOverQ,'
            'startBadRatio: bad[0].u / bad[0].q,'
            'uGood: good[good.length - 1].u,'
            'uBad: bad[bad.length - 1].u,'
            '}));'
        )
        out = subprocess.run(["node", "--input-type=module", "-e", script], capture_output=True, text=True, encoding="utf-8", check=True)
        js_data = json.loads(out.stdout)
        self.assertAlmostEqual(js_data["half"], float(py_data["exp_4pi_over_sqrt47"]), places=8)
        self.assertAlmostEqual(js_data["full"], float(py_data["exp_8pi_over_sqrt47"]), places=8)
        self.assertAlmostEqual(js_data["minZoom"], float(py_data["min_zoom_step"]), places=8)
        self.assertAlmostEqual(js_data["tanGood"], float(py_data["sonic_tangent_pfaff_n3"]), places=7)
        self.assertAlmostEqual(js_data["tanBad"], float(py_def["sonic_tangent_rk4_n3"]), places=6)
        self.assertAlmostEqual(js_data["startBadRatio"], float(py_def["sonic_start_u_over_q"]), places=5)
        self.assertLess(js_data["tanGood"], 0.0)
        self.assertGreater(js_data["tanBad"], 0.5)
        self.assertGreater(abs(js_data["uBad"] - js_data["uGood"]), 1.0)

    def test_round1_review_regressions(self) -> None:
        # 1. CSS [hidden] override for .tp-pg-range-wrap + disabled input toggle
        css = (SRC / "informatico.css").read_text(encoding="utf-8")
        self.assertIn(".tp-pg-range-wrap[hidden] {", css)
        js_space = (SRC / "modules" / "playgrounds-space.mjs").read_text(encoding="utf-8")
        self.assertIn("kRange.input.disabled = !showStiffness;", js_space)
        self.assertIn("vOverQ: Number.NaN", js_space)
        self.assertIn("Number.isFinite(lastGood.vOverQ)", js_space)

        # 2. SVG host lifecycle coalescing + teardown
        js_host = (SRC / "modules" / "playground-host.mjs").read_text(encoding="utf-8")
        self.assertIn("function destroy()", js_host)
        self.assertIn("requestAnimationFrame(flushUpdates)", js_host)
        self.assertIn("removeEventListener(\"tp-lang-change\"", js_host)

        # 3. /about/ and about-evidence.json mention Space and Cosmos for the 51 defect-tested verifiers
        about_en = (SRC / "about" / "index.html").read_text(encoding="utf-8")
        about_es = (SRC / "es-mx" / "about" / "index.html").read_text(encoding="utf-8")
        self.assertIn("Space and Cosmos", about_en)
        self.assertIn("Espacio y Cosmos", about_es)
        ev = json.loads((SRC / "data" / "about-evidence.json").read_text(encoding="utf-8"))
        s6 = next(r for r in ev["sentences"] if r["id"] == "s6")
        self.assertIn("Space and Cosmos", s6["sentence_en"])
        self.assertIn("Espacio y Cosmos", s6["sentence_es"])
        self.assertEqual(s6["value"], "125")

        # 4. Contents dialog includes S.01 for search & reading memory
        cover_en = (SRC / "index.html").read_text(encoding="utf-8")
        cover_es = (SRC / "es-mx" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="./space/radiation-collapse-spiral-ladder/"', cover_en)
        self.assertIn('href="./space/radiation-collapse-spiral-ladder/"', cover_es)
        self.assertIn('data-aria-es="Espacio y Cosmos"', cover_en)

        # 5. Full Spanish localization & preserved DOI links on /es-mx/space/radiation-collapse-spiral-ladder/
        mono_es = (SRC / "es-mx" / "space" / space_builder.MONOGRAPH_SLUG / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-aria-es="Estado epistémico"', mono_es)
        self.assertIn(">límite</text>", mono_es)
        self.assertIn("guía del colapso crítico de un fluido perfecto", mono_es)
        self.assertIn('href="https://doi.org/10.1103/PhysRevLett.72.1782"', mono_es)
        self.assertIn('href="https://arxiv.org/abs/2612.11898"', mono_es)
        self.assertIn("Rung 4", (SRC / "space" / space_builder.MONOGRAPH_SLUG / "index.html").read_text(encoding="utf-8"))
        self.assertIn("Q₄/Q₃ ≈ 38.3941 → 39.0947 (sin revisión por pares)", mono_es)

        # 6. Responsive <picture> AVIF wrapping on Space Hub .jpg cards
        hub_en = (SRC / "space" / "index.html").read_text(encoding="utf-8")
        hub_es = (SRC / "es-mx" / "space" / "index.html").read_text(encoding="utf-8")
        self.assertGreaterEqual(hub_en.count("<picture><source type=\"image/avif\""), 4)
        self.assertGreaterEqual(hub_es.count("<picture><source type=\"image/avif\""), 4)

        # 7. check_folio_citations audits S.01 (84 essays total)
        import check_folio_citations as cfc  # noqa: E402
        self.assertTrue(any(f.get("id") == "S.01" for f in cfc.load_informatico_folios()))


if __name__ == "__main__":
    unittest.main()
