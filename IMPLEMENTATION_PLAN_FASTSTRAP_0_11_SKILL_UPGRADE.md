# Implementation Plan: Faststrap App Builder Skill Upgrade

**Status:** Complete; external skill eval and real-browser Motion checks remain unrun
**Scope:** Upgrade `faststrap-app-builder` reference material and its API-checking/eval tooling to describe Faststrap accurately.
**Source of truth:** Faststrap source at a verified release tag, not web prose or an unpinned installed package.
**No Faststrap framework changes are included in this plan.**

## 1. Goal

### Final release target update (2026-12-18)

The source gate was refreshed before implementation. Faststrap `0.11.1` is now the current stable release on PyPI; tag `v0.11.1` resolves to `b95ecf2cf22578e1ad9f02f761de25520ffb6a90`. The published wheel is `faststrap-0.11.1-py3-none-any.whl`, SHA-256 `b2ac3591c4a78882363e512ce26c67cc36be0cc7a5d5e1735a43f166e2870fdf`. It was downloaded from the wheel URL in PyPI JSON, extracted to a temporary isolated import path, and confirmed as version `0.11.1` from that path. The old 0.11.0a1 lane below is retained as the original audit history only; the current skill uses `0.11.1` as stable and `0.10.3` as historical compatibility reference.

Current implementation status: A signature tooling/reference regenerated from the published wheel; B mobile guide refreshed; C dedicated Motion guide written from the `v0.11.1` docs/source; D toast/offline/agent guidance refreshed; E SKILL routing, index, release notes, and evals updated. Final self-tests, strict signature checks, stale-claim scan, and diff checks are still required before marking closed.

Make the skill reliable for creating applications against the currently published stable Faststrap version and the current v0.11 prerelease. Keep stable, prerelease, beta, and experimental APIs distinguishable. Make every signature, behavior statement, example, and maturity label traceable to the corresponding Faststrap source or test.

The work is complete only when the reference generator and checker can be run against a controlled Faststrap install, regenerated API output identifies that install, the known stale statements are removed or made explicitly historical, and mobile/Motion evaluation cases exercise the new material.

## 2. Source and version gate

Do this before editing the skill references:

1. Refresh GitHub tags and PyPI release metadata. Record the exact selected stable release and prerelease, their tag names, commit IDs, and published package versions.
2. Current audit snapshot: local `main` is `1c1fc68452cfe20114916d14135bb0a706186a3e`; remote tag `v0.11.0a1` resolves to source commit `4bf87af29bad6ec58dfc752a5066546023232ec6`. PyPI metadata reported stable `0.10.3` and prerelease `0.11.0a1`. Re-check these facts when implementation begins. If a final v0.11 release has since been published, use that exact tag as the prerelease/stable target as appropriate; do not silently treat the alpha as stable.
3. Create a clean, isolated environment for each target and install the wheel built from its exact tag. Record `faststrap.__version__`, `faststrap.__file__`, wheel filename, source tag, and commit. Do not generate the new reference from the current shared `.venv`: the skill checker currently imports Faststrap `0.10.3`, so its passing result does not validate v0.11 APIs.
4. Keep two explicit support lanes in the skill until the prerelease becomes stable:
   - Stable package: latest confirmed stable release.
   - Prerelease: exact `0.11.x` prerelease tag and its experimental API boundary.
5. If package metadata, tag, wheel version, or imported module path disagree, stop reference generation and resolve that mismatch first. Never label a reference with a version inferred only from the current branch name.

### Audit facts behind this gate

- The current Faststrap changelog records Motion v2 under `[Unreleased]`; the tagged `v0.11.0a1` contains the implementation candidate.
- `src/faststrap/__init__.py` obtains `__version__` from installed distribution metadata. A checkout’s version string therefore depends on the installed distribution; it is not proof that the checked source matches that version.
- Running the skill checker from the existing shared environment reported `faststrap 0.10.3`, `0 problems` in 32 files, 672 calls resolved, 111 fences parsed, and 195 inline calls checked. This result only covers the imported 0.10.3 API and its stated parser coverage; it does not validate v0.11 additions.
- Gemini’s pasted report is a useful issue list, not the authority for version mapping or maturity. The source/tag checks above decide those facts.

## 3. Evidence rules

For each API claim added or changed:

- Link the claim to a Python source definition, export, stability decorator, test, or current public Faststrap documentation page.
- Prefer implementation and tests for behavior. Use the changelog to identify when a feature was introduced, not to infer its current signature.
- Record whether the API is a component, preset, integration helper, browser-runtime API, plugin registry entry, or an application responsibility. Do not call every browser asset an integration or every plugin registry entry a verified feature.
- Derive maturity from the actual `@stable`, `@beta`, and `@experimental` markers for the selected release. Do not carry blanket maturity claims from an older release.
- Do not claim full GSAP API parity. Document only Faststrap’s declared helpers, supported plugin names, runtime behavior, and tested examples.
- Preserve historical version mentions only when visibly dated and marked as historical.

## 4. Workstreams

### Workstream A — Correct and regenerate the API inventory

**Files:**

- `scripts/dump_signatures.py`
- `scripts/check_signatures.py`
- `references/component-api.md`
- Generator/checker tests or fixtures (add if absent)

**Source-backed changes:**

1. Change the signature dump header to identify the exact installed package version and imported module path. Include the target tag/commit as explicit invocation metadata or a generated preamble supplied by the operator; do not invent a source commit from package metadata.
2. Keep component registry output, then add separate sections for public non-registry exports, `faststrap.presets`, `faststrap.integrations`, `faststrap.integrations.three`, `faststrap.integrations.gsap`, and `faststrap.agents`.
3. Include public helpers currently omitted from the manual export list, including `DataTableState`, `datatable_from_query`, and the current public query helpers where exported by the target release.
4. Dump the public methods on the `Gsap` class (and the `Motion` alias if it is present) as `Gsap.method(...)` entries. Dump `GsapTimeline`, `Step`, `Label`, `NestedTimeline`, `Scroll`, `GsapPreset`, and `MotionPreset` only if present in the selected target. Preserve signature defaults and distinguish class/type documentation from callable signatures.
5. Correct the generator’s fixed sentence that says no Markdown or map integration exists in 0.10.1. The source exports `Markdown`, `Math`, `Mermaid`, and `MapView` as Faststrap components; describe their classification accurately instead of treating “not an optional integration” as “not shipped.”
6. Extend the signature checker’s callable catalog to include the agent module, Three.js module, and public `Gsap` methods. Add AST support for the exact call forms used in examples (for example `Gsap.on_scroll(...)`) without treating ordinary HTML attributes as Faststrap parameters.
7. Keep and expose the checker’s coverage limitations. Add fixtures proving that it detects an invalid Faststrap method call and resolves a valid nested GSAP method and agent helper.
8. Regenerate `references/component-api.md` using the isolated install from Workstream 0. Its header must match the recorded version and its output must contain the expected v0.11 exports only when generated from the v0.11 target.

**Acceptance evidence:**

- Generator tests cover version/module provenance and each new export category.
- Checker self-tests cover valid and invalid `Gsap.*`, `faststrap.agents.*`, and Three.js calls.
- Generated reference header, wheel metadata, import path, and chosen source tag are recorded together and agree.
- A fresh run of the updated checker against the updated skill references reports its version and coverage; a zero count is not presented as proof outside that coverage.

### Workstream B — Publish an accurate mobile-wave reference

**Files:**

- `references/mobile-data-patterns.md`
- `references/api-baseline.md`
- `references/component-api.md`
- `references/reference-index.md`
- `SKILL.md`

**Source-backed changes:**

1. Replace the old “verified on 0.10.1” statement with the exact release/tag used for verification. Separate earlier mobile foundations from later refinements and additions using release notes only after confirming each feature against source at the corresponding tag.
2. Preserve and verify the existing guidance on `MobileAppShell`, safe areas, collections, `DataTable` mobile modes, chips, segmented controls, and snackbars. Add the later `MobileAppShell(breakpoint=..., content_id=...)` behavior and `DataTable(mobile_sortable=...)` only with current source signatures and behavior.
3. Add focused examples and limits for:
   - `MobileFilterSheet`: button plus Bootstrap `Sheet`/offcanvas, active-count rendering, and the fact that filter application/state remains application/server work.
   - `TouchTarget`: wrapper sizing, minimum accepted size, and its scope as a hit-area helper rather than proof of full accessibility.
   - `ResponsiveVisibility`: Bootstrap breakpoint display wrapper, accepted `show_on`/`hide_on`/`display` values, and mutual-exclusion validation.
4. Document `DataTableState` parsing/validation and `datatable_from_query` from their current signatures. Explain the boundary: the helper does not replace authorization, database policy, application-specific filtering, or allow-listed sort policy. Only describe SQLAlchemy/SQLModel support that is present in the selected source and tests.
5. Verify maturity per component from the target’s registry metadata/source decorators. Do not blanket-label all mobile APIs beta or stable.
6. Update the mobile eval to request and check a mobile filter sheet, a 44px touch-target use, responsive visibility, shell breakpoint/content ID, query-preserving sorting/filtering, and at least one narrow viewport. Keep the eval grounded in APIs available in the target stable/prerelease lane.

**Source anchors to verify during implementation:**

- `src/faststrap/components/layout/mobile_app_shell.py`
- `src/faststrap/components/navigation/mobile_filter_sheet.py`
- `src/faststrap/components/layout/touch_target.py`
- `src/faststrap/components/layout/responsive_visibility.py`
- `src/faststrap/components/display/data_table.py`
- `CHANGELOG.md` release sections for 0.10.1, 0.10.2, and 0.10.3
- Corresponding component and browser tests

**Acceptance evidence:**

- Each mobile example’s keywords and imports resolve against the target install.
- Each behavior statement is backed by implementation/test evidence; app-owned route behavior is labeled as app-owned.
- No current mobile guide says verified on 0.10.1 after the target version has moved forward.
- The mobile eval’s rubric checks behavior and accessibility constraints without requiring a component to provide behavior it does not own.

### Workstream C — Replace the stale GSAP reference with Motion v2 guidance

**Files:**

- `references/integrations.md` (or split to `references/gsap-motion.md` and link it from `integrations.md`)
- `references/component-api.md`
- `references/reference-index.md`
- `SKILL.md`
- GSAP-specific examples/evals

**Source-backed content required:**

1. Record GSAP `3.15.1` only for the selected Motion target. Document exact `add_gsap()` / `gsap_assets()` parameters from source, including plugin selection, `asset_base`, static URL, defer/init behavior, and repeated-call warn/merge semantics.
2. Retain the seven actual presets and document the `Gsap.attrs()` options verified from signature/source: `method`, `vars`, `to_vars`, `keyframes`, `repeat`, `yoyo`, `mobile`, `timeline_id`, and `trigger`; document valid trigger and mobile-mode values from the constants in `gsap.py`.
3. Document public helpers by capability group, using source signatures and appropriate short examples:
   - presets/configuration and browser triggers;
   - ScrollTrigger helpers and `Scroll` options;
   - first-class timelines (`GsapTimeline`, `Step`, `Label`, `NestedTimeline`) and control events;
   - text/splitting and SVG/path helpers;
   - FLIP, Draggable, Observer, magnetic/quick setter, and interaction helpers;
   - custom effects and custom ease.
4. Add an exact helper-to-plugin matrix from source constants and docs. Distinguish a plugin that can be loaded from a helper whose workflow is verified. Document rejected/deferred plugins and the extra `InertiaPlugin` requirement for inertia-enabled dragging only if still present in the selected source.
5. Document the external browser runtime API by reading `static/js/faststrap-gsap.js`; include every public method present there (including `utils()` and `defaults()` if still exported), its arguments/return behavior, lifecycle cleanup, selectors/scoping, and custom-effect cleanup.
6. Explain HTMX 2/4, replacement/append/OOB/history behavior using the actual bridge/runtime and browser tests. State untested boundaries explicitly; do not infer all history-cache or browser-device behavior from generic lifecycle coverage.
7. Explain progressive enhancement and failure behavior: server-rendered content remains available; reduced-motion and missing-plugin/runtime paths reveal content; animation is not the sole carrier of information. Include CSP/self-hosting and third-party license references, but avoid claims that Faststrap bundles GSAP or grants plugin rights.
8. Mark Motion as optional/experimental according to the target docs and decorators. Do not imply full GSAP parity or that every listed plugin/helper has equal maturity.
9. Link the current Motion docs and runnable demos, with the right evidence boundary. The changelog describes 14 motion demos and three flagship apps; verify each path and current count from the selected tag before writing the number into skill content.

**Acceptance evidence:**

- Every documented Python symbol exists in the selected target’s exports and the checker resolves every example.
- Every plugin name is checked against the target’s plugin registry; exclusions/deferred status match source.
- Browser API names and lifecycle statements are checked against JavaScript source and corresponding tests.
- At least one eval requires a timeline and a plugin-backed scroll effect; it must also require a visible reduced-motion/no-JavaScript fallback and avoid describing Faststrap as a complete GSAP wrapper.
- At least one browser-backed example/eval checks a supported HTMX swap lifecycle. It must not claim device or assistive-technology coverage that was not run.

### Workstream D — Close 0.10.3 feedback, offline, agent, and discovery gaps

**Files:**

- `references/ux-feedback.md`
- `references/reference-index.md`
- `references/api-baseline.md`
- `references/registry-and-discovery.md`
- `SKILL.md`
- `references/component-api.md`

**Source-backed changes:**

1. Add the `Toast(dismissible=...)`, `ModernToast(dedupe_key=..., show_progress=...)`, and `toast_response(..., modern=True)` signatures and behavior from source. State which runtime/assets are needed for each family and distinguish `SimpleToast` from closable Bootstrap/Modern toasts.
2. Add a concise `faststrap.agents` reference for `AgentManifest`, `agent_action`, `build_agent_manifest`, `export_form_schema`, `export_table_schema`, and `mount_agent_manifest`. Explain exactly what the helpers discover/export and what remains the application’s responsibility; do not imply autonomous or secure action execution is provided by the manifest.
3. Add or link practical guidance for `OfflineBanner`, `PendingChangesList`, `SyncQueueBadge`, and `SyncStatusIndicator`. State that UI primitives do not implement a durable sync queue or persistence layer unless source proves otherwise.
4. Surface newer document/workflow helpers (`Sidebar`, `PdfViewer`/`PdfEmbed`, `ResourceList`, `CopyButton`, `DiffViewer`, `BulkActionBar`) in the appropriate feature index or references, preserving source-backed limits and beta status.
5. Correct `data-viz-and-tables.md` where it calls `ConfusionMatrix` unshipped. Keep `LiveChart`/`ROCCurve` marked unshipped only if they remain absent in the selected target’s public API/source.
6. Remove stale version wording from `api-pitfalls.md` only after checking each “unpatched” claim against the target. If a behavior is historical, name its affected version and current fix instead of leaving a present-tense warning.

**Acceptance evidence:**

- Updated examples import from the actual namespace (`faststrap`, `faststrap.presets`, or `faststrap.agents`) confirmed by source.
- Feedback signatures match inspected implementations and generated output.
- Agent/offline docs clearly separate rendering/discovery helpers from app-owned persistence, authorization, and execution behavior.
- Every “shipped”/“unshipped” statement in this scope is checked against exports and source at the target tag.

### Workstream E — Refresh discoverability and skill evaluations

**Files:**

- `SKILL.md`
- `references/reference-index.md`
- `evals/evals.json`
- `CHANGES.md`
- `assets/AGENTS.template.md` where it repeats obsolete API/version claims

**Changes:**

1. Update the skill’s opening baseline to a compact stable/prerelease version policy. Route Mobile Wave, DataTable state, GSAP Motion, feedback, and agent tasks to their dedicated updated references.
2. Keep the skill’s decision/design/deployment guidance intact unless a specific stale Faststrap API claim is found. Avoid bloating the main skill with every signature; use progressive disclosure.
3. Add eval scenarios for GSAP Motion, mobile refinements, modern toast response behavior, and agent discovery. Make requirements conditional on the selected installed version and require the skill to check that version first.
4. Inspect existing eval cases for stale assumptions (for example, the old mobile minimum version) and update the expectation to match the verified release and API availability.
5. Add an entry to `CHANGES.md` identifying the target Faststrap version(s), newly covered API areas, tool changes, and known verification limits.

**Acceptance evidence:**

- JSON parses and each eval exercises an observable behavior rather than only requesting API names.
- `SKILL.md` routes each new task type to the right reference.
- No eval asks the assistant to use an API absent from its stated target version.

## 5. Final verification sequence

Run from clean target-specific environments and record the exact commands/output:

1. **Version/source identity:** Verify tag, commit, built artifact filename, installed metadata version, and imported module path agree.
2. **Reference generation:** Generate component/helper signatures from stable and prerelease environments separately. Review the diff; ensure version headers and callables match each environment.
3. **Stale-claim scan:** Search the entire skill tree for `0.10.1`, `0.10.2`, `0.10.3`, `3.12.5`, “unshipped”, “planned”, and obsolete API names. Every remaining hit must be correct, version-scoped, and intentionally historical.
4. **Signature validation:** Run the updated checker with strict code-fence parsing over all skill `references/`, `assets/`, and Python examples against each selected version. Record coverage counts and explicitly list unsupported parser forms.
5. **Tool self-tests:** Run `scripts/selftest.py` and tests for signature dumping, nested helper resolution, and version/source provenance.
6. **Example validation:** Run signature checks and smoke rendering for copied mobile, toast, agent, and Motion examples in their target environments. For Motion examples requiring browser assets/plugins, verify exact file setup and keep unavailable-network behavior/fallback explicit.
7. **Evaluation review:** Validate `evals/evals.json` syntax and review every scenario against the target version and source. Run the skill eval suite if the harness is available; do not claim eval success if only JSON validation was performed.
8. **Documentation consistency:** Confirm all links resolve within the skill or to current source docs, all API maturity statements match metadata, and examples use exact current signatures.
9. **Read-only boundary:** Do not modify Faststrap source, publish a skill package, or alter a release tag as part of this skill-only upgrade.

## 6. Definition of done

- [x] Current stable and historical compatibility targets are named with verified package version, tag, commit, and artifact.
- [x] `component-api.md` is regenerated from the published 0.11.1 wheel with unambiguous provenance; the 0.10.3 compatibility reference remains historical.
- [x] The dump/check tools cover public components, relevant top-level helpers, presets, GSAP/Three integrations, and `faststrap.agents` within documented limits.
- [x] Mobile documentation covers the earlier wave and later refinements/additions with exact signatures and verified maturity.
- [x] GSAP guidance covers Motion helpers, plugin/runtime setup, limits, CSP/reduced-motion behavior, and examples without claiming full GSAP parity.
- [x] Feedback, agent, offline, and shipped/unshipped statements are source-accurate.
- [x] Stale present-tense version claims and contradictions are removed or explicitly historical.
- [x] The eval set covers Mobile, Motion, toast dismissal, and agent/offline boundaries.
- [x] Generator/checker self-tests, strict reference checks, and the Motion example smoke render pass, with coverage limits reported.
- [x] No Faststrap framework files or release tags were changed.

## 6.1 Implementation progress

### Workstream A - complete

- Stable source: tag `v0.10.3`, commit `d34854c2129452cba61a77ceb7e811dbd7ba04ab`; locally built wheel `faststrap-0.10.3-py3-none-any.whl`, SHA-256 `1339be359bb809a92efc7f9acb050339fb5cff51532823098348775dbba590ed`.
- Prerelease source: GitHub tag `v0.11.0a1`, commit `4bf87af29bad6ec58dfc752a5066546023232ec6`; source-built wheel `faststrap-0.11.0a1-py3-none-any.whl`, SHA-256 `05cf197fb6f6432a445d4d184204d7c5d4c699104e3f77f11e729d3f25aeea2e`. The PyPI release entry has no downloadable files; this is not represented as a PyPI package upload.
- References: `references/component-api-stable-0.10.3.md` and `references/component-api.md`; each records its installed version, module path, source tag/commit, artifact filename, and SHA-256.
- Tools: `dump_signatures.py` now inventories non-registry exports, presets, integrations, Three, agents, and public Gsap/Motion methods. `check_signatures.py` resolves these nested calls and flags unknown calls in the covered namespaces.
- Verification: `scripts/selftest.py` passed on both targets (20 checks on 0.10.3; 22 checks on 0.11.0a1). Strict signature checks passed on both targets: 0 findings in 36 files. Coverage was 1058/1066 calls resolved, 111 code fences, 539 inline calls, and 4700 prose lines; dynamic splats remain partly checked.
- Scope: no Faststrap source or release tag was changed.

### Workstream B - complete

- Updated `references/mobile-data-patterns.md` with the v0.10.0 foundations, v0.10.1 mobile sorting/shell refinements, and v0.10.3 `MobileFilterSheet`/`TouchTarget`/`ResponsiveVisibility`/DataTable query-state additions. Added exact API limits, Bootstrap JS requirements for an explicit `add_bootstrap` component list, app-owned filter/query behavior, and safe server-side query guidance.
- Checked `__faststrap_stability__` on both installed target wheels. `MobileAppShell`, `SafeArea`, `MobileToolbar`, `StickyActionBar`, `ListItem`, `ListView`, `GridList`, `CollectionView`, `ViewToggle`, `DataTable`, `Chip`, `ChipGroup`, `SegmentedControl`, `Snackbar`, `MobileFilterSheet`, `TouchTarget`, and `ResponsiveVisibility` report `beta` on both. `DataTableState` and `datatable_from_query` have no component stability marker.
- Replaced the stale 0.10.1 API baseline with the stable/prerelease target table, commit/artifact provenance, current source links, release installability boundary, and verification instructions. Updated the reference index for both signature files and the Three.js integration.
- Updated mobile eval 17 for version-aware usage, filter sheet/JS behavior, shell breakpoint/content ID, DataTableState allow-lists, 44px targets, responsive visibility, and narrow-viewport/query-state checks.
- Verification: strict signature checks passed on both targets (0 findings in 36 files; after these edits 117 code fences parsed and 538 inline calls checked). A mobile smoke render of the filter sheet, shell, target, visibility wrapper, query state, and duck-typed DataTable query passed on both targets. `evals/evals.json` parsed as JSON; the external skill-eval harness was not run.

### Final release refresh and remaining workstreams - complete

- **Release provenance:** PyPI JSON reports `0.11.1`; tag `v0.11.1` resolves to `b95ecf2cf22578e1ad9f02f761de25520ffb6a90`. Downloaded published wheel SHA-256 matches PyPI: `b2ac3591c4a78882363e512ce26c67cc36be0cc7a5d5e1735a43f166e2870fdf`. Import verification returned Faststrap `0.11.1` from the isolated extracted wheel path.
- **A refreshed:** `references/component-api.md` regenerated from that exact published wheel and provenance. The older `0.10.3` signature inventory is retained as compatibility reference. `dump_signatures.py` example now names `v0.11.1`.
- **B refreshed:** mobile guide now labels `0.11.1` current stable, preserves 0.10.x feature history, and records verified beta markers on 0.11.1. Query/state limits and Bootstrap JS boundary remain explicit.
- **C complete:** added `references/gsap-motion.md` from `v0.11.1` user docs/source: setup, helper groups, explicit plugin map, serialized options, timeline controls, runtime API/HTMX lifecycle, reduced-motion/fail-safe behavior, CSP/self-hosting/licensing and evidence limits. Updated integration routing and added `assets/examples/gsap_motion.py`.
- **D complete:** corrected the ConfusionMatrix/LogViewer shipped claim; clarified Toast/SimpleToast/ModernToast dismissal and runtime differences; documented offline UI versus app-owned durable queue behavior; documented `faststrap.agents` metadata versus security/execution behavior.
- **E complete:** updated SKILL.md baseline/routing, API baseline, reference index, changelog, and evals 17-20 (mobile, Motion, toast dismissal, and offline/agent boundaries).
- **Verification:** `scripts/selftest.py` passed (22 broken patterns caught, correct code clean). Strict signature check passed on Faststrap 0.11.1: 0 problems in 38 files; coverage was 1088 calls resolved (358 dynamic splats only partly checked), 118 code fences, 539 inline calls, 4815 prose lines. `scripts/smoke_render.py assets.examples.gsap_motion:app` returned HTTP 200 and 0 problems. `evals/evals.json` parsed as JSON and `git diff --check` passed. External skill-eval harness and real-browser/plugin behavior were not run.

## 7. Audit references

Faststrap source/docs inspected for this plan:

- `src/faststrap/__init__.py`, `src/faststrap/integrations/__init__.py`
- `src/faststrap/integrations/gsap.py`, `src/faststrap/static/js/faststrap-gsap.js`, `src/faststrap/static/js/faststrap-htmx.js`
- `src/faststrap/components/display/data_table.py`
- `src/faststrap/components/navigation/mobile_filter_sheet.py`
- `src/faststrap/components/layout/mobile_app_shell.py`, `touch_target.py`, `responsive_visibility.py`
- `src/faststrap/components/feedback/toast.py`, `modern_toast.py`; `src/faststrap/presets/responses.py`
- `src/faststrap/agents/__init__.py`, `src/faststrap/agents/core.py`
- `CHANGELOG.md`, `docs/integrations/gsap/`, matching tests and examples

Skill files inspected for this plan:

- `SKILL.md`, `CHANGES.md`, `references/api-baseline.md`, `component-api.md`, `integrations.md`, `mobile-data-patterns.md`, `data-viz-and-tables.md`, `api-pitfalls.md`, `ux-feedback.md`, `registry-and-discovery.md`, `reference-index.md`
- `scripts/dump_signatures.py`, `scripts/check_signatures.py`, `scripts/selftest.py`, `evals/evals.json`
