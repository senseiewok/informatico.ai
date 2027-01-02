"""Make responsive AVIF variants of each editorial plate: src/plates/<slug>-640.avif, -960.avif and -1280.avif.

Why: every plate used to ship as one 1280-px JPEG to every slot and every screen. A phone showing a 345-px card
was downloading the full 300 KB to 1 MB file. The pages now offer these AVIFs through <picture srcset>, and keep
the JPEG as the fallback and as the social-preview image.

Rules (council 2026-11-29, delivery seat):
- Never upscale: a variant wider than its master is not made. All plates are 1280x720 masters today.
- Each variant has a byte ceiling (CEILING_KB). The encoder tries qualities from high to low and keeps the first
  that fits, never below MIN_QUALITY, so a busy plate gets a little softer rather than heavier.
- The JPEG master is left alone; this tool only writes the AVIFs.

Usage:
    python tools/build_plate_variants.py --check    # exit 1 if a variant is missing, the wrong size or over its ceiling
    python tools/build_plate_variants.py --write    # (re)make every variant

`variant_problems(slug)` and the constants are imported by tests/test_plate_images.py and the page builder.
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLATES = ROOT / "src" / "plates"
WIDTHS = (640, 960, 1280)
CEILING_KB = {640: 35, 960: 70, 1280: 110}
START_QUALITY = 66
MIN_QUALITY = 40
SPEED = 4  # slower encode, smaller file; the whole set still takes under a minute


def variant_name(slug: str, width: int) -> str:
    return f"{slug}-{width}.avif"


def variant_path(slug: str, width: int, directory: Path = PLATES) -> Path:
    return directory / variant_name(slug, width)


def masters(directory: Path = PLATES) -> list[Path]:
    return sorted(directory.glob("*.jpg"))


def encode(master: Path, width: int) -> bytes | None:
    """AVIF bytes for one width, or None when the master is narrower (no upscaling)."""
    from PIL import Image

    with Image.open(master) as im:
        im = im.convert("RGB")
        if im.width < width:
            return None
        if im.width != width:
            im = im.resize((width, round(width * im.height / im.width)), Image.LANCZOS)
        best = b""
        for quality in range(START_QUALITY, MIN_QUALITY - 1, -4):
            buf = io.BytesIO()
            im.save(buf, "AVIF", quality=quality, speed=SPEED)
            best = buf.getvalue()
            if len(best) <= CEILING_KB[width] * 1024:
                break
        return best


def variant_problems(slug: str, directory: Path = PLATES) -> list[str]:
    from PIL import Image

    master = directory / f"{slug}.jpg"
    with Image.open(master) as m:
        master_w = m.width
    problems = []
    for width in WIDTHS:
        path = variant_path(slug, width, directory)
        if master_w < width:
            if path.exists():
                problems.append(f"{path.name} would be an upscale of a {master_w}-px master")
            continue
        if not path.is_file():
            problems.append(f"{path.name} is missing")
            continue
        size = path.stat().st_size
        if size > CEILING_KB[width] * 1024:
            problems.append(f"{path.name} is {size // 1024} KB, ceiling {CEILING_KB[width]} KB")
        try:
            with Image.open(path) as v:
                if v.width != width:
                    problems.append(f"{path.name} is {v.width} px wide, expected {width}")
        except Exception as exc:  # a truncated or corrupt file is a problem to report, not a crash
            problems.append(f"{path.name} is not a readable image ({type(exc).__name__})")
    return problems


# Small copies of the drawn PNG plates for the Latest page, where each is shown 104 to 280 px wide.
THUMB_WIDTH = 560
THUMB_CEILING_KB = 30
THUMB_LEDGER = ROOT / "data" / "plate-thumbs.json"
# Shown 1200 px wide as the still of the cover's live Space picture, so it also gets a full-width copy.
POSTERS = ("s01", "s03")
POSTER_WIDTH = 1200
POSTER_CEILING_KB = 110


def thumb_masters(directory: Path = PLATES) -> list[Path]:
    return sorted([*directory.glob("essay*.png"), *directory.glob("cc0*.png"), *directory.glob("s0*.png")])


def thumb_path(slug: str, directory: Path = PLATES) -> Path:
    return directory / f"{slug}-{THUMB_WIDTH}.avif"


def _sha8(path: Path) -> str:
    import hashlib

    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def thumb_problems(directory: Path = PLATES, ledger: Path = THUMB_LEDGER) -> list[str]:
    """A thumb that is missing, too heavy, or made from an older drawing than the one on disk."""
    import json

    made = json.loads(ledger.read_text(encoding="utf-8")) if ledger.is_file() else {}
    out = []
    for master in thumb_masters(directory):
        t = thumb_path(master.stem, directory)
        if not t.is_file():
            out.append(f"{t.name}: missing")
        elif t.stat().st_size > THUMB_CEILING_KB * 1024:
            out.append(f"{t.name}: over the {THUMB_CEILING_KB} KB ceiling")
        elif made.get(master.stem) != _sha8(master):
            out.append(f"{t.name}: made from an older {master.name}")
        if master.stem in POSTERS:
            p = variant_path(master.stem, POSTER_WIDTH, directory)
            if not p.is_file():
                out.append(f"{p.name}: missing")
            elif p.stat().st_size > POSTER_CEILING_KB * 1024:
                out.append(f"{p.name}: over the {POSTER_CEILING_KB} KB ceiling")
    return out


def write_thumbs(directory: Path = PLATES, ledger: Path = THUMB_LEDGER) -> int:
    import json
    from PIL import Image

    old = json.loads(ledger.read_text(encoding="utf-8")) if ledger.is_file() else {}
    made = {}
    for master in thumb_masters(directory):
        made[master.stem] = _sha8(master)
        sizes = [(THUMB_WIDTH, THUMB_CEILING_KB)] + ([(POSTER_WIDTH, POSTER_CEILING_KB)] if master.stem in POSTERS else [])
        # A copy made from this same drawing is left alone: another encoder version would only change its bytes.
        if old.get(master.stem) == made[master.stem] and all(variant_path(master.stem, w, directory).is_file() for w, _ in sizes):
            continue
        with Image.open(master) as im:
            full = im.convert("RGB")
        for width, ceiling in sizes:
            small = full.resize((width, round(width * full.height / full.width)), Image.LANCZOS)
            for quality in range(START_QUALITY, 19, -4):
                buf = io.BytesIO()
                small.save(buf, "AVIF", quality=quality, speed=SPEED)
                if buf.tell() <= ceiling * 1024:
                    break
            variant_path(master.stem, width, directory).write_bytes(buf.getvalue())
    ledger.write_text(json.dumps(made, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    return len(made)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--thumbs", action="store_true", help="(re)make the small copies of the drawn PNG plates")
    ap.add_argument("--dir", type=Path, default=PLATES)
    args = ap.parse_args(argv)
    if args.thumbs:
        print(f"PASS: wrote {write_thumbs(args.dir)} thumbs")
        return 0

    bad = 0
    totals = {w: 0 for w in WIDTHS}
    for master in masters(args.dir):
        slug = master.stem
        if args.write:
            for width in WIDTHS:
                data = encode(master, width)
                if data is not None:
                    variant_path(slug, width, args.dir).write_bytes(data)
        problems = variant_problems(slug, args.dir)
        for width in WIDTHS:
            p = variant_path(slug, width, args.dir)
            if p.is_file():
                totals[width] += p.stat().st_size
        if problems:
            bad += 1
            print(f"{slug}: " + "; ".join(problems))
    n = len(masters(args.dir))
    print(f"{n} plates; total KB per width: " + ", ".join(f"{w}px {totals[w] // 1024}" for w in WIDTHS))
    print(f"{bad} plate(s) with problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
