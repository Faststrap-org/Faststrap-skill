#!/usr/bin/env python3
"""Render every parameter-free GET route of a FastHTML app and check the output.

Usage (run from the project root):
    python smoke_render.py app:app          # module:attribute of the FastHTML app

Checks per page:
  * HTTP status is not 4xx/5xx (redirects are reported, not followed)
  * every hx-target="#id" refers to an id present on the same page (warning if it
    might be provided by a partial that is swapped in later)
  * stray attributes that signal a wrong Faststrap keyword, e.g. cols="12" on a div,
    g="3", vertical="..." (kwargs silently become attributes)
  * local /assets/... links (src/href) return 200

Exit code 1 if any problem is found.
"""
from __future__ import annotations

import importlib
import sys
from html.parser import HTMLParser
from pathlib import Path

STRAY = {
    "cols", "cols-sm", "cols-md", "cols-lg", "cols-xl", "cols-xxl",
    "g", "gx", "gy", "vertical", "page-size", "interval-ms", "sse-id",
    "chart-type", "confirm-endpoint",
}
OK_TARGETS = {"this", "closest", "next", "previous", "find", "body", "window", "document"}


class Scan(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.dup_ids: set[str] = set()
        self.targets: list[str] = []
        self.stray: list[str] = []
        self.assets: set[str] = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if d.get("id"):
            if d["id"] in self.ids:
                self.dup_ids.add(d["id"])
            self.ids.add(d["id"])
        t = d.get("hx-target") or d.get("data-hx-target")
        if t and t.startswith("#"):
            self.targets.append(t[1:])
        for k in d:
            if k in STRAY and tag not in ("textarea", "col", "colgroup", "td", "th"):
                self.stray.append(f"<{tag} {k}=\"{d[k]}\">")
        for k in ("src", "href"):
            v = d.get(k)
            if v and v.startswith("/assets/"):
                self.assets.add(v.split("?")[0])


def load_app(spec: str):
    mod_name, _, attr = spec.partition(":")
    sys.path.insert(0, str(Path.cwd()))
    return getattr(importlib.import_module(mod_name), attr or "app")


def get_routes(app) -> list[str]:
    paths = []
    for r in getattr(app, "routes", []):
        path = getattr(r, "path", "")
        methods = getattr(r, "methods", None) or set()
        if "{" in path or path.startswith(("/static", "/assets", "/_")):
            continue
        # Mounts (static files) have no methods; FastHTML registers routes as HostRoute
        if "GET" in methods and path and path not in paths:
            paths.append(path)
    return paths or ["/"]


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    from starlette.testclient import TestClient

    client = TestClient(load_app(argv[0]), follow_redirects=False)
    problems = 0
    for path in get_routes(client.app):
        r = client.get(path)
        tag = f"GET {path} -> {r.status_code}"
        if r.status_code >= 400:
            print(f"FAIL {tag}")
            problems += 1
            continue
        if r.status_code in (301, 302, 303, 307, 308):
            print(f"note {tag} (redirect to {r.headers.get('location')})")
            continue
        scan = Scan()
        scan.feed(r.text)
        issues = []
        for t in scan.targets:
            if t not in scan.ids and t not in OK_TARGETS:
                issues.append(f"hx-target #{t} not found on this page")
        issues += [f"duplicate element id={eid!r}" for eid in sorted(scan.dup_ids)]
        issues += [f"stray attribute {s} (wrong Faststrap keyword?)" for s in sorted(set(scan.stray))]
        for a in sorted(scan.assets):
            ar = client.get(a)
            if ar.status_code != 200:
                issues.append(f"asset {a} -> {ar.status_code}")
        if issues:
            problems += len(issues)
            print(f"WARN {tag}")
            for i in issues:
                print(f"       - {i}")
        else:
            print(f"ok   {tag}")
    print(f"\n{problems} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
