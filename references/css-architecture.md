# CSS Architecture

Use this guide when a Faststrap project is larger than a single-file showcase and needs a clear CSS structure.

The goal is to keep:

- Bootstrap and Faststrap responsible for layout and component structure
- local CSS responsible for brand identity, surface treatment, depth, and refinement
- app styles organized enough that future edits do not collapse into one large `custom.css`
- shared product tokens distinct from narrowly scoped page-specific composition

For product discovery, token roles, and decisions about shared rules versus route exceptions, see `design-system-workflow.md`. This file defines where those decisions belong in CSS.

---

## Recommended Structure

```text
assets/
├── css/
│   ├── _brand.css
│   ├── _typography.css
│   ├── _layout.css
│   ├── _surfaces.css
│   ├── _interactions.css
│   └── custom.css
```

Recommended responsibility split:

- `_brand.css`
  - app-owned semantic tokens, brand-specific values, and mappings to theme-aware Bootstrap roles
- `_typography.css`
  - headings, body, labels, helper text, rhythm for text
- `_layout.css`
  - section spacing, wrappers, stacks, shell-level layout adjustments
- `_surfaces.css`
  - cards, panels, shells, overlays, glass, borders, shadows
- `_interactions.css`
  - buttons, links, hover states, focus polish, transitions
- `custom.css`
  - imports or aggregates the above files

---

## Example: `_brand.css`

```css
:root {
  /* Application tokens: name by role, not by a single component or page. */
  --app-content-max: 72rem;
  --app-panel-radius: 0.75rem;

  /* Use Bootstrap theme values for standard semantic roles. */
  --app-action: var(--bs-primary);
  --app-text: var(--bs-body-color);
  --app-surface: var(--bs-body-bg);
  --app-border: var(--bs-border-color);
}

[data-bs-theme="light"] {
  --app-accent-soft: #eaf1ff;
}

[data-bs-theme="dark"] {
  --app-accent-soft: #172742;
}
```

Bootstrap/Faststrap owns standard semantic theme roles such as primary, body, border, and status colors. In Faststrap 0.11.1, `create_theme` recognizes a defined set of `fs_*` theme keys (for example `radius_lg` and `surface_bg_dark`) and maps them to `--fs-*`; other extra keys map to `--bs-*`. For project-specific tokens such as `--app-content-max`, define them in app CSS. Check `style-directions.md` and the installed version before relying on a framework token.

---

## Example: `_typography.css`

```css
.app-hero-title {
  font-size: clamp(1.9rem, 4vw, 2.6rem);
  font-weight: 800;
  line-height: 1.02;
  letter-spacing: -0.03em;
}

.app-section-title {
  font-size: 1.15rem;
  font-weight: 700;
  letter-spacing: -0.015em;
}

.app-body-copy {
  font-size: 0.95rem;
  line-height: 1.65;
  color: var(--bs-secondary-color);
}

.app-label {
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--bs-secondary-color);
}
```

---

## Example: `_layout.css`

```css
body {
  background: radial-gradient(circle at top, rgba(91, 108, 255, 0.12), transparent 38%),
    var(--bs-body-bg);
  color: var(--bs-body-color);
}

.app-shell {
  min-height: 100vh;
}

.app-section {
  padding-block: clamp(3rem, 6vw, 5rem);
}

.app-stack-lg > * + * {
  margin-top: var(--space-lg);
}

.app-stack-md > * + * {
  margin-top: var(--space-md);
}
```

---

## Example: `_surfaces.css`

```css
.app-card {
  background: var(--app-surface);
  border: 1px solid var(--app-border);
  border-radius: var(--app-panel-radius);
  box-shadow: var(--fs-surface-shadow, none);
}

.app-stat-card {
  padding: 1.25rem;
  border-left: 4px solid var(--app-action);
}

.app-shell-panel {
  background: var(--app-surface);
  border: 1px solid var(--app-border);
  border-radius: var(--app-panel-radius);
}
```

These are structural examples, not a required visual style. Add translucency, gradients, blur, or stronger shadows only when the chosen direction needs them and contrast remains sound.

---

## Example: `_interactions.css`

```css
.app-action-button {
  /* Apply this only when the product needs a custom primary-button treatment. */
  background: var(--app-action);
  border-color: var(--app-action);
  transition:
    transform 0.2s ease,
    box-shadow 0.2s ease;
}

.app-action-button:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 14px color-mix(in srgb, var(--app-action) 24%, transparent);
}

.app-secondary-action {
  border-color: var(--app-border);
  color: var(--app-text);
}
```

---

## Example: `custom.css`

```css
@import url("./_brand.css");
@import url("./_typography.css");
@import url("./_layout.css");
@import url("./_surfaces.css");
@import url("./_interactions.css");
```

---

## Delivery: `@import` is for development

`custom.css` that `@import`s five partials makes the browser discover and fetch them one after another, which slows first paint. Keep editing the partials, but ship one file in production:

```bash
python scripts/build_css.py assets/css/custom.css assets/css/app.css
```

Link `app.css` in production (generated, do not edit) and `custom.css` while developing, or always link `app.css` and rebuild on change. The script inlines local `@import url("./x.css");` lines only.

## Mounting Pattern

For a production-style app:

```python
from fasthtml.common import FastHTML, Link
from faststrap import add_bootstrap, mount_assets

app = FastHTML(hdrs=[])

add_bootstrap(app, theme=theme, mode="dark")
mount_assets(app, "assets")

app.hdrs.append(Link(rel="stylesheet", href="/assets/css/custom.css"))
```

Keep project CSS mounted after Faststrap so local brand polish can override defaults cleanly.

---

## Practical Rules

- Use Bootstrap and Faststrap for grid, spacing utilities, containers, and structural responsiveness first.
- Put repeated visual decisions into CSS classes, not inline `style=...` fragments.
- Treat mobile as the base layout. Use CSS for polish, not to replace Bootstrap's responsive structure.
- Define global semantic tokens once and consume them across routes. Use a page class or a component class for a justified local variation; avoid redefining global theme roles to solve a single-page issue.
- Prefer Bootstrap variables such as `--bs-primary`, `--bs-body-bg`, `--bs-body-color`, `--bs-border-color`, and `--bs-secondary-color` for adaptive foundation roles. Test custom overrides in every supported theme.
- Keep page composition differences in layout classes, not duplicated token sets. For example, a marketing page may be spacious while a report is dense, with the same action, status, and focus language.
- Put responsive decisions close to the relevant semantic layout rule, and verify that CSS does not hide content or cover a primary action at narrow widths.
- Keep app-level classes semantic and stable:
  - `.app-shell`
  - `.app-section`
  - `.app-card`
  - `.app-label`
- Avoid large anonymous utility piles such as long class strings repeated across every card.

---

## When Inline `Style(...)` Is Still Fine

Inline style blocks are acceptable when:

- the file is a one-off showcase
- the code is intentionally self-contained
- the app does not yet have multiple pages or shared assets

As soon as a project has multiple routes or reusable sections, move the CSS into mounted asset files.
