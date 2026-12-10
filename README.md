# Faststrap App Builder Skill

Public Agent Skill (`SKILL.md` + references + verification scripts + starter examples) for building production-ready **FastHTML + Faststrap + HTMX** web applications, dashboards, ML/data tools, and SaaS interfaces.

## What's Inside

- `SKILL.md` — Core workflow, decision framework, Faststrap API rules, style directions, and verification loop.
- `references/` — Focused guides for component APIs, common pitfalls, ML dashboards, HTMX/SSE recipes, deployment (serverless vs. stateful), and production architecture.
- `scripts/` — Automated verification tools:
  - `check_signatures.py` — Validates Faststrap component signatures and `FormGroup` / `Row` / `Col` usage.
  - `smoke_render.py` — Renders GET routes and checks HTMX targets and asset links.
  - `browser_check.py` — Playwright responsive overflow, console error, and accessibility checks.
  - `check_deploy.py` — Checks for common serverless/stateful deployment pitfalls.
  - `build_css.py` — Bundles CSS partials for production.
- `assets/` — Starter templates and example apps.

## Installation

Clone this repository into your agent's skills directory as `faststrap-app-builder`:

```bash
# Antigravity (global)
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.gemini/antigravity/skills/faststrap-app-builder

# Claude Code (global)
git clone https://github.com/Faststrap-org/Faststrap-skill.git ~/.claude/skills/faststrap-app-builder

# Project-local (any compatible agent)
git clone https://github.com/Faststrap-org/Faststrap-skill.git .agent/skills/faststrap-app-builder
```

## Related

- [Faststrap](https://github.com/Faststrap-org/Faststrap) — Python-native Bootstrap 5.3 UI components for FastHTML + HTMX.
