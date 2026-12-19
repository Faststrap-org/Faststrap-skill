# Style directions

Choose a direction from the audience, task, content, and usage context; state it briefly for a new or substantially redesigned interface ("Direction: Enterprise Calm"). These six directions are starting points, not fixed templates, and a product may use different page compositions for distinct tasks. Keep shared semantic tokens and component behavior coherent across those surfaces. See `design-system-workflow.md`. Do not default to dark glass or add a second accent/type system without a clear product reason.

| Audience and tone | Direction |
| --- | --- |
| Data/ML, internal ops, analysts | **Quiet Utility** (default, no custom CSS) |
| Reading-heavy, portfolio, publication, premium craft | **Editorial Light** |
| B2B SaaS, finance, healthcare admin, trust over flash | **Enterprise Calm** |
| Storefront, food, lifestyle, friendly consumer | **Warm Commerce** |
| Developer tools, ML platform marketing, infra | **Technical Dark** |
| AI product launch, showcase, creative demo | **Dark Glass** (library in `visual-patterns.md`) |

## How tokens are applied in Faststrap

1. Palette: `add_bootstrap(app, theme=create_theme(primary=..., secondary=..., success=..., danger=..., warning=..., info=...), mode="light"|"dark"|"auto")`. Buttons, badges and links follow `--bs-primary`.
2. Font: `add_bootstrap(..., font_family="Inter", font_weights=[400, 600])` (loads from Google Fonts, so it needs internet; always keep a system fallback) or `create_theme(..., **{"body-font-family": "Georgia, serif"})`.
3. Shape and surfaces: in Faststrap 0.11.1, recognized `fs_*` keys (including `radius`, `radius_lg`, and `surface_*`) map to `--fs-*`; other extra keys map to `--bs-*`. For app-only values, define semantic variables in the existing CSS partials and link the application stylesheet after Faststrap. Do not assume an arbitrary token name is a recognized framework token:

```css
:root { --fs-radius: .5rem; --fs-radius-lg: .75rem; }
```

Verify text/background contrast (4.5:1 for text, 3:1 for UI) in both modes if `mode="auto"`.

Use the theme for standard palette values and verified framework tokens. Keep application-owned typography, spacing, page surfaces, and component-specific values in named CSS variables, grouped according to `css-architecture.md`. This keeps global product rules separate from justified page-level composition or density choices.

---

## Quiet Utility (Data/ML default)

- **Use:** dashboards, evaluation tools, admin, notebooks-to-apps.
- **Setup:** `add_bootstrap(app, mode="auto")`, default theme, no custom CSS. Optionally `create_theme(primary="#1d4ed8")`.
- **Type:** system UI stack, 14-16 px, tabular numerals in tables.
- **Shape:** `--fs-radius: .5rem`; flat cards with a `border`, no shadows; semantic colors only for status.
- **Moves:** compact `Row`/`Col` grids, `MetricCard` row, honest charts, `DataTable`, filters at the top, one primary button.
- **Avoid:** hero sections, gradients, glass, animation.

## Editorial Light

- **Use:** content sites, portfolios, magazines, high-craft marketing.
- **Theme:** `create_theme(primary="#9a3412", secondary="#57534e", **{"body-font-family": "'Source Serif 4', Georgia, serif"})`, `mode="light"`.
- **Tokens:**

```css
:root { --bs-body-bg: #fbfaf7; --bs-body-color: #1c1917; --bs-border-color: #e7e5e4; --fs-radius: .25rem; --fs-radius-lg: .25rem; }
h1, h2, h3 { letter-spacing: -.01em; text-wrap: balance; }
```

- **Type:** serif body 18 px / 1.65, sans (`Inter`) for UI labels; large headlines at 2.5-3.5 rem; measure 65 characters.
- **Moves:** generous whitespace, thin rules instead of boxes, small caps eyebrows, one accent color used sparingly, asymmetric two-column layouts, real photography or none.
- **Avoid:** card grids for everything, shadows, rounded pills.

## Enterprise Calm

- **Use:** B2B SaaS, billing, healthcare admin, compliance.
- **Theme:** `create_theme(primary="#1d4ed8", secondary="#475569", success="#15803d", danger="#b91c1c", warning="#b45309", info="#0369a1")`, `mode="auto"`, `font_family="Inter"`.
- **Tokens:**

```css
:root { --bs-body-bg: #f8fafc; --fs-radius: .5rem; --fs-radius-lg: .75rem; }
.card { box-shadow: 0 1px 2px rgba(15, 23, 42, .06); }
```

- **Moves:** `DashboardLayout` with a light sidebar (`SidebarNavItem(theme="light")`), `PageHeader` with actions, status badges with icons, dense tables, clear empty states, confirmation on destructive actions, visible audit/last-updated info.
- **Avoid:** loud color, animation, marketing voice inside the product.

## Warm Commerce

- **Use:** storefronts, food, local services, friendly consumer apps.
- **Theme:** `create_theme(primary="#c2410c", secondary="#78716c", success="#15803d")`, `mode="light"`, `font_family="DM Sans"`.
- **Tokens:**

```css
:root { --bs-body-bg: #fffaf5; --bs-body-color: #292524; --fs-radius: .75rem; --fs-radius-lg: 1rem; }
```

- **Moves:** large, warm photography (or typographic cards if no images exist), visible price and primary CTA on every product card, trust row (shipping, returns, reviews), sticky mobile CTA (`StickyActionBar`), friendly microcopy.
- **Avoid:** cold grays, dense tables, dark mode defaults.

## Technical Dark

- **Use:** developer tools, ML platform marketing, observability.
- **Theme:** `create_theme(primary="#0369a1", secondary="#94a3b8")`, `mode="dark"`, `font_family="Inter"` plus a mono stack for code and numbers (`ui-monospace, "JetBrains Mono", monospace`).
- **Tokens:**

```css
[data-bs-theme="dark"] { --bs-body-bg: #0b0f14; --bs-body-color: #e6edf3; --bs-border-color: #232c38; --bs-link-color: #7dd3fc; --bs-tertiary-bg: #121821; }
```

- **Moves:** high contrast, thin 1px borders instead of shadows, monospace for identifiers and metrics, code blocks (`CodeBlock`) and terminal-like panels as hero visuals, one cool accent.
- **Avoid:** glow everywhere, blur, rainbow gradients. Contrast on dark: check muted text stays at 4.5:1.

## Dark Glass

- **Use:** AI product launches, showcases, creative demos. Not for dense data tools.
- Use the pattern library in `visual-patterns.md` (atmosphere, glass surfaces, hero compositions) and `css-architecture.md`. Keep to one or two glass surfaces per view, keep body text at 4.5:1, and provide a reduced-motion fallback.

---

## Choosing, then committing

1. Relate the direction to the user and task; name one or two defining choices (for example "thin rules and an oversized serif headline" for a reading-led portfolio).
2. Set shared semantic tokens once (theme call plus app CSS), then compose pages with Faststrap components and Bootstrap utilities. If the same visual value repeats in Python markup, move it into a token or class.
3. Allow a route to vary composition, density, or surface when its task differs. Keep shared action/status meanings and common interaction states stable; scope and explain exceptions rather than forcing every page into one template.
4. Make deliberate visual choices that support the product. A departure from Bootstrap defaults is useful when it improves hierarchy or identity, not as a quota.
