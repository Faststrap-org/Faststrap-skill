# Design principles for Faststrap apps

Principles first, recipes second. Apply these to every mode; data/ML apps apply them quietly (no flourish), consumer apps apply them with a stated direction (`style-directions.md`). For new interfaces and broad redesigns, use `design-system-workflow.md`; for a small fix, reuse the existing system and inspect only the affected states and breakpoints.

## 1. Process

1. **Brief.** Audience, the one job-to-be-done, frequency of use (daily tool vs one-time visit), content/data, risk, and device. Infer what the request or app already makes clear; ask only for missing context that changes the solution.
2. **Hierarchy.** Decide the single most important thing on each screen and the single primary action. Everything else is secondary or hidden behind progressive disclosure.
3. **Direction and tokens.** Choose a visual direction for the product's task, then reuse type, spacing, semantic color roles, radius, elevation, and component variants. Directions are starting points, not templates; see `style-directions.md` and `design-system-workflow.md`.
4. **Layout.** Start with the content's reading and task order, then adapt it across widths. Keep prose around 60–75 characters; tables and charts can be wider when their data requires it.
5. **States.** Identify which loading, empty, error, partial/stale, success, disabled, selected, and focus states apply to each data region and action before polishing the happy path. Do not add fictitious states where the feature has no such behavior.
6. **Polish and verify.** Contrast, focus, keyboard, touch targets, 375/768/1280 px.

## 2. Hierarchy and layout

- One primary action per view (`variant="primary"`); secondary actions use `outline` or `link`; destructive actions use `danger` and confirmation.
- Group by proximity: related controls sit closer to each other than to unrelated ones. Use consistent gaps (`gap-2` inside a group, `gap-3` between groups, `mb-4` or `mb-5` between sections).
- Align to a grid: left edges line up, numbers right-align in tables, labels sit consistently above inputs.
- Whitespace is structure. Dense is fine for data screens, but density comes from tight tables and small type, not from removing grouping.
- Progressive disclosure: advanced filters in a `Collapse`/`Accordion`, row details in a `Drawer` or `Modal`, long text clamped (`TextClamp`).
- Navigation: at most 5-7 top-level items; the current location is visibly marked (`active`); breadcrumbs for depth > 2.
- Do not center everything. Left-align reading content and data; center only short hero or empty-state content.
- Let visual emphasis reflect task priority and content evidence. A dashboard, editorial page, and marketing page can share tokens while using different compositions and density.
- For responsive design, decide what changes in order, visibility, interaction, and data presentation at narrow widths; do not treat a stacked desktop layout as automatically usable.

## 3. Tokens

Define tokens as reusable roles rather than assigning unrelated values per component. Map standard color roles through Bootstrap/Faststrap theme values and adaptive Bootstrap variables; put app-specific identity and layout values in semantic CSS variables following `css-architecture.md`. See `design-system-workflow.md` for the product-to-token decisions and page-level exception rules.

**Type scale** (ratio about 1.2-1.25): 0.8125, 0.875, 1, 1.25, 1.5, 2, 2.5 rem. Use Bootstrap `small`, `fs-5`, `h4`, `display-6`. Body 16 px minimum, line-height 1.5; headings 1.1-1.25. At most two families (one for headings optional). Numeric columns: `font-variant-numeric: tabular-nums` (`cls="tabular"` with a one-line CSS rule, or inline `style`).

**Spacing:** 4/8 px rhythm via Bootstrap scale 1-5 (4, 8, 16, 24, 48 px). Do not invent 13 px or 22 px values.

**Color roles** (define as roles, not hex everywhere): surface, raised surface, text, secondary text, border, accent, and semantic success/warning/danger/info. In Bootstrap 5.3 use the adaptive variables so light and dark both work:

```text
text:       text-body, text-body-secondary          (not text-white / text-muted for primary content)
surfaces:   bg-body, bg-body-tertiary, bg-body-secondary
borders:    border, border-opacity-25
accent:     var(--bs-primary), var(--bs-primary-rgb)
semantic:   text-success, text-warning, text-danger, text-bg-*
```

Contrast: body text 4.5:1 against its background, large text and UI boundaries (inputs, chart lines, focus rings) 3:1. Never convey meaning by color alone: pair status color with an icon or label (`StatusBadge(status=..., icon=...)`). Check both modes when `mode="auto"`.

**Radius and elevation:** one radius family (for example `rounded-2` everywhere, `rounded-pill` only for tags). Elevation is a hierarchy tool: flat for page content, `shadow-sm` for raised cards, `shadow` for overlays. Avoid stacking border + heavy shadow + gradient on one card.

## 4. Motion

- Purpose only: feedback (button press, toast), orientation (drawer slide), loading continuity. 150-250 ms, ease-out.
- No decorative animation on data screens. No autoplay carousels.
- Respect reduced motion:

```css
@media (prefers-reduced-motion: reduce) { *, ::before, ::after { animation: none !important; transition: none !important; } }
```

- Faststrap's `Fx` helpers and effect cards (`FlipCard`, `TiltCard`, `GlowCard`) are for consumer showcase moments, one or two per page.

## 5. Accessibility checklist

- Every input has a visible label (`Input(..., label=...)`); placeholders are hints, not labels.
- Focus is always visible (do not remove outlines); tab order follows reading order; modals trap focus (Faststrap `Modal` does); add `SkipLink` on multi-page shells.
- Interactive targets at least 44 x 44 px on touch layouts (`btn-lg`/`py-2`, spaced list actions).
- Icon-only buttons have `aria_label="Delete row"`. Decorative icons are `aria_hidden="true"`.
- Images have `alt`; charts have a text summary or `aria-label` and the numbers available in a table.
- Live updates (`SSETarget`, toasts, validation) announce through `aria-live="polite"` regions (`LiveRegion`).
- Tables use real `<th scope>`; do not build tables from `Div`s.
- Test: keyboard-only pass, 200% zoom, light and dark.

## 6. Forms (summary; details in `form-workflow.md`)

- Label above input, one column, group related fields with `FormSection`.
- Validate on blur or submit, not on every keystroke; show the error next to the field and a `FormErrorSummary` on submit; say how to fix it ("Use at least 12 characters"), not that it failed.
- Preserve user input on error; disable the submit button during the request (`LoadingButton`).
- Confirm destructive actions; offer undo where cheap.
- Use the right `input_type` (`email`, `tel`, `number`, `date`) for mobile keyboards; set `autocomplete`.

## 7. States and microcopy

- **Loading:** skeleton (`Placeholder`) for layout-shaped waits over about 300 ms; spinner for actions; progress bar when duration is known.
- **Empty:** `EmptyState(icon=, title=, description=, action=)` that explains why it is empty and offers the next step. Never a bare empty table.
- **Error:** plain language, what happened, what to do, a retry control. Keep technical detail behind a disclosure.
- **Success:** a toast for low-stakes actions, an inline `Alert` for important ones.
- Buttons are verbs ("Export CSV", "Start training"). Use sentence case. Use real, domain-plausible sample data, never lorem ipsum.
- Check focus, pressed/selected, disabled, and repeated-use states as well as the initial view. Loading and success feedback must match actual request behavior; HTMX responses should preserve the user's task context.

## 8. Performance and polish

- Lazy-load below-the-fold regions (`LazyLoad`), paginate and aggregate on the server, set `width`/`height` on images, avoid layout shift.
- One font family loaded with a fallback stack; limit weights (`font_weights=[400, 600]`).
- Polish list: consistent radius, aligned baselines, no orphaned single words in headings (`text-wrap: balance`), hover and focus states on every interactive card, consistent icon size and stroke.

## 9. Anti-patterns (the "generic AI UI" tells)

Purple-to-blue gradients by default; emoji as icons; everything centered; a row of three identical feature cards on every page; glass blur on every surface; fake company logos and testimonials; lorem ipsum; unlabeled icon buttons; walls of text in cards; modals for everything; a dark theme chosen only because it looks "techy"; charts with default colors and no axis labels; six font sizes within one card.

## 10. Enforceable accessibility & quality gate

Before calling a screen done, confirm:

**Accessibility**
- [ ] Every form control has a visible label (not just placeholder).
- [ ] Icon-only buttons have `aria_label`.
- [ ] Focus rings are visible; tab order matches reading order.
- [ ] Interactive targets ≥ 44×44 px on touch layouts.
- [ ] Real table semantics (`<th scope>`) for data tables.
- [ ] Live regions (`aria-live`) for toasts, validation and SSE updates.
- [ ] `prefers-reduced-motion` is respected.
- [ ] Contrast meets 4.5:1 (text) / 3:1 (UI) in both light and dark when `mode="auto"`.

**Visual & interaction**
- [ ] One clear primary action per view.
- [ ] Loading / empty / error states exist and match the visual system.
- [ ] Numbers use consistent formatting and tabular numerals where scanned vertically.
- [ ] Mobile layout was intentionally designed (not just “it scrolls”).
- [ ] No invented local image paths.

For Data/ML screens also run the checklist in `dense-dashboard-checklist.md`.
For any metric shown to users also follow `ml-scientific-integrity.md`.
For a multi-page product, review shared tokens and component behavior across routes while allowing scoped differences in density and composition when the task warrants them.
