#!/usr/bin/env python3
"""Regression test for the checkers: feed check_signatures.py deliberately broken code and make sure every
class of mistake is still caught, and that correct code stays clean. Run after upgrading faststrap or
editing the checker:    python scripts/selftest.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path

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


def main() -> int:
    fails = []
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
    if fails:
        print("\n".join(fails))
        return 1
    print(f"selftest ok: {len(EXPECT_PY) + len(EXPECT_MD) + len(EXPECT_DEPLOY)} broken patterns caught, correct code clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
