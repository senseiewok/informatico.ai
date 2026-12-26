"""Run every Python file the pages offer, the way a reader would: downloaded alone into an empty folder.

Usage: python -X utf8 tools/measure_checkers.py [--repo] [--json FILE]
`--repo` also runs each original from the repository. Prints one line per file (exit code, seconds, reason) and the
counts. Exit 0 when every download passes. Standard library only.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
# A calculator, not a checker: it needs its model file beside it and the reader's own numbers (here the worked example).
NEEDS = {"rooftop_solar_yield.py": (["model.json"], ["--roof-area-m2", "400", "--usable-roof-pct", "30", "--in-plane-irradiation", "1600"])}


def offers() -> dict[str, dict]:
    """Every downloadable .py on the pages: key to the text delivered, the file name it is saved under, and the pages."""
    found: dict[str, dict] = {}
    for page in sorted(SRC.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        for tag in re.findall(r"<a\b[^>]*\bdownload=[^>]*>", text):
            link, name = re.search(r'href="([^"]+)"', tag), re.search(r'download="([^"]+)"', tag)
            if link and name and name[1].endswith(".py"):
                served = (page.parent / link[1]).resolve()
                rec = found.setdefault(served.relative_to(SRC).as_posix(), {"name": name[1], "folder": served.parent, "pages": []})
                rec["text"] = served.read_text(encoding="utf-8")
                rec["pages"].append(page.relative_to(SRC).as_posix())
        for box in re.split(r'(?=class="tp-skill-box")', text)[1:]:  # buttons that save a script printed in the page
            name = re.search(r'data-py-download="([^"]+)"', box)
            code = re.search(r"<code data-py-source>(.*?)</code>", box, re.S)
            if name:
                assert code, f"{page}: the button for {name[1]} has nothing to save"
                rec = found.setdefault(name[1], {"name": name[1], "folder": page.parent, "pages": []})
                rec["text"] = html.unescape(code[1])
                rec["pages"].append(page.relative_to(SRC).as_posix())
    return found


def original(offer: dict) -> Path | None:
    """The file in the repository that a download comes from."""
    if offer["name"] == "reproduce.py":
        return next(p for p in (ROOT / "skills" / "essays").glob("*/reproduce.py") if any(p.parent.name in page for page in offer["pages"]))
    return next((p for folder in ("skills", "bounties") for p in sorted((ROOT / folder).rglob(offer["name"]))), None)


def run(script: Path, args: list[str], cwd: Path, isolated: bool, no_lean: bool = False) -> dict:
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONUTF8", "PYTHONIOENCODING")}
    if no_lean:  # an installed Lean would compile proofs for several seconds; most readers do not have it
        env.update(PATH=str(Path(sys.executable).parent), HOME=str(cwd), USERPROFILE=str(cwd))
    start = time.time()
    try:
        r = subprocess.run([sys.executable, *(["-I"] if isolated else []), str(script), *args], cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240)
        code, out, err = r.returncode, r.stdout.strip(), r.stderr.strip()
    except subprocess.TimeoutExpired:
        code, out, err = -1, "", "timed out after 240 s"
    return {"code": code, "seconds": round(time.time() - start, 1), "out": out, "reason": "" if code == 0 else (err or out).splitlines()[-1][:160] if err or out else ""}


def run_alone(offer: dict, extra: list[str] | None = None, no_lean: bool = False) -> dict:
    """Save the file under its own name in an empty folder and run it there, cut off from any other Python code."""
    beside, args = NEEDS.get(offer["name"], ([], []))
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / offer["name"]
        script.write_text(offer["text"], encoding="utf-8", newline="\n")
        for name in beside:
            (Path(tmp) / name).write_bytes((offer["folder"] / name).read_bytes())
        got = run(script, args + (extra or []), Path(tmp), isolated=True, no_lean=no_lean)
        got["left_behind"] = sorted(p.name for p in Path(tmp).iterdir() if p.name not in (offer["name"], *beside))
    return got


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", action="store_true", help="also run each original from the repository")
    ap.add_argument("--json", type=Path, help="write the full record to this file")
    a = ap.parse_args()
    found = offers()

    def one(key: str) -> tuple[str, dict, dict | None]:
        o, where = found[key], original(found[key])
        args = NEEDS.get(o["name"], ([], []))[1]
        return key, run_alone(o), run(where, args, ROOT, isolated=False) if a.repo and where else None

    with ThreadPoolExecutor(max(2, (os.cpu_count() or 4) // 3)) as pool:
        rows = list(pool.map(one, sorted(found)))
    for key, alone, repo in rows:
        line = f"{key}: alone {alone['code']} in {alone['seconds']} s {alone['reason']}"
        print(line.rstrip() + (f" | repository {repo['code']} {repo['reason']}".rstrip() if repo else ""))
    good = sum(r[1]["code"] == 0 for r in rows)
    print(f"{len(rows)} downloads offered: {good} pass alone, {len(rows) - good} do not."
          + (f" From the repository {sum(bool(r[2]) and r[2]['code'] == 0 for r in rows)} pass." if a.repo else ""))
    if a.json:
        a.json.write_text(json.dumps([{"file": k, "alone": x, "repository": y, "pages": found[k]["pages"]} for k, x, y in rows], indent=1), encoding="utf-8")
    return 0 if good == len(rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
