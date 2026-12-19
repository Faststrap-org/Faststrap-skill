#!/usr/bin/env python3
"""Check Faststrap usage in .py files and .md docs against the INSTALLED faststrap package.

Why this exists: almost every Faststrap component accepts **kwargs, so a wrong keyword
never raises. It silently becomes an HTML attribute, for example
Col("x", cols=12) renders <div cols="12" class="col">. This script flags:

  * keyword arguments that are not real parameters (and do not look like HTML attributes)
  * missing required arguments
  * known silent-failure patterns and wrong VALUE shapes (see RULES below)
  * the same mistakes written in markdown prose and inline code, not just in code fences

Coverage (what "0 problems" does and does not mean) is printed at the end. A clean result
means "no problems detected within that coverage". It is not proof the whole project is right:
dynamic **kwargs, getattr() calls and code that is never parsed are not checked.

Usage:
    python check_signatures.py app.py [more files or directories]
    python check_signatures.py --strict-fences docs/     # also fail on unparseable code fences
    python check_signatures.py --expected-version 0.11.1 --strict-fences references assets

Exit code is 1 when problems are found, so it can gate a CI step or an agent loop.
"""
from __future__ import annotations

import ast
import argparse
import inspect
import re
import sys
from pathlib import Path

try:
    import faststrap
    import faststrap.presets as presets
    import faststrap.integrations as integrations
except ImportError:  # pragma: no cover
    sys.exit("faststrap is not installed in this environment (pip install faststrap)")

HTML_ATTRS = {
    "cls", "id", "style", "name", "href", "src", "alt", "title", "type", "value", "placeholder",
    "role", "target", "rel", "action", "method", "for", "tabindex", "hidden", "disabled",
    "required", "checked", "selected", "readonly", "min", "max", "step", "width", "height",
    "colspan", "rowspan", "enctype", "accept", "multiple", "autofocus", "autocomplete",
    "maxlength", "pattern", "download", "loading", "lang", "dir", "rows", "label", "list",
    "media", "content",
}
HTML_PREFIXES = ("data_", "aria_", "hx_", "on", "x_", "hx-", "data-", "aria-")

# Silent-failure patterns with a precise fix message (checked against Faststrap 0.11.1).
KNOWN = {
    ("Col", "cols"): "Col has no `cols`. Use span=/sm=/md=/lg=/xl= on Col, or cols=/cols_md= on Row.",
    ("Col", "cols_sm"): "Use Col(sm=...) or Row(cols_sm=...).",
    ("Col", "cols_md"): "Use Col(md=...) or Row(cols_md=...).",
    ("Col", "cols_lg"): "Use Col(lg=...) or Row(cols_lg=...).",
    ("Col", "cols_xl"): "Use Col(xl=...) or Row(cols_xl=...).",
    ("Row", "g"): "Row has no `g`. Use cls='g-3' for gutters.",
    ("Row", "gx"): "Use cls='gx-3'.",
    ("Row", "gy"): "Use cls='gy-3'.",
    ("Stack", "vertical"): "Stack is always vertical (flex-column). Use Cluster for a horizontal row.",
    ("DataTable", "page_size"): "Use per_page= together with pagination=True.",
    ("DataTable", "df"): "Pass the DataFrame/records as the first positional argument `data`.",
    ("Center", "text"): "Use text_center=.",
    ("Toast", "duration"): "Use delay= (ms) and autohide=. (ModernToast takes duration.)",
    ("AutoRefresh", "interval_ms"): "Use interval= (milliseconds).",
    ("Feature", "desc"): "Use description=.",
    ("ChartJS", "chart_type"): "Use type= ('line', 'bar', ...).",
    ("RingLoader", "text"): "Loaders take label=.",
    ("PulseLoader", "text"): "Loaders take label=.",
    ("DotsLoader", "text"): "Loaders take label=.",
    ("LiveValidationField", "endpoint"): "Use validate_url=.",
    ("ConfirmDialog", "trigger"): "ConfirmDialog has no trigger; open it with a Button using data_bs_toggle/data_bs_target.",
    ("Input", "type"): "Use input_type= (Input(name, input_type='email')). A stray type= happens to override, but is not the API.",
}

FENCE_OPEN = re.compile(r"^```(\w*)\s*$")
INLINE_CALL = re.compile(r"`([A-Z][A-Za-z0-9_]*\([^`\n]*\))`")
STATIC_CSS = re.compile(r"/static/(css|js|img|images)/")
DOCS_EXEMPT = {"api-pitfalls.md"}  # intentionally quotes wrong code


def _public_callables() -> dict:
    """Index supported public call forms by their canonical and short names."""
    out: dict = {}
    modules = [
        ("faststrap", faststrap),
        ("faststrap.presets", presets),
        ("faststrap.integrations", integrations),
    ]
    for sub in ("chartjs", "gsap", "three"):
        mod = getattr(integrations, sub, None)
        if inspect.ismodule(mod):
            modules.append((f"faststrap.integrations.{sub}", mod))
    try:
        import faststrap.agents as agents
        modules.append(("faststrap.agents", agents))
    except ImportError:  # Older releases do not provide the agent namespace.
        agents = None

    for module_path, module in modules:
        for name in dir(module):
            if name.startswith("_"):
                continue
            obj = getattr(module, name)
            if callable(obj) and not inspect.ismodule(obj):
                out.setdefault(name, obj)
                out.setdefault(f"{module_path}.{name}", obj)

    gsap_module = getattr(integrations, "gsap", None)
    for class_name in ("Gsap", "Motion"):
        cls = getattr(gsap_module, class_name, None) if gsap_module is not None else None
        if not inspect.isclass(cls):
            continue
        for method_name in dir(cls):
            if method_name.startswith("_"):
                continue
            method = getattr(cls, method_name)
            if callable(method):
                key = f"{class_name}.{method_name}"
                out.setdefault(key, method)
                out.setdefault(f"faststrap.integrations.gsap.{key}", method)
                out.setdefault(f"faststrap.{key}", method)
    return out


CALLABLES = _public_callables()


class Stats:
    files = 0
    calls = 0
    splat_calls = 0
    fences_parsed = 0
    fences_unparsed: list = []
    inline_checked = 0
    prose_lines = 0


def _sig(name: str):
    try:
        return inspect.signature(CALLABLES[name])
    except (TypeError, ValueError, KeyError):
        return None


def _attr_ok(kw: str) -> bool:
    return kw in HTML_ATTRS or kw.startswith(HTML_PREFIXES)


def _imports(tree: ast.AST):
    """Return (names imported from fasthtml, local->real faststrap names, module aliases)."""
    fh, local, mods = set(), {}, {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.startswith("fasthtml"):
                for a in node.names:
                    if a.name != "*":
                        fh.add(a.asname or a.name)
            elif node.module.startswith("faststrap"):
                for a in node.names:
                    if a.name != "*":
                        alias = a.asname or a.name
                        is_module = (
                            node.module == "faststrap" and a.name in {"agents", "presets", "integrations"}
                        ) or (
                            node.module == "faststrap.integrations" and a.name in {"chartjs", "gsap", "three"}
                        )
                        if is_module:
                            mods[alias] = f"{node.module}.{a.name}"
                        else:
                            local[alias] = a.name
        elif isinstance(node, ast.Import):
            for a in node.names:
                if a.name.startswith("faststrap"):
                    mods[a.asname or a.name.split(".")[0]] = a.name
    return fh, local, mods


def _resolve(func: ast.AST, fh: set, local: dict, mods: dict):
    """Resolve a call target to a real faststrap callable name, or None."""
    if isinstance(func, ast.Name):
        if func.id in local:
            return local[func.id]
        if func.id in fh:
            return None
        return func.id if func.id in CALLABLES else None
    if isinstance(func, ast.Attribute):
        parts = [func.attr]
        base = func.value
        while isinstance(base, ast.Attribute):
            parts.append(base.attr)
            base = base.value
        if isinstance(base, ast.Name):
            if base.id in mods:
                target = ".".join([mods[base.id], *reversed(parts)])
                if target in CALLABLES:
                    return target
                if target.startswith((
                    "faststrap.agents.",
                    "faststrap.integrations.three.",
                    "faststrap.integrations.gsap.",
                    "faststrap.Gsap.",
                    "faststrap.Motion.",
                )):
                    return target
                # Preserve support for imports such as `import faststrap as fs`.
                short = parts[-1]
                return short if short in CALLABLES else None
            canonical = local.get(base.id, base.id)
            target = ".".join([canonical, *reversed(parts)])
            if target in CALLABLES:
                return target
            if canonical in {"Gsap", "Motion"}:
                return target
    return None


def _const(node):
    return node.value if isinstance(node, ast.Constant) else None


def value_rules(name: str, node: ast.Call, ln: int, origin: str) -> list:
    """Checks on argument VALUES that a signature comparison cannot see."""
    out = []
    kw = {k.arg: k.value for k in node.keywords if k.arg}
    if name == "ChartJS":
        for dim in ("height", "width"):
            v = _const(kw.get(dim)) if dim in kw else None
            if isinstance(v, str):
                out.append((origin, ln, f"ChartJS({dim}={v!r})",
                            f"{dim} is an int (canvas pixels). For a CSS size use ChartJS(..., style='height:320px') "
                            "on the wrapper together with options={'maintainAspectRatio': False}."))
    if name == "FormGroup" and node.args and isinstance(_const(node.args[0]), str):
        out.append((origin, ln, "FormGroup('text', ...)",
                    "FormGroup's FIRST argument is the input element; the label is label='...'."))
    if name == "add_bootstrap":
        comp = kw.get("components")
        if isinstance(comp, (ast.List, ast.Tuple)) and any(isinstance(_const(e), str) for e in comp.elts):
            out.append((origin, ln, "add_bootstrap(components=[...])",
                        "components= takes Faststrap component FUNCTIONS used in the app (to skip unused JS), "
                        "not CSS paths. Serve your own CSS with mount_assets(app, 'assets') and link it in hdrs."))
    return out


def check_tree(tree: ast.AST, origin: str, line_offset: int = 0, inline: bool = False) -> list:
    problems = []
    fh, local, mods = _imports(tree)

    # structural rules: add_bootstrap shadowed or used inside a function/handler
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name == "add_bootstrap":
                problems.append((origin, node.lineno + line_offset, "def add_bootstrap(...)",
                                 "do not redefine or hook add_bootstrap. Call it once at startup: "
                                 "app = FastHTML(); add_bootstrap(app, mode='auto')."))
            for sub in ast.walk(node):
                if (isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name)
                        and sub.func.id == "add_bootstrap" and node.name != "add_bootstrap"):
                    problems.append((origin, sub.lineno + line_offset, "add_bootstrap(...) inside a function",
                                     "call add_bootstrap once at module level, not in a handler or factory per request."))

    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = _resolve(node.func, fh, local, mods)
        if name is None:
            continue
        sig = _sig(name)
        if sig is None:
            if name.startswith((
                "Gsap.", "Motion.", "faststrap.Gsap.", "faststrap.Motion.",
                "faststrap.integrations.gsap.Gsap.", "faststrap.integrations.gsap.Motion.",
                "faststrap.agents.", "faststrap.integrations.three.",
            )):
                Stats.calls += 1
                problems.append((origin, node.lineno + line_offset, f"{name}(...)" ,
                                 "unknown public Faststrap API in this namespace for the installed version"))
            continue
        Stats.calls += 1
        params = sig.parameters
        has_var_kw = any(p.kind is p.VAR_KEYWORD for p in params.values())
        # Helpers such as create_theme(**extra_vars) / set_component_defaults(**defaults) accept
        # arbitrary names on purpose; only components forwarding **kwargs to HTML need the heuristic.
        var_kw_name = next((p.name for p in params.values() if p.kind is p.VAR_KEYWORD), None)
        free_kwargs = var_kw_name not in (None, "kwargs")
        has_var_pos = any(p.kind is p.VAR_POSITIONAL for p in params.values())
        kws = [k for k in node.keywords if k.arg]
        splat = any(k.arg is None for k in node.keywords) or any(
            isinstance(a, ast.Starred) for a in node.args
        )
        if splat:
            Stats.splat_calls += 1
        base_ln = node.lineno + line_offset
        problems += value_rules(name, node, base_ln, origin)
        for k in kws:
            ln = getattr(k, "lineno", node.lineno) + line_offset
            msg = KNOWN.get((name, k.arg))
            if msg and (k.arg not in params):
                problems.append((origin, ln, f"{name}({k.arg}=...)", msg))
                continue
            if k.arg in params:
                continue
            if msg is None and not has_var_kw:
                problems.append((origin, ln, f"{name}({k.arg}=...)",
                                 "unknown parameter (this component takes no **kwargs)"))
            elif msg is None and not free_kwargs and not _attr_ok(k.arg):
                problems.append((origin, ln, f"{name}({k.arg}=...)",
                                 "not a parameter; renders as a stray HTML attribute. Typo or wrong API?"))
        if not splat and not has_var_pos and not inline:  # inline prose names components, not full calls
            required = [
                p.name for p in params.values()
                if p.default is p.empty and p.kind in (p.POSITIONAL_OR_KEYWORD, p.KEYWORD_ONLY)
            ]
            positional = [p.name for p in params.values()
                          if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]
            given = set(positional[: len(node.args)]) | {k.arg for k in kws}
            miss = [r for r in required if r not in given]
            if miss:
                problems.append((origin, base_ln, f"{name}(...)",
                                 f"missing required argument(s): {', '.join(miss)}"))
    return problems


def _tolerant_parse(code: str):
    """Doc fragments often use a bare `...` line as a placeholder argument. Make those parse."""
    fixed = re.sub(r"(?m)^(\s*)\.\.\.\s*$", r"\1...,", code)
    for candidate in (code, fixed):
        try:
            return ast.parse(candidate)
        except SyntaxError:
            continue
    return None


def split_markdown(text: str):
    """Yield ('fence', lang, code, start_line) and ('prose', None, line, lineno) items."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        m = FENCE_OPEN.match(lines[i])
        if m:
            lang, start, buf = m.group(1).lower(), i + 1, []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            yield ("fence", lang, "\n".join(buf), start)
        else:
            yield ("prose", None, lines[i], i + 1)
        i += 1


NEGATIVE_CONTEXT = re.compile(r"renders|silently|has no|wrong|stray|instead of|not a parameter", re.I)


def lint_prose_line(line: str, lineno: int, origin: str) -> list:
    out = []
    Stats.prose_lines += 1
    if NEGATIVE_CONTEXT.search(line):  # the line is explaining a mistake, so quoting it is fine
        return out
    for (comp, kw), msg in KNOWN.items():
        call_like = re.search(rf"\b{comp}\([^)\n]*\b{kw}\s*=", line)
        adjacent = re.search(rf"`{comp}`\s*(?:with|using|and|\+)\s*`{kw}\s*=", line)
        if call_like or adjacent:
            out.append((origin, lineno, f"{comp}({kw}=...)", msg))
    if STATIC_CSS.search(line) and "reserved" not in line and "never" not in line.lower():
        out.append((origin, lineno, "/static/<css|js|img>/",
                    "/static is Faststrap's framework mount. App files belong in assets/ via mount_assets()."))
    for m in INLINE_CALL.finditer(line):
        try:
            expr = ast.parse(m.group(1), mode="eval")
        except SyntaxError:
            continue
        Stats.inline_checked += 1
        out += check_tree(ast.Module(body=[ast.Expr(expr.body)], type_ignores=[]), origin, lineno - 1, inline=True)
    return out


def check_markdown(path: Path, text: str, strict: bool) -> list:
    problems = []
    exempt = path.name in DOCS_EXEMPT
    for kind, lang, payload, ln in split_markdown(text):
        if kind == "fence":
            if lang not in ("python", "py", ""):
                continue  # text/bash/json/css fences are not Python
            if exempt or lang == "":
                continue
            tree = _tolerant_parse(payload)
            if tree is None:
                Stats.fences_unparsed.append(f"{path}:{ln + 1}")
                if strict:
                    problems.append((str(path), ln + 1, "python fence", "does not parse; fix the snippet or use a ```text fence"))
                continue
            Stats.fences_parsed += 1
            problems += check_tree(tree, str(path), ln)
        elif not exempt:
            problems += lint_prose_line(payload, ln, str(path))
    return problems


def check_file(path: Path, strict: bool) -> list:
    Stats.files += 1
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if path.suffix == ".py":
        try:
            return check_tree(ast.parse(text), str(path))
        except SyntaxError as e:
            return [(str(path), e.lineno or 0, "syntax", str(e))]
    if path.suffix == ".md":
        return check_markdown(path, text, strict)
    return []


def main(argv: list) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict-fences", action="store_true")
    parser.add_argument("--expected-version", help="fail unless the imported Faststrap version matches this value")
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args(argv)
    strict = args.strict_fences
    paths = args.paths
    if not paths:
        parser.error("at least one file or directory path is required")
    ver = getattr(faststrap, "__version__", "?")
    module_path = Path(faststrap.__file__).resolve()
    print(f"Faststrap environment: version={ver}; module={module_path}")
    if args.expected_version and ver != args.expected_version:
        print(f"VERSION MISMATCH: expected Faststrap {args.expected_version}, imported {ver}")
        return 2
    files: list = []
    for p in paths:
        if p.is_dir():
            files += sorted(p.rglob("*.py")) + sorted(p.rglob("*.md"))
        else:
            files.append(p)
    allp: list = []
    for f in files:
        allp += check_file(f, strict)
    seen = set()
    for origin, ln, call, msg in allp:
        key = (origin, ln, call)
        if key in seen:
            continue
        seen.add(key)
        print(f"{origin}:{ln}: {call}: {msg}")
    print(f"\nfaststrap {ver}: {len(seen)} problem(s) in {Stats.files} file(s)")
    print(f"coverage: {Stats.calls} Faststrap calls resolved ({Stats.splat_calls} use *args/**kwargs and are only partly checked), "
          f"{Stats.fences_parsed} code fences parsed, {Stats.inline_checked} inline `Call(...)` snippets, "
          f"{Stats.prose_lines} prose lines linted")
    if Stats.fences_unparsed:
        print(f"NOT CHECKED: {len(Stats.fences_unparsed)} python fence(s) did not parse "
              f"(first: {', '.join(Stats.fences_unparsed[:3])}). Use --strict-fences to fail on them.")
    print("A clean result means: no problems detected within this coverage. It is not proof of correctness.")
    return 1 if seen else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
