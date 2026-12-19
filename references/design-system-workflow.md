# Design system workflow

Use this workflow to turn a product request into a coherent Faststrap interface. Scale the work to the change: a small component fix needs a brief check of its role and states, a new screen needs a compact set of design decisions, and a new or substantially redesigned multi-page product needs a reusable system. Do not create a design specification for a one-line change.

## 1. Understand the product

Before choosing a look, extract what is already known from the request, routes, models, copy, and existing interface. Ask only for missing details that would change the design or behavior.

- **Audience and context:** who uses this, where, and with what constraints?
- **Job and journey:** what is the main task, and what should the user do before and after this screen?
- **Content and evidence:** prose, records, metrics, media, forms, or live updates? What must remain accurate and visible?
- **Frequency and risk:** occasional discovery, repeated operations, or a consequential decision?
- **Interactions:** navigation, filtering, editing, submission, review, or monitoring? Which states can occur?
- **Devices and environment:** phone, tablet, desktop, touch, keyboard, narrow viewport, or intermittent connection?

Write the smallest useful brief. For a small change, this can be one sentence in working notes; for multiple routes, record the product brief and decisions in the application repository if the project already has a suitable design document.

## 2. Choose a visual direction with a reason

Select a direction that supports the product's task, audience, content, and frequency. Use `style-directions.md` as a set of starting points, not a mandatory template. Name the direction and one or two defining choices, and connect them to a product need.

Examples: a scientific dashboard needs legible evidence, clear units, and efficient comparison; a premium portfolio needs strong editorial type, image composition, and narrative pacing; a finance workflow needs calm surfaces, precise amounts, and predictable actions; a lesson needs a readable sequence, examples, and useful progress; a storefront needs product confidence, clear prices, and an easy path to purchase. These products may share accessible controls and color roles without sharing the same page composition.

Decide hierarchy before decoration: what must be noticed first, what is the primary action, and what can wait or be disclosed? Do not add a hero, card grid, gradient, or dark mode unless it helps the product's content or task.

## 3. Define a reusable system at the right size

For a single small change, reuse the established system. For a new screen, state its type, hierarchy, layout, and state treatment. For a multi-page product, define shared rules once and identify any justified page-level variation.

Establish only the decisions the product needs:

1. **Color roles:** page/background, surface/raised surface, primary text, supporting text, border, action/accent, and semantic success/warning/danger/info.
2. **Typography roles:** display or page title, section heading, body, label/help, and numeric/code roles when needed. Choose a readable scale, line-height, measure, and a small number of families/weights.
3. **Space and shape:** a repeatable spacing rhythm, control/card/shell radii, and an intentional elevation/border strategy.
4. **Component language:** variants and shared treatment for navigation, buttons, fields, cards/panels, tables, status, and feedback.
5. **Behavioral states:** default, focus, hover where relevant, pressed/selected, disabled, loading, empty, success, and error. Include partial or stale data states when the product can produce them.
6. **Responsive rules:** what reflows, changes order, scrolls, collapses, or becomes a different presentation at narrow widths.

Treat these as roles and decisions, not a requirement to create a large token file. A few reused Bootstrap utilities may be enough for a small page; a multi-route product benefits from semantic CSS variables and shared component classes.

### Shared rules and page variation

Keep brand identity, semantic color meaning, type roles, spacing rhythm, focus treatment, control behavior, and common component variants consistent across routes. Let each route choose a composition and density appropriate to its task. A public landing page can use an editorial hero while the signed-in workspace uses a compact navigation shell and a report uses a dense table; they can still share the same action color, typography roles, radii, and feedback language.

Add a page-specific override only when content, task, or device needs justify it. Scope it to a semantic page or component class, and record the reason for multi-page systems. Do not fork a whole palette or redefine shared component behavior to solve one local layout problem.

## 4. Translate decisions into Faststrap

Use FastHTML and Faststrap for server-rendered elements and components, Bootstrap 5.3 for grid/utilities and theme-aware foundations, and application CSS for the product's visual identity. Verify component signatures in `component-api.md` or the installed package before using unfamiliar properties; see `api-pitfalls.md` and `registry-and-discovery.md`.

Faststrap 0.11.1's `create_theme` accepts named Bootstrap colors and recognized Faststrap theme tokens. Its other extra keys become Bootstrap variables. For app-owned values such as a brand-specific surface or page spacing, use semantic variables in the existing CSS partial architecture rather than assuming every custom name is a framework token. Keep adaptive body, border, and text roles compatible with the selected `mode`.

Example: centralize the palette at app startup, then define local brand and surface tokens in `_brand.css` and consume them from semantic classes. This uses the documented `add_bootstrap` and `create_theme` APIs; confirm the installed baseline for the target project.

```python
from fasthtml.common import FastHTML
from faststrap import add_bootstrap, create_theme

app = FastHTML()
theme = create_theme(primary="#1d4ed8", secondary="#475569")
add_bootstrap(app, theme=theme, mode="auto")
```

```css
/* assets/css/_brand.css */
:root {
  --app-accent-soft: #eaf1ff;
  --app-content-max: 72rem;
  --app-radius-panel: 0.75rem;
}

[data-bs-theme="dark"] {
  --app-accent-soft: #172742;
}

.app-panel {
  border-radius: var(--app-radius-panel);
  background: var(--bs-body-bg);
  border: 1px solid var(--bs-border-color);
}
```

Place repeated application tokens and classes in `_brand.css`, `_typography.css`, `_layout.css`, `_surfaces.css`, or `_interactions.css` according to `css-architecture.md`; import them through `custom.css` and use the existing build script when producing the bundled stylesheet. Prefer Bootstrap's adaptive classes and variables for standard semantic roles. Do not scatter literal colors across Python component trees.

Compose actual FastHTML/Faststrap components and use `Container`, `Row`, and `Col` for responsive structure where appropriate. `Row(cols=1, cols_md=2, cols_lg=3)` is the documented equal-column pattern; verify other signatures before use. Use HTMX and server responses for server-owned interactions, with feedback and states designed as part of the system; see `htmx-recipes.md` and `ux-feedback.md`.

## 5. Implement the smallest coherent slice

Build the shared shell and tokens before repeated page details when the scope spans routes. For a single screen, avoid creating abstractions that have no second use. Use real product content or clearly identified placeholders, and preserve existing route, form, HTMX, and data contracts during a redesign.

For each interactive region, decide which element owns the state and how the user can recover. A visual state must correspond to real behavior; do not show a success state before the server confirms a mutation or invent stock, metrics, or progress.

## 6. Verify the design and behavior

Review the result at representative narrow, medium, and wide widths (the existing browser checker uses 375, 768, and 1280 px). Check the actual content, not only an empty shell.

- **Hierarchy and fit:** can the target user find the task, interpret the content, and identify the next action?
- **System consistency:** do shared colors, type roles, spacing, controls, feedback, and navigation agree across routes? Are exceptions scoped and justified?
- **Responsive behavior:** do reading order, navigation, filters, charts/tables, and primary actions remain usable without clipping or accidental occlusion?
- **States and behavior:** exercise loading, empty, error, success, disabled, and repeated interactions that apply; verify HTMX targets and returned content in the browser for dynamic flows.
- **Accessibility:** inspect semantics, labels, keyboard order/focus, contrast, zoom, non-color cues, and reduced-motion behavior. Automated checks do not establish visual quality or assistive-technology usability.
- **Evidence:** use the existing signature, render, browser, and CSS checks appropriate to the changed app. Report what ran and what still needs browser or human review; `testing-and-verification.md` describes their coverage.

## 7. Refine by observed defect

Make a focused pass for unclear hierarchy, inconsistent token use, awkward wrapping, insufficient contrast, missing states, or broken interactions. Change the system rule when a defect repeats across routes; use a scoped page rule when the need is genuinely local. Avoid rewriting working pages just to impose uniformity.

## Fast selection guide

| Scope | Design work before implementation |
| --- | --- |
| Small fix or one component | Identify its role, reuse tokens, check affected states and widths. No new design document. |
| New or redesigned screen | Briefly state user/task, direction, hierarchy, responsive behavior, and relevant states. Reuse the product's system. |
| New multi-page product or broad redesign | Record the product brief, shared semantic tokens/components/states, page compositions, justified exceptions, and route-wide verification. |

Related guidance: `design-principles.md` for quality/accessibility, `style-directions.md` for visual starting points, `visual-design-rules.md` for craft checks, and `css-architecture.md` for implementation structure.
