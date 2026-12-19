#!/usr/bin/env python3
"""Regression test for the checkers: feed check_signatures.py deliberately broken code and make sure every
class of mistake is still caught, and that correct code stays clean. Run after upgrading faststrap or
editing the checker:    python scripts/selftest.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path
import re

import faststrap

HERE = Path(__file__).parent
BROKEN_PY = '''
import faststrap as fs
from faststrap import Col as GridColumn, add_bootstrap
from faststrap.integrations import ChartJS
from faststrap import Row, Stack, FormGroup, Input, Toast, DataTable, Navbar
app = None
def hook(req):
    add_bootstrap(app)
add_bootstrap(app, components=["/static/css/theme.css"])
a = GridColumn("x", cols=12, cols_md=6)
b = fs.Col("x", cols=12)
c = Row("x", g=3)
d = Stack("x", vertical=False)
e = FormGroup("Name", Input(name="n"))
f = ChartJS("c", type="bar", height="320px")
g = Toast("hi", duration=3000)
h = DataTable(df=None, page_size=10)
i = Input("e", type="email")
'''
BROKEN_MD = '''# doc
```python
Row(
    Col(
        Sidebar(...),
        cols=12, cols_md=3
    ),
    Col(
        ...
        cols=12,
    ),
)
```
Use `Toast` with `duration=3000` and `Col(cols_md=4)` for grids.
'''
GOOD_PY = '''
from fasthtml.common import FastHTML
from faststrap import add_bootstrap, mount_assets, Row, Col, Cluster, FormGroup, Input, DataTable, Navbar
app = FastHTML(); add_bootstrap(app, mode="auto")
Row(Col("x", span=12, md=6), cols=1, cols_md=2, cls="g-3")
FormGroup(Input("email", input_type="email"), label="Email")
'''
EXPECT_PY = ["Col(cols=", "Col(cols_md=", "Row(g=", "Stack(vertical=", "FormGroup('text'", "ChartJS(height=",
             "Toast(duration=", "DataTable(df=", "DataTable(page_size=", "Input(type=",
             "add_bootstrap(components=", "add_bootstrap(...) inside a function"]
EXPECT_MD = ["Col(cols=", "Col(cols_md=", "Toast(duration="]


BAD_DEPLOY = '''
import threading, asyncio
from fasthtml.common import FastHTML
from fastapi import FastAPI
JOBS = {}
OK = {}  # never mutated
app = FastAPI()
ui = FastHTML()
app.mount("/admin", ui)
def start(jid):
    JOBS[jid] = 1
    open("data.json", "w").write("x")
    threading.Thread(target=start).start()
'''
GOOD_DEPLOY = '''
import os
from fasthtml.common import FastHTML
CONFIG = {"a": 1}
app = FastHTML(secret_key=os.environ["SECRET_KEY"])
SESS = {}  # stateless-ok: demo
def f(k): SESS[k] = 1
'''
EXPECT_DEPLOY = ["without secret_key", "`JOBS` is mutated", "writes to local disk", "Thread(...)", "mounted at '/admin'"]

GOOD_EXTENDED_APIS = '''
import faststrap.integrations.gsap as motion
from faststrap.integrations import Gsap
import faststrap.agents as agents
from faststrap.agents import agent_action
from faststrap.integrations.three import ThreeCanvas
motion.Gsap.on_scroll("fade-up", start="top 80%")
Gsap.on_scroll("fade-up")
agents.agent_action(name="publish")
agent_action(name="archive")
ThreeCanvas("hero-scene")
'''
BAD_EXTENDED_APIS = '''
from faststrap.integrations import Gsap
Gsap.not_a_motion_helper()
'''


def run_deploy(path: Path) -> tuple[int, str, str]:
    r = subprocess.run(
        [sys.executable, str(HERE / "check_deploy.py"), str(path)],
        cwd=str(path.parent),
        capture_output=True,
        text=True,
    )
    return r.returncode, r.stdout, r.stderr


def run(path: Path) -> tuple[int, str, str]:
    r = subprocess.run(
        [sys.executable, str(HERE / "check_signatures.py"), str(path)],
        cwd=str(path.parent),
        capture_output=True,
        text=True,
    )
    return r.returncode, r.stdout, r.stderr


def run_dump() -> tuple[int, str, str]:
    r = subprocess.run(
        [
            sys.executable,
            str(HERE / "dump_signatures.py"),
            "--source-tag", "selftest-tag",
            "--source-commit", "selftest-commit",
            "--artifact", "selftest.whl",
            "--artifact-sha256", "selftest-sha256",
        ],
        cwd=str(HERE.parent),
        capture_output=True,
        text=True,
    )
    return r.returncode, r.stdout, r.stderr


def version_tuple(value: str) -> tuple[int, ...]:
    match = re.match(r"^(\d+(?:\.\d+)*)", value)
    return tuple(int(part) for part in match.group(1).split(".")) if match else ()


def check_api_reference() -> list[str]:
    """Check the checked-in target reference independently of the imported package."""
    failures = []
    references = (
        ("component-api.md", "0.11.1"),
        ("component-api-stable-0.10.3.md", "0.10.3"),
    )
    for filename, version in references:
        path = HERE.parent / "references" / filename
        text = path.read_text(encoding="utf-8-sig")
        expected_header = f"# Faststrap API reference (generated from faststrap {version})"
        if expected_header not in text:
            failures.append(f"{path}: expected the pinned {version} API reference header")
        if "datatable_from_query(" not in text:
            failures.append(f"{path}: {version} API reference is missing datatable_from_query")
    print("API reference check: pinned 0.10.3 and 0.11.1 inventories independently include datatable_from_query")
    return failures


def main() -> int:
    fails = []
    extended_available = False
    installed_version = str(getattr(faststrap, "__version__", "unknown"))
    installed_supports_query_helper = hasattr(faststrap, "datatable_from_query")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Installed Faststrap: {installed_version} ({Path(faststrap.__file__).resolve()})")
    print(f"Installed package API: datatable_from_query={'available' if installed_supports_query_helper else 'not exported'}")
    fails += check_api_reference()
    if version_tuple(installed_version) >= (0, 11, 1) and not installed_supports_query_helper:
        fails.append(f"Faststrap {installed_version} is expected to export datatable_from_query")
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "broken.py").write_text(BROKEN_PY)
        (d / "broken.md").write_text(BROKEN_MD)
        (d / "good.py").write_text(GOOD_PY)
        (d / "bad_deploy.py").write_text(BAD_DEPLOY)
        (d / "good_deploy.py").write_text(GOOD_DEPLOY)
        rc, out, err = run(d / "broken.py")
        if err.strip():
            fails.append(f"broken.py stderr: {err.strip()}")
        fails += [f"broken.py: not caught: {e}" for e in EXPECT_PY if e not in out]
        rc, out, err = run(d / "broken.md")
        if err.strip():
            fails.append(f"broken.md stderr: {err.strip()}")
        fails += [f"broken.md: not caught: {e}" for e in EXPECT_MD if e not in out]
        rc, out, err = run(d / "good.py")
        if rc != 0 or " 0 problem" not in out:
            fails.append(f"good.py: false positives (rc={rc}):\n{out}\n{err}".strip())
        rc, out, err = run_deploy(d / "bad_deploy.py")
        if err.strip():
            fails.append(f"bad_deploy.py stderr: {err.strip()}")
        fails += [f"bad_deploy.py: not caught: {e}" for e in EXPECT_DEPLOY if e not in out]
        if "`OK`" in out:
            fails.append("bad_deploy.py: unmutated container flagged")
        rc, out, err = run_deploy(d / "good_deploy.py")
        if rc != 0 or "0 deployment warning" not in out:
            fails.append(f"good_deploy.py: false positives (rc={rc}):\n{out}\n{err}".strip())
        rc, out, err = run_dump()
        if rc != 0:
            fails.append(f"dump_signatures.py failed (rc={rc}):\n{out}\n{err}".strip())
        for required in (
            f"Package version: `{faststrap.__version__}`",
            "Imported module: `",
            "Source tag: `selftest-tag`",
            "Source commit: `selftest-commit`",
            "Artifact: `selftest.whl`",
            "Artifact SHA-256: `selftest-sha256`",
            "## faststrap.presets",
            "## faststrap.integrations",
            "## faststrap.integrations.three",
            "## faststrap.agents",
        ):
            if required not in out:
                fails.append(f"dump_signatures.py: missing expected output: {required}")
        if installed_supports_query_helper and "datatable_from_query(" not in out:
            fails.append("dump_signatures.py: installed package exports datatable_from_query but inventory omitted it")
        if "No Markdown or map integration exists in 0.10.1" in out:
            fails.append("dump_signatures.py: stale Markdown/map claim remains")
        try:
            from faststrap.integrations.gsap import Gsap
            extended_available = hasattr(Gsap, "on_scroll")
        except ImportError:
            extended_available = False
        if extended_available and "Gsap.on_scroll(" not in out:
            fails.append("dump_signatures.py: public Gsap method signatures are missing")
        # New namespaces are tested when the installed Faststrap release provides them.
        try:
            from faststrap.integrations.gsap import Gsap
            import faststrap.agents as _agents  # noqa: F401
            from faststrap.integrations.three import ThreeCanvas  # noqa: F401
            extended_available = hasattr(Gsap, "on_scroll")
        except ImportError:
            extended_available = False
        if extended_available:
            (d / "good_extended.py").write_text(GOOD_EXTENDED_APIS)
            (d / "bad_extended.py").write_text(BAD_EXTENDED_APIS)
            rc, out, err = run(d / "good_extended.py")
            if rc != 0 or " 0 problem" not in out:
                fails.append(f"good_extended.py: false positives (rc={rc}):\n{out}\n{err}".strip())
            rc, out, err = run(d / "bad_extended.py")
            if "unknown public Faststrap API in this namespace" not in out:
                fails.append(f"bad_extended.py: invalid GSAP method not caught:\n{out}\n{err}".strip())
    if fails:
        print("\n".join(fails))
        return 1
    total = len(EXPECT_PY) + len(EXPECT_MD) + len(EXPECT_DEPLOY) + (2 if extended_available else 0)
    print(f"selftest ok: {total} broken patterns caught, correct code clean; installed API checks reflect Faststrap {installed_version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
