# Reference index

Open the smallest set that fits. Start here only if the SKILL.md routing table was not enough.

## By task

| Task | Primary | Also useful |
| --- | --- | --- |
| Model evaluation, metrics, confusion matrix | `ml-dashboard-archetypes.md` (1) | `data-viz-and-tables.md`, `assets/examples/ml_dashboard.py` |
| Experiment tracker, run table | `ml-dashboard-archetypes.md` (2) | `data-viz-and-tables.md` (server-side DataTable) |
| Dataset explorer / profiler | `ml-dashboard-archetypes.md` (3) | `ml-jobs-and-uploads.md` (large data, uploads) |
| Inference demo with upload | `ml-dashboard-archetypes.md` (4) | `ml-jobs-and-uploads.md`, `form-workflow.md` |
| Training or batch job progress | `ml-dashboard-archetypes.md` (5) | `ml-jobs-and-uploads.md`, `htmx-recipes.md`, `realtime-charts.md` |
| Admin / CRUD back office | `page-archetypes.md` (4) | `form-workflow.md`, `ux-feedback.md`, `project-structure.md` |
| SaaS or AI product site | `style-directions.md`, `page-archetypes.md` (1) | `visual-patterns.md` (Dark Glass), `css-architecture.md` |
| Storefront / catalogue | `style-directions.md` (Warm Commerce) | `component-selection.md`, `responsive-layout.md`, `mobile-data-patterns.md` |
| Onboarding / settings wizard | `page-archetypes.md` (3) | `form-workflow.md` |
| Mobile-first data views | `mobile-data-patterns.md` | `responsive-layout.md` |
| Animation and effects | `fx-animations.md` | `design-principles.md` (motion, reduced motion) |
| Something renders wrong | `api-pitfalls.md`, `troubleshooting.md` | run `scripts/check_signatures.py` |

## Public reference apps (in the Faststrap repository, `showcase/`)

`novaflow_ai_saas.py` (AI SaaS landing), `northstar_ops_dashboard.py` and `atlas_command_center.py` (dashboards), `onboardflow_workspace.py` (onboarding), `hotel_booking_showcase.py` (booking/company), `ledgerleaf_finance.py` (finance). Read the closest one for structure; apply this skill's rules for APIs and design quality, since showcase code and docs are not guaranteed to be signature-clean.

## File map

- `component-api.md` generated from the installed package (regenerate with `scripts/dump_signatures.py`)
- `api-pitfalls.md` verified wrong -> right table
- `design-principles.md`, `style-directions.md`, `visual-patterns.md`, `css-architecture.md`
- `dense-dashboard-checklist.md` (professional dense Data/ML screens)
- `data-viz-and-tables.md`, `ml-dashboard-archetypes.md`, `ml-jobs-and-uploads.md`, `ml-scientific-integrity.md`
- `registry-and-discovery.md` (list_components / find_components / stability)
- `ux-feedback.md`, `form-workflow.md`, `htmx-recipes.md`, `realtime-charts.md`
- `responsive-layout.md`, `mobile-data-patterns.md`, `component-selection.md`, `fx-animations.md`
- `page-archetypes.md`, `project-structure.md`, `production-architecture.md`, `testing-and-verification.md`
- `fasthtml-integration.md`, `faststrap-quickstart.md`, `troubleshooting.md`, `integrations.md`, `visual-design-rules.md`, `api-baseline.md`

## Added / strengthened in the merged best-of-both pass

| File | Purpose |
| --- | --- |
| `dense-dashboard-checklist.md` | Positive rules for calm, high-signal Data/ML dashboards |
| `registry-and-discovery.md` | Agent-friendly component discovery and stability guidance |
| `design-principles.md` §10 | Enforceable accessibility & quality gate checklist |
| `integrations.md` | Chart.js and GSAP: the only shipped integrations, canonical calls, theme and size rules |
| `production-architecture.md` | tiers, layering, database and migrations, auth, authorization, security, jobs, tests, performance |
| `ml-scientific-integrity.md` | provenance, leakage, baselines, thresholds, imbalance, calibration, uncertainty, drift |
| `deployment-and-backends.md` | backend modes (full-stack, FastAPI+FastHTML one process, split/BFF), stateless vs stateful hosting, Vercel facts and limits, per-host rules |
