# API pitfalls (verified against Faststrap 0.11.1; historical 0.10.1 findings are version-scoped)

Almost every component accepts `**kwargs` and turns unknown keywords into HTML attributes. A wrong keyword does not raise: it renders, looks "fine" in the code, and the UI is quietly wrong. Every row below was reproduced against the installed package. Wrong examples are in `text` fences on purpose so the signature checker ignores them.

Run `python scripts/check_signatures.py <file>` before finishing, and `python scripts/dump_signatures.py` to see real signatures.

## Layout

| Wrong (silently broken) | Right | Why |
| --- | --- | --- |
| `Col(x, cols=12, cols_md=6)` | `Col(x, span=12, md=6)` | `Col` has `span, sm, md, lg, xl, xxl, offset*`. `cols` renders `<div cols="12" class="col">`. |
| `Row(a, b, g=3)` | `Row(a, b, cls="g-3")` | `Row` has no `g`; it renders a `g="3"` attribute, so gutters vanish. |
| `Row(..., justify="center", align="center")` | `Row(..., cls="justify-content-center align-items-center")` | Same: not parameters. |
| `Stack(a, b, vertical=False)` | `Cluster(a, b)` | `Stack` is always `flex-column`. It has `gap, align, justify` but no `vertical`. |
| `Center(x, text=True)` | `Center(x, text_center=True)` | Parameters are `min_height, max_width, text_center`. |

| `Navbar(A("Runs", cls="nav-link"), brand="App")` | `Navbar(items=[A("Runs", href="/runs", cls="nav-link")], brand="App")`. Positional children are not wrapped in `.navbar-nav`, so the links render with no spacing (seen in a real screenshot). |
| `DataTable(rows, searchable=True)` for accessible search | Faststrap 0.10.1 rendered its search `<input>` with a placeholder and no `aria-label` (historical browser finding, fixed in 0.10.2). On 0.11.1 use the component's current accessible search behavior; retain a separately labeled `ActiveSearch` only when its interaction better fits the page. |
| `Chip("X", removable=True, href="/x")` (or `type=` / `hx_*`) | `Chip("X", removable=True, on_remove="hx-delete='/x'")`. Removable chips cannot also be links or action controls (`ValueError`) because the close `<button>` cannot be nested inside another interactive control. |
| `DataTable(...)` inside a narrow card on phones | Wrap in `Div(..., cls="table-responsive")` or the last columns are clipped. |

Equal-width grid: `Row(c1, c2, c3, cols=1, cols_md=2, cols_lg=3, cls="g-3")`.
Custom split: `Row(Col(main, span=12, lg=8), Col(side, span=12, lg=4), cls="g-3")`.

## Data and display

| Wrong | Right |
| --- | --- |
| `DataTable(df=df, page_size=20)` | `DataTable(df, pagination=True, per_page=20)`. The first argument is `data` (DataFrame or list of dicts). |
| `DataTable(rows, endpoint="/t", hx_target="#t")` with no `table_id` | Set `table_id="t"` so the root `<div id>` matches `hx_target`. Responses must return the whole table (swap is `outerHTML`). |
| `ChartJS("c", chart_type="bar")` | `ChartJS("c", type="bar", data=..., options=...)` |
| `Card(x, shadow=None)` | `Card(x, cls="shadow-none")`. Card has no `shadow`. |
| `Feature(title="A", desc="...")` | `Feature(title="A", description="...")` |
| `SidebarNavItem(...)` in a light layout | Pass `theme="light"` (default is `"dark"`). |

`DataTable`, `StatCard`, `MetricCard`, `TrendCard`, `KPICard`, `Chart`, `EmptyState` all exist. `Chart(figure)` accepts matplotlib (inlined SVG), Plotly (add `include_js=True` once per page) and Altair. DataFrames work directly in `DataTable`; use `none_as="-"`, `header_map={...}`, `max_rows=`.

## Feedback and overlays

| Wrong | Right |
| --- | --- |
| `Toast("Saved", duration=3000)` | `Toast("Saved", delay=3000, autohide=True)`. `ModernToast` does take `duration`. |
| `DotsLoader(text="Loading")` (also `PulseLoader`, `RingLoader`) | `DotsLoader(label="Loading")` |
| `ErrorDialog("Title", details="...")` | `ErrorDialog("message text", title="Title")`. Message is first. |
| `ErrorPage(404, back_href="/")` | `ErrorPage(404, action_href="/", action_text="Go home")` |
| `ConfirmDialog(trigger=Button(...), confirm_endpoint=...)` | `ConfirmDialog("Delete this?", dialog_id="del", hx_confirm_method="post", hx_confirm_url="/x", hx_target="#row", hx_swap="outerHTML")` and open it with `Button("Delete", data_bs_toggle="modal", data_bs_target="#del")`. |
| `NotificationCenter(..., placement="end")` | No `placement`. (`ModernToastStack` has `placement`.) |

## HTMX presets (import from `faststrap.presets`)

```python
from faststrap.presets import (LoadingButton, AutoRefresh, ActiveSearch, PollUntil, LazyLoad,
                               InfiniteScroll, toast_response, multi_response, SSEStream, sse_event)
```

| Wrong | Right |
| --- | --- |
| `from faststrap import LoadingButton` (or `AutoRefresh`, `ActiveSearch`) | import from `faststrap.presets` |
| `AutoRefresh(endpoint="/m", interval_ms=5000)` | `AutoRefresh(endpoint="/m", target="this", interval=5000)`. `target` is required; interval is milliseconds. |
| `OptimisticAction(..., swap=..., success_selector=...)` | Parameters are `endpoint, method, target, action_id, payload, variant`. |
| `SSETarget(..., sse_id="x")` | `SSETarget(endpoint="/sse", target="#x", swap="inner", id="x")` |
| `LiveValidationField(Input(...), endpoint="/v")` | `LiveValidationField(Input(...), validate_url="/v")` |

Polling that must stop: `PollUntil(endpoint, interval=1000, id="job", content=...)` polls with `outerHTML` swap. The server stops it by returning markup that does **not** contain `PollUntil`. `AutoRefresh` never stops by itself.

`FilterBar(..., endpoint="/", hx_target="#body", hx_swap="outerHTML")` swaps whatever it targets with the response. Without `hx_target` it targets itself and would replace the filter form with a full page. Return a fragment when `htmx.request` is set (`def get(htmx=None): ...`).

## Forms and inputs

- `Input(name, input_type="email", label=..., help_text=..., required=True)`. Name first. A stray `type=` happens to override, but use `input_type`.
- `Select("plan", ("free", "Free"), ("pro", "Pro"), label="Plan")`.
- `Form` from FastHTML is the raw `<form>`. For a Faststrap form builder use `FormBuilder`. Do not rely on `from faststrap import *` for `Form`.
- `FormGroup(input_element, label=..., error=..., is_invalid=True)` wraps one control; `FormErrorSummary(errors)` renders a list at the top.

## Theming and defaults

- `add_bootstrap(app, theme="...", mode="auto"|"light"|"dark", font_family="Inter")`. `mode` defaults to `"light"`. Theme and mode are separate.
- `create_theme(primary=..., secondary=..., ..., **extra_vars)` and `set_component_defaults("Button", variant="primary")` take free names. Component defaults are keyed by real parameter names, so `set_component_defaults("Card", shadow=...)` has no effect.
- `create_theme(**extra_vars)` always prefixes `--bs-`: `create_theme(**{"fs-radius": "1rem"})` emits `--bs-fs-radius`, which nothing reads. Set Faststrap tokens (`--fs-radius`, `--fs-surface-*`) in your own CSS. `add_bootstrap(font_family="Inter")` loads Google Fonts, so it needs internet access.
- Registry helpers (`list_components()`, `find_components("table")`, `get_component(name)`) exist for discovery.

## Component counts and docs

Different sources quote 152, 179 and other totals; do not hard-code a number. The installed package is the truth: `len(faststrap.list_component_metadata())`.
