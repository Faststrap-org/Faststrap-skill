# Testing and verification workflow

A passing Python signature check is not proof that an application works. Verify at the level the task requires, and report what was not run.

## 1. Static and API checks

```bash
python -m compileall -q .
python scripts/check_signatures.py .
```

- Run in the project's virtual environment with its pinned Faststrap installed.
- Treat `component-api.md` as a version-specific signature snapshot, not a replacement for inspecting the installed package.
- Review any dynamic `**kwargs`, aliases, module-qualified calls and HTML attributes that static analysis cannot resolve.
- Run lint/type checks already configured by the project; do not add tools without a reason.

## 2. Route and render smoke tests

```bash
python scripts/smoke_render.py app:app
```

This helper is a smoke check for route rendering and selected markup contracts. It is not a browser test and does not prove that JavaScript, CSS, HTMX swaps, authentication, POST flows or responsive layout work.

Add tests for:

- full-page GET routes;
- HTMX fragment routes;
- form validation and success/failure responses;
- authorization failures and cross-tenant access;
- pagination, filtering and sorting;
- file upload limits and rejected file types;
- background job state transitions and cancellation.

## 3. Browser verification

When browser automation is available, use Playwright (or the project's existing browser harness) to:

- open representative pages at 375, 768, 1024 and 1280+ CSS pixels;
- exercise navigation, forms, filters, pagination, dialogs, toasts and upload flows;
- verify HTMX requests target the intended element and preserve the expected root IDs;
- inspect horizontal overflow, clipping, sticky elements and mobile navigation;
- test keyboard-only navigation, visible focus, labels and dialog focus behavior;
- inspect console errors and failed network requests.

If no browser is available, do not claim visual or interaction testing. Say that only static/render checks were performed.

## 4. Visual review checklist

- Is the primary task obvious in the first viewport?
- Is there a clear hierarchy between page title, section headings, controls and data?
- Are spacing, alignment, typography and component variants consistent?
- Are long labels, empty states, loading states and errors handled without layout collapse?
- Do interactive elements look interactive and expose hover, focus, disabled and active states?
- Does the page work in the configured light/dark mode?
- Are charts and tables legible at narrow widths?
- Are touch targets usable and is information not conveyed by color alone?
- Does the interface avoid decorative effects that compete with task completion?

## 5. Data and ML correctness

- Verify metric formulas and aggregation (micro/macro/weighted) against the intended task.
- Keep train, validation and test splits distinct; do not use test data for model selection or tuning.
- Compare models on the same dataset version, split, preprocessing and metric definition.
- Label denominators, sample counts, units, thresholds, time windows and missingness.
- Do not silently coerce missing measurements to zero.
- Identify synthetic/demo values visibly in the UI and source code.
- Distinguish a visual mock curve from a curve computed from predictions and ground truth.
- State whether confidence intervals or uncertainty estimates are present; do not imply precision that was not calculated.

## 6. Completion report

Report:

1. What changed.
2. Which commands/tests were run and whether they passed.
3. Whether a browser review was performed.
4. What remains unverified.
5. Any assumptions, mocked data, or production gaps.

Never claim a route, interaction, responsive layout or metric is verified unless the corresponding check actually ran.
