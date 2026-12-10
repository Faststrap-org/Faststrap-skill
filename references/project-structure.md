# Project structure and CSS organization

Choose structure by app size and audience. Do not over-engineer a notebook-style data tool, but do not dump a serious multi-route product into one giant file.

### Structure Tiers

**Tier 1: tiny demo or single-page experiment**

Use this for quick concepts, isolated component demos, docs examples, or throwaway prototypes:

```text
app.py
assets/
  css/custom.css     # optional
```

Inline `Style(...)` is acceptable when CSS is small and local to the page.

**Tier 2: medium multi-page app**

Use this for small stores, portals, simple SaaS demos, dashboards, and most generated apps:

```text
app.py               # app setup, add_bootstrap, mount_assets, shared page shell
components.py        # reusable UI: navbar, footer, cards, filters, empty states
data.py              # sample data or data adapters
state.py             # sessions, cart/wishlist/filter state when needed
routes/
  __init__.py
  home.py
  listing.py
  detail.py
  api.py
assets/
  css/
    custom.css
```

This is the safest default for consumer/SaaS/e-commerce prompts because it keeps the app understandable without creating too many files.

**Tier 3: production/admin/data platform**

Use this for admin systems, CRUD back offices, ML/data platforms, apps with persistence, auth, PDFs, uploads, or several bounded domains. This is the shape proven in two real projects (a Vercel-deployed admin and a logbook automation system): four layers plus a thin entrypoint.

```text
main.py                      # thin: `from app.main import app` (hosts look for a top-level `app` here)
pyproject.toml | requirements.txt
.python-version  .env.example  .env.production.example  .gitignore  .vercelignore
app/
  __init__.py
  config.py                  # settings from env: the ONLY module that reads os.environ
  main.py                    # composition root: create app, add_bootstrap, mount_assets, wire routes and adapters
  theme.py                   # create_theme + set_component_defaults
  domain/                    # entities, value objects, business rules. No I/O, no web imports
    models/
  application/               # use cases. Depends on domain and on ports; returns data, never HTML
    services/
    ports.py                 # Protocols the application needs (repositories, gateways, clock, storage)
  infrastructure/            # adapters that implement ports
    database/                # engine, session, migrations helpers
    repositories/
    security/                # password hashing, tokens, permissions
    services/                # email, PDF, object storage, external APIs
  presentation/              # Faststrap/FastHTML only
    routes/                  # thin handlers: parse request -> call service -> return page or fragment
    components/              # reusable UI: cards/, forms/, feedback/, shared/
    pages/                   # page-level composition (optional when routes are small)
    assets/css/              # custom.css + _brand/_typography/_layout/_surfaces/_interactions (or ./assets at root)
assets/                      # root-level assets if you mount "assets" from the repo root
data/  docs/  scripts/  tests/  screenshots/   # screenshots, data and docs stay out of the deploy bundle
```

**Dependency rule:** `presentation -> application -> domain`. `infrastructure` implements the ports defined in `application` and `domain`. `presentation` never imports `infrastructure` directly; the composition root (`app/main.py`) builds the adapters and hands them to routes. A route handler reads like a sentence: authorize, call a service, return markup.

Keep it consistent:
- Pick **one** home for routes (`presentation/routes/` is recommended) rather than splitting between `app/routes/` and `presentation/routes/`.
- One-off data fixes and patch scripts (`*_patch.py`) belong in `scripts/` or a migration, not loose in a layer root. Middleware belongs in `infrastructure/middleware/` or `presentation/middleware/`.
- Business rules never live in `presentation/`; page-rendering files never open a database connection or call an external service.
- Add `screenshots/` (visual evidence), `scripts/` (checks, builds), `docs/` (decisions, API notes) at the repo root, and list them in `.vercelignore`.

**With a FastAPI backend** (`deployment-and-backends.md`):
- *One process:* add `app/api/v1/` (routers that call `application/services`) beside `presentation/`; `app/main.py` creates `api = FastAPI()`, mounts the UI at `/` last, and exports `app = api`.
- *Split deployments:* two projects, `backend/` (domain, application, infrastructure, api) and `frontend/` (presentation plus `infrastructure/api_client/` implementing the same ports over HTTP). The frontend has no database code.

Keep business logic out of `presentation/`. Keep repositories and external services out of page-rendering files.

### CSS Organization

- For single-file showcases or isolated demos, inline `Style(...)` blocks are acceptable.
- For multi-route or production-style apps, move custom CSS into local asset files and mount them properly with `mount_assets(app, "assets")`.
- Prefer a small production CSS shape such as:
  - `custom.css` as the import hub
  - `_brand.css` for tokens, theme variables, color modes, shadows, radii
  - `_typography.css` for headings, labels, prose, numeric/data text
  - `_layout.css` for shells, sections, grids, sidebars, sticky regions
  - `_surfaces.css` for cards, panels, navs, product/data surfaces
  - `_interactions.css` for hover, focus, transitions, loaders, reduced-motion rules
- Keep Bootstrap utilities for layout/responsiveness and custom CSS for brand identity, surface treatment, image handling, and advanced polish.
- Avoid scattering one-off inline `style=` strings across a codebase when the app is larger than a simple showcase.
- For data/ML/internal tools, CSS can stay minimal, but still centralize shared tokens and repeated surfaces.
- For consumer/product apps, CSS should define a recognizable visual system rather than relying on default Bootstrap alone.

Example `custom.css` hub:

```css
@import url("./_brand.css");
@import url("./_typography.css");
@import url("./_layout.css");
@import url("./_surfaces.css");
@import url("./_interactions.css");
```

See `css-architecture.md` for the recommended production CSS structure.
