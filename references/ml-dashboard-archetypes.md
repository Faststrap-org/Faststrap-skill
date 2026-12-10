# ML / data-science dashboard archetypes

Direction: **Quiet Utility** (see `style-directions.md`): `add_bootstrap(app, mode="auto")`, default theme, no custom CSS, light by default. These recipes are tested in `assets/examples/ml_dashboard.py` (evaluation, runs, training monitor). Read it for working code; it passes `check_signatures.py` and `smoke_render.py`.

## The zero-styling shell

Every archetype uses the same skeleton so the result looks coherent without CSS:

```python
from fasthtml.common import Title
from faststrap import Container, Navbar, PageHeader, ToastContainer

def shell(title, header, *body):
    nav = Navbar(items=[A("Evaluation", href="/", cls="nav-link")], brand="ML Console", expand="md", container="fluid")  # links go in items=
    return (Title(title), nav, Container(header, *body, fluid=True, cls="py-4"), ToastContainer())
```

- `PageHeader(title, subtitle=, eyebrow=, badge=StatusBadge(...), actions=[...])` for scope and primary actions.
- `FilterBar(Select(...), DateRangePicker(...), endpoint=..., hx_target="#body", hx_swap="outerHTML")` under it.
- Body region `Div(..., id="body")`, replaced by the filter response (return a fragment when `htmx.request`).
- Cards use `Card(content, title=, subtitle=)`; grids use `Row(..., cols=1, cols_md=2, cls="g-3")`.

## 1. Model evaluation report

**For:** "how good is this model, and where does it fail?"
**Layout:** header (model, dataset, version, status) -> filters (split, threshold) -> 4 `MetricCard`s with deltas vs baseline -> two-up: confusion matrix + ROC/PR -> per-class table -> error examples.
**Rules:** row-normalize the confusion matrix and show counts; report macro and per-class metrics on imbalanced data; show n; label the baseline in every delta; link a misclassified example list (sortable by confidence).
**States:** no evaluation yet (EmptyState with "Run evaluation"), evaluation running (progress), failed (Alert with retry).

## 2. Experiment tracker / run comparison

**For:** many runs, pick the best, compare hyperparameters.
**Layout:** header -> `DataTable` (sortable, searchable, server-side paginated) with metrics columns -> selection (checkboxes) -> compare drawer or page with metric curves overlaid (one accent + neutrals) and a hyperparameter diff table.
**Rules:** sort by the primary metric by default; show run status with `StatusBadge`; truncate IDs with a copy action; never plot more than 5 curves without a highlight-on-hover rule; export CSV.

```python
from faststrap import DataTable

def runs_table(rows, sort=None, direction="asc", q="", page=1, per_page=10, total=0):
    return DataTable(rows, sortable=True, sort=sort, direction=direction, searchable=True, search=q,
                     pagination=True, page=page, per_page=per_page, total_rows=total,
                     endpoint="/runs/table", hx_target="#runs-table", table_id="runs-table",
                     empty_text="No runs match this search.")
```

## 3. Dataset explorer / profile

**For:** understand a dataset before modeling.
**Layout:** header (name, rows x columns, size, last updated) -> summary `KPICard`/`MetricCard`s (rows, columns, missing %, duplicates) -> schema table (name, dtype, missing %, unique, example) -> column detail panel (histogram or top values) loaded on click via HTMX -> sample rows (`max_rows`).
**Rules:** never send the whole DataFrame to the client; compute summaries and histograms server-side, cache them; show sampling clearly ("showing 1,000 of 2.4M rows"); highlight problems (high missingness) with icon plus text.

## 4. Inference playground

**For:** try the model on an input and see the output.
**Layout:** two columns: input (text area, file upload, example buttons) | result (prediction, confidence bar, top-k table, latency, model version). Examples first, so a user gets a result in one click.
**Rules:** a loading state on the submit (`LoadingButton`); show confidence as a number and a `Progress`, not only color; handle bad input with a field-level error; limit upload size and type; say when the model is uncertain; keep history in a small table.

## 5. Training / job monitor

**For:** long-running work with progress.
**Layout:** header (run name, status badge, elapsed) -> `Progress` (percent, step/epoch) -> live metrics (loss/accuracy line, updated) -> logs tail (monospace, `max-height` with scroll, `aria-live="off"`) -> actions (cancel, resume, download checkpoint).
**Pattern:** `LoadingButton` starts the job and returns a `PollUntil("/status", interval=1000, id="job", content=...)`; the status endpoint returns another poller while running and plain final markup when done, which ends polling. For streaming logs use `SSETarget` + `SSEStream`. See `ml-jobs-and-uploads.md`.
**States:** queued, running, cancelling, failed (show the last error line and a retry), finished.

## 6. Explainability and feature importance

**For:** why did the model predict this?
**Layout:** prediction summary -> sorted horizontal bar of signed contributions (diverging, two colors plus +/- text) -> input values table -> counterfactual or nearest-neighbor examples.
**Rules:** sort by magnitude; state the method (SHAP, permutation) and its caveat in one line; do not imply causality.

## 7. Monitoring and drift

**For:** is the production model healthy?
**Layout:** header (model, environment, freshness) -> status row (`StatusBadge`s: data quality, drift, latency, error rate) -> time-series of the key metric with thresholds -> drift table per feature (PSI/KS, sorted) -> alert history table.
**Rules:** show the threshold line and the window; use `AutoRefresh(endpoint, target="this", interval=30000)` for slow refresh, never faster than the data changes; explicit "last updated" text; an alert row links to the evidence.

## Cross-cutting rules for these apps

- **Density:** compact tables (`table-sm` via `table_cls="table-sm"`), 14 px type is fine, but keep clear grouping and 3:1 contrast on borders.
- **Honest numbers:** n, units, baseline, interval. No metric without its denominator.
- **Navigation:** 3-5 top-level sections; current page marked; breadcrumbs for run -> detail.
- **Empty and error first:** every region renders something useful with no data.
- **Performance:** paginate, aggregate and cache on the server; lazy-load heavy panels (`LazyLoad` from `faststrap.presets`).
- **Mobile:** these are desk tools, but they must not break: `Row(cols=1, cols_md=2)`, horizontally scrollable tables, no hover-only information.
- **No styling work:** if you feel the urge to write CSS, first try a `Card`, `Row` or `Cluster` and Bootstrap utilities.
