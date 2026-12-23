#!/usr/bin/env python3
"""AST check enforcing explicit `newline=` on every `.write_text(...)` call in `tools/build_*.py`.

Prevents Windows CRLF/LF churn across dual-builder outputs (`src/index.html`, `src/es-mx/index.html`,
`src/llms.txt`, `src/sitemap.xml`). Pure Python standard library (`ast`).

Usage:
    python tools/check_build_newlines.py
    python tools/check_build_newlines.py --planted-defect   # must exit non-zero
"""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def check_file(path: Path, display_name: str | None = None) -> list[dict[str, object]]:
    """Return a list of unpinned `.write_text(...)` call findings in `path`."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    label = display_name or path.as_posix()
    findings: list[dict[str, object]] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "write_text"
        ):
            has_newline = any(kw.arg == "newline" for kw in node.keywords)
            if not has_newline:
                findings.append({
                    "file": label,
                    "line": int(node.lineno),
                    "message": "Path.write_text() call is missing explicit newline= keyword (pin newline='\\n')",
                })
    findings.sort(key=lambda r: (str(r["file"]), int(r["line"])))
    return findings


def scan_builders(paths: list[Path], root: Path | None = None) -> dict[str, object]:
    """Scan all supplied builder scripts and return structured PASS/FAIL report."""
    findings: list[dict[str, object]] = []
    scanned: list[str] = []
    for p in sorted(paths):
        rel = p.relative_to(root).as_posix() if root and p.is_relative_to(root) else p.name
        scanned.append(rel)
        findings.extend(check_file(p, display_name=rel))
    return {
        "status": "PASS" if not findings else "FAIL",
        "files_checked": len(scanned),
        "scanned": scanned,
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify every .write_text() in tools/build_*.py pins newline=.")
    ap.add_argument("--planted-defect", action="store_true", help="Run AST check on a temp file with one unpinned write_text call.")
    args = ap.parse_args(argv)

    if args.planted_defect:
        with tempfile.TemporaryDirectory() as td:
            bad_file = Path(td) / "build_planted_defect.py"
            bad_file.write_text(
                'from pathlib import Path\nPath("out.html").write_text("hello\\n", encoding="utf-8")\n',
                encoding="utf-8",
                newline="\n",
            )
            res = scan_builders([bad_file])
    else:
        builders = sorted((ROOT / "tools").glob("build_*.py"))
        for helper in ("tools/folios/css_bundle.py", "tools/folios/mathml_render.py"):
            hp = ROOT / helper
            if hp.is_file():
                builders.append(hp)
        res = scan_builders(builders, root=ROOT)

    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
