#!/usr/bin/env python3
"""Heuristic lint for stateless/serverless-hostile patterns in a FastHTML/FastAPI project.

    python scripts/check_deploy.py app/ main.py            # warnings, exit 0
    python scripts/check_deploy.py --strict app/           # exit 1 when anything is found

It reports (by AST, not by running the app):
  * FastHTML()/fast_app() without secret_key=   (session key is then written to a local .sesskey file)
  * module-level dict/list/set that functions mutate  (in-memory state: lost on restart, per-worker, per-instance)
  * writes to local disk (open(..., "w"), Path.write_text/bytes)  except under /tmp or tempfile
  * threading.Thread / asyncio.create_task            (work that may not outlive a serverless request)
  * mounting a FastHTML app at a prefix such as /admin (root-absolute links and /static break; see deployment-and-backends.md)

Suppress an intentional case with a trailing comment `# stateless-ok: reason` on that line.
This is a heuristic: silence does not prove an app is stateless, and a warning is a question, not a verdict.
"""
from __future__ import annotations

import ast
import sys
from pathlib import Path

MUTATORS = {"append", "extend", "update", "pop", "popitem", "clear", "add", "remove", "discard", "setdefault", "insert"}


def _lines(text):
    return text.splitlines()


def check(path: Path):
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return []
    lines = _lines(text)
    out = []

    def ok(lineno):
        return "stateless-ok" in lines[lineno - 1] if 0 < lineno <= len(lines) else False

    def warn(node, msg):
        if not ok(node.lineno):
            out.append((str(path), node.lineno, msg))

    # module-level containers
    containers = {}
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            val = node.value
            is_container = isinstance(val, (ast.Dict, ast.List, ast.Set)) or (
                isinstance(val, ast.Call) and getattr(val.func, "id", getattr(val.func, "attr", "")) in
                {"dict", "list", "set", "defaultdict", "OrderedDict", "deque"})
            if is_container:
                for t in targets:
                    if isinstance(t, ast.Name):
                        containers[t.id] = node
    mutated = set()
    for fn in ast.walk(tree):
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for n in ast.walk(fn):
                if isinstance(n, (ast.Assign, ast.AugAssign, ast.Delete)):
                    tg = n.targets if not isinstance(n, ast.AugAssign) else [n.target]
                    for t in tg:
                        if isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) and t.value.id in containers:
                            mutated.add(t.value.id)
                if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in MUTATORS
                        and isinstance(n.func.value, ast.Name) and n.func.value.id in containers):
                    mutated.add(n.func.value.id)
    for name in mutated:
        warn(containers[name], f"module-level `{name}` is mutated by handlers: in-memory state is per-process, lost on restart "
                               "and not shared between workers or serverless instances. Put it behind an adapter (database, Redis) "
                               "or mark a demo with `# stateless-ok: demo`.")

    ui_apps = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            fname = getattr(node.value.func, "id", getattr(node.value.func, "attr", ""))
            if fname in {"FastHTML", "fast_app"}:
                for t in node.targets:
                    for el in (t.elts if isinstance(t, ast.Tuple) else [t]):
                        if isinstance(el, ast.Name):
                            ui_apps.add(el.id)
        if isinstance(node, ast.Call):
            fname = getattr(node.func, "id", getattr(node.func, "attr", ""))
            kws = {k.arg for k in node.keywords}
            if fname in {"FastHTML", "fast_app"} and "secret_key" not in kws and None not in kws:
                warn(node, f"{fname}() without secret_key=: the session key is generated into a local .sesskey file, which "
                           "is lost on serverless/ephemeral disks (everyone is logged out) and must not be committed. "
                           "Set secret_key from the environment.")
            if fname == "open" and len(node.args) >= 2 and isinstance(node.args[1], ast.Constant) \
                    and isinstance(node.args[1].value, str) and any(c in node.args[1].value for c in "wax"):
                p = node.args[0]
                if not (isinstance(p, ast.Constant) and str(p.value).startswith("/tmp")):
                    warn(node, "writes to local disk: lost on serverless and not shared between instances. "
                               "Use object storage or the database (or /tmp for scratch files).")
            if fname in {"write_text", "write_bytes"}:
                warn(node, "writes to local disk: lost on serverless and not shared between instances.")
            if fname in {"Thread", "create_task"}:
                warn(node, f"{fname}(...): background work may not outlive the request on serverless hosts. "
                           "Use a queue or scheduled call for anything that must finish.")
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "mount" and len(node.args) >= 2
                and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)
                and node.args[0].value not in ("/", "") and isinstance(node.args[1], ast.Name)
                and node.args[1].id in ui_apps):
            warn(node, f"FastHTML app mounted at {node.args[0].value!r}: its root-absolute links, hx-* paths and /static URLs "
                       "will 404 under a prefix. Mount the UI at '/' and put the API under /api.")
    return out


def main(argv):
    strict = "--strict" in argv
    paths = [Path(a) for a in argv if not a.startswith("--")]
    if not paths:
        print(__doc__)
        return 2
    files = []
    for p in paths:
        files += sorted(p.rglob("*.py")) if p.is_dir() else [p]
    found = []
    for f in files:
        if any(part in {"__pycache__", ".venv", "venv", "node_modules", "tests"} for part in f.parts):
            continue
        found += check(f)
    for path, ln, msg in found:
        print(f"{path}:{ln}: {msg}")
    print(f"\n{len(found)} deployment warning(s) in {len(files)} file(s). Heuristic only: see references/deployment-and-backends.md")
    return 1 if (found and strict) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
