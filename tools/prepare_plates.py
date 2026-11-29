"""Prepare editorial JPEG plates in src/plates/: strip metadata and bring each to exact 16:9.

What it does, per JPEG:
- Removes every APP1-APP15 and COM segment (EXIF, XMP, ICC, C2PA/JUMBF content credentials, comments), wherever it
  sits in the file, and any bytes after the end-of-image marker. The 52 sRGB ICC profiles on disk are the sRGB the
  browser assumes anyway, so dropping them changes no colors.
- Keeps an Adobe APP14 segment: it holds no personal data, and it tells a decoder whether three components are
  RGB or YCbCr, so removing it can change the colors.
- Refuses (raises) rather than guess when stripping would change what a viewer sees: an ICC profile that is not
  sRGB (convert the image to sRGB first) or an EXIF orientation other than 1 (rotate the image first).
- Center-crops a plate that is not 16:9, trimming the sides of a too-wide plate and the top and bottom of a
  too-tall one, and resizes it to 1280x720 when it is wider than that. A centered crop is what the page's
  `object-fit: cover` already showed visitors, so nothing visible moves.
  When a file is already clean and already 16:9, its bytes are left untouched (no re-encode).

Usage:
    python tools/prepare_plates.py --check     # list what would change; exit 1 if anything would
    python tools/prepare_plates.py --write     # rewrite the files in place

`jpeg_metadata_markers(data)` and `plate_problems(path)` are imported by tests/test_plate_images.py.
Law 8 and the licence rules in AGENTS.md still apply: this tool changes no content, only container and crop.
"""
from __future__ import annotations

import argparse
import io
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLATES = ROOT / "src" / "plates"
TARGET_W, TARGET_H = 1280, 720
ASPECT = 16 / 9
ASPECT_TOLERANCE = 0.002  # relative; 1376x768 is 0.78% wide of 16:9 and must fail
JPEG_QUALITY = 90
TRAILING = "trailing"  # pseudo-marker for bytes after EOI


def _is_metadata(marker: int, payload: bytes) -> bool:
    """APP1-APP15 and COM are metadata, except an Adobe APP14 (colour transform flag)."""
    if marker == 0xEE and payload.startswith(b"Adobe"):
        return False
    return 0xE1 <= marker <= 0xEF or marker == 0xFE


def _walk(data: bytes):
    """Yield (marker, start, end) for every segment from SOI to EOI, including those between progressive scans.

    The entropy-coded bytes after a start-of-scan segment are skipped: inside them 0xFF is followed by 0x00 (a
    stuffed byte) or by RSTn (0xD0-0xD7); any other 0xFF-marker pair is the next segment. Bytes after EOI come back
    as marker TRAILING. Raises ValueError on a malformed file.
    """
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (no SOI)")
    i, n = 2, len(data)
    while i < n:
        if data[i] != 0xFF:
            raise ValueError(f"expected a marker at byte {i}")
        marker = data[i + 1] if i + 1 < n else 0
        if marker == 0xFF:  # fill byte
            i += 1
            continue
        if marker == 0xD9:  # EOI
            yield marker, i, i + 2
            if i + 2 < n:
                yield TRAILING, i + 2, n
            return
        if marker in (0x01,) or 0xD0 <= marker <= 0xD8:  # standalone markers
            yield marker, i, i + 2
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        end = i + 2 + length
        yield marker, i, end
        i = end
        if marker == 0xDA:  # SOS: skip the entropy-coded data to the next real marker
            while i < n:
                if data[i] == 0xFF and i + 1 < n and data[i + 1] != 0x00 and not 0xD0 <= data[i + 1] <= 0xD7:
                    break
                i += 1
    # No EOI before the end of the file is tolerated: the caller sees whatever segments were found.


def jpeg_metadata_markers(data: bytes) -> list:
    """Return the metadata marker bytes present anywhere in the file, plus TRAILING when bytes follow EOI."""
    found = []
    for marker, start, end in _walk(data):
        if marker == TRAILING:
            found.append(TRAILING)
        elif _is_metadata(marker, data[start + 4 : end]):
            found.append(marker)
    return found


def strip_metadata(data: bytes) -> bytes:
    """Remove metadata segments and trailing bytes without touching the compressed image data."""
    return b"".join(_copy_without(data))


def _copy_without(data: bytes):
    """Copy the file, dropping the byte ranges of metadata segments and trailing bytes."""
    drop = []
    for marker, start, end in _walk(data):
        if marker == TRAILING or (isinstance(marker, int) and _is_metadata(marker, data[start + 4 : end])):
            drop.append((start, end))
    pos = 0
    for start, end in drop:
        yield data[pos:start]
        pos = end
    yield data[pos:]


def _size(data: bytes) -> tuple:
    from PIL import Image

    with Image.open(io.BytesIO(data)) as im:
        return im.size


def is_16x9(w: int, h: int) -> bool:
    return abs(w / h - ASPECT) / ASPECT <= ASPECT_TOLERANCE


def _check_safe_to_strip(data: bytes) -> None:
    """Raise when dropping the metadata would change what a viewer sees."""
    from PIL import Image, ImageCms

    with Image.open(io.BytesIO(data)) as im:
        orientation = im.getexif().get(0x0112, 1)
        icc = im.info.get("icc_profile")
    if orientation not in (None, 1):
        raise ValueError(f"EXIF orientation {orientation}: rotate the image first")
    if icc:
        try:
            desc = ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(icc))).strip()
        except Exception as exc:  # unreadable profile: do not guess
            raise ValueError(f"unreadable ICC profile ({type(exc).__name__}): convert to sRGB first") from exc
        if "srgb" not in desc.lower():
            raise ValueError(f"ICC profile {desc!r} is not sRGB: convert the image to sRGB first")


def plate_problems(path: Path) -> list:
    data = path.read_bytes()
    problems = []
    markers = jpeg_metadata_markers(data)
    if markers:
        problems.append("metadata segments " + ", ".join(m if isinstance(m, str) else f"0xFF{m:02X}" for m in markers))
    w, h = _size(data)
    if not is_16x9(w, h):
        problems.append(f"{w}x{h} is not 16:9")
    return problems


def rewrite(path: Path) -> bytes:
    """Return the cleaned bytes for one plate (unchanged bytes when nothing needs to change)."""
    from PIL import Image

    data = path.read_bytes()
    w, h = _size(data)
    if jpeg_metadata_markers(data):
        _check_safe_to_strip(data)
    if is_16x9(w, h):
        return strip_metadata(data) if jpeg_metadata_markers(data) else data
    with Image.open(io.BytesIO(data)) as im:
        im = im.convert("RGB")
        if w / h > ASPECT:  # too wide: trim the sides
            want_w = round(h * ASPECT)
            left = (w - want_w) // 2
            im = im.crop((left, 0, left + want_w, h))
        else:  # too tall (4:3, 5:4, ...): trim top and bottom, never pad with black
            want_h = round(w / ASPECT)
            top = (h - want_h) // 2
            im = im.crop((0, top, w, top + want_h))
        if im.width > TARGET_W:
            im = im.resize((TARGET_W, TARGET_H), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)
    return buf.getvalue()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="report what would change; exit 1 if anything would")
    mode.add_argument("--write", action="store_true", help="rewrite files in place")
    ap.add_argument("--dir", type=Path, default=PLATES)
    args = ap.parse_args(argv)

    changed = refused = 0
    before_total = after_total = 0
    for path in sorted(args.dir.glob("*.jpg")):
        old = path.read_bytes()
        try:
            new = rewrite(path)
        except ValueError as exc:
            print(f"{path.name}: REFUSED: {exc}")
            refused += 1
            continue
        if new == old:
            continue
        changed += 1
        before_total += len(old)
        after_total += len(new)
        print(f"{path.name}: {'; '.join(plate_problems(path))}  ({len(old)} -> {len(new)} bytes)")
        if args.write:
            path.write_bytes(new)
    print(f"{changed} plate(s) {'rewritten' if args.write else 'would change'}; {before_total} -> {after_total} bytes")
    if refused:
        print(f"{refused} plate(s) REFUSED: fix them by hand, then run again")
        return 1
    return 0 if (args.write or changed == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
