#!/usr/bin/env python3
"""Generate and verify Lean 4.36.0 ground-truth data for math-reading-tools.

MIT License (c) 2026 Informatico.ai
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "src" / "data" / "math_reading_tools.json"


def canonical_bytes(payload: dict) -> bytes:
    """Serialize payload with sorted keys, UTF-8, and trailing LF."""
    return (
        json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        + "\n"
    ).encode("utf-8")


def compute_sha256(payload: dict) -> str:
    """Return lowercase hex SHA-256 of canonical payload bytes."""
    return hashlib.sha256(canonical_bytes(payload)).hexdigest()


def _normalize_lf(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def _detect_lean_version() -> tuple[str, str]:
    proc = subprocess.run(
        ["lean", "--version"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        timeout=30,
    )
    full = _normalize_lf(proc.stdout).strip()
    m = re.search(r"version\s+(\d+\.\d+\.\d+)", full)
    if not m:
        raise RuntimeError(f"Could not parse Lean version from: {full!r}")
    return full, m.group(1)


def _run_lean_case(
    case_id: str,
    filename: str,
    source: str,
    lean_version: str,
) -> dict:
    source_lf = _normalize_lf(source)
    with tempfile.TemporaryDirectory(prefix="mrt_lean_") as tmp_dir:
        tmp_path = Path(tmp_dir) / filename
        tmp_path.write_bytes(source_lf.encode("utf-8"))
        proc = subprocess.run(
            ["lean", filename],
            cwd=tmp_dir,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
            timeout=60,
        )
    stdout = _normalize_lf(proc.stdout)
    stderr = _normalize_lf(proc.stderr)
    combined = stdout + (("\n" + stderr) if stdout and stderr and not stdout.endswith("\n") else stderr)
    return {
        "id": case_id,
        "source": source_lf,
        "lean_version": lean_version,
        "command": ["lean", filename],
        "exit_code": int(proc.returncode),
        "stdout": stdout,
        "stderr": stderr,
        "output": combined.rstrip("\n"),
    }


def _parse_grid_pairs(stdout: str) -> list[dict]:
    pairs: list[dict] = []
    for raw_line in _normalize_lf(stdout).splitlines():
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split(",")
        if len(parts) != 5:
            raise ValueError(f"Unexpected grid line from Lean: {line!r}")
        a, b, sub_val, div_val, mod_val = (int(p) for p in parts)
        pairs.append({
            "a": a,
            "b": b,
            "sub": sub_val,
            "div": div_val,
            "mod": mod_val,
        })
    if len(pairs) != 169:
        raise RuntimeError(f"Expected 169 Nat grid pairs from Lean, got {len(pairs)}")
    return pairs


def _parse_counterexample_strip(stdout: str) -> list[dict]:
    strip: list[dict] = []
    for raw_line in _normalize_lf(stdout).splitlines():
        line = raw_line.strip()
        if not line or "," not in line:
            continue
        parts = line.split(",")
        if len(parts) != 2:
            raise ValueError(f"Unexpected strip line from Lean: {line!r}")
        x, nat_sub_5 = (int(p) for p in parts)
        strip.append({
            "x": x,
            "nat_sub_5": nat_sub_5,
            "int_sub_5": x - 5,
        })
    if len(strip) != 11:
        raise RuntimeError(f"Expected 11 strip entries from Lean, got {len(strip)}")
    return strip


def build_payload() -> dict:
    """Run Lean on all tool cases and assemble the canonical payload."""
    lean_version, lean_short = _detect_lean_version()

    axiom_sources = [
        (
            "no_axioms",
            "axiom_none.lean",
            "theorem add_zero_example (n : Nat) : n + 0 = n := rfl\n"
            "#print axioms add_zero_example\n",
        ),
        (
            "standard_axioms",
            "axiom_standard.lean",
            "theorem em_example (P : Prop) : P ∨ ¬P := Classical.em P\n"
            "#print axioms em_example\n",
        ),
        (
            "sorry_axiom",
            "axiom_sorry.lean",
            "theorem unfinished_example : 1 = 2 := by sorry\n"
            "#print axioms unfinished_example\n",
        ),
        (
            "native_axiom",
            "axiom_native.lean",
            "theorem native_example : 2 + 2 = 4 := by native_decide\n"
            "#print axioms native_example\n",
        ),
        (
            "custom_axiom",
            "axiom_custom.lean",
            "axiom authorAssumption : 1 = 2\n"
            "theorem uses_author_axiom : 1 = 2 := authorAssumption\n"
            "#print axioms uses_author_axiom\n",
        ),
        (
            "multi_sample",
            "axiom_sample.lean",
            "theorem add_zero_example (n : Nat) : n + 0 = n := rfl\n"
            "theorem em_example (P : Prop) : P ∨ ¬P := Classical.em P\n"
            "theorem unfinished_example : 1 = 2 := by sorry\n"
            "theorem native_example : 2 + 2 = 4 := by native_decide\n"
            "axiom authorAssumption : 1 = 2\n"
            "theorem uses_author_axiom : 1 = 2 := authorAssumption\n"
            "#print axioms add_zero_example\n"
            "#print axioms em_example\n"
            "#print axioms unfinished_example\n"
            "#print axioms native_example\n"
            "#print axioms uses_author_axiom\n",
        ),
        (
            # An author axiom whose name happens to contain "native": Lean
            # lists it like any other declared axiom, so it must stay amber.
            "author_axiom_named_native",
            "axiom_alternative.lean",
            "axiom alternative_choice : 1 = 2\n"
            "theorem uses_alternative : 1 = 2 := alternative_choice\n"
            "#print axioms uses_alternative\n",
        ),
        (
            # Lean wraps a long axiom list across lines (one name per line,
            # continuation lines start with a space).
            "wrapped_list",
            "axiom_wrapped.lean",
            "axiom first_author_assumption_about_widgets : 1 = 1\n"
            "axiom second_author_assumption_about_widgets : 2 = 2\n"
            "axiom third_author_assumption_about_widgets : 3 = 3\n"
            "axiom fourth_author_assumption_about_widgets : 4 = 4\n"
            "theorem a_rather_long_theorem_name_that_uses_several_author_assumptions :\n"
            "    1 = 1 ∧ 2 = 2 ∧ 3 = 3 ∧ 4 = 4 :=\n"
            "  ⟨first_author_assumption_about_widgets, second_author_assumption_about_widgets,\n"
            "   third_author_assumption_about_widgets, fourth_author_assumption_about_widgets⟩\n"
            "#print axioms a_rather_long_theorem_name_that_uses_several_author_assumptions\n",
        ),
        (
            # Names with apostrophes: Lean prints them inside the same quotes.
            "apostrophe_names",
            "axiom_apostrophe.lean",
            "theorem h'' : True := trivial\n"
            "axiom h' : 1 = 2\n"
            "theorem k' : 1 = 2 := h'\n"
            "#print axioms h''\n"
            "#print axioms k'\n",
        ),
    ]
    axiom_cases = [
        _run_lean_case(cid, fname, src, lean_version)
        for cid, fname, src in axiom_sources
    ]

    grid_source = (
        "#eval IO.println (String.intercalate \"\\n\" (\n"
        "  (List.range 13).flatMap fun a =>\n"
        "    (List.range 13).map fun b =>\n"
        "      s!\"{a},{b},{a - b},{a / b},{a % b}\"\n"
        "))\n"
    )
    grid_run = _run_lean_case("nat_grid_0_to_12", "nat_grid.lean", grid_source, lean_version)
    if grid_run["exit_code"] != 0:
        raise RuntimeError(f"Lean grid run failed: {grid_run['output']}")
    grid_pairs = _parse_grid_pairs(grid_run["stdout"])

    counterexample_source = (
        "theorem nat_sub_counterexample : ∃ x : Nat, x - 5 = 0 ∧ x ≠ 5 := ⟨3, rfl, by decide⟩\n"
        "#print axioms nat_sub_counterexample\n"
        "#eval IO.println (String.intercalate \"\\n\" (\n"
        "  (List.range 11).map fun x => s!\"{x},{x - 5}\"\n"
        "))\n"
    )
    counterexample_run = _run_lean_case(
        "nat_sub_counterexample",
        "nat_counterexample.lean",
        counterexample_source,
        lean_version,
    )
    if counterexample_run["exit_code"] != 0:
        raise RuntimeError(f"Lean counterexample run failed: {counterexample_run['output']}")
    counterexample_strip = _parse_counterexample_strip(counterexample_run["stdout"])

    message_sources = [
        (
            "unknown_identifier",
            "msg_unknown_id.lean",
            "theorem demo_missing : True := stepB\n",
        ),
        (
            "unknown_constant",
            "msg_unknown_const.lean",
            "#print axioms stepB\n",
        ),
        (
            "unsolved_goals",
            "msg_unsolved_goals.lean",
            "theorem demo_unsolved (P : Prop) : P := by\n  skip\n",
        ),
        (
            "declaration_uses_sorry",
            "msg_sorry.lean",
            "theorem demo_sorry : 1 = 2 := by\n  sorry\n",
        ),
        (
            "unrecognized_type_mismatch",
            "msg_type_mismatch.lean",
            "theorem demo_type_mismatch : Nat := \"hello\"\n",
        ),
    ]
    message_cases = [
        _run_lean_case(cid, fname, src, lean_version)
        for cid, fname, src in message_sources
    ]

    # Evidence only (not shown as a sample): the names Lean.ofReduceBool and
    # Lean.trustCompiler are not defined in Lean 4.36.0, so the tool has no
    # rule for them.
    reference_cases = [
        _run_lean_case(
            "legacy_compiler_names_absent",
            "ref_legacy_names.lean",
            "#check Lean.ofReduceBool\n#check Lean.trustCompiler\n",
            lean_version,
        ),
    ]

    return {
        "lean_short_version": lean_short,
        "lean_version": lean_version,
        "axiom_cases": axiom_cases,
        "nat_arithmetic": {
            "grid_run": grid_run,
            "pairs": grid_pairs,
            "counterexample_run": counterexample_run,
            "counterexample_strip": counterexample_strip,
        },
        "message_cases": message_cases,
        "reference_cases": reference_cases,
    }


def write_bundle(out_path: Path = OUT_PATH) -> dict:
    """Build payload, compute SHA-256, and write JSON with LF line endings."""
    payload = build_payload()
    bundle = {
        "payload": payload,
        "sha256": compute_sha256(payload),
    }
    encoded = (
        json.dumps(bundle, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    ).encode("utf-8")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(encoded)
    return bundle


def verify_bundle_file(path: Path = OUT_PATH) -> tuple[bool, str]:
    """Verify that JSON file parses cleanly, uses LF, and matches SHA-256."""
    raw = path.read_bytes()
    if b"\r" in raw:
        return False, "JSON file contains CR characters (expected LF only)"
    data = json.loads(raw.decode("utf-8"))
    if set(data.keys()) != {"payload", "sha256"}:
        return False, f"Unexpected top-level keys: {sorted(data.keys())}"
    expected = compute_sha256(data["payload"])
    if data["sha256"] != expected:
        return False, f"SHA-256 mismatch: recorded {data['sha256']} != computed {expected}"
    pairs = data["payload"].get("nat_arithmetic", {}).get("pairs", [])
    if len(pairs) != 169:
        return False, f"Expected 169 Nat pairs, found {len(pairs)}"
    return True, f"OK: {expected} (169 Nat pairs, Lean {data['payload'].get('lean_short_version')})"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build or check math_reading_tools.json")
    parser.add_argument("--check", action="store_true", help="Verify existing JSON SHA-256 without rewriting")
    args = parser.parse_args(argv)

    if args.check:
        ok, msg = verify_bundle_file(OUT_PATH)
        print(msg)
        return 0 if ok else 1

    bundle = write_bundle(OUT_PATH)
    ok, msg = verify_bundle_file(OUT_PATH)
    print(msg)
    return 0 if ok and bundle["sha256"] else 1


if __name__ == "__main__":
    sys.exit(main())
