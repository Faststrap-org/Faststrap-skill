# Faststrap App Builder — Merged Best-of-Both (2026-11-25)

## Faststrap 0.11.1 skill refresh (2026-12-18)

- Promoted the current API baseline from the 0.11.0a1 prerelease to released Faststrap 0.11.1 after verifying its Git tag, PyPI metadata, published wheel hash, imported version, and module path.
- Regenerated `references/component-api.md` from the published 0.11.1 wheel; retained 0.10.3 as a clearly historical compatibility reference.
- Added `references/gsap-motion.md` for Motion v2 setup, helper groups, plugin-to-helper rules, timelines, runtime lifecycle, reduced motion, CSP, self-hosting, licensing and evidence limits.
- Updated mobile, integration, toast, offline/PWA and agent-discovery references with current signatures/maturity and explicit application-owned behavior boundaries.
- Added eval coverage for Motion, toast dismissal diagnosis, offline UI versus persistence, and agent metadata versus route security.
- Still not verified here: physical-device motion behavior, every plugin workflow, every app-specific HTMX cache/history flow, live deployment assets/CSP, or full upstream GSAP parity.

---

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
- Always confirm the project’s pinned Faststrap version; mobile APIs introduced in 0.10.x are absent from earlier pins that predate those releases.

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

## Design engineering skill evolution (2026-12-19)

- Added a task-scaled design-system workflow that moves from product understanding through visual direction and reusable rules to Faststrap implementation and refinement.
- Added motion and interaction engineering guidance for purpose, choreography, interruption, HTMX DOM changes, reduced motion, performance, and review. Faststrap GSAP API/runtime details remain in `references/gsap-motion.md`; CSS/Fx capabilities remain in `references/fx-animations.md`.
- Strengthened HTMX state, responsive behavior, layout-stability, and verification guidance while keeping app-owned lifecycle behavior distinct from framework support.
- Expanded `evals/evals.json` with cases 21–35 and documented that the repository contains no model runner or automatic grader; these cases require external agent evaluation and evidence-based review.
- Made signature checks report the imported Faststrap version/path and added an optional exact-version gate. The self-test now verifies the 0.10.3 and 0.11.1 API references separately from runtime package capabilities.
- Release preparation is documented in `ATTRIBUTION.md` and `README.md`. Browser, external-agent evaluation, and public release checks remain subject to the limitations recorded in the final assessment.
