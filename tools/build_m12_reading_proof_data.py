#!/usr/bin/env python3
"""Write src/data/m12_reading_proof.json for Folio M.12, "Reading a machine-checked proof".

Every value the four figures draw comes from this file, and every value in this file comes from a tool:

- Lean: the small .lean sources below are run with the `lean` on PATH (one process per file, no Lake project);
  the file records the version line, the exact source, the exit code and the printed output of every run. The
  structured fields (axioms per theorem, errors per theorem, names each proof mentions, #eval values) are parsed
  from that printed output, and the page re-parses the output in the browser and compares.
- GitHub: four files of anthropics/fermats-last-theorem are read at one pinned commit with `gh api` (the
  contents endpoint); the file records the API's size and blob sha and the SHA-256 of the bytes received.

Run from the repository root (needs `lean` and an authenticated `gh` on PATH; network for the GitHub reads):

    python -X utf8 tools/build_m12_reading_proof_data.py

With --context (add --reuse-checker to keep the recorded leanchecker runs) it keeps the recorded Lean runs, re-reads README.md at the pinned commit (its SHA-256 must not have
changed) for the excerpts, runs leanchecker on the compiled toy chain, and rewrites the "context" key from
tools/m12_reading_proof_context.py (credits, timeline, criteria, scale, trust card, people).

The output is written with LF line endings (.gitattributes pins it), because the page checks its SHA-256.
The site builder (tools/build_longform_folios.py) only reads this file; it never runs Lean or the network.
"""
from __future__ import annotations

import base64
import datetime as _dt
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "data" / "m12_reading_proof.json"

REPO = "anthropics/fermats-last-theorem"
COMMIT = "6e837e75355538c7f80bab5b956861e86c4eacc2"

CHAIN = ("stepA", "stepB", "stepC")
CHAIN_LINES = {
    "stepA": "theorem stepA (n : Nat) : n + 0 = n := Nat.add_zero n",
    "stepB": "theorem stepB (n : Nat) : 0 + n = n := by rw [Nat.add_comm]; exact stepA n",
    "stepC": "theorem stepC (n : Nat) : 0 + (0 + n) = n := by rw [stepB, stepB]",
}
# Prints, for each chain theorem in the environment, the chain names its proof term mentions.
USES_EVAL = (
    "open Lean in\n"
    "#eval show CoreM Unit from do\n"
    "  let env ← getEnv\n"
    "  for n in [`stepA, `stepB, `stepC] do\n"
    "    if let some (.thmInfo t) := env.find? n then\n"
    "      let used := t.value.getUsedConstants.filter (fun c => c == `stepA || c == `stepB || c == `stepC)\n"
    "      IO.println s!\"uses {n}: {used.toList}\"\n"
)


def chain_source(removed: str | None, omega_c: bool = False) -> str:
    lines = ["import Lean"]
    for name in CHAIN:
        if name == removed:
            continue
        if name == "stepC" and omega_c:
            lines.append("theorem stepC (n : Nat) : 0 + (0 + n) = n := by omega")
        else:
            lines.append(CHAIN_LINES[name])
    for name in CHAIN:
        if name != removed:
            lines.append(f"#print axioms {name}")
    return "\n".join(lines) + "\n" + USES_EVAL


LABELS_SOURCE = (
    "theorem addComm' (a b : Nat) : a + b = b + a := Nat.add_comm a b\n"
    "theorem lem (p : Prop) : p ∨ ¬p := Classical.em p\n"
    "theorem broken (a b : Nat) : a * b = b * a := by sorry\n"
    "theorem nd : 2 + 2 = 4 := by native_decide\n"
    "#print axioms addComm'\n"
    "#print axioms lem\n"
    "#print axioms broken\n"
    "#print axioms nd\n"
)
# The prototype file, unchanged (lean-demo/Misstated.lean, 2026-11-29).
MISSTATED_SOURCE = (
    "-- Lean accepts this. Does \"x - 5 = 0\" mean \"x = 5\"? On natural numbers, subtraction stops at 0.\n"
    "theorem looks_like_x_is_five : ∃ x : Nat, x - 5 = 0 ∧ x ≠ 5 := ⟨3, by decide⟩\n"
    "#print axioms looks_like_x_is_five\n"
)
VALUES_SOURCE = (
    "#eval IO.println s!\"x-5: {(List.range 10).map (fun x => (x, x - 5))}\"\n"
    "#eval IO.println s!\"read: {(List.range 10).filter (fun x => x - 5 == 0)}\"\n"
    "#eval IO.println s!\"meant: {(List.range 10).filter (fun x => x == 5)}\"\n"
)

# (key, path, mode, excerpts): mode "full" keeps the whole text; "excerpt" keeps exact substrings only;
# "size" keeps the size and hashes only.
GH_FILES = (
    ("challenge", "verification/comparator/Challenge.lean", "full", ()),
    ("config", "verification/comparator/config.json", "full", ()),
    ("readme", "README.md", "excerpt", (
        ("comparator",
         "- **comparator.** [leanprover/comparator](https://github.com/leanprover/comparator) `v4.33.0` checked the build against\n"
         "  `verification/comparator/Challenge.lean`, which states the theorem using only Mathlib. It confirmed that the proved\n"
         "  statement and every constant it mentions are identical to the challenge, that no other axiom is used, and that the\n"
         "  whole proof, Mathlib included, replays through the Lean kernel. Verdict: `Your solution is okay!`"),
        ("nanoda",
         "- **A second kernel.** [nanoda](https://github.com/ammkrn/nanoda_lib) 0.4.13, an independent Lean kernel written in\n"
         "  Rust, accepted an export of the same environment (written with lean4export): `Checked 1052234 declarations with no\n"
         "  errors`."),
        ("trust",
         "Together, these checks establish that the statement above follows from the three axioms, given trust in the Lean\n"
         "kernel (or nanoda) and the checking tools."),
        ("standard", "so the build fails unless the proof rests on exactly Lean's three standard axioms"),
        ("no_tool",
         "What no tool can check is that\n"
         "each intermediate theorem means what its name suggests; that is for the reader to judge"),
        ("modules", "All 60,475 modules of this repository built"),
        ("theorems", "a page for each of the 29,511 theorems"),
        ("platform", "You need Linux or macOS (some paths are too long for Windows)"),
        ("build_time", "Ours took 5 h 32 min at 96 jobs, with a\n  peak of 153 GB of memory."),
    )),
    ("runsh", "verification/comparator/run.sh", "excerpt", (
        # The whole clause, so the page does not read harsher than the source (accuracy review, 2026-11-29).
        ("sandbox",
         "LANDRUN (path to a landrun binary - untested with this\n"
         "# layout, whose build directory symlinks outside the wrapper; without one, comparator's own scripts/fake-landrun.sh is used = no sandbox, which is\n"
         "# how the recorded run was made; the sandbox guards against an untrusted solution, which is moot when you built the tree yourself)."),
    )),
    ("intree", "Theorems/Thm_fermat_last_theorem.lean", "size", ()),
)

AXIOM_RE = re.compile(r"^'(.+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])$")
ERROR_RE = re.compile(r"^([\w.]+\.lean):(\d+):(\d+): error(?:\([^)]*\))?: (.*)$")
USES_RE = re.compile(r"^uses (\S+): \[(.*)\]$")


def parse_axioms(output: str) -> dict[str, list[str]]:
    """Python twin of parseAxioms() in the module: names may hold apostrophes ('h'' for h'), and an axiom list that
    Lean wraps over several lines is joined until its closing bracket."""
    found: dict[str, list[str]] = {}
    lines = output.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^'.+' depends on axioms: \[", line) and not line.rstrip().endswith("]"):
            while i + 1 < len(lines) and not line.rstrip().endswith("]"):
                i += 1
                line = re.sub(r"\[\s+", "[", f"{line.rstrip()} {lines[i].strip()}")
        m = AXIOM_RE.match(line.rstrip())
        if m:
            found[m.group(1)] = [a.strip() for a in m.group(2).split(",") if a.strip()] if m.group(2) else []
        i += 1
    return found


def theorem_lines(source: str) -> dict[int, str]:
    out = {}
    for i, line in enumerate(source.splitlines(), 1):
        m = re.match(r"theorem (\S+) ", line)
        if m:
            out[i] = m.group(1)
    return out


def parse_errors(output: str, source: str) -> dict[str, list[str]]:
    """Errors keyed by the theorem declared on the error's line (computed here from Lean's line numbers)."""
    lines = theorem_lines(source)
    found: dict[str, list[str]] = {}
    for line in output.splitlines():
        m = ERROR_RE.match(line)
        if m:
            name = lines.get(int(m.group(2)), "(other)")
            found.setdefault(name, []).append(m.group(4))
    return found


def parse_uses(output: str) -> dict[str, list[str]]:
    found = {}
    for line in output.splitlines():
        m = USES_RE.match(line)
        if m:
            found[m.group(1)] = [a.strip() for a in m.group(2).split(",")] if m.group(2).strip() else []
    return found


def run_lean(filename: str, source: str) -> dict:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / filename
        p.write_bytes(source.encode("utf-8"))
        r = subprocess.run(["lean", str(p)], capture_output=True, text=True, encoding="utf-8")
    text = (r.stdout + r.stderr).replace(str(p), filename).replace("\\", "/").strip()
    return {"file": filename, "command": f"lean {filename}", "source": source, "exit": r.returncode, "output": text}


def gh_file(path: str) -> dict:
    r = subprocess.run(
        ["gh", "api", f"repos/{REPO}/contents/{path}?ref={COMMIT}"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    )
    meta = json.loads(r.stdout)
    raw = base64.b64decode(meta["content"])
    if len(raw) != meta["size"]:
        raise SystemExit(f"{path}: decoded {len(raw)} bytes, API size {meta['size']}")
    return {"raw": raw, "size": meta["size"], "git_blob_sha": meta["sha"]}


def readme_excerpts(text: str, key: str = "readme") -> dict:
    """The excerpts named in GH_FILES for one file, each with its line range (exact substrings only)."""
    spec = next(e for k, _, _, e in GH_FILES if k == key)
    out = {}
    for name, quote in spec:
        at = text.find(quote)
        if at < 0:
            raise SystemExit(f"{key}: excerpt {name!r} not found verbatim")
        first = text.count("\n", 0, at) + 1
        out[name] = {"text": quote, "line_start": first, "line_end": first + quote.count("\n")}
    return out


LEANCHECKER_DOC = 'This is not an external verifier, simply a tool to detect "environment hacking".'


def run_leanchecker(chain_src: str) -> dict:
    """Compile the unchanged toy chain to an .olean, then replay it with Lean's built-in second checker.

    leanchecker (formerly lean4checker) ships with every Lean toolchain since v4.28.0. Four runs are recorded: the
    default replay, the paranoid build of the checker, a --fresh replay of every imported constant too, and a control
    that names a module which does not exist (so the record shows the checker really looks for the file)."""
    import os
    import time

    prefix = subprocess.run(["lean", "--print-prefix"], capture_output=True, text=True, check=True).stdout.strip()
    paranoid = str(Path(prefix) / "bin" / ("leanchecker-paranoid.exe" if os.name == "nt" else "leanchecker-paranoid"))
    doc_file = Path(prefix) / "src" / "lean" / "LeanChecker.lean"
    doc_lines = doc_file.read_text(encoding="utf-8").splitlines()
    doc_line = next(i for i, line in enumerate(doc_lines, 1) if line.strip() == LEANCHECKER_DOC)
    runs = []
    with tempfile.TemporaryDirectory() as d:
        Path(d, "Chain.lean").write_bytes(chain_src.encode("utf-8"))
        comp = subprocess.run(["lean", "-o", "Chain.olean", "Chain.lean"], cwd=d, capture_output=True, text=True, encoding="utf-8")
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([d, str(Path(prefix) / "lib" / "lean")]))
        for label, cmd in (
            ("default", ["leanchecker", "--verbose", "Chain"]),
            ("paranoid", [paranoid, "--verbose", "Chain"]),
            ("fresh", ["leanchecker", "--fresh", "--verbose", "Chain"]),
            ("control", ["leanchecker", "--verbose", "NoSuchModule"]),
        ):
            t0 = time.monotonic()
            r = subprocess.run(cmd, cwd=d, env=env, capture_output=True, text=True, encoding="utf-8", timeout=900)
            shown = ["leanchecker-paranoid" if c == paranoid else c for c in cmd]
            runs.append({"label": label, "command": " ".join(shown), "exit": r.returncode,
                         "output": (r.stdout + r.stderr).strip(), "seconds": round(time.monotonic() - t0)})
            print("leanchecker", label, r.returncode, (r.stdout + r.stderr).strip()[:80])
    return {
        "tool": "leanchecker (formerly lean4checker), bundled with the Lean toolchain",
        "compile": {"command": "lean -o Chain.olean Chain.lean", "exit": comp.returncode, "source_run": "none"},
        "lean_path": "the folder holding Chain.olean, then <lean prefix>/lib/lean",
        "runs": runs,
        "doc": {"text": LEANCHECKER_DOC, "file": "src/lean/LeanChecker.lean (Lean 4.36.0 toolchain)", "line": doc_line},
    }


def verify_offline_excerpts(data: dict) -> None:
    """Confirm that every GH_FILES entry and excerpt specification sits intact in data['repository']['files'] offline."""
    files = data.get("repository", {}).get("files") if isinstance(data, dict) else None
    if not isinstance(files, dict):
        raise ValueError("offline repository.files dictionary missing")
    for key, path, mode, excerpts in GH_FILES:
        entry = files.get(key)
        if not isinstance(entry, dict) or entry.get("path") != path:
            raise ValueError(f"offline repository entry missing or mismatched for {key!r} ({path})")
        size = entry.get("size_bytes")
        sha = entry.get("sha256")
        if isinstance(size, bool) or not isinstance(size, int) or size <= 0 or not isinstance(sha, str) or len(sha) != 64:
            raise ValueError(f"offline repository metadata invalid for {key!r}")
        if mode == "full":
            text = entry.get("text")
            if not isinstance(text, str):
                raise ValueError(f"offline full text missing for {key!r}")
            raw = text.encode("utf-8")
            if len(raw) != size or hashlib.sha256(raw).hexdigest() != sha:
                raise ValueError(f"offline full text for {key!r} does not match recorded size or SHA-256")
        elif mode == "excerpt":
            recorded = entry.get("excerpts")
            if not isinstance(recorded, dict):
                raise ValueError(f"offline excerpts dictionary missing for {key!r}")
            want_keys = {name for name, _ in excerpts}
            if set(recorded.keys()) != want_keys:
                raise ValueError(f"offline excerpt key set mismatch for {key!r}: {sorted(recorded.keys())} != {sorted(want_keys)}")
            for name, quote in excerpts:
                rec = recorded.get(name)
                if not isinstance(rec, dict) or rec.get("text") != quote:
                    raise ValueError(f"offline excerpt {key}/{name} differs from GH_FILES specification")
                ls, le = rec.get("line_start"), rec.get("line_end")
                if (
                    isinstance(ls, bool)
                    or isinstance(le, bool)
                    or not isinstance(ls, int)
                    or not isinstance(le, int)
                    or ls < 1
                    or le != ls + quote.count("\n")
                ):
                    raise ValueError(f"offline excerpt {key}/{name} has invalid line range ({ls!r}..{le!r})")


def add_context(argv: list[str] | None = None, out_path: Path = OUT) -> int:
    """Rewrite only the README excerpts and the "context" key of the existing data file (no chain re-run)."""
    args = sys.argv[1:] if argv is None else list(argv)
    sys.path.insert(0, str(ROOT / "tools"))
    import m12_reading_proof_context as ctx  # noqa: PLC0415

    data = json.loads(out_path.read_text(encoding="utf-8"))
    if "--offline" in args:
        verify_offline_excerpts(data)
    else:
        readme = data["repository"]["files"]["readme"]
        f = gh_file("README.md")
        if hashlib.sha256(f["raw"]).hexdigest() != readme["sha256"]:
            raise SystemExit("README.md at the pinned commit no longer matches the recorded SHA-256")
        readme["excerpts"] = readme_excerpts(f["raw"].decode("utf-8"))
        runsh = data["repository"]["files"]["runsh"]
        f = gh_file(runsh["path"])
        if hashlib.sha256(f["raw"]).hexdigest() != runsh["sha256"]:
            raise SystemExit(f"{runsh['path']} at the pinned commit no longer matches the recorded SHA-256")
        runsh["excerpts"] = readme_excerpts(f["raw"].decode("utf-8"), "runsh")
    if "--reuse-checker" in args:
        ctx_obj = data.get("context")
        checker = ctx_obj.get("leanchecker") if isinstance(ctx_obj, dict) else None
        if not isinstance(checker, dict) or not isinstance(checker.get("runs"), list):
            raise ValueError("--reuse-checker requires recorded context.leanchecker runs in the data file")
    else:
        version = subprocess.run(["lean", "--version"], capture_output=True, text=True).stdout.strip()
        if version != data["lean_version"]:
            raise SystemExit(f"lean on PATH is {version!r}, the data file was made with {data['lean_version']!r}")
        checker = run_leanchecker(data["chain"]["runs"]["none"]["source"])
    data["context"] = ctx.context(checker)
    text = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    rel = out_path.relative_to(ROOT) if out_path.is_relative_to(ROOT) else out_path.name
    print("wrote", rel, len(text.encode("utf-8")), "bytes, sha256", hashlib.sha256(text.encode("utf-8")).hexdigest())
    return 0


def main() -> int:
    if "--context" in sys.argv[1:]:
        return add_context()
    version = subprocess.run(["lean", "--version"], capture_output=True, text=True).stdout.strip()

    chain_runs = {}
    for removed in (None, "stepA", "stepB"):
        run = run_lean("Chain.lean", chain_source(removed))
        run["removed"] = removed
        axioms, errors, uses = parse_axioms(run["output"]), parse_errors(run["output"], run["source"]), parse_uses(run["output"])
        run["theorems"] = {
            n: {"present": n != removed, "axioms": axioms.get(n), "errors": errors.get(n, []), "uses": uses.get(n)}
            for n in CHAIN
        }
        chain_runs[removed or "none"] = run
        print("chain", removed, {n: (t["axioms"], len(t["errors"]), t["uses"]) for n, t in run["theorems"].items()})

    omega = run_lean("ChainOmega.lean", chain_source("stepA", omega_c=True))
    omega["removed"] = "stepA"
    axioms, errors, uses = parse_axioms(omega["output"]), parse_errors(omega["output"], omega["source"]), parse_uses(omega["output"])
    omega["theorems"] = {
        n: {"present": n != "stepA", "axioms": axioms.get(n), "errors": errors.get(n, []), "uses": uses.get(n)}
        for n in CHAIN
    }
    print("omega", {n: (t["axioms"], len(t["errors"]), t["uses"]) for n, t in omega["theorems"].items()})

    labels = run_lean("Labels.lean", LABELS_SOURCE)
    lab_axioms = parse_axioms(labels["output"])
    labels["rows"] = [{"name": n, "axioms": lab_axioms[n]} for n in ("addComm'", "lem", "broken", "nd")]

    mis = run_lean("Misstated.lean", MISSTATED_SOURCE)
    mis["axioms"] = parse_axioms(mis["output"])["looks_like_x_is_five"]
    mis["witness"] = int(re.search(r"⟨(\d+),", MISSTATED_SOURCE).group(1))
    vals = run_lean("MisstatedValues.lean", VALUES_SOURCE)
    out = vals["output"]
    pairs_line = re.search(r"^x-5: (.*)$", out, re.M).group(1)
    vals["pairs"] = [[int(a), int(b)] for a, b in re.findall(r"\((\d+), (\d+)\)", pairs_line)]
    vals["read"] = [int(v) for v in re.findall(r"\d+", re.search(r"^read: (.*)$", out, re.M).group(1))]
    vals["meant"] = [int(v) for v in re.findall(r"\d+", re.search(r"^meant: (.*)$", out, re.M).group(1))]
    print("misstated", mis["axioms"], vals["pairs"], vals["read"], vals["meant"])

    repo = {}
    for key, path, mode, excerpts in GH_FILES:
        f = gh_file(path)
        raw = f.pop("raw")
        entry = {
            "path": path,
            "url": f"https://github.com/{REPO}/blob/{COMMIT}/{path}",
            "size_bytes": f["size"],
            "git_blob_sha": f["git_blob_sha"],
            "sha256": hashlib.sha256(raw).hexdigest(),
        }
        if mode == "full":
            entry["text"] = raw.decode("utf-8")
        elif mode == "excerpt":
            text = raw.decode("utf-8")
            entry["excerpts"] = {}
            for name, quote in excerpts:
                at = text.find(quote)
                if at < 0:
                    raise SystemExit(f"{path}: excerpt {name!r} not found verbatim")
                first = text.count("\n", 0, at) + 1
                last = first + quote.count("\n")
                entry["excerpts"][name] = {"text": quote, "line_start": first, "line_end": last}
        repo[key] = entry
        print("github", path, entry["size_bytes"], entry["sha256"][:12])

    data = {
        "schema": "m12-reading-proof/1",
        "about": "Lean output and repository reads behind the four figures of Folio M.12, 'Reading a machine-checked proof'.",
        "generator": "tools/build_m12_reading_proof_data.py",
        "run_date": _dt.date.today().isoformat(),
        "lean_version": version,
        "lean_command": "lean <file> (one process per file, no Lake project, no Mathlib)",
        "chain": {"theorems": list(CHAIN), "runs": chain_runs, "omega_variant": omega},
        "labels": labels,
        "misstated": {"statement": mis, "values": vals},
        "repository": {
            "name": REPO,
            "commit": COMMIT,
            "read_with": "gh api repos/{repo}/contents/{path}?ref={commit}",
            "read_on": _dt.date.today().isoformat(),
            "files": repo,
        },
    }
    sys.path.insert(0, str(ROOT / "tools"))
    import m12_reading_proof_context as ctx  # noqa: PLC0415

    data["context"] = ctx.context(run_leanchecker(chain_runs["none"]["source"]))
    text = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote", OUT.relative_to(ROOT), len(text.encode("utf-8")), "bytes, sha256", hashlib.sha256(text.encode("utf-8")).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
