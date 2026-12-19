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

For HTMX-driven routes, include the relevant initial, loading, success, empty, validation/error, and interrupted/repeated outcomes. Verify the server remains authoritative and that the chosen response/swap strategy preserves expected IDs, values, focus context, and secondary/OOB targets. Only add cases that the feature can actually reach.

## 3. Browser verification

When browser automation is available, use Playwright (or the project's existing browser harness) to:

- open representative pages at the existing harness widths (375, 768 and 1280 CSS pixels) and additional widths that exercise the app's actual layout decisions;
- exercise navigation, forms, filters, pagination, dialogs, toasts and upload flows;
- verify HTMX request triggers, targets, response roots, selected swap behavior, OOB updates, and loading/error/empty states that apply;
- test rapid repeated requests, replacement of focused elements, keyboard flow, focus restoration policy, and status/error announcements where relevant;
- inspect horizontal overflow, clipping, sticky elements, safe-area spacing, dynamic expansion, and mobile navigation;
- test keyboard-only navigation, visible focus, labels and dialog focus behavior;
- inspect console errors and failed network requests.

If no browser is available, do not claim visual or interaction testing. Say that only static/render checks were performed.

## 4. Evidence levels and limits

Report evidence by what the check actually observed:

| Evidence | What it can establish | What it does not establish by itself |
| --- | --- | --- |
| Static/source and signature checks | Python syntax covered by the checker, known Faststrap call signatures, selected source patterns | Dynamic calls, arbitrary `**kwargs`, browser behavior, visual quality, accessibility conformance |
| Route/render smoke checks | Selected routes return renderable markup; configured structural assertions pass | Successful JavaScript, CSS, HTMX exchange, authentication, responsive behavior, real backend persistence |
| Browser interaction checks | Exercised routes/actions, network and console results, DOM states at the tested browser/version | Untested flows, production environment behavior, all assistive technologies, all devices |
| Responsive viewport checks | Layout at the exact tested viewport sizes and content states | Every intermediate width, physical-device behavior, or all content lengths |
| Visual judgement | Human/agent assessment of hierarchy, readability, consistency, and product fit in reviewed views | Objective proof from a screenshot alone; unreviewed states and viewports |
| Accessibility/AT review | Findings from named keyboard, zoom, screen-reader, or automated checks actually performed | Complete accessibility from an automated scan or a single assistive technology |
| Performance profiling | Bottlenecks observed under the recorded device/browser/content and interaction | Performance on other devices, loads, production networks, or unprofiled flows |

The existing `browser_check.py` exercises GET routes at its default 375, 768, and 1280 px viewports and checks overflow, failed same-origin requests, console/page errors, and selected markup/accessibility signals. Reuse it where applicable; application-specific HTMX state, focus, history, and visual cases need targeted browser exercises. Do not add duplicate generic tooling or report visual quality/accessibility as passed solely because static checks are clean.

## 5. Visual review checklist

- Is the primary task obvious in the first viewport?
- Is there a clear hierarchy between page title, section headings, controls and data?
- Are spacing, alignment, typography and component variants consistent?
- Are long labels, empty states, loading states and errors handled without layout collapse?
- Do interactive elements look interactive and expose hover, focus, disabled and active states?
- Does the page work in the configured light/dark mode?
- Are charts and tables legible at narrow widths?
- Are touch targets usable and is information not conveyed by color alone?
- Does the interface avoid decorative effects that compete with task completion?

## 6. Data and ML correctness

- Verify metric formulas and aggregation (micro/macro/weighted) against the intended task.
- Keep train, validation and test splits distinct; do not use test data for model selection or tuning.
- Compare models on the same dataset version, split, preprocessing and metric definition.
- Label denominators, sample counts, units, thresholds, time windows and missingness.
- Do not silently coerce missing measurements to zero.
- Identify synthetic/demo values visibly in the UI and source code.
- Distinguish a visual mock curve from a curve computed from predictions and ground truth.
- State whether confidence intervals or uncertainty estimates are present; do not imply precision that was not calculated.

## 7. Completion report

Report:

1. What changed.
2. Which commands/tests were run and whether they passed.
3. Whether a browser review was performed.
4. What remains unverified.
5. Any assumptions, mocked data, or production gaps.

Never claim a route, interaction, responsive layout or metric is verified unless the corresponding check actually ran.
