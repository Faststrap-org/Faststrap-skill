# Component Selection Guide

Use this guide before inventing a custom wrapper or dropping into raw HTML.

The goal is to choose the closest existing Faststrap surface first, then add CSS and HTMX around it if needed.

---

## Quick Rule

- If Faststrap already has the structural component, use it.
- If Faststrap already has the interaction preset, use it.
- If the remaining need is purely visual polish, solve it with CSS.
- Invent a new component only when the same composition keeps repeating across real apps.

---

## Need a Card or Display Surface?

Use:

- `Card(*children, title=None, header=None, footer=None, **kwargs)` — general-purpose content card
- `StatCard(title, value, icon=None, trend=None, trend_type="neutral", **kwargs)` — one metric with optional trend
- `MetricCard(title, value, delta=None, delta_type="neutral", **kwargs)` — metric + compact delta
- `TrendCard(title, value, sparkline=None, delta=None, delta_type="neutral", **kwargs)` — metric + sparkline
- `DataCard(title, subtitle=None, status=None, metrics=None, fields=None, footer=None, variant="default", **kwargs)` — structured metadata card for models, datasets, experiments
- `FilePreview(src, kind=None, title=None, height=None, width=None, fallback=None, **kwargs)` — generic file preview shell with safe fallback
- `KPICard(title, metrics, columns=2, **kwargs)` — grouped KPI surface
- `EmptyState(icon=None, title="No data available", description=None, action=None, **kwargs)` — empty/no-data screen
- `Table(*children, striped=False, hover=False, responsive=False, **kwargs)` — simple table markup
- `DataTable(data, sortable=False, searchable=False, pagination=False, **kwargs)` — sorting, search, pagination
- `Chart(figure, responsive=True, **kwargs)` — chart display wrapper (matplotlib/plotly/altair)
- `Markdown(text, sanitize=True, **kwargs)` — rendered markdown blocks
- `Math(latex, display_mode=None, throw_on_error=None, renderer="katex", **kwargs)` — KaTeX-based LaTeX math/chemistry rendering
- `Figure(src, caption=None, fluid=True, **kwargs)` — image + caption
- `Image(src, alt=None, fluid=None, rounded=None, **kwargs)` — product/media image
- `Sheet(*children, sheet_id=None, title=None, **kwargs)` — mobile-first bottom sheet
- `Kbd(*children, size="md", variant="light", **kwargs)` — keyboard key display
- `Tag(children, variant="secondary", size="md", removable=False, **kwargs)` — tag badge; use `Chip` and `ChipGroup` (v0.10+) for selectable filter chips and link/button semantics
- `AspectRatio(children, ratio="16/9", **kwargs)` — ratio-constrained container
- `Separator(orientation="horizontal", thickness=None, spacing=None, **kwargs)` — semantic divider
- `CodeBlock(code, language=None, filename=None, copy=False, **kwargs)` — code display with copy
- `JsonViewer(data, title=None, expanded=True, **kwargs)` — collapsible JSON viewer
- `KeyValueList(items, striped=False, compact=False, **kwargs)` — key-value pair list
- `RecordDetail(items, title=None, actions=None, **kwargs)` — record detail view

Choose raw `Card()` when:

- the content is mostly custom layout
- you do not need a dedicated metric/table/chart abstraction

Choose `DataTable()` instead of a raw table when:

- users need search
- users need sort
- users need pagination
- the route already has server-backed filtering

### Choose the right mobile data presentation

Faststrap 0.10+ (verified against 0.11.1) adds two complementary options. They are not a mandate to turn every table into cards:

- Use `DataTable(mobile_mode="scroll")` (the default) when column-to-column comparison, dense metrics, or analysis is the priority. It keeps the semantic table and allows horizontal scrolling on narrow screens.
- Use `DataTable(mobile_mode="cards")` when each record can be understood as a standalone summary, such as products, experiment runs, or student records.
- Use `DataTable(mobile_mode="stack")` for a denser mobile summary than cards while still labeling each field.
- Use `DataTable(mobile_mode=None)` when the alternate mobile representation is not wanted.
- Use `CollectionView` with `ListItem`/`ListView` or `GridList` for record browsing when table semantics and column comparison are not central. Pair it with `ViewToggle` only when the application can preserve the selected view in a route/query parameter.

For server-side tables, the route—not the component—owns authorization, filtering, sorting, and page selection. Return only the selected page and pass the full filtered count as `total_rows`. See `references/mobile-data-patterns.md` for copy-ready patterns.

---

## Need Form Controls & Button Grouping?

Use:

- `Input()` — text, email, password, numeric, and general field input
- `Select()` — standard select menus
- `SearchableSelect()` — server-side searchable option picker
- `MultiSelect()` — multiple option selection
- `Checkbox()`, `Radio()`, `Switch()` — boolean and option selection
- `Range()`, `RangeSlider()` — single and dual range value sliders
- `DateRangePicker()` — time window & calendar range selector
- `FileInput()` — file attachment picker
- `FloatingLabel()` — floating animated labels
- `InputGroup()` / `InputGroupText()` — prefix/suffix addons for inputs
- `ButtonGroup(*buttons, vertical=False, size=None)` — seamless visual grouping of independent action buttons / toolbar items
- `ToggleGroup(*buttons, name=None, values=None, active_index=0)` — single-active segmented control with synchronized hidden form input (e.g. Monthly vs Annual pricing, View toggles)
- `ThemeToggle()` — light / dark mode toggle button

### Choose `ButtonGroup` vs `ToggleGroup` vs `SegmentedControl` / `ViewToggle`:
- Choose `ButtonGroup` when buttons represent **independent separate actions** grouped together visually (e.g. `[Edit] [Duplicate] [Delete]`).
- Choose `ToggleGroup` when buttons represent **client-side mutually exclusive toggles** with Faststrap's bundled JS updating the active button and hidden input.
- Choose `SegmentedControl` (v0.10+) for **server-rendered / HTMX / link-driven single-choice controls** without client-side toggle JS, and `ViewToggle` (v0.10+) specifically for `list` / `grid` / `cards` collection view switching. See `references/mobile-data-patterns.md`.

---

## Need Display, Graphics, or Rich Content?

Use:

- `Markdown(text, sanitize=True)` — rendered and sanitized markdown prose
- `Svg(src=..., content=...)` / `render_svg(...)` — inline SVG vector graphics with sanitization
- `Math(latex, display_mode=True)` — KaTeX scientific LaTeX math & chemical formulas
- `Mermaid(diagram)` — flowcharts, sequence diagrams, and architecture maps
- `CodeBlock(code, language=None, copy=True)` — syntax-highlighted code block with copy button
- `JsonViewer(data)` — interactive collapsible JSON tree explorer
- `KeyValueList(items)` — structured metadata key-value pairs
- `RecordDetail(items, title=None, actions=None)` — master-detail record views

---

## Need Feedback or Status UI?

Use:

- `Alert()` — inline status messages
- `NoticeAlert(message, kind="info")` — quick alert helper
- `Toast()` / `SimpleToast()` / `ToastContainer()` — standard and zero-JS transient notifications
- `ModernToast(title, message, intent="success", visual_style="glass")` — high-polish modern toasts with action buttons, custom icons, and swipe dismissal
- `Snackbar(*children, title=None, action=None, placement="inline", duration="infinite")` — inline, action-oriented feedback near its source; duration is metadata only and does not auto-dismiss by itself
- `SuccessToast()`, `ErrorToast()`, `WarningToast()`, `InfoToast()` — standard preset notifications
- `toast_response(content, message, variant="success")` — out-of-band HTMX mutation feedback
- `Modal()` — blocking modal dialog content
- `ConfirmDialog()` — destructive action confirmation modal
- `NotificationCenter()` — sliding offcanvas drawer for user notification history
- `InstallPrompt()` — PWA "Install App to Home Screen" banner
- `Spinner()` — simple spinning loader
- `DotsLoader()`, `PulseLoader()`, `RingLoader()` — stylized loaders
- `Placeholder()`, `PlaceholderCard()` — skeleton loading placeholders
- `Progress()`, `ProgressRing()` — completion and circular progress bars
- `ErrorPage()` — full-page 404/500 failure state

Use `ConfirmDialog()` instead of raw `Modal()` when:

- the interaction is a standard "are you sure?" flow
- the user needs a clear confirm/cancel action

Use `PlaceholderCard()` instead of a blank gap when:

- a card-shaped region is loading
- the user would benefit from visible structure before content arrives

---

## Need Navigation?

Use:

- `Navbar()`
  - standard top navigation
- `GlassNavbar()`
  - premium/styled top navigation
- `NavbarModern()`
  - pattern-level marketing navbar
- `SidebarNavbar()`
  - dashboard or app sidebar navigation
- `BottomNav()` / `BottomNavItem()`
  - mobile navigation
- `MobileAppShell()`
  - composes caller-supplied desktop and mobile navigation slots with page content
- `MobileToolbar()` / `StickyActionBar()` / `SafeArea()`
  - compact mobile page chrome, persistent actions, and device inset handling
- `Breadcrumb()`
  - location path / page hierarchy
- `Tabs()` / `TabPane()`
  - section switching
- `Accordion()` / `AccordionItem()`
  - collapsible grouped sections
- `Dropdown()` / `DropdownItem()`
  - menu actions or grouped nav links
- `Drawer()`
  - off-canvas navigation or side panel
- `Collapse()`
  - show/hide structural content
- `Pagination()`
  - standalone basic pagination UI
- `SearchBar(placeholder="Search...", endpoint=None, target=None, swap="innerHTML", name="q", method="get", **kwargs)`
  - global search input with optional HTMX integration
- `ProfileDropdown(name, subtitle=None, src=None, items=None, alignment="end", **kwargs)`
  - authenticated user menu for dashboards and portals

Use `BottomNav()` when:

- the app is mobile-first
- the main navigation must stay reachable on small screens

Use `MobileAppShell()` when:

- the app needs coordinated desktop navigation and mobile navigation/content slots
- the shell should reuse existing `Navbar`, `SidebarNavbar`, `Drawer`, or `BottomNav` components rather than invent a new navigation API

Use `Drawer()` when:

- the nav or settings surface should slide in
- the content should feel panel-based instead of page-based

---

## Need Layout or App Shell Structure?

Use:

- `Container()`
- `Row()`
- `Col()`
- `Hero()`
- `DashboardGrid()`
- `Switcher(*children, breakpoint="md", ratio=None, gap=3, min_item_width=None, **kwargs)`
  - responsive row-to-column layout without custom CSS
- `SplitPane(left, right, *, initial_ratio="30/70", collapsible=False, stack_on="md", **kwargs)`
  - resizable master/detail layout
- `DashboardLayout()`
- `AuthLayout()`
- `LandingLayout()`

Recommended responsive rule:

- start with mobile-first row definitions such as `Row(..., cols=1, cols_md=2, cols_lg=3)`
- do not rely on desktop structure "just collapsing nicely"

Use `DashboardLayout()` when:

- the page is a dashboard/admin/internal tool
- there is sidebar or app-shell behavior

Use `AuthLayout()` when:

- the page is login, register, reset-password, or onboarding-focused

---

## Need Marketing / Pattern Components?

Use:

- `Feature()`
- `FeatureGrid()`
- `PricingTier()`
- `PricingGroup()`
- `Testimonial()`
- `TestimonialSection()`
- `FooterModern()`

Use these instead of rebuilding:

- feature lists
- pricing tables
- social proof sections
- multi-column marketing footers

---

## Need Interaction Without Custom JavaScript?

Use presets:

- `ActiveSearch`
  - live search/filtering
- `InfiniteScroll`
  - feed or list pagination on scroll
- `AutoRefresh`
  - polling updates
- `LazyLoad`
  - delayed region loading
- `LoadingButton`
  - loading-state actions
- `hx_redirect`
  - redirect after server action
- `hx_refresh`
  - full refresh after server action
- `hx_trigger`
  - trigger client events
- `hx_reswap`
  - adjust swap strategy
- `hx_retarget`
  - adjust swap target
- `toast_response`
  - response + toast

Use these before writing custom interaction wrappers.

---

## Need Theme / Defaults / Shared Design Language?

Use:

- `create_theme()`
- `set_component_defaults()`
- `resolve_defaults()`
- `ThemeToggle()`

Recommended shared setup:

- keep palette and theme creation in one module
- keep component defaults in one module
- add project CSS after Faststrap assets

---

## Need Accessibility / SEO / PWA Support?

Accessibility:

- `SkipLink`
- `LiveRegion`
- `FocusTrap`
- `VisuallyHidden`

SEO:

- `PageMeta`
- `SEO`
- `StructuredData`

PWA:

- `PwaMeta`
- `add_pwa()`

Do not reinvent these with custom snippets when Faststrap already provides the primitive.

---

## Practical Selection Cheatsheet

If you need:

- KPI dashboard cards
  - `StatCard`, `MetricCard`, `TrendCard`, `KPICard`
- searchable/sortable list
  - `DataTable`
- mobile transactional UI
  - `BottomNav`, `Sheet`, `Drawer`
- auth page
  - `AuthLayout`, `FormGroup`, `ThemeToggle`
- premium landing page
  - `Hero`, `FeatureGrid`, `PricingGroup`, `TestimonialSection`, `FooterModern`
- live search
  - `ActiveSearch`
- polling metrics
  - `AutoRefresh`
- confirm delete/archive
  - `ConfirmDialog`
- no-data state
  - `EmptyState`
- loading skeleton
  - `Placeholder`, `PlaceholderCard`

---

## When You Still Need Custom Composition

Custom composition is still correct when:

- the structure is domain-specific and not repeated across apps
- the content is mostly bespoke layout inside an existing `Card()` or `Row()`
- the interaction is a small HTMX endpoint swap rather than a reusable framework primitive

In those cases:

- keep Faststrap for the structural base
- keep HTMX for the interaction
- use CSS for polish
- avoid inventing a framework-level component too early
