# Mobile Shells, Collections, and Responsive Data

Use this reference for the Faststrap 0.10+ mobile APIs (verified on 0.10.1). These primitives remain FastHTML/Bootstrap-first: the server renders the chosen state, Bootstrap CSS handles responsive visibility, and HTMX can request updated server-rendered fragments. Confirm the app's pinned Faststrap version before copying these APIs. The v0.10 mobile additions covered here are beta APIs; check the installed package's stability metadata and release notes before adopting them.

## Choose the Right Surface

| Need | Prefer |
|---|---|
| Desktop navigation plus compact mobile navigation | `MobileAppShell` with caller-supplied nav components |
| A mobile-safe content wrapper or bottom action | `SafeArea` or `StickyActionBar` |
| A mobile page title, back link, and actions | `MobileToolbar` |
| Searchable/sortable/paginated records with columns | `DataTable` |
| Browse independent records in rows or cards | `CollectionView`, `ListView`, `GridList`, `ListItem` |
| Let the user switch list/grid via a server route | `ViewToggle` plus query/HTMX state |
| Compact filter choices | `Chip` / `ChipGroup`; app supplies the HTMX action or navigation |
| A route-driven single-choice segmented control | `SegmentedControl` built from links or HTMX-enabled options |
| Short action feedback close to its source | `Snackbar`; use `Toast`/`ModernToast` for global notifications |

Do not convert dense tables to cards by default. Data and ML workflows often benefit from side-by-side value comparison, so retain `mobile_mode="scroll"` unless record summaries are more useful on small screens.

## Compose a Mobile Shell

`MobileAppShell` composes slots; it does not create navigation, routes, or drawer behavior. Supply the actual Faststrap navigation components used by the app.

```python
from faststrap import BottomNav, BottomNavItem, Button, MobileAppShell, MobileToolbar, Navbar
from fasthtml.common import H2, P

def dashboard_page():
    return MobileAppShell(
        H2("Experiment runs"),
        P("Review the latest model evaluations."),
        desktop_nav=Navbar(brand="Lab Console", brand_href="/"),
        mobile_toolbar=MobileToolbar(
            "Experiment runs",
            subtitle="Model evaluation",
            actions=Button("New run", href="/runs/new", size="sm"),
        ),
        bottom_nav=BottomNav(
            BottomNavItem("Home", href="/", icon="house", active=True),
            BottomNavItem("Runs", href="/runs", icon="activity"),
            BottomNavItem("Settings", href="/settings", icon="gear"),
        ),
        safe_area=True,
    )
```

The shell places desktop navigation/sidebar in large-screen slots and toolbar/bottom navigation in mobile slots. Its content is placed in a `Main` region with `id="main-content"`. With `safe_area=True`, the shell wraps its content in bottom safe-area padding. Avoid adding another bottom `SafeArea` around the same content unless double inset padding is intentional.

Use `SafeArea(*content, edges="all", mode="padding")` for standalone content that must respect device insets. Use `StickyActionBar(*actions, stack_at="sm", safe_area=True)` for actions that should remain visible at the bottom of a mobile workflow. Keep enough bottom content padding so a sticky bar does not obscure the last form field or result.

## Build Record Collections

`ListItem` provides named slots rather than prescribing the content. `ListView` and `GridList` can wrap ready-made elements, while `CollectionView(records=...)` separates a record from its list/card renderers.

```python
from faststrap import Avatar, CollectionView, EmptyState, ListItem, StatusBadge

page_records = [
    {"id": 1, "name": "Ada Lovelace", "team": "Research", "last_seen": "Today", "status": "Active"},
    {"id": 2, "name": "Grace Hopper", "team": "Platform", "last_seen": "Yesterday", "status": "Active"},
]

def person_row(person):
    return ListItem(
        leading=Avatar(name=person["name"]),
        title=person["name"],
        subtitle=person["team"],
        meta=person["last_seen"],
        trailing=StatusBadge(person["status"], status="success"),
        href=f"/people/{person['id']}",
        density="comfortable",
        lines=3,
    )

people = CollectionView(
    records=page_records,
    mode="list",
    list_renderer=person_row,
    label="People",
    empty=EmptyState(title="No people found"),
)
```

For `mode="list"` or `"compact"`, provide `list_renderer`; for `"grid"` or `"cards"`, provide `card_renderer`. Pass either `records` or child elements, not both. The component renders only the collection presentation: filtering, authorization, pagination, and selected view are application responsibilities.

`ListItem`'s `href` makes the row a link. Avoid nesting buttons/links inside a linked row; use a non-link row with explicit actions when each record needs multiple independent controls. `selected`, `active`, `disabled`, and `loading` render states, but do not implement application selection or loading requests for you.

## Keep View State in the Route

`ViewToggle(endpoint=...)` adds/replaces its `param` in the endpoint URL. Include existing filter/search parameters in that endpoint so a view change does not lose them. The route must parse the requested mode and render the matching `CollectionView` on every request.

```python
from urllib.parse import urlencode
from fasthtml.common import Div
from faststrap import CollectionView, ViewToggle

def files_fragment(q="", kind="", view="list", page=1):
    view = view if view in {"list", "grid"} else "list"
    filtered = repository.find_files(query=q, kind=kind)
    page_records = paginate(filtered, page=page, per_page=24)
    toggle_url = "/files?" + urlencode({"q": q, "kind": kind})

    return Div(
        ViewToggle(
            value=view,
            endpoint=toggle_url,
            options=("list", "grid"),
            hx_target="#file-results",
            push_url=True,
        ),
        CollectionView(
            records=page_records,
            mode=view,
            list_renderer=render_file_row,
            card_renderer=render_file_card,
            label="Files",
        ),
        id="file-results",
    )
```

The route above is a rendering helper; in a full app, the `/files` handler should return the complete page for ordinary requests and this fragment for HTMX requests. Import the actual `Div`, renderers, repository adapter, and pagination helper used by your project rather than copying placeholder names.

For a normal navigation, omit HTMX attributes and use the `href` links. For HTMX, ensure the target exists in the initial page and that the endpoint returns a fragment with the expected target ID when using `outerHTML`. Preserve the query string when adding pagination, sorting, and filters.

## Choose a DataTable Mobile Mode

`DataTable.mobile_mode` controls the narrow-screen representation without changing the existing desktop table:

| Value | Behavior | Good fit |
|---|---|---|
| `"scroll"` | Responsive semantic table with horizontal scrolling; default | Dense metrics and direct column comparison |
| `"cards"` | Card-like record summary below `mobile_breakpoint` | Catalogs, users, experiments, results |
| `"stack"` | Compact labeled record rows below the breakpoint | Admin records where cards feel too spacious |
| `None` | No alternate mobile presentation | When the app supplies its own responsive treatment |

The cards/stack modes render both the desktop table and the mobile representation, then CSS switches visibility at `mobile_breakpoint`. They use the same current page and filtered records, including after HTMX swaps. This avoids client-side data duplication and resizing logic.

```python
from faststrap import DataTable

records = [
    {"run_id": "exp-01", "name": "baseline", "status": "Complete", "accuracy": 0.91, "updated": "Today"},
    {"run_id": "exp-02", "name": "candidate", "status": "Running", "accuracy": None, "updated": "Now"},
]

def format_accuracy(value, row):
    return "Pending" if value is None else f"{value:.1%}"

DataTable(
    records,
    columns=["run_id", "name", "status", "accuracy", "updated"],
    header_map={"run_id": "Run", "accuracy": "Accuracy", "updated": "Updated"},
    mobile_mode="cards",
    mobile_breakpoint="lg",
    mobile_title="name",
    mobile_subtitle="status",
    mobile_meta=["accuracy", "updated"],
    mobile_hidden=["run_id"],
    mobile_field_renderers={"accuracy": format_accuracy},
    mobile_card_cls="p-3",
    mobile_card_attrs={"data-testid": "run-card"},
)
```

`mobile_field_renderers` maps a column key to a callable `(value, row) -> content` and applies to generated cards/stack rows. A `mobile_card_renderer(row)` replaces the generated record content in either alternate mode; it receives the row dict and is wrapped by DataTable with the card classes/attributes. When using the custom renderer, render any status/metric fields yourself; generated field renderers no longer supply those values. Do not put duplicate IDs in custom-rendered records because the desktop table and mobile cards coexist in the DOM, even though one is visually hidden.

## Server-Side DataTable Contract

With `endpoint=...`, DataTable creates links and search requests but does not run the database query, authorize records, sort all rows, or paginate your repository. The route should:

1. Validate requested sort columns and directions against an allow-list.
2. Apply authorization and filters before counting or paging.
3. Compute the full filtered `total_rows`.
4. Fetch only the requested page and pass those rows to `DataTable`.
5. Return the table fragment for HTMX requests and preserve the same filters/view mode in URLs.

```python
def runs_table(q="", status="all", sort=None, direction="asc", page=1, per_page=25, mobile_mode="cards"):
    allowed_sort = {"name", "status", "accuracy", "updated"}
    if sort not in allowed_sort:
        sort = None
    if direction not in {"asc", "desc"}:
        direction = "asc"

    result = run_repository.search_and_page(
        query=q,
        status=status,
        sort=sort,
        direction=direction,
        page=page,
        per_page=per_page,
    )
    mode = None if mobile_mode == "none" else mobile_mode
    return DataTable(
        result.rows,  # only the current page
        columns=["id", "name", "status", "accuracy", "updated"],
        total_rows=result.total_rows,  # full filtered count, not len(result.rows)
        endpoint="/runs/table",
        filters={
            "status": status,
            "mobile_mode": mobile_mode,
        },
        mobile_mode=mode,
        searchable=True,
        search=q,
        sortable=True,
        sort=sort,
        direction=direction,
        pagination=True,
        page=page,
        per_page=per_page,
        mobile_hidden=["id"],
        mobile_title="name",
        mobile_meta=["status", "accuracy", "updated"],
        hx_target="#runs-table",
        table_id="runs-table",
    )
```

If the UI exposes table-only mode (`None`), represent it in query state with a concrete value such as `mobile_mode="none"`, then translate that value back to `None` in the route. Query parameter helpers omit `None`, so passing `None` in `filters` will not preserve a literal opt-out value.

## Chips, Segmented Controls, and Snackbars

These are composable presentation primitives, not a client-side state framework:

- `Chip` can show a selected/removable state and carry `value`; attach an `href` or HTMX request to make a filter action happen. `ChipGroup(selected=...)` renders an active index but does not run the filtering logic.
- `SegmentedControl` renders the active state on the server. Use link/HTMX-enabled option elements for route-driven selection. The hidden input contains the server-rendered selected value; the component itself does not install JavaScript to update selection when a plain button is clicked.
- `Snackbar` is an inline/anchored status surface with optional action and dismiss button. Its `duration` is metadata only; core does not schedule auto-dismiss. Use the global `Toast`/`ModernToast` family for global notifications. Dismissal uses Bootstrap alert behavior and therefore requires Bootstrap JS to be included.

For filter choices, derive `selected` from request/query state and return the updated fragment from the route. This keeps URLs, accessibility state, and server-rendered content in sync without inventing a parallel client state store.

## Mobile Verification Checklist

- Test the actual breakpoints used by the app, not only the desktop viewport.
- At narrow widths, confirm the chosen table presentation matches the task: compare columns, or scan record summaries.
- Verify search, filter, sort, pagination, and view mode survive each other in the query string and HTMX responses.
- Check that every HTMX target exists initially and is returned with the expected ID for `outerHTML` swaps.
- Keep record actions independently operable; avoid interactive controls nested inside link rows.
- Inspect rendered markup for duplicate IDs when desktop and mobile views coexist.
- Ensure sticky actions do not obscure fields, pagination, or focus targets, and test safe-area behavior on a real device when relevant.
- Treat beta APIs as version-sensitive; pin the dependency and run application tests before upgrading.
