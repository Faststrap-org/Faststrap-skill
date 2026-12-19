# Faststrap App Builder (`faststrap-app-builder`)

An Agent Skills package for building, redesigning, and verifying **FastHTML + Faststrap + HTMX** applications, from small experiments to layered production platforms.

The skill follows the portable `SKILL.md` convention and uses relative Markdown references. Client discovery, upload flows, and runtime behavior vary; the client-specific examples below are installation guidance, not a claim that every named client has been tested.

## Design engineering workflow

The skill combines three layers:

| Layer | What it guides | Main entry points |
| --- | --- | --- |
| Design intelligence | Understand users and tasks, choose a suitable direction, and establish reusable visual rules | `SKILL.md`, `references/design-system-workflow.md`, `references/design-principles.md` |
| Motion and interaction intelligence | Decide whether motion helps; design states and transitions; account for HTMX updates, accessibility, and performance | `references/motion-engineering.md`, `references/htmx-recipes.md`, `references/ux-feedback.md` |
| Faststrap implementation intelligence | Translate decisions into verified FastHTML/Faststrap APIs, Bootstrap structure, custom CSS, and server-driven HTMX behavior | `references/component-api.md`, `references/api-pitfalls.md`, `references/css-architecture.md` |

For a new or substantially redesigned interface, follow the product-to-design-system workflow. For a small change, reuse the existing system and inspect only affected states. Treat `SKILL.md` as the router; use `references/reference-index.md` when the needed guide is not obvious. The motion guide covers decisions and review, while `references/gsap-motion.md` and `references/fx-animations.md` describe implementation capabilities.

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
python scripts/check_signatures.py --expected-version 0.11.1 app.py  # replace with the app's pinned version when different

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

For this skill's own Markdown and examples, run `python scripts/check_signatures.py --expected-version 0.11.1 --strict-fences references assets` from the skill repository root. Signature, render, browser, and deployment checks cover different evidence; none proves visual quality or complete accessibility. The browser checker requires Playwright and Chromium. See `references/testing-and-verification.md` for coverage and manual review boundaries.

---

## Repository Contents

```text
faststrap-app-builder/
├── SKILL.md                  # Compact Agent Skills entrypoint and task router
├── CHANGES.md                # Changelog
├── ATTRIBUTION.md            # Consulted sources, licenses, and adaptation boundaries
├── references/               # Focused design, motion, API, HTMX, responsive, and production guides
├── scripts/                  # Signature, render, browser, deployment, CSS, and self-check tools
├── assets/                   # Agent template and starter examples
└── evals/                    # Prompt/rubric cases and evaluation limitations
```

---

## Installation

Install or copy the complete folder as `faststrap-app-builder` in a location recognized by your agent. Codex and Antigravity support project-local `.agents/skills/` directories. Their global locations differ, and Antigravity IDE and CLI use different paths:

```bash
# Codex (project-local)
mkdir -p .agents/skills
git clone https://github.com/Faststrap-org/Faststrap-skill.git .agents/skills/faststrap-app-builder

# Codex (global)
mkdir -p ~/.agents/skills
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.agents/skills/faststrap-app-builder

# Claude Code (global)
mkdir -p ~/.claude/skills
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.claude/skills/faststrap-app-builder

# Antigravity IDE (global; the legacy ~/.gemini/antigravity/skills path is also supported)
mkdir -p ~/.gemini/config/skills
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.gemini/config/skills/faststrap-app-builder

# Antigravity CLI (global)
mkdir -p ~/.gemini/antigravity-cli/skills
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.gemini/antigravity-cli/skills/faststrap-app-builder
```

### File-upload or project-knowledge clients

If a client supports uploading a skill folder or project knowledge, provide `SKILL.md` and the references needed for the task. Whether a client discovers references automatically or needs them attached explicitly depends on that client's features; this repository does not test those client flows.

## Evaluation

`evals/evals.json` contains 35 prompts with expected-behavior rubrics. This repository has no model runner or automatic grader, so JSON validation checks data integrity only. Use the procedure and scoring limitations in `evals/README.md` before comparing skill revisions; do not treat the presence of cases as evidence of improved output.

## Attribution and project license

See [`ATTRIBUTION.md`](ATTRIBUTION.md) for consulted references, license review, and provenance. This checkout has no root project `LICENSE`; public redistribution terms remain for the repository owner to decide.

---

## Related

- [Faststrap](https://github.com/Faststrap-org/Faststrap) — Python-native Bootstrap 5.3 UI components for FastHTML + HTMX.
