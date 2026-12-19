# Data visualization and tables

For data science and ML interfaces the visual quality is mostly honesty and legibility. These rules apply with zero custom CSS.

## Choose the chart from the question

| Question | Use | Avoid |
| --- | --- | --- |
| How does a value change over time? | line (one to five series), sparkline for small multiples | stacked area unless parts-of-whole over time is the point |
| How do categories compare? | horizontal bar sorted by value (long labels), column for few categories | pie/donut beyond 3 slices, 3D, dual axes |
| How is a variable distributed? | histogram, box/violin, ECDF | bar chart of means with no spread |
| How do two variables relate? | scatter with alpha, optional trend line | connecting scatter points with lines |
| Where does a classifier err? | confusion matrix (row-normalized), per-class precision/recall table, ROC/PR curves | accuracy alone on imbalanced data |
| How well calibrated is a model? | reliability diagram with a diagonal | ranking only by AUC |
| Which features matter? | sorted horizontal bar with sign/uncertainty | unsorted bars |
| Which runs are better? | sortable table plus a small parallel/scatter view | a chart per run |
| One number that matters | `MetricCard` with delta and comparison basis | gauge dials |

## Chart rules

1. Title states the takeaway or the measure ("Validation accuracy by epoch"), with units and sample size in a subtitle.
2. Label both axes with units; direct-label lines and bars instead of relying on a legend where possible.
3. Bars start at zero. Lines may use a truncated axis only if clearly marked.
4. Color: 1 accent for the focus series, muted neutrals for the rest. For categories use a color-blind-safe palette (Okabe-Ito: `#0072B2 #E69F00 #009E73 #D55E00 #CC79A7 #56B4E9 #F0E442 #000000`) and add a second encoding (dash, marker, direct label). Never red/green alone.
5. Show uncertainty when you have it: confidence bands, error bars, or n per bar. A metric without n or interval invites overreading.
6. Compare on shared scales (small multiples with the same axes). Sort categories meaningfully.
7. Annotate thresholds and baselines (target, previous run, chance diagonal).
8. Keep the data-ink high: light gridlines (`--bs-border-color`), no chart borders, no gradients, no 3D.
9. Provide the numbers: tooltip or an adjacent table, plus an `aria-label` summary for assistive tech.
10. Theme-aware: in inline SVG use `var(--bs-primary)`, `var(--bs-border-color)`, `var(--bs-secondary-color)`, `var(--bs-body-color)` so light and dark both work. For Plotly set `template="plotly_white"` or `"plotly_dark"` to match, or use `paper_bgcolor="rgba(0,0,0,0)"`.

## Rendering options

| Need | Use |
| --- | --- |
| Static plot from matplotlib | `Chart(fig)` inlines SVG. Close the figure afterwards (`plt.close(fig)`), and use the `Agg` backend on servers. |
| Interactive plot | Plotly: `Chart(fig, include_js=True)` (include JS once per page). Altair also works. |
| Simple dashboards, small data | `from faststrap.integrations import ChartJS, add_chartjs`; call `add_chartjs(app)` once, then `ChartJS("id", type="line", data={...}, options={...})` |
| Tiny trends in cards | `TrendCard(title, value, sparkline=...)` or a hand-rolled inline SVG |
| Zero dependencies | Inline SVG as in `assets/examples/ml_dashboard.py` (`roc_svg`) |
| Heatmap/confusion matrix | HTML `<table>` with `background: rgba(var(--bs-primary-rgb), alpha)` per cell (theme-aware) |

`LiveChart` and `ROCCurve` are not present in the verified Faststrap 0.11.1 registry; compose those views from existing primitives. `ConfusionMatrix` and `LogViewer` are shipped components (added in 0.10.3); use the current `component-api.md` signature inventory.

## Numbers and units

- Thousands separators (`f"{n:,}"`), consistent decimals per column, percentages with one decimal (`f"{x:.1%}"`), significant figures for losses (`f"{x:.3g}"`).
- Always state units (ms, %, GB, USD) in the header or label, not only in a tooltip.
- Deltas carry sign, unit and basis: "+2.1 pts vs last run".
- Right-align numeric columns and use tabular numerals. `DataTable` accepts DataFrames or list-of-dicts; format values before passing them in or use `header_map`.
- Missing values display as a dash (`none_as="-"`), not "None" or "NaN".

## Tables

- `DataTable(df, sortable=True, searchable=True, pagination=True, per_page=25)` for browsing; for large data use server-side mode: `endpoint="/runs/table"`, `table_id="runs-table"`, `hx_target="#runs-table"`, `total_rows=len(filtered)`, and return the whole `DataTable` from that endpoint (it receives `sort`, `direction`, `q`, `page`, `per_page`).
- Default sort by the most useful column (most recent, best metric). Show the active sort.
- Freeze context: keep filters and the row count visible ("47 runs, 31 shown").
- Row actions: one primary link (the row name opens the detail), a small overflow for the rest. Destructive actions confirm.
- Mobile: choose `mobile_mode` deliberately (`scroll` keeps comparison, `cards` or `stack` favors reading). Set `mobile_title`, `mobile_subtitle`, `mobile_meta`.
- Never render an unbounded table: paginate, aggregate or cap with `max_rows`, and say so.
- Export: `ExportButton("Export CSV", endpoint="/runs/export")` serving the filtered data.

## Dashboards (layout)

1. Header: title, scope (dataset, model version, date range), freshness ("updated 2 min ago"), actions.
2. Filters under the header (`FilterBar`), applied via HTMX to the body region.
3. Headline metrics (4 max) with deltas and comparison basis.
4. Primary visualization, then supporting views, then the detail table.
5. Every region has loading, empty and error states. Long computations never block the first paint (`LazyLoad` from `faststrap.presets`).
