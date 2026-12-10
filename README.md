# Faststrap App Builder (`faststrap-app-builder`)

An agent skill (`SKILL.md` + 31 focused references + automated verification scripts + starter templates) for building, redesigning, and shipping **FastHTML + Faststrap + HTMX** web applications—from single-file data experiments to layered production platforms with FastAPI backends.

Works with **Claude (Claude Code / Claude AI)**, **Grok AI**, **Antigravity**, **Codex**, **Cursor**, **Gemini CLI**, and any agent that supports the `SKILL.md` specification.

---

## Who This Skill Is For

### 1. Frontend & Full-Stack Developers
- **Deliberate visual craft** via named style directions (*Enterprise Calm*, *Editorial Light*, *Warm Commerce*, *Technical Dark*, *Dark Glass*, and *Quiet Utility*) instead of generic default Bootstrap.
- **Zero-JS-first UI + HTMX**: `add_bootstrap()`, `mount_assets()`, responsive `Row`/`Col` grids, `Stack`/`Cluster`, `MobileAppShell`/`SafeArea`/`MobileToolbar`, modals, drawers, forms, auth flows, and SSE/polling recipes (`faststrap.presets`).
- **Production CSS architecture**: Modular partials (`_brand.css`, `_typography.css`, `_layout.css`, `_surfaces.css`, `_interactions.css`) compiled into a single production file with `scripts/build_css.py`.
- **FastAPI + FastHTML patterns**: Full-stack FastHTML, FastAPI + FastHTML mounted in one process (API routes + FastHTML at `/`), or split backend-for-frontend (BFF) deployments (`assets/examples/hybrid/main.py`).

### 2. ML Engineers & Developers
- **5 ML Dashboard Archetypes** (`references/ml-dashboard-archetypes.md` & `assets/examples/ml_dashboard.py`):
  1. Model evaluation, metrics & confusion matrices
  2. Experiment trackers & run comparison tables
  3. Dataset explorers & profilers
  4. Inference demos with file uploads
  5. Training & batch job progress monitors (HTMX polling / SSE)
- **ML Scientific Integrity** (`references/ml-scientific-integrity.md`): Enforces provenance, train/test leakage checks, baseline comparisons, operating thresholds, class-imbalance awareness, calibration, uncertainty, and drift visibility.

### 3. Data Scientists
- **Quiet Utility by default**: Keeps data tools calm, dense, and scannable without forcing marketing gradients or heavy motion onto analytical screens (`references/dense-dashboard-checklist.md`).
- **Data-viz & table ergonomics** (`references/data-viz-and-tables.md`): Labeled axes and units, tabular numerals, consistent precision, server-side `DataTable` pagination/filtering, explicit mobile presentation (`mobile_mode`), and Chart.js integration rules.

---

## Project Structure by Project Size

The skill enforces **right-sized architecture** (`references/project-structure.md`)—never over-engineering a quick prototype and never dumping a multi-domain platform into one giant file:

| Tier | Best For | Layout |
| --- | --- | --- |
| **Tier 1: Tiny Demo / Experiment** | Quick concepts, isolated component demos, notebook-style data tools | `app.py` + optional `assets/css/custom.css` (inline `Style(...)` allowed) |
| **Tier 2: Medium Multi-Page App** | Small stores, portals, SaaS MVPs, focused dashboards | `app.py`, `components.py`, `data.py`, `state.py`, `routes/` (`home.py`, `listing.py`, `detail.py`, `api.py`), `assets/css/custom.css` |
| **Tier 3: Production / Admin / Data Platform** | Admin back offices, CRUD systems, ML platforms, apps with auth/DB/uploads/PDFs | Thin `main.py` + 4-layer `app/`: `domain/` → `application/` (`services/`, `ports.py`) → `infrastructure/` (`database/`, `repositories/`, `security/`, `services/`) → `presentation/` (`routes/`, `components/`, `pages/`, `assets/css/`) + `config.py` |

Tier 3 also includes ready-to-follow **one-process FastAPI + FastHTML** and **split backend/frontend** layouts, plus **stateless (Vercel/serverless) vs. stateful (VM/container)** deployment guidance (`references/deployment-and-backends.md`).

---

## Built-in Verification Loop & Tooling

Instead of guessing whether generated Faststrap code is valid, the skill ships an automated verification suite in `scripts/`:

```bash
# 1. Catch silent **kwargs typos, Row/Col mixups, and FormGroup arg order bugs
python scripts/check_signatures.py app.py

# 2. Render every GET route and verify hx_target IDs and /assets links
python scripts/smoke_render.py app:app

# 3. Check responsive overflow (375 / 768 / 1280 px), console errors, labels & tab focus (Playwright)
python scripts/browser_check.py app:app

# 4. Lint for stateless/Vercel pitfalls (missing secret_key, mutable globals, disk writes, prefix mounts)
python scripts/check_deploy.py app/ main.py

# 5. Bundle CSS partials (@import) into one production stylesheet
python scripts/build_css.py assets/css/custom.css assets/css/app.css

# Regenerate reference signatures from your installed Faststrap version
python scripts/dump_signatures.py
```

`scripts/selftest.py` verifies that the checkers continue catching known API and deployment mistakes.

---

## Repository Contents

```text
faststrap-app-builder/
├── SKILL.md                  # Decision framework, 12 hard rules, style routing & verify loop
├── CHANGES.md                # Changelog and design notes
├── references/               # 31 focused guides (APIs, pitfalls, ML, HTMX, CSS, architecture, deploy)
├── scripts/                  # check_signatures, smoke_render, browser_check, check_deploy, build_css, selftest
├── assets/                   # AGENTS.template.md + hybrid FastAPI & ML dashboard starter examples
└── evals/                    # Skill evaluation scenarios (evals.json)
```

---

## Installation

Clone this repository into your AI assistant's skills directory as `faststrap-app-builder` (or upload/attach the folder / `SKILL.md` in Claude or Grok AI):

```bash
# Claude Code (global)
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.claude/skills/faststrap-app-builder

# Antigravity (global)
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.gemini/antigravity/skills/faststrap-app-builder

# Codex / Project-local (any SKILL.md-compatible agent)
git clone https://github.com/Faststrap-org/Faststrap-skill.git .agent/skills/faststrap-app-builder
```

### Using with Claude AI / Grok AI
- **Claude AI (Projects / Skills)**: Upload the `faststrap-app-builder` skill zip/folder in Claude Settings → Capabilities / Skills, or add `SKILL.md` + needed `references/` files to your Claude Project knowledge.
- **Grok AI**: Upload or attach `SKILL.md` (and relevant `references/` guides for your task) to your Grok workspace/session instructions so Grok follows Faststrap's component signatures, project-tier structure, and verification rules.

---

## Related

- [Faststrap](https://github.com/Faststrap-org/Faststrap) — Python-native Bootstrap 5.3 UI components for FastHTML + HTMX.
