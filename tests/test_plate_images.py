"""Editorial plate hygiene (council 2026-11-29): clean files, true 16:9, plain alts, few eager images per page.

Every check has a planted-defect control further down: a check that has never failed proves nothing.
"""
from __future__ import annotations

import io
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from PIL import Image  # noqa: E402

import build_plate_variants  # noqa: E402
import check_plate_text  # noqa: E402
import prepare_plates  # noqa: E402
from folios.plate_alts import PLATE_ALT_MAX, PLATE_ALTS  # noqa: E402

PLATES = ROOT / "src" / "plates"
IMG_TAG = re.compile(r"<img\b[^>]*>", re.I)
BAD_ALT_PHRASES = ("conceptual visualization", "imagining what", "artistic impression", "diagram")
MAX_EAGER_PER_PAGE = 4
MAX_HIGH_PRIORITY_PER_PAGE = 1


def _attr(tag: str, name: str) -> str | None:
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def alt_problems(alt: str) -> list[str]:
    problems = []
    if not alt.strip():
        problems.append("empty")
    if len(alt) > PLATE_ALT_MAX:
        problems.append(f"{len(alt)} characters (max {PLATE_ALT_MAX})")
    low = alt.lower()
    for phrase in BAD_ALT_PHRASES:
        if phrase in low:
            problems.append(f"contains {phrase!r}")
    return problems


def _jpeg(size=(320, 180), extra_segments: bytes = b"") -> bytes:
    """A small JPEG; extra_segments is spliced in right after SOI (and any JFIF APP0 Pillow writes)."""
    buf = io.BytesIO()
    Image.new("RGB", size, (120, 90, 60)).save(buf, "JPEG", quality=80)
    data = buf.getvalue()
    if not extra_segments:
        return data
    # Pillow writes SOI + APP0; insert after APP0.
    app0_len = int.from_bytes(data[4:6], "big")
    cut = 4 + app0_len
    return data[:cut] + extra_segments + data[cut:]


def _segment(marker: int, payload: bytes) -> bytes:
    return bytes([0xFF, marker]) + (len(payload) + 2).to_bytes(2, "big") + payload


class PlateFiles(unittest.TestCase):
    def test_every_plate_is_clean_and_16x9(self):
        bad = {}
        for path in sorted(PLATES.glob("*.jpg")):
            problems = prepare_plates.plate_problems(path)
            if problems:
                bad[path.name] = problems
        self.assertEqual(bad, {}, "run: python tools/prepare_plates.py --write")

    def test_every_plate_has_its_avif_variants_within_budget(self):
        bad = {}
        for path in sorted(PLATES.glob("*.jpg")):
            problems = build_plate_variants.variant_problems(path.stem)
            if problems:
                bad[path.stem] = problems
        self.assertEqual(bad, {}, "run: python tools/build_plate_variants.py --write")

    def test_plate_set_stays_under_its_byte_budget(self):
        jpg = sum(p.stat().st_size for p in PLATES.glob("*.jpg"))
        avif = sum(p.stat().st_size for p in PLATES.glob("*.avif"))
        self.assertLess(jpg, 20 * 1024 * 1024)
        self.assertLess(avif, 14 * 1024 * 1024)
        self.assertLess(jpg + avif, 32 * 1024 * 1024)

    def test_every_plate_has_a_plain_alt_and_no_alt_without_a_plate(self):
        slugs = {p.stem for p in PLATES.glob("*.jpg")}
        self.assertEqual(sorted(slugs - set(PLATE_ALTS)), [], "plate without an alt in tools/folios/plate_alts.py")
        self.assertEqual(sorted(set(PLATE_ALTS) - slugs), [], "alt without a plate")

    def test_alts_are_plain_short_and_unique(self):
        bad = {slug: alt_problems(alt) for slug, alt in PLATE_ALTS.items() if alt_problems(alt)}
        self.assertEqual(bad, {})
        seen: dict[str, str] = {}
        for slug, alt in PLATE_ALTS.items():
            self.assertNotIn(alt, seen, f"{slug} repeats the alt of {seen.get(alt)}")
            seen[alt] = slug


class GeneratedPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = sorted((ROOT / "src").rglob("index.html"))

    def test_there_are_pages_to_check(self):
        self.assertGreater(len(self.pages), 200)

    def test_plate_images_in_pages_have_plain_alts(self):
        bad = []
        for page in self.pages:
            for tag in IMG_TAG.findall(page.read_text(encoding="utf-8")):
                src = _attr(tag, "src") or ""
                if "plates/" not in src or ".jpg" not in src:
                    continue
                alt = _attr(tag, "alt")
                if alt is None or alt == "":
                    continue  # decorative on purpose (alt="") is allowed; a missing attribute is not
                if alt_problems(alt):
                    bad.append(f"{page.relative_to(ROOT)}: {alt[:60]!r}: {alt_problems(alt)}")
            for tag in IMG_TAG.findall(page.read_text(encoding="utf-8")):
                if "plates/" in (_attr(tag, "src") or "") and _attr(tag, "alt") is None:
                    bad.append(f"{page.relative_to(ROOT)}: plate image with no alt attribute")
        self.assertEqual(bad[:10], [], f"{len(bad)} problem(s)")

    def test_picture_sources_point_at_files_that_exist(self):
        source = re.compile(r'<source type="image/avif" srcset="([^"]+)" sizes="([^"]+)">')
        bad, count = [], 0
        for page in self.pages:
            for srcset, sizes in source.findall(page.read_text(encoding="utf-8")):
                count += 1
                self.assertTrue(sizes.strip())
                for item in srcset.split(","):
                    url, width = item.strip().split(" ")
                    target = (page.parent / url.split("?")[0]).resolve()
                    if not target.is_file() or not width.endswith("w"):
                        bad.append(f"{page.relative_to(ROOT)}: {url}")
        self.assertGreater(count, 250, "expected responsive plates on the hubs and folio pages")
        self.assertEqual(bad[:10], [], f"{len(bad)} broken srcset url(s)")

    def test_every_picture_keeps_a_jpeg_fallback_img(self):
        bad = []
        for page in self.pages:
            html = page.read_text(encoding="utf-8")
            for block in re.findall(r"<picture>.*?</picture>", html, re.S):
                if not re.search(r'<img\b[^>]*src="[^"]+\.(?:jpg|png)\?v=[0-9a-f]{8,12}"', block):
                    bad.append(str(page.relative_to(ROOT)))
        self.assertEqual(bad[:10], [])

    def test_few_eager_images_per_page(self):
        bad = []
        for page in self.pages:
            tags = IMG_TAG.findall(page.read_text(encoding="utf-8"))
            eager = [t for t in tags if _attr(t, "loading") == "eager"]
            high = [t for t in tags if _attr(t, "fetchpriority") == "high"]
            if len(eager) > MAX_EAGER_PER_PAGE or len(high) > MAX_HIGH_PRIORITY_PER_PAGE:
                bad.append(f"{page.relative_to(ROOT)}: {len(eager)} eager, {len(high)} high priority")
        self.assertEqual(bad[:10], [], f"{len(bad)} page(s)")


class PlantedDefects(unittest.TestCase):
    """Each check must fail on a file or string that is wrong in exactly its way, and pass on a clean one."""

    def test_clean_jpeg_has_no_problems(self):
        path = Path(self._tmp()) / "clean.jpg"
        path.write_bytes(_jpeg())
        self.assertEqual(prepare_plates.plate_problems(path), [])

    def test_exif_xmp_comment_and_c2pa_markers_are_found(self):
        for marker, label in ((0xE1, "EXIF/XMP"), (0xE2, "ICC"), (0xEB, "C2PA/JUMBF"), (0xFE, "comment")):
            data = _jpeg(extra_segments=_segment(marker, b"planted"))
            self.assertIn(marker, prepare_plates.jpeg_metadata_markers(data), label)

    def test_strip_removes_markers_and_keeps_pixels(self):
        data = _jpeg(extra_segments=_segment(0xE1, b"Exif\x00\x00planted") + _segment(0xFE, b"hi"))
        clean = prepare_plates.strip_metadata(data)
        self.assertEqual(prepare_plates.jpeg_metadata_markers(clean), [])
        a = Image.open(io.BytesIO(data)).convert("RGB").tobytes()
        b = Image.open(io.BytesIO(clean)).convert("RGB").tobytes()
        self.assertEqual(a, b)

    def test_off_ratio_is_found(self):
        self.assertFalse(prepare_plates.is_16x9(1376, 768))  # the real defect found on nine plates
        self.assertFalse(prepare_plates.is_16x9(1024, 768))
        self.assertTrue(prepare_plates.is_16x9(1280, 720))
        path = Path(self._tmp()) / "odd.jpg"
        path.write_bytes(_jpeg(size=(1376, 768)))
        self.assertTrue(any("not 16:9" in p for p in prepare_plates.plate_problems(path)))

    def test_rewrite_fixes_ratio_and_strips(self):
        path = Path(self._tmp()) / "odd.jpg"
        path.write_bytes(_jpeg(size=(1376, 768), extra_segments=_segment(0xEB, b"c2pa")))
        path.write_bytes(prepare_plates.rewrite(path))
        self.assertEqual(prepare_plates.plate_problems(path), [])

    def test_missing_oversized_and_upscaled_variants_are_found(self):
        import tempfile

        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "s.jpg").write_bytes(_jpeg(size=(1280, 720)))
            self.assertTrue(any("missing" in p for p in build_plate_variants.variant_problems("s", d)))
            for w in build_plate_variants.WIDTHS:
                data = build_plate_variants.encode(d / "s.jpg", w)
                build_plate_variants.variant_path("s", w, d).write_bytes(data)
            self.assertEqual(build_plate_variants.variant_problems("s", d), [])
            build_plate_variants.variant_path("s", 640, d).write_bytes(b"x" * (40 * 1024))  # over the 35 KB ceiling
            self.assertTrue(any("ceiling" in p for p in build_plate_variants.variant_problems("s", d)))
            # a 800-px master must not get a 960 or 1280 variant
            (d / "n.jpg").write_bytes(_jpeg(size=(800, 450)))
            self.assertIsNone(build_plate_variants.encode(d / "n.jpg", 960))
            build_plate_variants.variant_path("n", 960, d).write_bytes(b"x")
            self.assertTrue(any("upscale" in p for p in build_plate_variants.variant_problems("n", d)))

    def test_ocr_reply_parsing_flags_real_text_and_ignores_empty_replies(self):
        fence = "```markdown" + chr(10) + chr(10) + "```"  # what glm-ocr returns for an image with no text
        for reply in (fence, "", "None", "no text", "  "):
            self.assertFalse(check_plate_text.ocr_has_text(reply), repr(reply))
        for reply in ("Pirelli", "EXIT", "```markdown" + chr(10) + "P ZERO" + chr(10) + "```", "7"):
            self.assertTrue(check_plate_text.ocr_has_text(reply), repr(reply))

    def test_text_gate_fails_on_lettering_and_passes_clean_with_a_fake_ocr(self):
        clean, texty = check_plate_text._planted_images()
        fake = lambda data: "PIRELLI 2026" if data == texty else "```markdown" + chr(10) + chr(10) + "```"  # noqa: E731
        self.assertEqual(check_plate_text.planted_defect(ocr=fake), 0)
        blind = lambda data: ""  # noqa: E731  an OCR that reads nothing must make the proof fail
        self.assertEqual(check_plate_text.planted_defect(ocr=blind), 1)

    def test_bad_alts_are_found(self):
        for alt in (
            "",
            "Conceptual visualization imagining what a bridge would look like (artistic impression, not a measured structure)",
            "Architectural truss diagram.",
            "x" * (PLATE_ALT_MAX + 1),
        ):
            self.assertTrue(alt_problems(alt), alt[:40])
        self.assertEqual(alt_problems("Stone arch model on a limestone slab in a sunlit workshop."), [])

    def _tmp(self) -> str:
        import tempfile

        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        return d.name


class ReviewRegressions(unittest.TestCase):
    """Each case is a defect a blind code review found (2026-11-29); every one failed before its fix."""

    def _tmp(self) -> Path:
        import tempfile

        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        return Path(d.name)

    # --- prepare_plates ---
    def test_a_too_tall_plate_is_cropped_top_and_bottom_never_padded_with_black(self):
        path = self._tmp() / "tall.jpg"
        path.write_bytes(_jpeg(size=(1024, 768)))  # 4:3, the shape that used to get black bars
        out = prepare_plates.rewrite(path)
        im = Image.open(io.BytesIO(out)).convert("RGB")
        self.assertTrue(prepare_plates.is_16x9(*im.size), im.size)
        for xy in ((0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)):
            r, g, b = im.getpixel(xy)
            self.assertGreater(r + g + b, 150, f"black bar at {xy}")  # the plate is (120, 90, 60): about 270

    def test_adobe_app14_is_kept_but_other_app14_is_stripped(self):
        adobe = _segment(0xEE, b"Adobe" + bytes(7))
        data = _jpeg(extra_segments=adobe)
        self.assertEqual(prepare_plates.jpeg_metadata_markers(data), [])
        self.assertIn(adobe, prepare_plates.strip_metadata(data))
        other = _jpeg(extra_segments=_segment(0xEE, b"planted"))
        self.assertEqual(prepare_plates.jpeg_metadata_markers(other), [0xEE])

    def test_metadata_between_progressive_scans_and_after_eoi_is_found_and_stripped(self):
        buf = io.BytesIO()
        Image.new("RGB", (320, 180), (120, 90, 60)).save(buf, "JPEG", quality=80, progressive=True)
        data = buf.getvalue()
        second_sos = data.index(b"\xff\xda", data.index(b"\xff\xda") + 2)
        # find the true start of that segment (a 0xFFDA inside entropy data would be stuffed as FF00)
        planted = data[:second_sos] + _segment(0xFE, b"hidden between scans") + data[second_sos:] + b"TRAILING-BYTES"
        found = prepare_plates.jpeg_metadata_markers(planted)
        self.assertIn(0xFE, found)
        self.assertIn(prepare_plates.TRAILING, found)
        clean = prepare_plates.strip_metadata(planted)
        self.assertEqual(prepare_plates.jpeg_metadata_markers(clean), [])
        self.assertEqual(Image.open(io.BytesIO(clean)).convert("RGB").tobytes(), Image.open(io.BytesIO(data)).convert("RGB").tobytes())

    def test_stripping_is_refused_when_it_would_change_what_a_viewer_sees(self):
        d = self._tmp()
        # a non-sRGB ICC profile (a real XYZ profile Pillow can make)
        from PIL import ImageCms

        icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("XYZ")).tobytes()
        buf = io.BytesIO()
        Image.new("RGB", (320, 180), (120, 90, 60)).save(buf, "JPEG", quality=80, icc_profile=icc)
        (d / "p3.jpg").write_bytes(buf.getvalue())
        with self.assertRaises(ValueError):
            prepare_plates.rewrite(d / "p3.jpg")
        # EXIF orientation 6 (rotate on display)
        exif = Image.Exif()
        exif[0x0112] = 6
        buf = io.BytesIO()
        Image.new("RGB", (320, 180), (120, 90, 60)).save(buf, "JPEG", quality=80, exif=exif)
        (d / "rot.jpg").write_bytes(buf.getvalue())
        with self.assertRaises(ValueError):
            prepare_plates.rewrite(d / "rot.jpg")

    def test_an_srgb_icc_profile_is_stripped_without_complaint(self):
        from PIL import ImageCms

        icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
        buf = io.BytesIO()
        Image.new("RGB", (1280, 720), (120, 90, 60)).save(buf, "JPEG", quality=80, icc_profile=icc)
        path = self._tmp() / "srgb.jpg"
        path.write_bytes(buf.getvalue())
        self.assertTrue(prepare_plates.jpeg_metadata_markers(path.read_bytes()))
        path.write_bytes(prepare_plates.rewrite(path))
        self.assertEqual(prepare_plates.plate_problems(path), [])

    # --- the text gate ---
    def test_text_in_other_scripts_is_text(self):
        for reply in ("ВЫХОД", "出口", "مخرج"):
            self.assertTrue(check_plate_text.ocr_has_text(reply), reply)

    # --- the page builder ---
    def test_picturize_wraps_once_matches_slug_and_hash_and_ignores_data_src(self):
        import hashlib

        import build_longform_folios as blf

        tag = f'<img class="tp-editorial-img" src="../../plates/e01.jpg?v=deadbeef" width="1280" height="720" alt="x">'
        once = blf.picturize_plates(tag)
        self.assertEqual(once.count("<picture>"), 1)
        self.assertEqual(blf.picturize_plates(once), once, "running twice must not nest another <picture>")
        srcs = re.findall(r"([\w./-]+)\?v=([0-9a-f]{8}) (\d+)w", once)
        self.assertEqual([w for _, _, w in srcs], ["640", "960", "1280"])
        for url, sha, width in srcs:
            self.assertTrue(url.endswith(f"/e01-{width}.avif"), url)  # the slug of the <img>, not another plate
            self.assertEqual(sha, hashlib.sha256((PLATES / f"e01-{width}.avif").read_bytes()).hexdigest()[:8])
        lazy = '<img class="tp-editorial-img" data-src="../../plates/e01.jpg?v=deadbeef" alt="x">'
        self.assertEqual(blf.picturize_plates(lazy), lazy)
        unknown = '<img class="tp-editorial-img" src="../../plates/no-such-plate.jpg?v=deadbeef" alt="x">'
        self.assertEqual(blf.picturize_plates(unknown), unknown, "a plate with no variants keeps the plain JPEG")
        other = '<img class="tp-front-img" src="plates/e01.jpg?v=deadbeef" alt="">'
        self.assertEqual(blf.picturize_plates(other), other, "only the two measured classes are wrapped")

    def test_spanish_pages_shift_every_srcset_address(self):
        import build_longform_folios as blf

        self.assertEqual(
            blf._es_shift_srcset("../../plates/a-640.avif?v=11111111 640w, ../../plates/a-960.avif?v=22222222 960w"),
            "../../../plates/a-640.avif?v=11111111 640w, ../../../plates/a-960.avif?v=22222222 960w",
        )
        self.assertEqual(blf._es_shift_srcset("/abs/a.avif 1x, https://x.test/b.avif 2x"), "/abs/a.avif 1x, https://x.test/b.avif 2x")

    def test_variant_urls_in_pages_carry_the_current_file_hash(self):
        import hashlib

        source = re.compile(r'<source type="image/avif" srcset="([^"]+)"')
        stale = []
        for page in sorted((ROOT / "src").rglob("index.html")):
            for srcset in source.findall(page.read_text(encoding="utf-8")):
                for item in srcset.split(","):
                    url, _ = item.strip().split(" ")
                    path, _, query = url.partition("?v=")
                    target = (page.parent / path).resolve()
                    if hashlib.sha256(target.read_bytes()).hexdigest()[:8] != query:
                        stale.append(f"{page.relative_to(ROOT)}: {url}")
        self.assertEqual(stale[:10], [], f"{len(stale)} stale ?v= value(s); rebuild the pages")

    def test_every_kind_of_page_gets_responsive_plates_in_both_languages(self):
        samples = (
            "engineering/index.html",  # pillar hub
            "engineering/e01/index.html",  # folio
            "bounties/index.html",  # bounty hub
            "bounties/b01/index.html",  # bounty folio
            "toolchain/index.html",  # toolbox hub
            "toolchain/x01/index.html",  # toolbox folio
        )
        missing = []
        for rel in samples:
            for base in ("src", "src/es-mx"):
                page = ROOT / base / rel
                if "<picture>" not in page.read_text(encoding="utf-8"):
                    missing.append(f"{base}/{rel}")
        self.assertEqual(missing, [], "a renderer lost its @picturized decorator")


if __name__ == "__main__":
    unittest.main()
