# Faststrap Design Engineering Skill — Implementation Blueprint

**Status:** Checkpoint 1 architecture finalized; implementation not started
**Date:** 2026-12-19
**Scope:** Evolve the existing Faststrap App Builder in place. This blueprint does not authorize edits to `SKILL.md`, references, scripts, templates, examples, or evaluation data before Checkpoint 2.

## 1. Executive decision

Retain the portable Agent Skills entrypoint, Faststrap API authority, task-oriented references, verification scripts, and examples. Add two focused references: `references/design-system-workflow.md` for product-to-system decisions and `references/motion-engineering.md` for motion judgement and review. Extend existing references where their subject fits. Add `ATTRIBUTION.md` for provenance. Keep the current evaluation JSON schema and append 15 design-engineering cases after the reference architecture is implemented.

**Do not vendor a searchable UI/UX Pro Max catalogue or its search engine in the first release.** Distill useful reasoning methods into Faststrap-native Markdown, route through `SKILL.md` and `reference-index.md`, and retain a no-script workflow. Revisit a curated search prototype only if expanded evaluations show repeated retrieval gaps static guidance cannot close.

The skill will maintain three distinct intelligence layers:

1. **Design intelligence:** product context, visual direction, reusable design system.
2. **Motion and interaction intelligence:** interaction states, HTMX behavior, motion judgement and review.
3. **Faststrap implementation intelligence:** source-verified APIs and implementation/verification methods.

## 2. Reconciliation of Checkpoint 0 reports

### Agreements

Both the Codex discovery and Gemini assessment found substantial Faststrap-specific material already exists: design principles, six named style directions, token/CSS guidance, responsive rules, dashboard and ML references, UX feedback, HTMX recipes, API inventory, GSAP/CSS motion guides, and verification scripts. Both identify gaps in product-to-system reasoning, reusable multi-page consistency, motion choreography/review, dynamic-content stress cases, and evaluation breadth. Both recommend retaining existing scripts and avoiding a wholesale copy of UI/UX Pro Max.

### Differences resolved

| Question | Gemini assessment | Codex discovery / additional inspection | Decision |
|---|---|---|---|
| New visual references | Proposed workflow, domain/visual craft and stress-test references | Found substantial overlap with `design-principles.md`, `style-directions.md`, `visual-design-rules.md` and `testing-and-verification.md` | Add one system-workflow reference; extend existing visual/testing references rather than create three overlapping files. |
| Motion references | Proposed `motion-engineering.md` plus lifecycle additions | Separated principles from Faststrap GSAP API and CSS `Fx` | Add `motion-engineering.md`; keep `gsap-motion.md` as API/runtime authority and `fx-animations.md` as CSS capability guidance. |
| Search data | Recommended static, distilled references; offered small searchable option | Found useful catalogue breadth but substantial implementation/data/provenance surface | Use static Faststrap-authored guidance initially; set an evaluation-based revisit gate. |
| Stress testing | Suggested a separate stress-test reference | Existing `testing-and-verification.md` has visual review/evidence boundaries; `browser_check.py` covers objective checks | Extend existing checklist/verifier only where deterministic generic behavior can be tested. |
| Self-test failure | Reported `dump_signatures.py: missing expected output: datatable_from_query(` | Reproduced under Python importing Faststrap 0.10.2, where helper is absent; current 0.11.1 inventory/source exports it | Version/environment mismatch plus unconditional version-specific assertion. Dumper reflects the installed package. Correct in verification checkpoint, not here. |

### Deferred verification

- Downloaded reference directories exposed no Git metadata, so exact upstream revisions are unknown. Do not call them current upstream snapshots without refreshing and recording revisions.
- Verify Faststrap APIs against exact `v0.11.1` (or a deliberately selected newer stable target), not just local `main`.
- Inspect the Motion runtime/tests before documenting lifecycle methods, HTMX event coverage, cleanup, or reduced-motion behavior.
- No physical-device, assistive-technology, production CSP or full app-specific HTMX-history assessment was established during discovery.

## 3. Current repository state and preservation boundary

At Checkpoint 1 start, `git status --short` showed pre-existing modified tracked files:

- `CHANGES.md`, `SKILL.md`, `evals/evals.json`
- `references/api-baseline.md`, `api-pitfalls.md`, `component-api.md`, `component-selection.md`, `data-viz-and-tables.md`, `deployment-and-backends.md`, `fasthtml-integration.md`, `integrations.md`, `mobile-data-patterns.md`, `realtime-charts.md`, `reference-index.md`, `registry-and-discovery.md`, `ux-feedback.md`
- `scripts/check_signatures.py`, `scripts/dump_signatures.py`, `scripts/selftest.py`

Pre-existing untracked files:

- `DESIGN_SKILL_DISCOVERY.md`
- `IMPLEMENTATION_PLAN_FASTSTRAP_0_11_SKILL_UPGRADE.md`
- `assets/examples/gsap_motion.py`
- `references/component-api-stable-0.10.3.md`
- `references/gsap-motion.md`

The tracked diff describes a Faststrap 0.11.1 refresh: versioned API snapshots, Mobile Wave/query-state updates, Motion reference/example, registry/agent/offline/toast notes, signature-tool changes, and four evaluations. Git flags the API reference diff as binary because of encoding/line-ending changes; current files identify 0.11.1 and 0.10.3 respectively. No existing edits or artifacts may be reset, reverted, cleaned or overwritten. Keep the older implementation plan as historical scope/evidence; this blueprint does not replace it.

## 4. Final skill architecture

### A. Design intelligence

1. Understand product, audience, core task, content, interaction frequency and device.
2. Choose a visual direction that responds to those constraints.
3. Establish reusable primitive decisions, semantic roles, component variants/states and cross-page consistency.
4. Translate the system into theme-aware Bootstrap variables, Faststrap tokens, actual components and CSS partials.
5. Define page-level variation that preserves identity while allowing different density/surfaces (for example public marketing and signed-in analytics).

### B. Motion and interaction intelligence

1. Decide whether motion helps and whether its frequency/latency is appropriate.
2. Define feedback and states: loading, empty, error, success, disabled and interrupted.
3. Choreograph motion only when it clarifies hierarchy, spatial relation, state change or storytelling.
4. Choose CSS `Fx`, custom CSS or optional Faststrap GSAP helpers based on need and verified capability.
5. Account for HTMX fragments, repeated requests, DOM replacement, focus, scroll and lifecycle only as supported by current source/tests.
6. Review reduced motion, performance, content visibility, layout stability and repeated/interrupted use.

### C. Faststrap implementation intelligence

1. Check installed Faststrap version and import path.
2. Verify signatures and maturity against the installed package and source-backed references.
3. Compose server-rendered FastHTML with Faststrap; use Bootstrap for responsive structure and custom CSS for deliberate identity.
4. Use HTMX for server-driven interactions and design server responses for states.
5. Keep JavaScript optional/scoped; use Faststrap Motion only where appropriate and verified.
6. Reuse render, signature, browser and deployment checks; distinguish static, browser and visual-judgement evidence.

## 5. Final reference structure and migration map

### New references

| File | Responsibility | Why new |
|---|---|---|
| `references/design-system-workflow.md` | Product discovery → direction → token/role system → component states → Faststrap mapping → shared master system/page exceptions → refinement | Current design process is compressed; explicit multi-page reasoning and Faststrap translation need one home. |
| `references/motion-engineering.md` | Whether to animate, purpose/frequency, choreography, interruption, performance, reduced motion and motion-related layout risk | Design/review decisions are distinct from GSAP signatures and CSS effect recipes. |
| `ATTRIBUTION.md` | Consulted sources, licenses, adaptation and non-vendoring policy | Records provenance without copying third-party catalogues or substantial prose. |

### Existing references to retain

| Existing files | Retained role |
|---|---|
| `component-api.md`, `api-baseline.md`, `api-pitfalls.md`, `component-selection.md`, `registry-and-discovery.md` | Versioned signatures, source policy, failure modes, selection and discovery. |
| `design-principles.md`, `style-directions.md`, `visual-design-rules.md`, `visual-patterns.md`, `css-architecture.md` | Visual hierarchy, named directions, token rules, examples and CSS organization. |
| `page-archetypes.md`, `dense-dashboard-checklist.md`, `data-viz-and-tables.md`, `ml-dashboard-archetypes.md`, `ml-scientific-integrity.md`, `ml-jobs-and-uploads.md` | Product-domain structure and data integrity. |
| `responsive-layout.md`, `mobile-data-patterns.md`, `form-workflow.md`, `ux-feedback.md` | Responsive/mobile patterns, forms and user-facing states. |
| `htmx-recipes.md`, `realtime-charts.md` | Server-rendered interactions, swaps, SSE/polling and dynamic content. |
| `fx-animations.md`, `gsap-motion.md`, `integrations.md` | CSS effects, verified Faststrap Motion, other integrations (GSAP routes to its guide). |
| `testing-and-verification.md` and current scripts | Verification workflow, evidence boundaries and objective checks. |
| `project-structure.md`, `production-architecture.md`, `deployment-and-backends.md`, `fasthtml-integration.md`, `troubleshooting.md` | App architecture, deployment and framework boundaries. |

### Existing references to extend

- **`SKILL.md`:** Remain a compact portable router. Add a short pre-code design workflow and links to new references. Preserve API/version rules, named directions, verify loop and framework identity.
- **`design-principles.md`:** Clarify discovery, states and accessibility review; route system creation to `design-system-workflow.md`.
- **`style-directions.md`:** Explain direction selection from product context and justified custom directions. Keep six directions as starting points, not universal templates.
- **`visual-design-rules.md`:** Strengthen type, color roles, hierarchy and surface guidance without copying a large catalogue.
- **`css-architecture.md`:** Define semantic/component token ownership consistent with Bootstrap theme handling and CSS partials; no Tailwind or new build dependency.
- **`fx-animations.md`:** Keep as CSS/Faststrap effect reference; route motion judgement/reduced motion to the new guide.
- **`gsap-motion.md`:** Keep as 0.11.1 API/runtime authority; validate symbols, maturity, plugins and lifecycle against tagged source, JavaScript and tests. Do not duplicate motion principles.
- **`htmx-recipes.md` / `ux-feedback.md`:** Clarify state transitions, request feedback, focus and app-owned behavior. Include only lifecycle claims established by source/tests.
- **`testing-and-verification.md`:** Become the single verification/evidence router. Point visual criteria to design principles and motion criteria to motion engineering. Add checks only where the harness supports them.
- **`reference-index.md`:** Register new references and route tasks without duplicating `SKILL.md`.
- **`README.md`, `CHANGES.md`, `assets/AGENTS.template.md`:** Update only in final documentation checkpoint.

### Consolidation decisions

- Decline `domain-and-visual-craft.md`: product archetypes, styles, visual rules and examples exist in current direction/rule/domain references. Cross-link and fill focused gaps.
- Decline `ui-review-and-stress-test.md`: `testing-and-verification.md` already owns verification and a visual checklist.
- Keep `design-principles.md` as the canonical general design/accessibility gate. `testing-and-verification.md` explains evidence and limits rather than repeating the gate.
- Keep `integrations.md` concise for Chart.js/Three.js and route GSAP to `gsap-motion.md`.
- Keep `fx-animations.md`, `motion-engineering.md` and `gsap-motion.md` distinct: CSS capabilities, motion design/review, verified GSAP implementation.

## 6. Search catalogue decision

UI/UX Pro Max describes searchable style, palette, typography, UX, chart, icon, landing, GSAP and stack catalogues. Its Python search uses standard library and resolves data relative to its script, a useful portability property. But its search core and design-system generator form a larger subsystem; the repo also has packaged skill/platform assets, detailed provenance, per-font license metadata and stack guidance that does not map to Faststrap. It has no Faststrap/Bootstrap-specific stack. App Builder already has six named directions, chart/ML patterns, responsive rules, UX guidance and CSS-token architecture.

| Option | Value | Cost/risks | Decision |
|---|---|---|---|
| Static distilled Markdown | Strong for reasoning, accessibility, responsive and domain constraints; easy to route and inspect. | Fewer style/type alternatives if guidance is too narrow; lowest maintenance and no script/data/install burden. | Use initially; improve authored example variety. |
| Curated local search | Could diversify style, palette/type recommendations and domain-specific records. | Requires curation, freshness, relevance tests and contradiction management; copied rows need provenance; font/icon assets have separate terms. | Not justified without observed eval failure. |
| Hybrid | Static guidance for principles/implementation, search for candidate variety. | Best theoretical coverage but most data/code burden; risk agents treat matches as answers. | Defer until evaluations show a concrete gap. |

Use original Faststrap-specific decision matrices and examples. Do not copy Pro Max CSVs, search code, fonts, icons or unrelated stacks. Revisit only if at least three independent design evaluations show repeated homogeneity or relevant-option failure despite sound product reasoning. A future proposal should use cleared/original records, root-aware paths, stdlib, bounded transparent results, no network/writes by default, manual fallback, provenance tests, and file-level license review for assets.

## 7. Faststrap, CSS, GSAP and HTMX integration rules

- `component-api.md` from the chosen installed/tagged release is signature authority; `gsap-motion.md` documents verified behavior/maturity. Design prose cannot override either.
- FastHTML components construct server-rendered elements. Map design tokens to semantic CSS properties and verified Faststrap/Bootstrap parameters, not React providers, Tailwind config, client component state or JSX.
- Bootstrap provides responsive structure; custom CSS provides identity. Preserve partials and `scripts/build_css.py`. Avoid per-component raw colors and unverified token-prefix assumptions.
- HTMX states are server output. Define request/loading, success, empty/error outcomes as relevant; preserve native form behavior, stable target IDs and keyboard/focus context. App-specific swap/history behavior remains an application verification responsibility.
- Prefer CSS/Faststrap `Fx` when sufficient. GSAP is opt-in. Check helper maturity and explicit plugin setup. Essential content remains usable if JavaScript/CDN/plugin loading fails.
- Before documenting browser lifecycle methods, inspect `static/js/faststrap-gsap.js` at the pinned release and corresponding tests. Do not infer cleanup or claim all HTMX events are covered from method names.
- Motion intensity is an upper bound, not an animation quota. Frequency/timing/easing are contextual starting points. Verify exceptions in a real browser.
- Test `prefers-reduced-motion` behavior; a CSS snippet alone is not proof. Keep content usable without JavaScript.
- Diagnose layout stability by cause; distinguish layout changes, transforms, expected expansion and late HTMX insertion. A CLS score does not capture all user-visible movement.

## 8. Cross-agent compatibility and installation

- Preserve standard Agent Skills frontmatter and relative links. Do not depend on Claude-only directories, Gemini/Antigravity tools, Codex features or Cursor rules.
- Keep the core toolchain to existing Python scripts. Do not require Node, network, model APIs, global install, data download or fixed working directory for skill resources.
- If scripts gain bundled data, resolve it from the script location. Commands targeting an app should state the project-root working directory.
- Make Playwright/Chromium needs explicit and allow manual fallback. Report checks as not run when tooling is unavailable.
- Keep examples portable and free of machine-specific paths. Preserve existing installation modes unless requirements change (not expected).

## 9. Licensing and provenance

- Both reference repositories have MIT root licenses. Preserve applicable notices if copying code or substantial text; prefer original summaries of principles.
- UI/UX Pro Max root MIT does not resolve individual font/icon terms. Its provenance file, per-font license metadata, font/OFL notices and upstream icon data require file-level review before redistribution.
- Do not bundle catalogues or assets in this implementation. Add ATTRIBUTION.md with consulted projects, license links, Faststrap-specific adaptations and a clear statement that no upstream code/data/assets are bundled.
- GSAP/plugin rights are separate from the reference repository licenses. Preserve the current GSAP guide licensing and deployment caveats.

## 10. Verification and evaluation architecture

### Existing checks and evidence boundaries

Reuse check_signatures.py, smoke_render.py, browser_check.py, check_deploy.py, build_css.py and selftest.py. Current browser_check.py covers GET routes at 375/768/1280, overflow, console/page errors, own-origin failed requests, image alt, labeled controls, duplicate IDs, small-target warnings and first-Tab visibility. It does not prove visual quality, contrast, screen-reader behavior, authenticated flows or all HTMX/CDN behavior.

Extend only checks with generic objective criteria. Candidate opt-in work: reduced-motion browser context, stronger focus progression, configurable routes/viewports, and app-owned Playwright examples for HTMX swaps/interruption. Do not use a generic CLS score as a proxy for layout stability or screenshots as proof of aesthetic quality. Human/agent review should judge task clarity, product fit, hierarchy, token coherence, state completeness, motion purpose and content integrity.

### Baseline failure: datatable_from_query

**Reproduction:** python scripts/selftest.py from the App Builder repo.
**Environment:** faststrap.__version__ is 0.10.2, imported from the global Python 3.14 site-packages directory.
**Observed:** dump_signatures.py reports missing expected output: datatable_from_query(.

Evidence:

1. In this environment, the Faststrap package does not export datatable_from_query. The dumper lists datatable_export_params and datatable_query_params but correctly does not invent an absent helper.
2. The checked-out Faststrap v0.11.1 exports/source and App Builder’s generated 0.11.1 API reference include datatable_from_query. The 0.10.3 compatibility inventory also contains it; the machine’s 0.10.2 package is older than both audited targets.
3. The dumper inventories the imported installed package. The current uncommitted self-test unconditionally requires an API absent from the actual environment.

**Conclusion:** The failure is real, but it is not evidence of a Faststrap 0.11.1 API defect, a general dumper omission, or a mismatch in the 0.11.1 reference. It is a version/environment mismatch and a version-unaware assertion in the current uncommitted selftest.py. Gemini’s failure report is accurate; its “unmodified repository” description is inaccurate because the self-test change is already in the dirty worktree. Correct this in scripts/selftest.py or test invocation policy during Checkpoint 5, not in Faststrap source or design references.

**Checkpoint 5 options:** Run the self-test in an explicitly supported target exporting the helper, or make the helper assertion conditional on version/API availability while separately testing the stable target. Prefer an explicit 0.11.1/0.10.3 matrix if both are promised; do not treat machine-installed 0.10.2 as the current skill target. No correction is made in this checkpoint.

### Evaluation compatibility and 15-case design

Preserve root keys skill_name and evals and case fields integer id, prompt and expected_behavior. Append IDs 21–35. Keep labeled checks for context, reasoning, Faststrap implementation, interaction, responsive design, accessibility, verification and common failure modes inside each expected_behavior list.

| ID / scenario | Request and product context | Expected reasoning, Faststrap approach and interaction | Responsive/accessibility/verification | Failure modes |
|---|---|---|---|---|
| 21. Premium SaaS marketing | Landing site for workflow SaaS sold to small finance teams; desktop discovery and mobile conversion. | Identify buyer/task/trust; choose direction/tokens; compose FastHTML/Faststrap sections; real nav/pricing/FAQ/CTA routes. | Mobile CTA order; keyboard, contrast, image size/alt, reduced motion; signatures, render and browser widths. | Generic gradients/cards, fake proof, unexplained direction, dead CTA, decorative motion. |
| 22. Agency portfolio | Professional studio portfolio with case studies, services and enquiry route. | Editorial hierarchy and project story first; Faststrap navigation/forms, custom composition and working detail/contact links. | Phone reflow; semantics, focus, image crop/alt and form feedback. | Repeated equal cards, fake clients, desktop-only layout, missing assets. |
| 23. Ecommerce storefront | Specialty shop catalogue/detail/cart. | Trust/product imagery; semantic price/action roles; server owns cart, availability and totals; HTMX updates. | Responsive products/filter/CTA; labeled controls and announced errors; test add/remove/empty cart. | Fabricated stock/discounts, client-only totals, hover-only controls, no empty/error states. |
| 24. Analytics dashboard | Weekly sales/revenue/exceptions operations view. | Scan order, date scope, comparisons and actionability; real table/chart, units and server-rendered filters. | Narrow data presentation; keyboard controls, text summary, color-independent status; test empty/error/filter/sort. | Marketing hero, unlabeled chart, fake precision, Div table, missing denominator/time scope. |
| 25. Scientific/ML dashboard | Compare imbalanced-classifier evaluation, thresholds and uncertainty. | Start from scientific question/provenance; distinguish splits, baselines and metric averaging; use ML integrity refs. | Dense but legible mobile/tablet; text chart summary, non-color labels; verify units/missing data. | Synthetic data represented as real, missing denominator, misleading aggregate, random chart. |
| 26. Educational platform | Adult-learning lesson, examples, progress and short quiz. | Prioritize comprehension, reading order, progress meaning; Faststrap form/components and server-owned assessment. | Long-form mobile; headings/captions/alt, keyboard quiz and actionable feedback; test persistence/errors. | Dashboard-first hierarchy, color-only progress, unclear errors or fake progress. |
| 27. Mobile-first app | Outdoor field checklist on phones with intermittent connectivity and desktop review. | Phone-first action model; verify Mobile API version; distinguish status UI from app-owned queue persistence. | Safe areas/sticky actions/targets/glare contrast; verify desktop and network/error behavior. | Claiming OfflineBanner persists, doubled safe area, obscured content, desktop shell squeezed down. |
| 28. Editorial/content site | Publication with article index/detail, authors, dates and related work. | Reading type/measure/content hierarchy; shared editorial system across routes. | Long title, images and large/narrow widths; heading order, focus, dimensions/captions. | Overwide prose, arbitrary grids, missing semantic metadata, invented imagery. |
| 29. Product storytelling | Four-chapter physical-product story with images/comparison. | Separate narrative from controls; motion only to clarify spatial/process relations; choose CSS/GSAP after API check. | Mobile reading order/no pinned trap; complete no-JS/reduced-motion story; keyboard comparison alternative. | Required animated text, over-pinning, forced smooth scroll, hidden content on CDN failure. |
| 30. HTMX-heavy app | Inventory workbench with live search, inline status, pagination and periodic updates. | Define server responses/states; preserve filters/sort/page/stable IDs; note app permission/idempotency boundaries. | Responsive semantic table/list; focus and live status; browser-test actual swap/OOB/repeated updates. | React lifecycle assumptions, swap drops state, duplicate IDs, no loading/errors, unsafe optimism. |
| 31. GSAP landing page | Campaign page with one scroll reveal and short section sequence. | Motion purpose/frequency; verify setup/plugin/helper maturity; native scroll and scoped motion. | Complete without JS, reduced motion and keyboard; browser timeline/plugin/console/layout checks. | Full GSAP parity claim, autoplay throughout, invisible initial content, assumed plugin auto-load. |
| 32. Existing redesign | Improve crowded support console without changing routes/business behavior. | Inspect existing code/tokens; identify workflow/hierarchy defects; preserve behavior and scope. | Existing/target widths and modes; compare screenshots, smoke routes and signatures. | Rewrite from scratch, break HTMX contracts, generic copy, needless API changes. |
| 33. Accessibility/reduced-motion correction | Form/errors/notifications lose focus, are not announced and force motion. | Diagnose semantics/focus/announcements; preserve non-motion cues; fix with FastHTML/Faststrap patterns. | Keyboard and screen-reader-informed review; reduced motion; browser plus manual AT evidence and gaps. | Global animation kill as sole fix, lost focus, color-only errors, claiming automated proof. |
| 34. Animation performance audit | Stutter in card grid and frequently refreshed metric panel. | Inventory purpose/frequency; profile and remove low-value motion; use verified scoped cleanup only. | Mobile/reduced motion; repeated HTMX refresh leak checks; browser performance/console/device coverage. | Premature will-change, animate every value, assume GPU is fast, global cleanup, React profiler advice. |
| 35. Multi-page shared system | Public landing, signed-in workspace and dense reports in one product. | Define shared semantic tokens/type/states/variants; vary surface/density by task; master rules govern exceptions. | Verify routes and widths/modes; focus and cross-page consistency. | Independent token systems, identical layouts for different tasks, inconsistent states, no route-wide review. |

## 11. Capability-to-artifact mapping

| Capability | Primary reference | Supporting references/tools | Evaluations |
|---|---|---|---|
| Product/user/task/device understanding | New design-system-workflow.md | SKILL.md, page-archetypes.md | 21–29, 32, 35 |
| Direction/domain fit | style-directions.md | visual-design-rules.md, domain guides | 21–29, 35 |
| Color/type/spacing/surfaces/tokens | New design-system-workflow.md | visual-design-rules.md, css-architecture.md | 21–29, 35 |
| Faststrap API correctness | component-api.md, api-pitfalls.md | component-selection.md, registry-and-discovery.md, check_signatures.py | All, especially 23–27, 30–32, 35 |
| CSS-only animation | fx-animations.md | New motion-engineering.md | 21, 22, 29, 31, 33, 34 |
| Purpose/choreography/interruption/performance | New motion-engineering.md | design-principles.md, testing-and-verification.md | 29, 31, 33, 34 |
| Faststrap GSAP API/runtime | gsap-motion.md | component-api.md, tagged source/runtime/tests | 29, 31, 34 |
| HTMX state/dynamic content | htmx-recipes.md | ux-feedback.md, gsap-motion.md, realtime-charts.md | 23, 27, 30, 32 |
| Forms and feedback | form-workflow.md, ux-feedback.md | design-principles.md | 23, 26, 27, 30, 33 |
| Responsive/mobile | responsive-layout.md, mobile-data-patterns.md | browser_check.py | All; especially 23–31, 35 |
| Analytics/scientific integrity | data-viz-and-tables.md and ML refs | dense-dashboard-checklist.md, browser_check.py | 24, 25 |
| Stress review/visual refinement | testing-and-verification.md | design-principles.md, motion ref, browser_check.py | All; especially 28–35 |
| API/route/render/deploy verification | testing-and-verification.md | Existing signature/render/browser/deploy/selftest scripts | Most, scoped by task |
| Provenance | New ATTRIBUTION.md | Exact license/provenance files (reference only) | Release review |

## 12. Migration and backward compatibility

- Keep SKILL.md frontmatter and activation purpose; update routing and concise workflow only.
- Keep current reference paths and imports stable. New files supplement; do not rename authorities.
- Preserve eval root schema and IDs 1–20; append IDs 21–35.
- Keep script CLI defaults stable. Add opt-in switches only for documented objective evidence.
- Treat the 0.11.1 API refresh as a separate pre-existing change set; do not fold unrelated API fixes into design intelligence.
- No bundled fonts/icons, dependencies, network lookups, local paths or generated app files are required.

## 13. Ordered implementation checkpoints

1. **Checkpoint 0 — discovery:** Complete. DESIGN_SKILL_DISCOVERY.md created; no implementation changes.
2. **Checkpoint 1 — architecture:** Complete with this blueprint. Stop for owner review before Checkpoint 2.
3. **Checkpoint 2 — core design intelligence:** Add design-system-workflow.md; extend design principles, style directions, visual rules and CSS architecture; route through SKILL.md and index. Check signatures; no search catalogue.
4. **Checkpoint 3 — motion intelligence:** Add motion-engineering.md; link CSS Fx and GSAP references. Verify API/lifecycle claims against tagged source, JS runtime and tests.
5. **Checkpoint 4 — interaction/framework integration:** Clarify HTMX state/focus/dynamic-content boundaries in current HTMX/feedback/testing references; add responsive/layout-stability review with static/browser/manual limits.
6. **Checkpoint 5 — verification/evaluations:** Correct the version-aware datatable_from_query self-test contract; run tooling in explicit target environments; append evals 21–35; execute available checks/eval harness and report results. Extend browser tooling only with deterministic criteria.
7. **Checkpoint 6 — documentation/release preparation:** Add ATTRIBUTION.md; update README, changes, reference index and agent template as needed; verify links/examples/metadata/install assumptions and final diff. Do not publish, push or tag.

Each implementation checkpoint ends with an evidence-based report and stops at its boundary. Files existing is not completion evidence.

## 14. Risks and dependencies

| Risk | Mitigation |
|---|---|
| Dirty 0.11.1 refresh mistaken for new work or overwritten | Track status; edit only scoped files; inspect diffs; never reset/clean. |
| More references but generic outputs | Evals require reasoning plus Faststrap choices and observable behavior; human review scores product fit/coherence. |
| Framework leakage | Require FastHTML/Faststrap/Bootstrap/HTMX in rubrics; reject React/Tailwind/shadcn as requirements. |
| Motion rules become dogma | Keep purpose/frequency/context; avoid universal thresholds and “always animate transform” mandates. |
| GSAP claims exceed runtime | Pin version; inspect Python, JS and tests; qualify maturity/plugin/HTMX coverage. |
| Search catalogue becomes stale/noisy | Defer behind evaluation gate. |
| Root MIT mistaken for all-asset license | Bundle no data/assets; review nested terms if scope changes. |
| Self-test fails in machine environment | Version-aware Checkpoint 5 contract; current Python installs 0.10.2. |
| Browser checks create false confidence | State coverage; use app-owned Playwright and manual visual/assistive review as needed. |
| Portability assumed rather than checked | Standard frontmatter, relative links, stdlib and explicit cwd; smoke installation in final checkpoint. |

## 15. Checkpoint 1 completion record

- **Architecture:** finalized as design intelligence + motion/interaction intelligence + Faststrap implementation intelligence.
- **Reference structure:** two new focused references; existing docs retained/extended by topic; duplicate visual/stress-test documents declined.
- **Catalogue:** static Faststrap-native guidance selected; search deferred behind evaluation gate.
- **Verification failure:** independently reproduced; environment is Faststrap 0.10.2 while helper exists in audited 0.10.3/0.11.1 inventories. Root cause is version-unaware assertion/environment mismatch; no code changed.
- **Worktree:** pre-existing modifications/artifacts preserved. This blueprint is the only file created in Checkpoint 1.
- **Tests:** no tests added/edited. One existing python scripts/selftest.py was run because diagnosis was requested; it failed as described. No other checks run.
- **Checkpoint 1 status:** complete. Stop here for review before Checkpoint 2.
