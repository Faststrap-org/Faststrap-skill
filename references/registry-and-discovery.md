# Component Registry & Agent Discovery

Faststrap maintains a component registry with metadata (category, stability, requires_js, etc.). Prefer discovery over inventing wrappers.

## Core helpers

```python
from faststrap import (
    list_components,
    find_components,
    get_component,
    get_components_by_pattern,
    list_component_metadata,
    register,          # only when authoring a new component
)

# List by category
list_components(category="display")
list_components(category="forms")
list_components(category="feedback")
list_components(category="navigation")
list_components(category="layout")

# Fuzzy / name search
find_components("card")
find_components("toast")
get_components_by_pattern("metric")

# Inspect one component
meta = get_component("DataTable")
# meta contains name, category, stability, requires_js, etc.

# Full metadata dump (useful for agents)
list_component_metadata()
```

## Stability markers

Components are annotated `@stable`, `@beta` or `@experimental`.

- Prefer `@stable` for long-lived product code.
- `@beta` is acceptable when the feature is clearly valuable and the project can absorb small API changes.
- Avoid `@experimental` in production paths unless the user explicitly accepts the risk.

## When to invent vs reuse

1. Search the registry first (`find_components` / `list_components`).
2. If a close component exists, compose or lightly style it instead of wrapping.
3. Invent a new component only when the same non-trivial composition appears in multiple real screens and cannot be expressed cleanly with existing primitives + CSS.

## Categories (high level)

- **forms** — Button family, Input, Select, Checkbox, Radio, Switch, FileInput, Form/FormBuilder/FormWizard, OTP, FilterBar, LiveValidation, etc.
- **display** — Card variants, DataTable, Chart, Metric/KPI/Trend/Stat cards, Avatar, Timeline, Stepper, Markdown, Mermaid, JsonViewer, CodeBlock, MapView, CollectionView, etc.
- **feedback** — Alert, Modal, Drawer, Toast family, loaders, Progress, Tooltip/Popover, Snackbar, NotificationCenter, EmptyState, ConfirmDialog.
- **navigation** — Navbar variants (Glass/Sidebar), Tabs, Accordion, Dropdown, Breadcrumb, Pagination, CommandPalette, BottomNav, SearchBar, ProfileDropdown.
- **layout** — Container/Row/Col, Stack/Cluster/Center, MobileAppShell, SafeArea, MobileToolbar, StickyActionBar, Hero, PageHeader, DashboardGrid, SplitPane, etc.
- **patterns** — FeatureGrid, Pricing, Testimonials, FooterModern, NavbarModern.

## Agent workflow recommendation

Before writing a non-trivial page:

1. Call `list_components` or `find_components` for the main building blocks you expect to need.
2. Confirm signatures of anything you have not used recently via `references/component-api.md` or `scripts/dump_signatures.py`.
3. Only then compose the page.

This dramatically reduces hallucinated component names and wrong kwargs.
