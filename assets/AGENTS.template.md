# App build guide (copy to the root of a FastHTML + Faststrap repo)

This repository is a FastHTML application built with Faststrap (verify the pinned version: `pip show faststrap`).

## Before changing UI
If the Faststrap App Builder skill is available, treat its `SKILL.md` as the task router. For new or substantially redesigned interfaces, consult its design-system workflow; consult motion guidance only when the interaction benefits from motion, and use the GSAP reference for Faststrap-specific API details.
1. Read the app entrypoint, the shared theme/defaults module, the layout shell, the app CSS and the closest route module.
2. Classify the app: Data/ML/Internal, Consumer/SaaS/E-commerce, or Hybrid. State the style direction in one line.
3. For any Faststrap signature you are unsure of, check the installed package (`python scripts/dump_signatures.py`) instead of guessing. Almost every component takes `**kwargs`, so wrong keywords never raise.

## Rules
- Layout: `Row(cols=1, cols_md=2, cls="g-3")` for equal grids, `Col(span=12, md=6)` for custom ones. `Col` has no `cols`; `Row` has no `g`; `Stack` is vertical only (use `Cluster` for rows).
- HTMX presets import from `faststrap.presets`. Every `hx_target` must exist. Every mutating action shows feedback.
- App files are served from `/assets` (`mount_assets(app, "assets")`); `/static` is reserved.
- Use adaptive Bootstrap classes (`text-body`, `bg-body-tertiary`, `border`) unless the direction is deliberately dark.
- Never invent image paths; use placeholders.
- Keep theme tokens and component defaults in one module; keep business logic out of presentation code.
- Layers: `domain` (rules) <- `application` (use cases, ports) <- `presentation` (Faststrap UI). `infrastructure` implements ports; only `app/main.py` wires them. One home for routes. Only `config.py` reads `os.environ`.
- CSS: `assets/css/custom.css` imports `_brand`, `_typography`, `_layout`, `_surfaces`, `_interactions`; production serves one bundled file (`scripts/build_css.py`).
- Backend mode: <full-stack FastHTML | FastAPI + FastHTML one process (UI mounted at `/` last, API under `/api`) | split: UI calls API_URL over HTTP>. Host: <stateless Vercel | stateful container>. If stateless: `secret_key` from env, no durable state in memory or on disk, uploads go to object storage.

## Definition of done
- The signature check passes with `--expected-version` set to the app's exact pinned Faststrap version; do not assume the global install matches.
- `python scripts/smoke_render.py app:app` passes (or report why it could not run).
- `python scripts/check_deploy.py app/` has no unexplained warnings.
- Loading, empty and error states exist; focus and labels are intact; checked at 375, 768 and 1280 px.
- Data/ML: charts have axis labels and units; large data is paginated or aggregated on the server.
- Tests for the changed behavior run against the pinned dependency versions.
