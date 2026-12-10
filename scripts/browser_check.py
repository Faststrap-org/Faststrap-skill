#!/usr/bin/env python3
"""Open a FastHTML app in headless Chromium at phone, tablet and desktop widths and report objective problems.

Usage (project root):
    python browser_check.py app:app [--paths / /runs] [--shots out_dir]

Needs: pip install playwright && playwright install chromium   (and uvicorn, which FastHTML apps already have)

Per path and width it checks:
  * horizontal overflow (document scrollWidth > viewport) and the widest offending element
  * console errors and uncaught page errors
  * failed requests to your own origin (4xx/5xx or network failure); failed third-party requests are only noted
  * <img> without alt, form controls without a label / aria-label / title
  * interactive targets smaller than 44x44 px at phone width (warning count, not a failure)
  * keyboard: the first Tab lands on something visible and focus moves forward

What this does NOT prove: visual quality, color contrast, screen-reader behavior, HTMX swap correctness
on third-party CDNs that are blocked in your environment, or anything behind a login. If pages need a login,
pass --storage-state with a saved Playwright state file. Exit code 1 if any hard problem is found.
"""
from __future__ import annotations

import argparse
import importlib
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

WIDTHS = {"phone": (375, 800), "tablet": (768, 1024), "desktop": (1280, 800)}

JS_OVERFLOW = """() => {
  const vw = document.documentElement.clientWidth;
  const bad = [...document.querySelectorAll('body *')].filter(e => {
    const r = e.getBoundingClientRect(); return r.width > 0 && r.right > vw + 1; });
  const w = bad.sort((a, b) => b.getBoundingClientRect().right - a.getBoundingClientRect().right)[0];
  return {scrollW: document.documentElement.scrollWidth, vw,
          worst: w ? (w.tagName.toLowerCase() + (w.id ? '#' + w.id : '') + (w.className && w.className.toString ? '.' + w.className.toString().split(' ')[0] : '')) : null};
}"""
JS_A11Y = """() => {
  const out = {imgs: 0, unlabeled: [], small: 0, dupIds: []};
  const seenIds = new Set();
  document.querySelectorAll('[id]').forEach(e => {
    if (e.id && seenIds.has(e.id) && !out.dupIds.includes(e.id)) out.dupIds.push(e.id);
    if (e.id) seenIds.add(e.id);
  });
  document.querySelectorAll('img:not([alt])').forEach(() => out.imgs++);
  document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]), select, textarea').forEach(e => {
    const has = e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.title ||
      (e.id && document.querySelector('label[for="' + e.id + '"]')) || e.closest('label');
    if (!has) out.unlabeled.push(e.tagName.toLowerCase() + (e.name ? '[name=' + e.name + ']' : ''));
  });
  document.querySelectorAll('a[href], button, [role=button], input[type=submit]').forEach(e => {
    const r = e.getBoundingClientRect();
    if (r.width > 0 && r.height > 0 && (r.width < 44 || r.height < 44)) out.small++;
  });
  return out;
}"""


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def discover_paths(spec: str) -> list[str]:
    sys.path.insert(0, str(Path.cwd()))
    mod, _, attr = spec.partition(":")
    app = getattr(importlib.import_module(mod), attr or "app")
    paths = []
    for r in getattr(app, "routes", []):
        p, methods = getattr(r, "path", ""), getattr(r, "methods", None) or set()
        if "GET" in methods and p and "{" not in p and not p.startswith(("/static", "/assets", "/_")) and p not in paths:
            paths.append(p)
    return paths or ["/"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("app")
    ap.add_argument("--paths", nargs="*")
    ap.add_argument("--shots", default=None, help="directory for screenshots")
    ap.add_argument("--storage-state", default=None)
    a = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("playwright is not installed (pip install playwright && playwright install chromium). Browser checks NOT run.")
        return 2

    paths = a.paths or discover_paths(a.app)
    port = free_port()
    proc = subprocess.Popen([sys.executable, "-m", "uvicorn", a.app, "--port", str(port), "--log-level", "warning"],
                            cwd=str(Path.cwd()))
    base = f"http://127.0.0.1:{port}"
    problems = 0
    try:
        for _ in range(60):
            try:
                socket.create_connection(("127.0.0.1", port), 0.2).close()
                break
            except OSError:
                time.sleep(0.25)
        if a.shots:
            Path(a.shots).mkdir(parents=True, exist_ok=True)
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for path in paths:
                for label, (w, h) in WIDTHS.items():
                    ctx = browser.new_context(viewport={"width": w, "height": h}, storage_state=a.storage_state)
                    page = ctx.new_page()
                    errs, failed, external = [], [], []
                    page.on("console", lambda m, errs=errs: errs.append(m.text) if m.type == "error" else None)
                    page.on("pageerror", lambda e, errs=errs: errs.append(str(e)))

                    def on_resp(r, failed=failed):
                        if urlparse(r.url).netloc == urlparse(base).netloc and r.status >= 400:
                            failed.append(f"{r.status} {r.url}")

                    def on_fail(r, failed=failed, external=external):
                        (failed if urlparse(r.url).netloc == urlparse(base).netloc else external).append(r.url)

                    page.on("response", on_resp)
                    page.on("requestfailed", on_fail)
                    try:
                        page.goto(base + path, wait_until="load", timeout=15000)
                        page.wait_for_timeout(400)
                    except Exception as e:  # noqa: BLE001
                        if "Download is starting" in str(e):
                            print(f"ok   {path} @{label} (file download, not a page)")
                            ctx.close()
                            continue
                        print(f"FAIL {path} @{label}: could not load ({e})")
                        problems += 1
                        ctx.close()
                        continue
                    issues, notes = [], []
                    ov = page.evaluate(JS_OVERFLOW)
                    if ov["scrollW"] > ov["vw"] + 1:
                        issues.append(f"horizontal overflow: page {ov['scrollW']}px > viewport {ov['vw']}px (widest: {ov['worst']})")
                    own_errs = [e for e in errs if "net::ERR" not in e or base in e]
                    issues += [f"console error: {e[:140]}" for e in own_errs[:5]]
                    issues += [f"failed request: {f}" for f in failed[:5]]
                    if external:
                        notes.append(f"{len(set(external))} third-party request(s) failed (offline or blocked CDN?), e.g. {external[0][:80]}")
                    ax = page.evaluate(JS_A11Y)
                    if ax["imgs"]:
                        issues.append(f"{ax['imgs']} <img> without alt")
                    if ax["unlabeled"]:
                        issues.append(f"controls without a label: {', '.join(ax['unlabeled'][:5])}")
                    if ax["dupIds"]:
                        issues.append(f"duplicate DOM id(s): {', '.join(ax['dupIds'][:5])}")
                    if label == "phone" and ax["small"]:
                        notes.append(f"{ax['small']} interactive element(s) under 44x44 px at phone width")
                    page.keyboard.press("Tab")
                    focus = page.evaluate("() => { const e = document.activeElement; if (!e || e === document.body) return null;"
                                          " const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; }")
                    if focus is None:
                        notes.append("first Tab did not move focus to any element")
                    elif not focus:
                        issues.append("first Tab focused an element that is not visible")
                    if a.shots:
                        name = (path.strip("/").replace("/", "_") or "home") + f"_{label}.png"
                        page.screenshot(path=str(Path(a.shots) / name), full_page=True)
                    status = "WARN" if issues else "ok  "
                    print(f"{status} {path} @{label} {w}px")
                    for i in issues:
                        print(f"       - {i}")
                    for n in notes:
                        print(f"       . {n}")
                    problems += len(issues)
                    ctx.close()
            browser.close()
    finally:
        proc.terminate()
    print(f"\n{problems} problem(s). Not verified by this script: visual quality, contrast, screen readers, pages behind login.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
