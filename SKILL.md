---
name: faststrap-app-builder
description: Build or redesign FastHTML apps with Faststrap (Bootstrap 5.3 components for FastHTML + HTMX), as a full-stack app or as the frontend of a FastAPI backend, on stateless (Vercel) or stateful hosts. Use for dashboards, data science/ML tools (model evaluation, experiment tracking, dataset explorers, inference demos, training monitors), admin and CRUD systems, SaaS and e-commerce sites, landing pages, portals, auth flows and multi-page products. Covers correct Faststrap APIs, design direction by app type, UX states, accessibility, data-viz rules, HTMX interaction, and a verify loop that checks generated code against the installed package.
---

# Faststrap App Builder

Faststrap components are plain Python functions that return FastHTML elements. Use Faststrap for UI primitives, Bootstrap utilities for layout, HTMX for interaction, and custom CSS only where the app type earns it.

Set `SECRET_KEY` in the environment before starting the app; do not hard-code a session secret or rely on FastHTML's local `.sesskey` fallback for deployment.

```python
from os import environ
from fasthtml.common import FastHTML, serve
from faststrap import add_bootstrap, mount_assets

app = FastHTML(secret_key=environ["SECRET_KEY"])
add_bootstrap(app, mode="auto")   # once, at startup. Pass theme= to pick a palette.
mount_assets(app, "assets")       # app files live in ./assets and serve from /assets
```

`/static` is reserved for framework files. App CSS, images and uploads go under `assets/`.

**API baseline: Faststrap 0.11.1 stable** (tag `v0.11.1`; `python-fasthtml>=0.14.13`). Confirm the installed version and module path before using an API. 0.11.1 includes the mobile wave, data/query helpers, modern-toast improvements, offline/PWA UI primitives, agent schemas/manifests, and Faststrap Motion over GSAP 3.15.1. These areas have different maturity levels and ownership boundaries; route to their dedicated references instead of treating them as one stable feature set. `0.10.3` remains a historical compatibility baseline. See `references/api-baseline.md`.

Work through three connected layers: product-led design and shared systems, interaction/motion decisions where useful, then implementation with version-verified Faststrap APIs and checks. Keep each layer proportional to the task; the references below are authorities for their specific subjects.

## Decision Framework (do this before writing code)

Scale the design work to the task. For a small change, reuse the current system and check affected states; for a new screen, briefly state the product need and design decisions; for a multi-page product, establish shared rules and justified page variations. Follow `references/design-system-workflow.md` when designing a new or substantially changed interface. Do not create a design brief for a trivial code fix.

For a new interface, answer these questions briefly, then build:

1. **Product** — Who uses it, what task matters, what content/data must remain clear, and how often is it used?
2. **Direction and hierarchy** — Which visual direction fits the product, what should be noticed first, and what is the primary action?
3. **System and states** — Which shared tokens/components already exist, what needs reuse, and which loading/empty/error/success states apply?
4. **Responsive behavior** — What changes across phone, tablet, and desktop beyond simply shrinking the grid?
5. **Mode and density** — Data/ML/Internal, Consumer/SaaS, or Hybrid; calm dense or spacious branded?
6. **Interaction and assets** — Filters/table, form, SSE/HTMX, CRUD, landing/CTA; zero CSS, token overrides, or the existing CSS partial structure?
7. **Backend and host** — Full-stack FastHTML, FastAPI + FastHTML in one process, or split deployments; stateless or stateful? See `references/deployment-and-backends.md`.

Use only the references needed for the task, then implement and verify.

## Mode

| Mode | For | Standard | CSS budget |
| --- | --- | --- | --- |
| Data / ML / Internal | dashboards, model eval, experiment tracking, dataset explorers, inference demos, training monitors, CRUD admin | clear, dense, accessible, calm. Prefer `mode="auto"` or light | none or a few token overrides |
| Consumer / SaaS / E-commerce | landing pages, storefronts, portals, onboarding, marketing | branded, strong first viewport, deliberate hierarchy | `assets/css/custom.css` with design tokens |
| Hybrid | AI workspaces, public analytics demos, data products | polished shell + dense functional interior | small token-based CSS |

Do **not** force marketing polish on data/ML users. Their quality comes from scanability, honest charts, table density, filters, export, progress and error states. Read `references/ml-dashboard-archetypes.md`, `references/data-viz-and-tables.md` and `references/dense-dashboard-checklist.md`.

## Hard rules (each one prevents a real failure)

1. **Kwargs never raise.** Almost every component takes `**kwargs`, so a wrong keyword silently becomes an HTML attribute (`Col(cols=12)` renders `<div cols="12" class="col">`). Verify with `scripts/check_signatures.py`. See `references/api-pitfalls.md`.
2. **Row and Col own different parameters.** `Row(cols=1, cols_md=2, cols_lg=4)` makes equal-width grids. `Col(span=12, md=6, lg=3)` sizes one column. `Col` has no `cols`. Gutters are `Row(cls="g-3")`; `Row` has no `g=`.
3. **`Stack` is vertical only.** Use `Cluster` for a horizontal wrapping row, or `cls="d-flex justify-content-between align-items-center"`.
4. **Faststrap owns UI primitive names.** Import raw tags (`Div`, `H1`, `P`, `Form`, `A`, `Img`, `Title`) from `fasthtml.common` and `Button`, `Card`, `Input`, `Select`, `Container`, `Row`, `Col` from `faststrap`. Never give a native FastHTML `Button` Faststrap kwargs like `variant=`.
5. **Forms have positional contracts.** `Input(name, input_type=...)` — name first, `input_type` not `type`, `label=` for the label. `FormGroup(control, label=...)` takes the control first. `LiveValidationField` already returns a FormGroup — do not wrap it again. `Select("plan", ("free", "Free"), ("pro", "Pro"))` takes `(value, label)` tuples.
6. **`cls=`, never `class=`.** Call `add_bootstrap()` once at startup, never inside a handler. Its `components=` argument is a list of component callables for JS detection, not file paths. Omit boolean params unless you intend to set them.
7. **HTMX presets import from `faststrap.presets`** (`LoadingButton`, `AutoRefresh`, `ActiveSearch`, `PollUntil`, `LazyLoad`, `toast_response`, `SSEStream`, `OptimisticAction`). They are not top-level exports.
8. **Every `hx_target="#id"` must exist** on the page. Every mutating action needs visible feedback (loading state, toast, alert or updated region). `toast_response()` requires `ToastContainer()` in the layout.
9. **Never invent local assets.** No `/assets/img/x.jpg` unless the file exists or you create it. Prefer CSS placeholders, inline SVG, or typography-led cards.
10. **Theme-aware colors.** Prefer Bootstrap adaptive classes (`text-body`, `text-body-secondary`, `bg-body-tertiary`, `border`) so light and dark both work. Hard-coded `text-white` / `bg-dark` only inside a deliberately dark direction.
11. **State lives outside the process by default.** Set `secret_key` from the environment (never rely on the generated `.sesskey` file), keep jobs, uploads and caches out of module globals and local disk, and mount a FastHTML UI inside FastAPI at `/` (last), never at a prefix. Run `scripts/check_deploy.py`. See `references/deployment-and-backends.md`.
12. **Check the installed version.** Run `pip show faststrap` and, for any unfamiliar API, `python scripts/dump_signatures.py`. Do not assume a component exists because online docs mention it. Roadmap items not yet shipped (e.g. `LiveChart`, `ROCCurve`) must be composed (see ML archetypes), whereas `ConfusionMatrix` and `LogViewer` are shipped in `0.10.3+`.

## Style Direction

For Consumer and Hybrid surfaces, pick one named direction from `references/style-directions.md` and state it before building ("Direction: Enterprise Calm"). Do not default to dark glass.

- Data/ML → **Quiet Utility** (restrained default, almost no custom CSS).
- B2B / trust-heavy → **Enterprise Calm**.
- Content / craft → **Editorial Light**.
- Friendly consumer / storefront → **Warm Commerce**.
- Developer / infra marketing → **Technical Dark**.
- AI launch / showcase → **Dark Glass** (use sparingly; library lives in `visual-patterns.md`).

Directions may differ by surface inside one product (landing vs signed-in workspace vs dense monitor) as long as they share the same token set.

## Routing (open only what the task needs)

| Task | Read |
| --- | --- |
| New interface, product-to-design-system decisions, shared multi-page rules | `references/design-system-workflow.md` |
| Any signature question | `references/component-api.md`, `references/api-pitfalls.md` |
| Visual quality, hierarchy, spacing, type, color, accessibility | `references/design-principles.md`, `references/visual-design-rules.md` |
| Motion decisions, choreography, interruption, performance, reduced motion | `references/motion-engineering.md` |
| Choosing a look for consumer/SaaS | `references/style-directions.md` → `references/visual-patterns.md` + `references/css-architecture.md` |
| Data/ML dashboards and tools | `references/ml-dashboard-archetypes.md`, `references/data-viz-and-tables.md`, `references/dense-dashboard-checklist.md`, `references/ml-jobs-and-uploads.md` |
| Scientific integrity of metrics | `references/ml-scientific-integrity.md` |
| Page structure by app type | `references/page-archetypes.md`, `references/reference-index.md` |
| Loading, empty, error, toasts, forms | `references/ux-feedback.md`, `references/form-workflow.md` |
| Responsive grids and mobile | `references/responsive-layout.md`, `references/mobile-data-patterns.md` |
| HTMX, SSE, polling | `references/htmx-recipes.md`, `references/realtime-charts.md` |
| Folder layout (layers: domain / application / infrastructure / presentation) and CSS partials | `references/project-structure.md`, `references/css-architecture.md` |
| FastAPI backend, split vs embedded, Vercel/serverless vs stateful hosting | `references/deployment-and-backends.md`, `assets/examples/hybrid/main.py` |
| Real users, auth, database, jobs, security, tests | `references/production-architecture.md` |
| Chart.js / Three.js | `references/integrations.md` |
| GSAP Motion APIs, runtime, plugins, maturity and lifecycle | `references/gsap-motion.md`, `references/component-api.md`; motion decisions in `references/motion-engineering.md` |
| Toast dismissal and OOB feedback | `references/ux-feedback.md` |
| Offline status/queued-change UI or agent discovery | `references/api-baseline.md`, `references/registry-and-discovery.md` |
| FastHTML boundaries, errors | `references/fasthtml-integration.md`, `references/troubleshooting.md` |
| Component discovery for agents | `references/registry-and-discovery.md` |

## First viewport contracts

- **Consumer / SaaS**: brand + navigation, clear headline and value proposition, primary CTA, one trust signal or secondary action, one strong visual or intentional placeholder. Avoid `min-height: 100vh` wrappers around only a navbar.
- **Data / ML**: page title and scope, primary controls or filters, headline metrics, the main table or chart near the fold, and a visible loading / error / empty path.

## Verify loop

Run these in the project environment, then fix and re-run until clean:

```text
python scripts/check_signatures.py app.py            # wrong keywords, missing required args, FormGroup order, etc.
python scripts/smoke_render.py app:app               # every GET route renders; hx targets exist; stray attributes; broken /assets links
python scripts/browser_check.py app:app              # needs playwright: 375/768/1280 px overflow, console errors, labels, tab focus
python scripts/check_deploy.py app/ main.py          # heuristic: in-memory state, local disk writes, missing secret_key, prefix mounts
python scripts/build_css.py assets/css/custom.css assets/css/app.css   # production: one CSS file from the partials
```

The signature checker prints its **coverage**. "0 problems" means none were detected within that coverage; it cannot see dynamic `**kwargs`, unparsed fences, visual quality or contrast. `scripts/selftest.py` proves the checker still catches the known mistakes.

If a browser is available, also check 375 / 768 / 1280 px widths and keyboard tab order. If you cannot run a check, say which checks were not run. Report remaining assumptions instead of claiming the code is verified.

## Done means

- Signature check and smoke render pass (or are reported as not run). Browser claims only after browser testing.
- Imports do not collide; `add_bootstrap()` called once; app files served from `/assets`.
- Loading, empty and error states exist for every data region and mutating action.
- Accessibility checklist in `references/design-principles.md` is satisfied (contrast, focus visibility, labels, touch targets ≥ 44 px, live regions, reduced motion).
- Data/ML: charts have labeled axes and units, numbers use consistent formatting and tabular numerals, large data is paginated or aggregated server-side, metrics follow `ml-scientific-integrity.md`.
- Consumer: a deliberate style direction was chosen and applied, assets are real or clearly placeholder, mobile layout works.
- Deployment target and backend mode were stated, and `check_deploy.py` warnings were fixed or explained (`# stateless-ok: reason`). Say plainly that a real preview deployment was or was not run.
- No invented local image paths; no hard-coded colors that break dark/light modes unless the direction requires them.

## Avoid

- Defaulting every app to dark glass or heavy gradients.
- Over-animating data tools.
- Using `DataTable` without a clear mobile presentation decision (`mobile_mode`).
- Building tables from `Div`s instead of real table semantics.
- Claiming verification that was not run.
- Inventing components that already exist in the registry (check `list_components` / `find_components` or `references/component-api.md` first).

## Agent discovery helpers

When unsure whether a component exists, prefer discovery over invention:

```python
from faststrap import list_components, find_components, get_component, list_component_metadata

list_components(category="display")
find_components("card")
get_component("DataTable")          # inspect metadata including requires_js and stability
```

See `references/registry-and-discovery.md`.

For AI-facing route/form/table discovery, `faststrap.agents` provides metadata and schemas only; it does not authorize the underlying routes. Offline components provide status and queued-change presentation; the application owns durable queue storage, retries, idempotency, conflict handling, and service-worker policy.
