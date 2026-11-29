"""Law 8 gate: no readable text, numbers or logos baked into an editorial plate.

Runs a local OCR model (`glm-ocr:q8_0` through Ollama on 127.0.0.1, no cloud, no tools) over each JPEG in
src/plates/ and fails when it reads any text. This is a lead-finder, not a proof: OCR misses stylized or very
small lettering, so a clean pass means "this model read none", not "there is none". A person still looks.

    python tools/check_plate_text.py                 # scan every plate; exit 1 if any text is read
    python tools/check_plate_text.py e01 p07         # scan named plates
    python tools/check_plate_text.py --planted-defect  # prove the gate: it must fail on text and pass on a clean image

Needs Ollama running locally with `glm-ocr:q8_0` pulled. It is opt-in and not part of `unittest discover`
(CI has no model); the pure parsing function `ocr_has_text` is unit-tested in tests/test_plate_images.py.
History: on 2026-11-29 this found a tyre brand on p07 and two tiny exit signs on a10; both were painted out.
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLATES = ROOT / "src" / "plates"
OLLAMA_CHAT = "http://127.0.0.1:11434/api/chat"  # loopback only, on purpose
MODEL = "glm-ocr:q8_0"
EMPTY_REPLIES = {"", "none", "no text", "n/a"}


def ocr_has_text(reply: str) -> bool:
    """True when an OCR reply contains any letter or digit once markdown fences and 'none' words are removed."""
    cleaned = re.sub(r"```[a-zA-Z]*", "", reply).strip()
    if cleaned.lower() in EMPTY_REPLIES:
        return False
    return any(ch.isalnum() for ch in cleaned)  # any script: Latin, Cyrillic, CJK, Arabic, digits


def ocr_image(image_bytes: bytes, *, timeout: int = 180) -> str:
    body = {
        "model": MODEL,
        "stream": False,
        "options": {"temperature": 0},
        "messages": [{"role": "user", "content": "Text Recognition:", "images": [base64.b64encode(image_bytes).decode()]}],
    }
    req = urllib.request.Request(OLLAMA_CHAT, json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (fixed loopback URL)
        return json.load(resp)["message"]["content"].strip()


def scan(path: Path, ocr=ocr_image) -> str:
    return ocr(path.read_bytes())


def _planted_images() -> tuple[bytes, bytes]:
    """(clean, with_text): two 1280x720 JPEGs, the second with large lettering."""
    from PIL import Image, ImageDraw, ImageFont

    def make(text: str | None) -> bytes:
        im = Image.new("RGB", (1280, 720), (24, 30, 40))
        d = ImageDraw.Draw(im)
        for i in range(0, 1280, 64):
            d.line([(i, 0), (i - 200, 720)], fill=(40, 52, 70), width=3)
        if text:
            d.text((300, 300), text, fill=(235, 235, 235), font=ImageFont.load_default(size=96))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=92)
        return buf.getvalue()

    return make(None), make("PIRELLI 2026")


def planted_defect(ocr=ocr_image) -> int:
    clean, texty = _planted_images()
    ok_clean = not ocr_has_text(ocr(clean))
    caught = ocr_has_text(ocr(texty))
    print(f"clean image passes the gate: {ok_clean}; image with lettering is caught: {caught}")
    return 0 if (ok_clean and caught) else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("slugs", nargs="*", help="plate slugs to scan (default: all)")
    ap.add_argument("--planted-defect", action="store_true", help="prove the gate on a planted image, then exit")
    args = ap.parse_args(argv)
    if args.planted_defect:
        return planted_defect()
    paths = [PLATES / f"{s}.jpg" for s in args.slugs] if args.slugs else sorted(PLATES.glob("*.jpg"))
    found = {}
    for path in paths:
        reply = scan(path)
        if ocr_has_text(reply):
            found[path.stem] = reply.replace("\n", " | ")[:80]
            print(f"{path.stem}: text read: {found[path.stem]}")
    print(f"{len(paths)} plate(s) scanned; {len(found)} with text read")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
