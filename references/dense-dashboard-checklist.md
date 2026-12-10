# Professional Dense Dashboard Checklist (Data / ML / Internal)

Use this when Mode = Data / ML / Internal. The goal is a calm, high-signal, scannable interface that feels professional without marketing polish.

## Layout & Density

- Prefer light or `mode="auto"`. Avoid dark glass and heavy gradients.
- Single primary column of content; side filters only when they are frequently used.
- Compact vertical rhythm: `gap-2` / `gap-3` inside groups, `mb-3` / `mb-4` between sections.
- KPI / metric row near the top (3–6 cards). Use `MetricCard`, `StatCard`, `KPICard` or `TrendCard`.
- Filters and primary actions sit above the main table/chart, not buried.
- One clear primary action per view; secondary actions are outline or icon+tooltip.

## Tables & Data

- Prefer `DataTable` for any interactive list that needs search, sort or pagination.
- Decide mobile presentation deliberately:
  - `mobile_mode="scroll"` (default) when column comparison matters.
  - `mobile_mode="cards"` or `"stack"` when each row is a self-contained record.
- Server-side pagination, sorting and filtering for anything larger than a few hundred rows. Pass `total_rows`.
- Numeric columns use tabular numerals (`font-variant-numeric: tabular-nums` or a small utility class).
- Right-align numbers; left-align text and IDs.
- Status values use `StatusBadge` or semantic color, never color alone.
- Always provide an `EmptyState` with explanation and next action when the filtered set is empty.

## Charts & Metrics

- Every chart has labeled axes, units, and a short title or caption.
- Prefer honest scales; do not zoom y-axes to exaggerate small differences unless the user explicitly asks for relative change.
- Show confidence intervals, error bars or sample size when the number is an estimate.
- Large or streaming series: aggregate server-side or use downsampling; do not push 10k+ points to the browser by default.
- Pair every important chart with a compact table or KPI that gives the exact numbers.

## Filters & Progressive Disclosure

- Keep the most-used 3–5 filters visible.
- Put advanced or rarely-used filters inside a `Collapse` / `Accordion` or a filter drawer.
- Preserve filter state in the URL (query params) so links are shareable and back-button works.
- Show active filter chips that can be cleared individually.

## States (non-negotiable)

- Loading: skeleton (`Placeholder` / `PlaceholderCard`) for layout-shaped waits; spinner or progress for actions.
- Empty: `EmptyState` with icon, title, description and primary action.
- Error: plain language + what to do + retry control. Keep stack traces behind a disclosure.
- Partial / stale: indicate when data is still loading or last-updated time for polling/SSE views.

## Interaction & Feedback

- Every mutating action uses `LoadingButton` or equivalent loading + disabled state.
- Prefer `toast_response` + `ToastContainer` for lightweight success/error.
- Destructive actions require confirmation (`ConfirmDialog` or `hx_confirm`).
- Long-running jobs (training, export, batch) use explicit status, progress and cancel where possible. See `ml-jobs-and-uploads.md`.

## Typography & Numbers

- Body 14–16 px. Headings restrained.
- Consistent number formatting (same decimal places, same units, same locale rules) across the whole page.
- Tabular numerals for any column that will be scanned vertically.
- Avoid all-caps labels except for small status chips.

## Accessibility & Robustness

- Real `<table>` / `<th scope>` semantics; do not fake tables with divs.
- Every input has a visible label.
- Icon-only buttons have `aria_label`.
- Live updates announce via `aria-live` regions.
- Keyboard and screen-reader paths work for the main filter → results loop.

## Final dense-dashboard audit

Before finishing a Data/ML screen ask:

1. Can a user answer the primary question in under 10 seconds?
2. Are the most important numbers visible without scrolling on a laptop?
3. Does the empty / loading / error path look intentional?
4. Is the mobile experience usable (not just “scrollable”)?
5. Would a skeptical domain expert trust the numbers and the way they are presented?

If any answer is no, revise before calling the work done.
