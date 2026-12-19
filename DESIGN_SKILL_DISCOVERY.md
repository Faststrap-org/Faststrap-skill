# Faststrap Design Engineering Skill Discovery

**Checkpoint:** 0 — repository discovery
**Date:** 2026-12-19
**Scope:** Read-only analysis of Faststrap App Builder, Faststrap, Emil Kowalski's skills, and UI/UX Pro Max. This document is the only requested discovery deliverable. No implementation files were changed during discovery.

## 1. Repository inventory and evidence boundary

| Role | Discovered repository | Relevant contents |
|---|---|---|
| Primary, to evolve | `C:\Users\Meshell\Desktop\FastHTML\faststrap-app-builder` | `SKILL.md`, `README.md`, `CHANGES.md`, 31 focused references, scripts, examples/assets, and `evals/evals.json` |
| Framework authority | `C:\Users\Meshell\Desktop\FastHTML\Faststrap` | Faststrap Python source, component docs/tests/examples, `src/faststrap/integrations/gsap.py`, and the Faststrap Motion runtime/docs |
| Reference A | `C:\Users\Meshell\Desktop\FastHTML\other-skills\skills-main` | Emil skill collection under `skills/`, including the requested design and motion skills |
| Reference B | `C:\Users\Meshell\Desktop\FastHTML\other-skills\ui-ux-pro-max-skill-main` | UI/UX Pro Max source under `src/ui-ux-pro-max/`, Claude-distributed skill docs/data under `.claude/skills/`, scripts, tests, platform templates, and licensing/provenance material |

Both reference repositories exist. Their downloaded working copies do not expose `.git` directories at the discovered roots, so this inspection cannot establish exact upstream commit IDs or whether they match today's upstream heads. The primary App Builder worktree was already dirty before this discovery: `SKILL.md`, `CHANGES.md`, `evals/evals.json`, multiple references, signature tools, and several untracked files (including the active implementation plan and GSAP additions) were present. Those pre-existing changes were left untouched; attribution of those edits is outside this checkpoint.

## 2. Existing Faststrap App Builder architecture and capability

The skill is already a progressive-disclosure package rather than a single prompt. `SKILL.md` routes among references and gives a compact decision framework. Supporting material covers component APIs/pitfalls/selection, design principles, named style directions, visual patterns/rules, CSS architecture, page archetypes, responsive and mobile patterns, form workflows, HTMX/SSE, feedback states, data visualization, ML/scientific integrity, project structure, deployment, and testing. Examples cover an ML dashboard, a FastAPI/FastHTML hybrid, CSS composition, and GSAP motion.

The current design workflow already asks agents to decide app mode and density, first-viewport needs, interaction model, asset/CSS approach, backend mode, and host state model. It has named directions (Quiet Utility, Enterprise Calm, Editorial Light, Warm Commerce, Technical Dark, Dark Glass), warns against defaulting to dark glass or marketing polish for data tools, and recommends shared tokens across product surfaces. Existing design principles include hierarchy, design tokens, accessibility, forms, UI states, performance/polish, and anti-patterns associated with generic AI interfaces.

The current implementation model is specific and valuable: FastHTML for server-rendered composition; Faststrap primitives; Bootstrap for responsive structure; custom CSS for product identity; HTMX for server-driven behavior; optional JavaScript; GSAP only for richer motion. The skill has real-signature and installed-version checks because Faststrap kwargs can silently render as HTML attributes. Existing verification includes signature checking, route/render smoke checks, browser checks for viewport overflow/console/labels/tab focus, deployment heuristics, CSS bundling, and checker self-tests. Existing evaluation data contains 20 scenarios, including recent mobile, Motion, toast, and agent/offline boundaries.

**Already solved well:** correct Faststrap imports/signature cautions, product-specific modes and directions, core token/CSS guidance, dashboard and ML integrity, responsive Bootstrap/Faststrap patterns, HTMX feedback states, basic accessibility and visual review, and practical code verification. Preserve these and consolidate only where evidence shows duplication or contradictions.

## 3. Faststrap implementation authority and current Motion boundary

The checked-out Faststrap source defines the authoritative API. `src/faststrap/integrations/gsap.py` currently pins GSAP `3.15.1`; defines optional `add_gsap()` and `gsap_assets()` asset registration; has a plugin registry and excluded/deferred entries; and exposes `Gsap`, `GsapReveal`/`Motion`, and advanced declarations/helpers. Advanced types and helpers include `GsapTimeline`, `Step`, `Label`, `NestedTimeline`, and `Scroll`. Source decorators and the generated App Builder API reference indicate mixed maturity, so “Faststrap Motion supports X” must be qualified per helper rather than generalized.

The current App Builder `references/gsap-motion.md` already provides setup, method groups, experimental status, explicit plugin loading, runtime API, CSP/self-hosting, reduced-motion/failure behavior, HTMX lifecycle, and verification limits. It is a strong baseline. Validate every API and lifecycle claim against the current source/runtime/tests at implementation time; do not repeat reference-library claims as Faststrap support without a corresponding source/test anchor. In particular, the downloaded Faststrap tree includes a Motion engineering bundle and audit artifacts. Treat these as design/specification/evidence inputs, not automatically shipped API. The shipped Python integration and runtime are authoritative.

**Value to users:** integration can build on an already verified framework guide, improving design/motion reasoning without creating a competing GSAP abstraction or importing arbitrary vanilla-JS/React lifecycles.

## 4. Emil skill capabilities worth adapting

Inspected the requested skills: `emil-design-eng`, `animate`, `review-animations`, `improve-animations`, `find-animation-opportunities`, `animation-performance`, `animation-vocabulary`, `choreograph`, `interrupt-ui`, `break-ui`, `fix-layout-shift`, and `learn-taste`, plus selected recipes, standards and catalogs. Useful recurring methods are:

- Decide whether motion should exist based on purpose, frequency, user context, and the cost of repetition.
- Give each animation a communication/feedback/spatial-continuity purpose; use restraint for frequent actions and data-heavy screens.
- Choreograph related items, choosing together/stagger/sequence and matching exits to the entering direction/state.
- Prefer interruptible behavior for controls users can trigger rapidly; inspect reversal, repeated activation, and mid-flight state changes.
- Diagnose performance at the rendered property and frame-work level; avoid layout-heavy animation by default and use `will-change` only after evidence.
- Review animation separately from implementation aesthetics, and verify reduced-motion behavior and actual-device/browser limitations.
- Diagnose layout shift by tracing the changing element above/alongside the reported moved element; reserve known image/media/content geometry and inspect font, async-data, state, viewport and animation causes.
- Stress-test interfaces with realistic edge-case data and environments (long text, empty/large collections, narrow containers, zoom, dark mode, RTL and touch).
- Capture repeated user corrections as generalized, explainable design rules rather than blindly preserving one-off preferences.

These methods improve repeated interaction feel, motion restraint, robustness, and review quality. Translate them into concise Faststrap-specific guidance. Do not copy React hooks, Motion/Framer Motion imports, Radix/Sonner/Vaul/Next patterns, React state advice, framework lifecycle assumptions, or browser-support claims without verification. The source contains strong prescriptive heuristics (for example fixed frequency bands, universal duration ceilings, or “only transform/opacity”); retain the decision principle, but qualify numeric rules and exceptions to avoid turning context-dependent guidance into a false Faststrap law.

## 5. UI/UX Pro Max capabilities worth adapting

The main skill at `.claude/skills/ui-ux-pro-max/SKILL.md` describes an intent-routed local search system: product/style/color/typography/UX/chart/landing/icon/GSAP domains, stack-specific advice, whole-system generation, token exports and optional project persistence. Its workflow begins with product, audience/context, style and stack analysis; chooses a small intent-specific query; checks the identity/relevance of results; retries once; and labels fallback guidance when search has no useful match. Its data includes product profiles, style catalogue, palettes, font pairings, UX rules, landing patterns, chart recommendations, icon guidance, animation presets and stack guidance. The search implementation uses local BM25-style matching and resolves data paths relative to `__file__`, making it a useful reference for portable root-aware tools.

The separate design-system skill describes primitive → semantic → component tokens, component state/variant definitions and reusable design-system structure. UI/UX Pro Max also has explicit priorities for accessibility, touch, performance, responsive layout, typography/color, motion, forms, navigation and charts, plus a dedicated source-provenance dataset and per-font license data.

**Value to users:** better product-to-visual-direction fit, more explicit rationale for palettes/type/layout, cohesive shared tokens, useful domain-specific heuristics, and a disciplined way to consult searchable design knowledge rather than selecting styles randomly. Re-express those concepts in Faststrap vocabulary and build around its current component registry and CSS architecture.

## 6. Capabilities already overlapping

| Need | App Builder today | Reference contribution that can improve it |
|---|---|---|
| Product and visual direction | Mode/density decision, named styles, app archetypes | More structured product/audience reasoning; richer choice criteria and output contract |
| Design system | Tokens, CSS partials, `set_component_defaults`, theme-aware Bootstrap roles | Explicit primitive/semantic/component roles; master system plus deliberate page exceptions |
| UX/accessibility | Checklist, feedback/forms, focus, responsive and touch guidance | Better outcome-focused guideline lookup, issue severity/rationale, edge-case stress cases |
| Motion | `fx-animations.md`, detailed verified GSAP guide, current GSAP example | Motion/no-motion decision, choreography, interruption review, quality/performance audit methods |
| Layout stability | Image/asset and loading guidance scattered across design, UX, browser check | Dedicated causal diagnostic and visual review workflow |
| Verification | Automated API, route, deployment, browser checks; visual checklist | More explicit stress scenarios and evaluation rubrics; motion/reduced-motion/live-update checks |
| Design catalogues | Named local style directions and practical patterns | Wider taxonomy and searchable recommendations, but at substantially higher data and maintenance cost |

The primary evolution should add decision quality and review depth. Repeating every checklist as a second reference family would raise token cost and make routing less reliable.

## 7. Overlap and contradiction to resolve

1. **Visual freedom vs named direction:** Pro Max can recommend a broad style family; App Builder currently asks for a named Faststrap direction. Keep the richer search result as an input, then map/reconcile it with a named direction or document a justified custom direction and its tokens. Avoid selecting two unrelated visual languages.
2. **Token architecture:** Pro Max’s three-layer model complements existing CSS tokens. Adapt it to semantic Bootstrap-compatible CSS custom properties and component defaults; do not require Tailwind config, shadcn variables or a compiler.
3. **Animation intensity:** Pro Max’s motion dial/preset search and Emil’s motion restraint are compatible only if motion intensity is treated as an upper bound, not an animation quota. Start from user/product purpose, decide whether/where motion helps, then use the selected intensity to tune justified motion.
4. **Timing/performance absolutes:** Emil and Pro Max include useful defaults, but their strict statements can conflict with varied durations, accessibility needs, plugin behavior, and actual performance. State starting ranges and verify in context.
5. **Framework stack outputs:** UI/UX Pro Max supports many stacks, but has no Faststrap stack catalog. Some entries for `html-tailwind`, React/Next, shadcn, and React animation libraries are not valid implementation direction here. Do not route Faststrap tasks to those instructions.
6. **Animation framework concepts:** Emil examples may use Framer Motion/Motion, CSS, WAAPI or component-library lifecycle hooks. Keep transferable principles; translate implementation to Faststrap’s verified Python declarations, its external runtime, CSS `Fx`, CSS transitions, and explicit application JS only when needed.
7. **Accessibility criteria:** A catalogue statement or a search result is not a substitute for checking a concrete interaction and semantic HTML. Keep source/outcome-specific checks and report automation limits.

## 8. Framework assumptions to exclude or translate

Exclude as requirements: React/Next/Vue/Svelte component syntax and hydration; Tailwind utility/config generation; shadcn/Radix/Framer Motion/Motion packages; JSX hooks/state; Next image/font and route APIs; client-only persistence; assumptions that JavaScript owns rendering or every interface has a client component lifecycle. Do not use generic HTML snippets where they obscure actual FastHTML element construction or Faststrap `cls=`/component signatures.

Translate: stack-agnostic visual reasoning → Faststrap/Bootstrap/CSS roles; component specifications → FastHTML composition and Faststrap variants (or clearly named custom components); dynamic transitions → HTMX request/swap states and application response markup; enter/exit motion → verified GSAP runtime/HTMX lifecycle or CSS; responsive behavior → Bootstrap breakpoints/utilities plus custom media queries where design requires; design-token export → CSS custom properties used by the existing partial structure and theme roles.

## 9. Licensing, attribution and data provenance

Both reference repository root licenses are MIT: Emil Kowalski skills (`skills-main/LICENSE`, copyright 2026 Emil Kowalski) and UI/UX Pro Max (copyright 2024 Next Level Builder). MIT permits redistribution subject to retaining applicable copyright and permission notices, but does not erase separate asset or dataset terms. UI/UX Pro Max includes `data-provenance.json`, `google-font-licenses.json`, and upstream icon data; its `.claude/skills/ui-styling` distribution includes font files with individual OFL notices and Tailwind/shadcn-oriented scripts/references. Do not infer that all data/assets share only the root MIT license. Faststrap Motion itself does not grant GSAP/plugin redistribution rights; the current App Builder reference already points implementers to GSAP licensing and self-hosting constraints.

Recommended handling: write original Faststrap instructions from generalized principles; cite upstream projects and licenses in an attribution/provenance note; avoid copying long verbatim prose. Prefer not to vendor the full UI/UX Pro Max catalog, font binaries, icon payload, or unrelated scripts. If any data/script is retained, inventory the exact files and row/asset provenance, preserve notices, review license applicability, and add a reproducible path test. The small value of raw bulk data may not justify this maintenance and licensing surface.

## 10. Missing capabilities and recommended integration architecture

### Gaps to close

- A repeatable, short product discovery record that connects audience/task/device to a chosen visual strategy.
- A design-system decision artifact with color roles, type/spacing/surface scales, component states, and rules for consistent page-level exceptions.
- A Faststrap-native mapping from intent to actual components, CSS tokens/partials, HTMX states and optional motion, including an API/version verification gate.
- Dedicated motion opportunity/choreography/interruption/performance review criteria rather than only setup/API documentation.
- A targeted layout-shift and edge-case inspection rubric for async/HTMX content, fonts, media, mobile browser geometry and live values.
- A task-oriented evaluation suite broad enough to test distinct product types and architecture boundaries; the current 20 evaluations are strong in API/version knowledge but do not yet constitute the requested 15-scenario design-engineering matrix.
- A documented policy for automated vs browser vs human visual judgment, including what existing scripts cannot prove.

### Recommended architecture for Checkpoint 1 planning

Keep `SKILL.md` as a portable router and retain existing API/implementation references as authority. Organize the new intelligence around a small number of focused references: (1) product-to-direction and design-system workflow; (2) style/color/type and domain selection (integrate with, rather than duplicate, `style-directions.md`, `visual-design-rules.md`, and `css-architecture.md`); (3) interaction/accessibility/responsive stress review; (4) motion decision, choreography, interruption, performance and layout-stability review, linked to `gsap-motion.md`; (5) Faststrap/HTMX translation and verification boundaries. The precise filenames and whether to merge or extend current files belong in Checkpoint 1 after a line-level redundancy map.

Prefer focused, independently authored references over mirroring Emil’s skill-per-task layout. For Pro Max, first evaluate whether a compact curated data slice is useful after inspecting its provenance and search semantics. The lower-maintenance default is to adapt a small number of concepts and sample reasoning patterns into local references; if a search capability is retained, keep only selected data with notices, resolve paths from the script’s installed location, use Python standard library where practical, and provide a no-script fallback. Do not vendor irrelevant framework stacks, packaged fonts, all icon data, or full generated skill distributions. Keep any generated product design system in the consuming application, not in the skill repository.

For verification, extend current checks only where they can reliably establish facts. Reuse `browser_check.py` and existing render/signature tools; consider focused motion/HTMX assertions only where current runtime support and browser setup make them deterministic. Keep visual direction, hierarchy, content fit, animation purpose, and perceived quality as explicit human/agent review items rather than fake pass/fail static checks. Expand evaluation scenarios to cover the user’s requested app archetypes and behavior boundaries, with expected Faststrap choices and observable verification.

### Integration value

This architecture adds decision support before coding and stronger review after coding, while keeping API facts and reusable Faststrap patterns in their existing source-backed locations. That should reduce generic Bootstrap-looking pages, incoherent per-page styling, framework leakage, and decorative/fragile motion without duplicating the project's current verification system.

## Checkpoint 0 status

- **Repositories located:** complete; all three expected repositories and Faststrap are present.
- **Inspection:** main manifests/references/tools/evals, requested Emil skill set and selected supporting materials, UI/UX Pro Max main/design-system instructions, data/search implementation and provenance/license indicators, and Faststrap GSAP source/current skill reference inspected.
- **Changes:** created this discovery document only. No source, scripts, templates, assets, reference skill repos, or Faststrap files were changed during discovery. Pre-existing primary-repository modifications remain as found.
- **Tests/verification:** no tests run; this checkpoint is discovery. Inspection confirmed the evaluation JSON contains 20 current scenarios and the UI/UX Pro Max search/data paths are rooted at the script location. No skill eval harness was run.
- **Remaining:** Checkpoint 1 must map current reference-level redundancy, propose final structure and exact file/data/script changes, compatibility, migration and verification plan. Then stop for review before implementation checkpoints.
- **Completion:** Checkpoint 0 discovery deliverable is complete. The overall skill evolution is not complete.
