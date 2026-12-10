# Faststrap App Builder — Merged Best-of-Both (2026-11-25)

This is a deliberate merge of the GPT-corrected skill (`faststrap-app-builder-corrected`) and the Claude-corrected skill (`faststrap-app-builder-2`), plus targeted gap-closing work.

## Sources

- **Claude version** used as the primary base (stronger ML scientific integrity, verification tooling with `browser_check.py` + `selftest.py`, design-principles depth, routing precision).
- **GPT version** contributed cleaner API-baseline language, solid style-directions framing, production/testing references, and several API-correctness fixes.

## What was improved / closed

### Decision quality
- Added an explicit **Decision Framework** (5 questions) that must be answered before code generation.
- Strengthened Mode → Direction → Reference workflow.

### Design systems
- Kept and lightly tightened Claude’s `design-principles.md`.
- Added an **Enforceable accessibility & quality gate** checklist so “Done means” is auditable.
- Preserved GPT’s clear named style directions (Quiet Utility, Enterprise Calm, Editorial Light, Warm Commerce, Technical Dark, Dark Glass).

### Data / ML excellence
- New dedicated `references/dense-dashboard-checklist.md` — positive rules for professional dense dashboards (layout, tables, charts, filters, states, numbers, a11y).
- Retained and surfaced Claude’s `ml-scientific-integrity.md`.
- Explicit mobile presentation decision for `DataTable`.

### Agent reliability
- New `references/registry-and-discovery.md` teaching use of `list_components`, `find_components`, `get_component`, stability markers.
- Hard rules expanded with the most common silent-failure modes (kwargs becoming HTML attributes, Row/Col parameter ownership, FormGroup order, etc.).

### Verification
- Full Claude tooling set (`check_signatures.py`, `smoke_render.py`, `browser_check.py`, `selftest.py`, `dump_signatures.py`).
- Clear coverage language: “0 problems” only means within the checker’s coverage.

### Structure
- SKILL.md kept short and decision-oriented (~120 lines).
- Progressive disclosure via the routing table.
- All critical references present and cross-linked.

## Remaining known limits

- Visual polish for elite consumer work still depends on the quality of the chosen style direction + the model’s execution of `visual-patterns.md` / `css-architecture.md`.
- The signature checker cannot see every dynamic `**kwargs` path or pure visual issues (contrast, spacing rhythm). Browser checks and the enforceable checklists close most of that gap.
- Always confirm the project’s pinned Faststrap version; 0.10.1 mobile APIs are not present in older pins.

## How to use

1. Place the skill folder where your agent expects skills.
2. Prefer this merged version over the previous Claude or GPT packages.
3. For any new screen, force the Decision Framework first.
4. Run the verify loop before claiming the work is done.


## Backend modes, hosting state, structure and CSS delivery (2026-11-25, follow-up)

Added after checking the merged skill against the maintainer's real project layouts and deployment habits.

- **Already covered by the merge:** CSS partials (`_brand/_typography/_layout/_surfaces/_interactions` + `custom.css` hub) and a layered Tier 3 layout.
- **Gaps closed**
  - `references/deployment-and-backends.md`: full-stack vs FastAPI+FastHTML in one process vs split deployments (backend-for-frontend with httpx), stateless vs stateful hosts, current Vercel entrypoint, size, body and duration limits (cited), stateless rules, decision guide, pre-deploy checklist.
  - Tested facts: FastHTML mounted in FastAPI works at `/` (API routes first, mount last) and **breaks under a prefix** (`/static`, `href` and `hx-get` are root-absolute and 404 under `/admin`); sessions persist through the mount; `base_dir=` makes `mount_assets` independent of the working directory; a UI server can call a FastAPI app in-process (`httpx.ASGITransport`) or remotely (`API_URL`) with one switch.
  - `assets/examples/hybrid/main.py`: tested single-file pattern for the above.
  - `project-structure.md` Tier 3 now matches the two real projects: adds the `application/` use-case layer and `ports.py`, infrastructure subpackages (`database`, `repositories`, `security`, `services`), the dependency rule, one-home-for-routes, where patch scripts and middleware go, and the FastAPI one-process and split variants.
  - `css-architecture.md`: `@import` chains are a development convenience; `scripts/build_css.py` inlines them into one production file.
  - `scripts/check_deploy.py` (heuristic AST lint): missing `secret_key`, module-level state mutated by handlers, local disk writes, threads/`create_task`, FastHTML mounted at a prefix. `# stateless-ok: reason` suppresses an intentional case. `selftest.py` now covers it (20 patterns).
  - SKILL.md: two new decision questions (backend mode, host state), hard rule 11, routing rows, verify-loop and done-means entries; `AGENTS.template.md` updated; evals restored (they were missing from the merge) and extended to 16, including FastAPI pairing, Vercel deployment and layered restructure.
- **Small fixes:** the ML example now sets `secret_key` and marks its in-memory job dict as a demo.
- **Not verified:** a real Vercel deployment of a FastHTML app (entrypoint detection, whether `/assets` is promoted to the CDN) was not run; Vercel limits are quoted from docs read in Nov 2026 and should be re-checked; `check_deploy.py` is a heuristic and misses state hidden behind classes or imports.
