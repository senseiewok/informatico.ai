#!/usr/bin/env python3
"""Turn each checker a page offers into one Python file that runs alone in an empty folder.

The checkers under skills/ import the site's own modules and compare numbers with the built pages, so a copy
downloaded from a page cannot run. This builder writes a self-contained copy to src/checkers/<name>.py.txt:

  * the functions the checker needs are cut out of the same source files, never copied by hand;
  * blocks under `if IN_REPO:` (comparisons with the site's own text) are left out, because there is no site there;
  * small data files are carried inside the file and unpacked into a temporary folder while it runs;
  * a report at the end prints the article's number, the number just computed, and one last PASS or FAIL line.

The expected numbers are listed in standalone_checkers_data.py and must appear on the page
(tests/test_standalone_checkers.py). Standard library only.
"""
from __future__ import annotations

import ast
import base64
import builtins
import re
import sys
from pathlib import Path

from standalone_checkers_data import CHECKERS

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "src" / "checkers"
SEARCH = (ROOT / "tools", ROOT / "tools" / "folios" / "essays")
TEXT_SUFFIXES = {".json", ".csv", ".txt", ".lean", ".step", ".dxf", ".py", ".md"}


def _is_guard(node: ast.stmt) -> bool:
    return isinstance(node, ast.If) and isinstance(node.test, ast.Name) and node.test.id == "IN_REPO"


def _drop_repository_blocks(src: str) -> str:
    """Remove every `if IN_REPO:` block, leaving `pass` where a body would otherwise be empty."""
    lines = src.split("\n")
    cuts: list[tuple[int, int, str | None]] = []

    def visit(node: ast.AST) -> None:
        for field in ("body", "orelse", "finalbody"):
            body = getattr(node, field, None)
            if not isinstance(body, list):
                continue
            guards = [s for s in body if _is_guard(s)]
            for i, g in enumerate(guards):
                assert not g.orelse, f"line {g.lineno}: `if IN_REPO:` may not have an else"
                keep = " " * g.col_offset + "pass" if len(guards) == len(body) and i == 0 else None
                cuts.append((g.lineno - 1, g.end_lineno, keep))
            for s in body:
                if not _is_guard(s):
                    visit(s)
        for h in getattr(node, "handlers", []):
            visit(h)

    visit(ast.parse(src))
    for start, end, keep in sorted(cuts, reverse=True):
        lines[start:end] = [keep] if keep else []
    return "\n".join(lines)


def _keep_only(src: str, slug: str) -> str:
    """Settle every `slug == "..."` test for one tool, so the other tools' checks are left out."""
    def other(test: ast.AST) -> bool:
        return (isinstance(test, ast.Compare) and isinstance(test.left, ast.Name) and test.left.id == "slug"
                and isinstance(test.ops[0], ast.Eq) and isinstance(test.comparators[0], ast.Constant) and test.comparators[0].value != slug)

    while True:
        node = next((n for n in ast.walk(ast.parse(src)) if isinstance(n, (ast.If, ast.IfExp)) and other(n.test)), None)
        if node is None:
            return src
        lines = [ln.encode("utf-8") for ln in src.split("\n")]
        if isinstance(node, ast.If):
            assert not node.orelse
            lines[node.lineno - 1:node.end_lineno] = []
        else:
            new = ast.get_source_segment(src, node.orelse).encode("utf-8")
            first, last = lines[node.lineno - 1], lines[node.end_lineno - 1]
            lines[node.lineno - 1:node.end_lineno] = [first[:node.col_offset] + new + last[node.end_col_offset:]]
        src = b"\n".join(lines).decode("utf-8")


def _find_module(dotted: str) -> Path | None:
    for base in SEARCH:
        p = base / (dotted.replace(".", "/") + ".py")
        if p.is_file():
            return p
    return None


class Module:
    """One source file: its top-level statements, what each defines, and where its names come from."""

    def __init__(self, path: Path, tag: str, only: str | None = None):
        self.path, self.tag = path, tag
        self.src = _drop_repository_blocks(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
        if only:
            self.src = _keep_only(self.src, only)
        self.lines = self.src.split("\n")
        self.tree = ast.parse(self.src)
        self.doc = ast.get_docstring(self.tree, clean=False) or ""
        self.defs: dict[str, ast.stmt] = {}
        self.stdlib: dict[str, str] = {}
        self.names: dict[str, tuple[Path, str]] = {}   # local name -> (module file, name there)
        self.aliases: dict[str, Path] = {}             # local name -> module file
        self.early: list[Path] = []                    # imported at the top: must come first in the output
        self.loose: list[ast.stmt] = []
        self.dropped: set[int] = set()                 # ids of local import statements to leave out
        for stmt in self.tree.body:
            self._take(stmt)
        for node in ast.walk(self.tree):               # imports written inside functions
            if isinstance(node, (ast.Import, ast.ImportFrom)) and node not in self.tree.body:
                self._local_import(node)

    def _local_import(self, node: ast.Import | ast.ImportFrom) -> list[Path]:
        found: list[Path] = []
        if isinstance(node, ast.ImportFrom):
            p = _find_module(node.module or "")
            if p:
                for a in node.names:
                    self.names[a.asname or a.name] = (p, a.name)
                found.append(p)
        else:
            for a in node.names:
                p = _find_module(a.name)
                if p:
                    self.aliases[a.asname or a.name] = p
                    found.append(p)
        if found:
            self.dropped.add(id(node))
        return found

    def _take(self, stmt: ast.stmt) -> None:
        if isinstance(stmt, (ast.Import, ast.ImportFrom)):
            local = self._local_import(stmt)
            self.early += local
            if not local and getattr(stmt, "module", "") != "__future__":
                for a in stmt.names:
                    tail = f" as {a.asname}" if a.asname else ""
                    text = f"from {stmt.module} import {a.name}{tail}" if isinstance(stmt, ast.ImportFrom) else f"import {a.name}{tail}"
                    self.stdlib[(a.asname or a.name).split(".")[0]] = text
        elif isinstance(stmt, (ast.FunctionDef, ast.ClassDef)):
            self.defs[stmt.name] = stmt
        elif isinstance(stmt, (ast.Assign, ast.AnnAssign)):
            targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
            names = [n.id for t in targets for n in ast.walk(t) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)]
            assert names, f"{self.path.name}:{stmt.lineno}: assignment without a name"
            for n in names:
                self.defs[n] = stmt
        else:
            self.loose.append(stmt)


def _bound(node: ast.AST) -> set[str]:
    """Names a function, lambda or comprehension binds itself (imports of site modules are not counted)."""
    out: set[str] = set()
    if isinstance(node, (ast.FunctionDef, ast.Lambda)):
        a = node.args
        out |= {x.arg for x in a.posonlyargs + a.args + a.kwonlyargs + [y for y in (a.vararg, a.kwarg) if y]}
    stack = list(ast.iter_child_nodes(node))
    declared: set[str] = set()
    while stack:
        x = stack.pop()
        if isinstance(x, (ast.FunctionDef, ast.ClassDef)):
            out.add(x.name)
            continue
        if isinstance(x, ast.Lambda) or (isinstance(x, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)) and x is not node):
            continue
        if isinstance(x, ast.Global):
            declared |= set(x.names)
        if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store):
            out.add(x.id)
        if isinstance(x, ast.ExceptHandler) and x.name:
            out.add(x.name)
        if isinstance(x, (ast.Import, ast.ImportFrom)) and not _find_module(getattr(x, "module", None) or x.names[0].name):
            out |= {(a.asname or a.name).split(".")[0] for a in x.names}
        stack += list(ast.iter_child_nodes(x))
    return out - declared


SCOPES = (ast.FunctionDef, ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


def _global_names(stmt: ast.AST):
    """Yield every Name node in `stmt` that refers to a module-level name."""
    def walk(node: ast.AST, hidden: frozenset):
        if isinstance(node, SCOPES):
            hidden = hidden | _bound(node)
        if isinstance(node, ast.Name) and node.id not in hidden:
            yield node
        for child in ast.iter_child_nodes(node):
            yield from walk(child, hidden)
    yield from walk(stmt, frozenset())


class Bundle:
    def __init__(self, verifier: Path, only: str | None = None):
        self.only = only
        self.mods: dict[Path, Module] = {}
        self.order: list[Path] = []
        self.main = self._load(verifier)
        self.need: dict[Path, set[int]] = {p: set() for p in self.order}
        self.imports: set[str] = set()
        self.uses_file = False
        self.final: dict[tuple[Path, str], str] = {}
        kept = [s for s in self.main.loose if self._keep_loose(s)]
        self.main.loose = kept
        for s in kept:
            self._require_stmt(self.main, s)
        self._require(self.main.path, "main")
        self._name_everything()

    @staticmethod
    def _keep_loose(stmt: ast.stmt) -> bool:
        text = ast.unparse(stmt)
        if text.startswith(("sys.path", "if __name__")) or "sys.path.insert" in text:
            return False
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant):
            return False
        if "reconfigure" in text:
            return False           # the report sets the output encoding itself
        raise AssertionError(f"line {stmt.lineno}: the standalone builder does not know what to do with {text[:80]!r}")

    def _load(self, path: Path) -> Module:
        if path in self.mods:
            return self.mods[path]
        m = Module(path, re.sub(r"^(timegravity_kernel_|toolchain_|verify_)", "", path.stem), self.only)
        self.mods[path] = m
        for p in m.early:
            self._load(p)
        self.order.append(path)
        for p in [q for q, _ in m.names.values()] + list(m.aliases.values()):
            self._load(p)
        return m

    def _require(self, path: Path, name: str) -> None:
        m = self.mods[path]
        if name in m.defs:
            self._require_stmt(m, m.defs[name])
        elif name in m.names:
            self._require(*m.names[name])
        elif name in m.stdlib:
            self.imports.add(m.stdlib[name])
        elif name == "__file__":
            self.uses_file = True
        else:
            assert hasattr(builtins, name) or name in ("__name__", "__doc__"), f"{path.name}: cannot find {name!r}"

    def _require_stmt(self, m: Module, stmt: ast.stmt) -> None:
        if id(stmt) in self.need[m.path]:
            return
        self.need[m.path].add(id(stmt))
        attrs = {id(a.value): a for a in ast.walk(stmt) if isinstance(a, ast.Attribute) and isinstance(a.value, ast.Name)}
        for n in _global_names(stmt):
            if n.id in m.aliases:
                assert id(n) in attrs, f"{m.path.name}:{n.lineno}: module {n.id!r} is used as a value"
                self._require(m.aliases[n.id], attrs[id(n)].attr)
            else:
                self._require(m.path, n.id)

    def _name_everything(self) -> None:
        """Give every kept definition a name; two different things with one name get told apart by their module."""
        taken: dict[str, str] = {i.split()[-1].split(".")[0]: "import" for i in self.imports}
        for path in self.order:
            m = self.mods[path]
            for name, stmt in m.defs.items():
                if id(stmt) not in self.need[path]:
                    continue
                plain = not any(isinstance(x, ast.Name) and isinstance(x.ctx, ast.Load) for x in ast.walk(stmt))
                key = ast.dump(stmt) if plain and not isinstance(stmt, ast.FunctionDef) else f"{path}:{name}"
                final = name
                if name in taken and taken[name] != key:
                    final = f"{name}_{m.tag}"
                    assert final not in taken, final
                taken[final] = key
                self.final[(path, name)] = final

    def _resolve(self, path: Path, name: str) -> str:
        while name in self.mods[path].names:
            path, name = self.mods[path].names[name]
        return self.final.get((path, name), name)

    def _text(self, m: Module, stmt: ast.stmt) -> str:
        """The statement as written, with only the names that must change changed."""
        edits: list[tuple[int, int, int, int, str]] = []
        attrs = {id(a.value): a for a in ast.walk(stmt) if isinstance(a, ast.Attribute) and isinstance(a.value, ast.Name)}
        for n in _global_names(stmt):
            if n.id in m.aliases:
                a = attrs[id(n)]
                edits.append((a.lineno, a.col_offset, a.end_lineno, a.end_col_offset, self._resolve(m.aliases[n.id], a.attr)))
            elif n.id == "__file__":
                rel = m.path.relative_to(ROOT).as_posix()
                edits.append((n.lineno, n.col_offset, n.end_lineno, n.end_col_offset, f'(_HOME / "{rel}")'))
            else:
                new = self._resolve(m.path, n.id)
                if new != n.id:
                    edits.append((n.lineno, n.col_offset, n.end_lineno, n.end_col_offset, new))
        name = getattr(stmt, "name", None)
        if name and self.final[(m.path, name)] != name:
            col = stmt.col_offset + (4 if isinstance(stmt, ast.FunctionDef) else 6)
            edits.append((stmt.lineno, col, stmt.lineno, col + len(name.encode()), self.final[(m.path, name)]))
        for x in ast.walk(stmt):
            if id(x) in m.dropped:
                edits.append((x.lineno, x.col_offset, x.end_lineno, x.end_col_offset, "pass"))
        first = min([stmt.lineno] + [d.lineno for d in getattr(stmt, "decorator_list", [])])
        raw = [ln.encode("utf-8") for ln in m.lines]
        for l0, c0, l1, c1, new in sorted(set(edits), reverse=True):
            raw[l0 - 1:l1] = [raw[l0 - 1][:c0] + new.encode("utf-8") + raw[l1 - 1][c1:]] + [None] * (l1 - l0)
        start = first - 1
        while start > 0 and m.lines[start - 1].startswith("#") and not m.lines[start - 1].startswith("#!"):
            start -= 1
        body = "\n".join(r.decode("utf-8") for r in raw[start:stmt.end_lineno] if r is not None)
        return re.sub(r"  # noqa: ?[A-Z0-9, ]+$", "", body, flags=re.M)

    def sections(self) -> list[tuple[str, str]]:
        out = []
        for path in self.order:
            m = self.mods[path]
            parts, done, prev = [], set(), None
            for stmt in m.tree.body:
                if id(stmt) not in self.need[path] or id(stmt) in done:
                    continue
                names = [n for n, s in m.defs.items() if s is stmt]
                done.add(id(stmt))
                if any(self._shared(path, n) for n in names):
                    continue
                big = isinstance(stmt, (ast.FunctionDef, ast.ClassDef))
                if parts:
                    parts.append("\n\n" if big or prev else "")
                parts.append(self._text(m, stmt))
                prev = big
            if parts:
                out.append((path.relative_to(ROOT).as_posix(), "\n".join(parts)))
        return out

    def _shared(self, path: Path, name: str) -> bool:
        """True when an earlier module already wrote this exact constant."""
        final = self.final[(path, name)]
        first = next(p for p in self.order if any(self.final.get((p, n)) == final for n in self.mods[p].defs))
        return first != path


REPORT = '''
def _value(result, path):
    """Follow a dotted path such as "reference.sag_m" or "rows.0" into the checker's result."""
    for key in path.split("."):
        result = result[int(key)] if isinstance(result, list) else result[key]
    return result


# Errors that mean the program itself broke, not that a check said no.
CRASHES = (NameError, ImportError, AttributeError, TypeError, LookupError, OSError, ArithmeticError)


class _Capture(io.StringIO):
    """Holds what the checker prints; some checkers also set the encoding of their output stream."""

    def reconfigure(self, **_options):
        return None


def _run_checker(argv):
    """Run the checker above, which prints one JSON result, and return (exit code, result, raw text)."""
    out, err = _Capture(), _Capture()
    saved, sys.argv = sys.argv, [sys.argv[0]] + argv
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = main()
            except SystemExit as stop:
                code = stop.code
            except Exception as exc:
                code = 1
                out = io.StringIO(json.dumps({"error": f"{type(exc).__name__}: {exc}", "crashed": isinstance(exc, CRASHES)}))
    finally:
        sys.argv = saved
    raw = out.getvalue().strip() or err.getvalue().strip()
    try:
        result = json.loads(raw)
    except ValueError:
        result = {}
    return code or 0, result, raw


def report() -> int:
    """Print the article's number beside the number just computed, then one last line."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    argv = sys.argv[1:]
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    planted = "--planted-defect" in argv
    code, result, raw = _run_checker(["--planted-defect"] if planted else [])
    if "--json" in argv:
        print(raw)
        return 1 if code else 0
    print(f"{TITLE}\\n{PAGE}\\n")
    same = 0
    for label, expected, path, shape in EXPECTED:
        try:
            got = shape.format(_value(result, path))
        except (KeyError, IndexError, TypeError, ValueError):
            got = "no value"
        same += got == expected
        print(f"{'same' if got == expected else 'DIFFERENT':<10}expected {expected:<16} got {got:<16} {label}")
    print()
    if NOT_CHECKED:
        print(f"Not checked here: {NOT_CHECKED}")
    problems = result.get("failures") or result.get("errors") or ([result["error"]] if result.get("error") else [])
    for p in problems if isinstance(problems, list) else [problems]:
        print(f"Problem: {str(p)[:400]}")
    good = code == 0 and same == len(EXPECTED)
    if planted and result.get("crashed"):
        print("BROKEN: the checker stopped before it could judge the planted formula.")
    elif planted:
        print("FAIL, as it should: a wrong formula was planted and the checker caught it." if not good
              else "PASS, and that is a problem: a wrong formula was planted and the checker did not notice.")
    elif good:
        print(f"PASS: {same} of {len(EXPECTED)} article values were computed again and match, and every other check passed.")
    else:
        print(f"FAIL: {same} of {len(EXPECTED)} article values match; the checker itself ended with code {code}.")
    return 0 if good else 1
'''

UNPACK = '''
def _unpack() -> None:
    """Write the data files above into a temporary folder that is removed when the script ends."""
    atexit.register(shutil.rmtree, _HOME, ignore_errors=True)
    for name, text in FILES.items():
        target = _HOME / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(base64.b64decode(text) if name in BINARY else text.encode("utf-8"))
'''


def _quote(text: str) -> str:
    """A readable triple-quoted literal that evaluates to exactly `text`."""
    body = text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"').replace("\r", "\\r")
    if body.endswith('"'):
        body = body[:-1] + '\\"'
    literal = f'"""\\\n{body}"""'
    assert ast.literal_eval(literal) == text
    return literal


def bundle(rel: str) -> str:
    """Return the standalone source for the checker at `rel` (a path under the repository)."""
    spec = CHECKERS[rel]
    path = ROOT / rel
    b = Bundle(path, spec.get("only"))
    files = [f for pattern in spec.get("files", ()) for f in sorted(ROOT.glob(pattern))]
    for pattern in spec.get("files", ()):
        assert any(ROOT.glob(pattern)), f"{rel}: no file matches {pattern}"
    home = bool(files) or b.uses_file
    imports = b.imports | {"import contextlib", "import io", "import json", "import sys"}
    if home:
        imports |= {"import tempfile", "from pathlib import Path"}
    if files:
        imports |= {"import atexit", "import base64", "import shutil"}
    name = path.name
    doc = b.main.doc.strip().replace("\\", "\\\\").replace('"""', "'''")
    carried = "It carries its own data files and unpacks them into a temporary folder while it runs.\n" if files else ""
    head = f'''#!/usr/bin/env python3
"""{spec["title"]}

This file runs alone: Python 3.12 or newer, standard library only, no network. {carried}
    python {name}                    compare the article's numbers with numbers computed here
    python {name} --planted-defect   put a wrong formula in on purpose; this must FAIL
    python {name} --json             print the checker's full result

It was assembled by tools/standalone_checkers.py from {rel}
in https://github.com/senseiewok/informatico.ai. The notes of that file follow.

{doc}
"""
from __future__ import annotations
'''
    plain = sorted(i for i in imports if i.startswith("import "))
    froms = sorted(i for i in imports if i.startswith("from "))
    out = [head, "\n".join(plain + froms) + "\n"]
    if home:
        out.append('_HOME = Path(tempfile.mkdtemp(prefix="informatico-")).resolve() if __name__ == "__main__" else Path(".").resolve()\n')
    for source, text in b.sections():
        out.append(f"\n# ---- from {source} ----\n\n{text}\n")
    rows = "".join(f"    {row!r},\n" for row in ((*r, "{}")[:4] for r in spec["expected"]))
    out.append(f'''
# ---- the article's numbers and the report ----

TITLE = {spec["title"]!r}
PAGE = {"https://informatico.ai/" + spec["page"]!r}
NOT_CHECKED = {spec.get("not_checked", "the wording of the article. That comparison needs the full repository.")!r}
# (what it is, the number printed in the article, where the checker reports it, how it is written)
EXPECTED = [
{rows}]
''')
    out.append(REPORT)
    if files:
        binary = [f for f in files if f.suffix not in TEXT_SUFFIXES]
        out.append("\n# ---- data files, exactly as in the repository ----\n\nFILES = {\n")
        for f in files:
            key = f.relative_to(ROOT).as_posix()
            if f in binary:
                b64 = base64.b64encode(f.read_bytes()).decode("ascii")
                out.append(f'    {key!r}: """\\\n' + "\n".join(b64[i:i + 120] for i in range(0, len(b64), 120)) + '""",\n')
            else:
                out.append(f"    {key!r}: {_quote(f.read_bytes().decode('utf-8'))},\n")
        out.append(f"}}\nBINARY = {[f.relative_to(ROOT).as_posix() for f in binary]!r}\n\n{UNPACK}")
    out.append('\n\nif __name__ == "__main__":\n' + ("    _unpack()\n" if files else "") + "    raise SystemExit(report())\n")
    text = "".join(out)
    text = re.sub(r"\n{4,}", "\n\n\n", text) if not files else text
    compile(text, name, "exec")
    return text


def _reproduce_name(folder: str) -> str:
    return f"reproduce-{folder}.py.txt"


def outputs(prefix: str = "skills/") -> dict[str, str]:
    """File name in src/checkers to its content, for everything whose path starts with `prefix`."""
    out = {Path(rel).name + ".txt": bundle(rel) for rel in CHECKERS if rel.startswith(prefix)}
    for path in sorted((ROOT / "skills").glob("*/*/reproduce.py")):  # these import nothing from the site: a plain copy
        if path.relative_to(ROOT).as_posix().startswith(prefix):
            out[_reproduce_name(path.parent.name)] = path.read_text(encoding="utf-8")
    return out


def write(prefix: str) -> list[Path]:
    """Write the standalone copy of every checker whose path starts with `prefix`."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    done = []
    for name, text in outputs(prefix).items():
        target = OUT_DIR / name
        target.write_text(text, encoding="utf-8", newline="\n")
        done.append(target)
    return done


def href(rel: str, rel_res: str) -> str:
    """Link from a page to the standalone copy; the .txt ending is what the server allows."""
    assert rel in CHECKERS, f"{rel} has no entry in standalone_checkers_data.py"
    return f"{rel_res}/checkers/{Path(rel).name}.txt"


def button(rel: str, rel_res: str) -> str:
    """The download button for a checker, in both languages. A plain link, so it works without JavaScript."""
    name = Path(rel).name
    return (f'<a class="tp-skill-btn tp-skill-btn-secondary" href="{href(rel, rel_res)}" download="{name}" '
            f'data-en="Download Python Verifier ({name})" data-es="Descargar verificador en Python ({name})">Download Python Verifier ({name})</a>')


def reproduce_href(slug: str, rel_res: str) -> str:
    """Link to an essay's short reproduce.py, or "" when it has none."""
    return f"{rel_res}/checkers/{_reproduce_name(slug)}" if (ROOT / "skills" / "essays" / slug / "reproduce.py").is_file() else ""


def main() -> int:
    for path in write(sys.argv[1] if len(sys.argv) > 1 else "skills/"):
        print(f"{path.relative_to(ROOT).as_posix()}  {path.stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
