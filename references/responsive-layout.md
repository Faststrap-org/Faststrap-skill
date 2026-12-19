# Responsive Layout Patterns

Use this reference whenever a Faststrap page needs cards, grids, sidebars, or responsive structure. Prefer Faststrap's verified `Row`/`Col` APIs and Bootstrap utilities for standard grids, spacing, and visibility. Choose breakpoints from the content and interaction; examples below are options, not a universal breakpoint prescription. Scoped CSS media queries remain appropriate when a custom composition cannot be expressed clearly with Bootstrap utilities.

---

## Core Rules

1. **Content first**: establish reading order, task priority, and necessary information; then choose where the layout changes.
2. **Use framework structure where it fits**: `Row` + `Col`, Bootstrap display utilities, and responsive spacing utilities cover common cases. Use scoped custom CSS only for a real design need that these do not express well.
3. **Choose breakpoints from content**: use `md`, `lg`, `xl`, or other verified options when a layout needs to change, rather than applying the same grid transitions to every page.
4. **Check semantics when hiding**: a display utility only changes presentation. Do not hide required actions or information from one device, and ensure duplicated variants have unique IDs and a coherent keyboard path.
5. **Know which component owns which parameter.** `Row` takes `cols`/`cols_sm`/`cols_md`/`cols_lg` (equal-width grids via `row-cols-*`). `Col` takes `span`/`sm`/`md`/`lg`/`xl`/`offset*`. `Col(cols=...)` does not exist: it renders a stray `cols` attribute and the column ignores it. Gutters are `cls="g-3"` on `Row`; `Row(g=3)` is also a stray attribute.

## Content behavior across widths

- Re-evaluate hierarchy at each width: keep the primary task and action easy to find; move secondary controls into a menu or filter surface only when their availability remains clear.
- Forms should keep labels, help, and validation messages adjacent to their fields. Test long errors, preserved values, keyboard order, and submit controls near the viewport edge.
- For dense data, choose an intentional mobile representation: horizontal table scrolling, a card/list view, a smaller field set with a detail path, or another task-appropriate pattern. `DataTable(mobile_mode=...)` and collection APIs are versioned Faststrap options; see `mobile-data-patterns.md` for their limits. Do not silently discard meaningful columns.
- Sticky navigation and action bars must leave content room. For Faststrap `MobileAppShell`, `SafeArea`, and `StickyActionBar` signatures and safe-area behavior, use `mobile-data-patterns.md`; avoid double safe-area padding and reserve space so the last result or field is not covered.
- Give images, video, and other media intrinsic `width`/`height` or an appropriate aspect-ratio container so the browser can reserve space. Use placeholders with dimensions close to the loaded content when a request is pending.
- For HTMX insertion or expansion, consider whether the new content pushes the user's current target away, changes scroll position, or replaces the focused node. Keep a stable region where helpful, then verify the chosen swap and focus behavior in the browser.

### Diagnose visible movement

Do not treat all movement as the same defect:

- **Layout shift:** content is reflowed because dimensions, fonts, or surrounding layout changed. Reserve media space and avoid late size changes where practical.
- **Transform/animation:** an element moves visually without necessarily changing document flow; it can still cover content, move under focus, or cause discomfort.
- **Intentional expansion:** a disclosure, validation message, or result list grows by design. Make the cause clear and avoid surprising focus/scroll jumps.
- **Asynchronous insertion:** a server response adds or replaces content. Select loading placeholders and swap targets that reduce disruptive displacement; do not conceal the updated content merely to keep the page still.

Review the interaction at realistic content lengths and slower response conditions. A generic overflow check or layout-shift metric does not determine whether movement is expected or disruptive.

---

## The Two Responsive Grid Paradigms

Faststrap provides two complementary responsive grid patterns from Bootstrap 5:

### Pattern A: `Row` Level (Uniform Equal-Width Columns)
Use when all items in the grid share the same responsive column widths. You do not need to repeat `span` on every `Col`:

```python
# 1-col on mobile, 2-col on tablet (≥768px), 4-col on desktop (≥992px)
Row(
    Card("A"),
    Card("B"),
    Card("C"),
    Card("D"),
    cols=1,
    cols_md=2,
    cols_lg=4,
    cls="g-3",
)
```

### Pattern B: `Col` Level (Heterogeneous / Custom Sized Columns)
Use when different columns occupy different widths (e.g., 8-col main area + 4-col sidebar, or 7/5 split):

```python
Row(
    Col(Card("Main Content Area"), span=12, lg=8),
    Col(Card("Sidebar / Actions"), span=12, lg=4),
    cls="g-3",
)
```

---

## Card Grid Templates

### 4 Cards (Dashboard, Stats, Features)

```python
# Approach 1: Uniform Row cols (cleanest)
Row(
    Card("A"), Card("B"), Card("C"), Card("D"),
    cols=1, cols_md=2, cols_lg=4, cls="g-3",
)

# Approach 2: Explicit Col spans
Row(
    Col(Card("A"), span=12, md=6, lg=3),
    Col(Card("B"), span=12, md=6, lg=3),
    Col(Card("C"), span=12, md=6, lg=3),
    Col(Card("D"), span=12, md=6, lg=3),
    cls="g-3",
)
```

- Mobile (`<768px`): 1 per row (full width)
- Tablet (`≥768px`): 2 per row
- Desktop (`≥992px`): 4 per row

### 3 Cards (Features, Pricing)

```python
# Uniform Row cols:
Row(
    Card("A"), Card("B"), Card("C"),
    cols=1, cols_md=3, cls="g-3",
)

# Or explicit Col spans:
Row(
    Col(Card("A"), span=12, md=4),
    Col(Card("B"), span=12, md=4),
    Col(Card("C"), span=12, md=4),
    cls="g-3",
)
```

- Mobile: 1 per row
- Tablet+: 3 per row

### 2 Cards (Split View, Comparison)

```python
Row(
    Col(Card("A"), span=12, md=6),
    Col(Card("B"), span=12, md=6),
    cls="g-3",
)
```

- Mobile: 1 per row
- Tablet+: 2 per row

### 1 Featured Main (8-cols) + 1 Secondary Stack (4-cols)

```python
Row(
    Col(Card("Featured"), span=12, lg=8),
    Col(
        Stack(Card("A"), Card("B"), gap=3),
        span=12, lg=4,
    ),
    cls="g-3",
)
```

- Mobile: stacked vertically (12-cols each)
- Desktop: featured takes 8/12 (66.7%), side stack takes 4/12 (33.3%)

---

## Dashboard Grid Pattern

```python
Row(
    Col(StatCard("Revenue", "$12K", "+5%"), span=12, md=6, lg=3),
    Col(StatCard("Users", "1.2K", "+12%"), span=12, md=6, lg=3),
    Col(StatCard("Orders", "456", "+3%"), span=12, md=6, lg=3),
    Col(StatCard("Growth", "8%", "+2%"), span=12, md=6, lg=3),
    cls="g-3",
)
```

Then a full-width table or chart below:

```python
Row(
    Col(DataTable(df, pagination=True, per_page=20), span=12, cls="mt-3"),
)
```

---

## Sidebar Layout Pattern

```python
Row(
    Col(
        SidebarNavbar(
            SidebarNavItem("Dashboard", icon="speedometer2", href="/"),
            SidebarNavItem("Users", icon="people", href="/users"),
            SidebarNavItem("Settings", icon="gear", href="/settings"),
        ),
        span=12, md=3,
        cls="d-none d-md-block",
    ),
    Col(
        # Main content
        DashboardGrid(...),
        span=12, md=9,
    ),
)
```

**Mobile**: sidebar hidden, content full width. Use `Drawer` or `BottomNav` for mobile navigation.

For coordinated desktop/mobile navigation and safe-area-aware content, prefer the 0.10+ `MobileAppShell` over repeating display utilities around every navigation slot. It composes caller-supplied `SidebarNavbar`, `Drawer`, `MobileToolbar`, `BottomNav`, and page content; it does not invent those components or own route state. Use `SafeArea` for focused inset handling and `StickyActionBar` when a mobile workflow needs persistent actions. See `references/mobile-data-patterns.md` for a composed example and DataTable/collection guidance.

---

## Show/Hide with Bootstrap Utilities

### Responsive visibility

```python
# Hide on mobile, show on tablet+
Div("Tablet+", cls="d-none d-md-block")

# Show on mobile, hide on desktop
Div("Mobile only", cls="d-block d-lg-none")

# Show on tablet and desktop
Div("Tablet+", cls="d-none d-md-block")

# Hide on all but extra-large
Div("XL only", cls="d-none d-xl-block")
```

### Responsive text alignment

```python
H1("Title", cls="text-center text-lg-start")
```

### Responsive spacing

```python
# p-2 on mobile, p-4 on desktop
Card("Content", cls="p-2 p-lg-4")

# mb-3 on mobile, mb-4 on tablet+
Div("Content", cls="mb-3 mb-md-4")

# gap-2 on mobile, gap-4 on desktop
Row(..., cls="g-md-4 g-2")
```

### Responsive display for cards

```python
Row(
    Col(
        Card("Summary"),
        span=12, md=6, lg=4,
        # Hide on mobile if too heavy
        cls="d-none d-lg-block",
    ),
    Col(
        Card("Main content"),
        span=12, lg=8,
    ),
)
```

---

## Mobile-First Card Sizing

### When to use 1, 2, or 4 columns

| Card min-width | Mobile | Tablet | Desktop |
| --- | --- | --- | --- |
| ~300px | 1 col | 2 cols | 4 cols |
| ~400px | 1 col | 2 cols | 3 cols |
| ~500px | 1 col | 1 col | 2 cols |

**Rule of thumb**: if a card needs more than ~350px to breathe, use 2 columns on tablet.

### Responsive card height

```python
Row(
    Col(
        Card("Content", cls="h-100"),
        span=12, md=6, lg=3,
    ),
    ...
)
```

Use `h-100` to make cards in a row equal height.

---

## Stack + Cluster for Non-Grid Layouts

Not everything needs a `Row`/`Col` grid. Use `Stack` and `Cluster` for toolbars, action rows, and vertical lists:

```python
Stack(
    # Header with actions
    Cluster(
        H2("Dashboard"),
        Button("Add", variant="primary"),
        justify="between",
        align="center",
    ),
    # Cards in a responsive grid
    Row(
        Col(StatCard("Revenue", "$84k"), span=12, md=6, lg=3),
        Col(StatCard("Orders", "1,284"), span=12, md=6, lg=3),
        Col(StatCard("Refunds", "37"), span=12, md=6, lg=3),
        Col(StatCard("Conversion", "3.9%"), span=12, md=6, lg=3),
        cls="g-3",
    ),
    gap=3,
)
```

---

## set_component_defaults() for Consistency

Call `set_component_defaults()` at app startup to avoid repeating common kwargs:

```python
from faststrap import set_component_defaults

# All Buttons default to these unless overridden
set_component_defaults("Button", {
    "variant": "primary",
    "size": "md",
})

# All Cards have consistent padding and shadow
set_component_defaults("Card", {
    "shadow": "sm",
    "cls": "h-100",
})

# All Inputs have consistent sizing
set_component_defaults("Input", {
    "size": "md",
})
```

Override per-call when needed:

```python
Button("Delete", variant="danger")  # Override global default
Card("Plain", cls="shadow-none")  # Per-instance utility override
```

---

## Common Mistakes

| Mistake | Fix |
| --- | --- |
| Repeated custom rules for a standard grid | Prefer `Row` + `Col(md=..., lg=...)`; use scoped media queries only for a composition needs the framework utilities cannot express |
| Writing `style="width: 50%"` for columns | Use `Col(..., md=6)` |
| Forgetting the mobile column width | Use `span=12` (or `Row(cols=1)`) as the mobile base |
| Using `d-none` without responsive variant | Use `d-none d-md-block`, not just `d-none` |
| Hardcoding `cols=3` for 4 cards on mobile | Use `Col(span=12, md=6, lg=3)` or `Row(cols=1, cols_md=2, cols_lg=4)` |
| Cards with different heights in a row | Add `cls="h-100"` to each `Col` or `Card` |
| Sidebar visible on mobile | Use `cls="d-none d-md-block"` on sidebar `Col` |

---

## Checklist

Before finishing a page with cards or grids:

- [ ] Mobile layout is explicitly designed (not just desktop collapsed)
- [ ] `Row` + `Col` uses responsive `cols_*` parameters
- [ ] Standard grids and spacing use framework utilities where they fit; custom responsive rules are scoped and justified
- [ ] Bootstrap display utilities (`d-none`, `d-md-block`) used for show/hide
- [ ] Bootstrap spacing utilities used for responsive padding/margin
- [ ] Cards in a row have equal height (`h-100` or `Card` with consistent content)
- [ ] `set_component_defaults()` is configured for the app

---

## See Also

- `references/ux-feedback.md` — loading states and UX checklist
- `references/visual-patterns.md` — 22 concrete visual patterns with responsive examples
- `references/css-architecture.md` — production CSS structure
- `docs/components/layout/primitives.md` — Stack, Cluster, Center reference
- `docs/components/layout/grid.md` — Row, Col reference
