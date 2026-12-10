# Visual Design Patterns

This file is the pattern library for the **Dark Glass** direction (see `style-directions.md`): concrete, extractable
patterns from the Faststrap showcase apps. Use it when the chosen direction is Dark Glass (AI product launches,
showcases, creative demos). For other directions use their tokens instead, and borrow only direction-neutral
patterns (eyebrow labels P-07, stat strip P-05, table/form overrides when the app is dark). Do not use it for
dense data/ML tools. Keep to one or two glass surfaces per view and keep body text at 4.5:1 contrast.

> **Design bar:** Premium = precision + restraint. Use 4–8px radii for cards and controls. Reserve 0px for
> section dividers. Reserve 2–3px for accent lines, not 4–5px bars. Bubbles (999px/1.25rem radii on
> nav links, cards, inputs) signal "stock Bootstrap". Sharp geometry signals product maturity.
> Avoid `border-radius: 999px` except on avatar initials, badges, and pills that semantically ARE pills.

---

## Source files

| App | File | Theme | Page type |
|-----|------|-------|-----------|
| NovaFlow AI | `showcase/novaflow_ai_saas.py` | Indigo + purple, dark/light | SaaS landing |
| Northstar Ops | `showcase/northstar_ops_dashboard.py` | Indigo + cyan, dark/light | Analytics dashboard |
| Agency Portfolio | `showcase/agency_portfolio.py` | Dark creative | Agency/portfolio |
| Hotel Booking | `showcase/hotel_booking_showcase.py` | Navy/gold | Booking/company |
| Furniture Store | `showcase/furniture_store_showcase.py` | Warm, light-first | Product/catalogue |

---

## P-01 · Dark radial page atmosphere

**Source:** `novaflow_ai_saas.py`, `northstar_ops_dashboard.py`
**Use for:** Any dark-themed SaaS, dashboard, or creative site

```css
.myapp {
  min-height: 100vh;
  background:
    radial-gradient(circle at 0% 0%, rgba(106, 111, 245, 0.28), transparent 24%),
    radial-gradient(circle at 100% 8%, rgba(77, 171, 247, 0.18), transparent 22%),
    linear-gradient(180deg, #08101f 0%, #0b1324 42%, #0f172a 100%);
  color: #e2e8f0;
}
```

Light mode counterpart:
```css
.myapp[data-bs-theme="light"] {
  background:
    radial-gradient(circle at 0% 0%, rgba(106, 111, 245, 0.12), transparent 26%),
    radial-gradient(circle at 100% 10%, rgba(77, 171, 247, 0.10), transparent 24%),
    linear-gradient(180deg, #eef4ff 0%, #f5f8fd 48%, #eef3fa 100%);
  color: #0f172a;
}
```

---

## P-02 · Mixed dark-to-light section split (contact form transition)

**Source:** `novaflow_ai_saas.py`
**Use for:** SaaS landing pages with a dark hero transitioning into a light body

```css
.nova-app {
  background:
    radial-gradient(circle at top left, rgba(91, 108, 255, 0.18), transparent 32%),
    radial-gradient(circle at 85% 18%, rgba(124, 92, 252, 0.18), transparent 22%),
    linear-gradient(180deg, #0b1120 0%, #0f172a 42%, #f6f8fc 42%, #f6f8fc 100%);
}
```

The CSS `linear-gradient` hard-stop at 42% creates the visual split between a dark hero half and a light body half — no extra wrappers needed.

---

## P-03 · Flat glass navbar (sticky bar — not a floating pill)

**Source:** `novaflow_ai_saas.py` (redesigned)
**Use for:** Marketing sites, SaaS landing — any page where the navbar spans full width

```css
/* The bar IS the border — no outer container padding, no pill shape */
.nova-nav-wrap {
  position: sticky;
  top: 0;
  z-index: 20;
  padding: 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
  background: rgba(8, 14, 28, 0.82);
  backdrop-filter: blur(22px) saturate(1.5);
  -webkit-backdrop-filter: blur(22px) saturate(1.5);
}

.nova-navbar {
  background: transparent;
  border: none;
  border-radius: 0;   /* not a pill — a bar */
  box-shadow: none;
  padding-top: 0.75rem;
  padding-bottom: 0.75rem;
}

.nova-navbar .nav-link {
  color: rgba(203, 213, 225, 0.78);
  font-size: 0.86rem;
  font-weight: 500;
  border-radius: 4px;  /* small for hover bg only, not the link shape */
  padding: 0.4rem 0.8rem !important;
  transition: color 0.15s ease, background 0.15s ease;
}

.nova-navbar .nav-link:hover,
.nova-navbar .nav-link:focus-visible {
  color: #fff;
  background: rgba(255, 255, 255, 0.07);
}

.nova-navbar .btn {
  font-size: 0.84rem;
  font-weight: 600;
  border-radius: 5px;
  padding: 0.4rem 1rem;
}

.nova-navbar .btn-primary {
  box-shadow:
    0 1px 0 rgba(255, 255, 255, 0.12) inset,
    0 0 0 1px rgba(91, 108, 255, 0.45),
    0 6px 20px rgba(91, 108, 255, 0.24);
}

[data-bs-theme="light"] .nova-nav-wrap {
  background: rgba(255, 255, 255, 0.92);
  border-bottom-color: rgba(15, 23, 42, 0.08);
}
[data-bs-theme="light"] .nova-navbar .nav-link { color: rgba(51, 65, 85, 0.8); }
[data-bs-theme="light"] .nova-navbar .nav-link:hover { color: #0f172a; background: rgba(15, 23, 42, 0.05); }
```

**Python:**
```python
# NavbarModern has no container_cls; wrap it in your own Div to get the sticky glass bar.
Div(
    NavbarModern(
        brand=Div(Span(Icon("lightning-charge"), cls="brand-mark me-2"), "AppName", cls="d-flex align-items-center fw-bold"),
        items=[...],  # your nav link items
        cls="nova-navbar",
    ),
    cls="nova-nav-wrap",
)
```

---

## P-04 · Hero display headline

**Source:** `novaflow_ai_saas.py`
**Use for:** Any app hero section

```css
.hero-display {
  font-size: clamp(3rem, 7vw, 5.8rem);
  line-height: 0.94;
  letter-spacing: -0.05em;
  color: #f8fbff;
}

@media (max-width: 991.98px) {
  .hero-display { font-size: clamp(2.6rem, 13vw, 4.2rem); }
}

[data-bs-theme="light"] .hero-display { color: #0f172a; }
```

**Python:**
```python
from fasthtml.common import H1
H1("Build faster.\nShip smarter.", cls=f"hero-display fw-black mb-4 {Fx.base} {Fx.fade_in}")
```

---

## P-05 · Stat pills / social proof strip

**Source:** `novaflow_ai_saas.py`
**Use for:** Below hero CTA — "trusted by 12,000+ teams" style

```css
.stat-pill {
  border: 1px solid rgba(255, 255, 255, 0.08);
  background: rgba(255, 255, 255, 0.04);
  color: #f8fbff;
  border-radius: 1rem;
  padding: 0.85rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 600;
}
[data-bs-theme="light"] .stat-pill {
  border-color: rgba(15, 23, 42, 0.08);
  background: rgba(255, 255, 255, 0.88);
  color: #0f172a;
}
```

**Python:**
```python
Row(
    Col(Div(Strong("12,000+"), P("Teams", cls="mb-0 text-muted small"), cls="stat-pill text-center"), cls="col"),
    Col(Div(Strong("99.9%"), P("Uptime SLA", cls="mb-0 text-muted small"), cls="stat-pill text-center"), cls="col"),
    Col(Div(Strong("4.9★"), P("On G2", cls="mb-0 text-muted small"), cls="stat-pill text-center"), cls="col"),
    cls="g-2 mt-4",
)
```

---

## P-06 · Logo rail (trusted-by strip)

**Source:** `novaflow_ai_saas.py`
**Use for:** Social proof between hero and features

```css
.logo-rail {
  border-top: 1px solid rgba(15, 23, 42, 0.08);
  border-bottom: 1px solid rgba(15, 23, 42, 0.08);
  background: rgba(255, 255, 255, 0.78);
  backdrop-filter: blur(10px);
}

.logo-pill {
  border: 1px solid rgba(15, 23, 42, 0.08);
  background: rgba(255, 255, 255, 0.85);
  color: #334155;
  border-radius: 999px;
  padding: 0.6rem 1.1rem;
  font-weight: 700;
  font-size: 0.9rem;
}
```

---

## P-07 · Section kicker / eyebrow label

**Source:** `novaflow_ai_saas.py`, `northstar_ops_dashboard.py`
**Use for:** Above section headlines — "FEATURES", "WHY NOVAFLOW", etc.

```css
.section-kicker {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.42rem 0.78rem;
  border-radius: 999px;
  background: rgba(106, 111, 245, 0.14);
  color: #c7d2fe;
  font-size: 0.82rem;
  font-weight: 700;
  letter-spacing: 0.03em;
  text-transform: uppercase;
}
[data-bs-theme="light"] .section-kicker { background: rgba(106,111,245,0.12); color: #4451d6; }
```

**Python:**
```python
Span(Icon("stars"), " Features", cls="section-kicker mb-3")
```

---

## P-08 · Feature card with hover lift and gradient top bar

**Source:** `novaflow_ai_saas.py`
**Use for:** Feature grid sections — primary selling-point cards

```css
.feature-card {
  position: relative;
  overflow: hidden;
  height: 100%;
  padding: 1.5rem;
  border-radius: 1.25rem;
  background: rgba(255, 255, 255, 0.88);
  border: 1px solid rgba(15, 23, 42, 0.08);
  box-shadow: 0 18px 50px rgba(15, 23, 42, 0.06);
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  color: #0f172a;
}

.feature-card::before {
  content: "";
  position: absolute;
  inset: 0 auto auto 0;
  width: 100%;
  height: 4px;
  background: linear-gradient(90deg, rgba(91, 108, 255, 0.95), rgba(124, 92, 252, 0.5));
}

.feature-card:hover {
  transform: translateY(-6px);
  border-color: rgba(91, 108, 255, 0.18);
  box-shadow: 0 28px 70px rgba(15, 23, 42, 0.10);
}

.feature-icon {
  width: 3.2rem;
  height: 3.2rem;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border-radius: 1rem;
  margin-bottom: 1rem;
  font-size: 1.25rem;
}
```

**Python:**
```python
def FeatureCard(icon, title, desc, icon_bg="bg-primary-subtle", delay=""):
    return Div(
        Div(Icon(icon), cls=f"feature-icon {icon_bg}"),
        H4(title, cls="fw-bold mb-2"),
        P(desc, cls="text-muted mb-0 small"),
        cls=f"feature-card {Fx.base} {Fx.fade_in} {delay}",
    )

Row(
    Col(FeatureCard("lightning-charge", "Fast deploy", "...", delay=Fx.delay_sm), cls="col-md-4"),
    Col(FeatureCard("shield-check", "Zero downtime", "...", delay=Fx.delay_md), cls="col-md-4"),
    Col(FeatureCard("graph-up-arrow", "Real-time analytics", "...", delay=Fx.delay_lg), cls="col-md-4"),
    cls="g-4 mt-2",
)
```

---

## P-09 · Glassmorphism data card (dashboard)

**Source:** `northstar_ops_dashboard.py` (redesigned)
**Use for:** Dashboard KPI cards, data panels, filter containers

Dark:
```css
.northstar-data-card,
.northstar-grid-card {
  border: 1px solid rgba(255, 255, 255, 0.07) !important;
  border-radius: 8px !important;  /* NOT 1.45rem — sharp, architectural */
  background: linear-gradient(180deg,
    rgba(255, 255, 255, 0.045),
    rgba(255, 255, 255, 0.025)) !important;
  backdrop-filter: blur(14px);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.05),
    0 16px 48px rgba(2, 6, 23, 0.2);
}
```

Light:
```css
[data-bs-theme="light"] .northstar-data-card,
[data-bs-theme="light"] .northstar-grid-card {
  border-color: rgba(15, 23, 42, 0.08) !important;
  background: linear-gradient(180deg,
    rgba(255, 255, 255, 0.98),
    rgba(246, 249, 255, 0.96)) !important;
  backdrop-filter: none;
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.9),
    0 2px 8px rgba(15, 23, 42, 0.05),
    0 12px 40px rgba(15, 23, 42, 0.06);
}
```

Thin accent top bar (on metric cards only — 2px, not 4px):
```css
.northstar-grid-card {
  overflow: hidden;
  position: relative;
}
.northstar-grid-card::before {
  content: "";
  position: absolute;
  inset: 0 0 auto 0;
  height: 2px;  /* 2px — precise, not a chunky bar */
  background: linear-gradient(90deg, rgba(106, 111, 245, 0.9), rgba(77, 171, 247, 0.15));
}
```

---

## P-10 · Sidebar nav link (dashboard sidebar)

**Source:** `northstar_ops_dashboard.py` (redesigned)
**Use for:** `DashboardLayout` + `SidebarNavbar` or custom sidebar

```css
.northstar-nav-link {
  display: flex;
  align-items: center;
  gap: 0.7rem;
  padding: 0.65rem 0.82rem;
  border-radius: 5px;   /* NOT 1rem — tight, precise */
  color: rgba(203, 213, 225, 0.7);
  text-decoration: none;
  font-size: 0.86rem;
  font-weight: 500;
  letter-spacing: 0.01em;
  transition: color 0.15s ease, background 0.15s ease;
}

.northstar-nav-link:hover,
.northstar-nav-link:focus-visible {
  color: #e2e8f0;
  background: rgba(255, 255, 255, 0.06);
  /* No translateX — active indicator is the left bar, not motion */
}

/* LEFT ACCENT BAR active state — not a gradient bubble */
.northstar-nav-link.active {
  color: #fff;
  background: rgba(106, 111, 245, 0.12);
  border-left: 2px solid #6a6ff5;
  padding-left: calc(0.82rem - 2px);
  /* No box-shadow glow — clean and precise */
}

[data-bs-theme="light"] .northstar-nav-link { color: rgba(51, 65, 85, 0.78); }
[data-bs-theme="light"] .northstar-nav-link:hover { color: #0f172a; background: rgba(15, 23, 42, 0.05); }
[data-bs-theme="light"] .northstar-nav-link.active {
  color: #3b4ee0;
  background: rgba(106, 111, 245, 0.08);
  border-left-color: #5b6cff;
}
```

```python
def sidebar_link(icon_name, label, href="#", active=False):
    return A(
        Span(Icon(icon_name), cls="fs-5"),
        Span(label),
        href=href,
        cls=f"northstar-nav-link{' active' if active else ''}",
    )
```

---

## P-11 · Sidebar shell (backdrop + border)

**Source:** `northstar_ops_dashboard.py`
**Use for:** Overriding `DashboardLayout` sidebar's default appearance

Dark:
```css
.myapp-shell #sidebar-wrapper {
  background: linear-gradient(180deg, rgba(9,17,31,0.96), rgba(11,18,35,0.92)) !important;
  border-right: 1px solid rgba(255,255,255,0.06) !important;
  backdrop-filter: blur(18px);
  box-shadow: 24px 0 60px rgba(2,6,23,0.25);
}
```
Light:
```css
[data-bs-theme="light"] .myapp-shell #sidebar-wrapper {
  background: linear-gradient(180deg, rgba(255,255,255,0.98), rgba(242,247,255,0.96)) !important;
  border-right: 1px solid rgba(15,23,42,0.08) !important;
  box-shadow: 18px 0 50px rgba(15,23,42,0.08);
}
```

---

## P-12 · Brand mark / logo badge

**Source:** `novaflow_ai_saas.py`, `northstar_ops_dashboard.py` (redesigned)
**Use for:** Navbar brand, sidebar top

```css
.nova-brand-mark,
.northstar-brand-mark {
  width: 1.9rem;
  height: 1.9rem;
  border-radius: 6px;   /* NOT 1rem — a mark, not a bubble */
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #5B6CFF, #4DABF7);
  color: #fff;
  font-size: 0.85rem;
  box-shadow: 0 2px 12px rgba(91, 108, 255, 0.38);
  flex-shrink: 0;
}
```

```python
brand = Div(
    Span(Icon("lightning-charge"), cls="brand-mark me-2"),
    Strong("AppName"),
    cls="d-flex align-items-center",
)
```

---

## P-13 · Dark-mode table overrides

**Source:** `northstar_ops_dashboard.py` (redesigned)
**Use for:** `DataTable` inside dark dashboard shells

```css
.northstar-table-shell .table {
  --bs-table-bg: transparent;
  --bs-table-color: #cbd5e1;
  --bs-table-border-color: rgba(255, 255, 255, 0.06);
  --bs-table-striped-bg: rgba(255, 255, 255, 0.018);
  --bs-table-hover-bg: rgba(106, 111, 245, 0.07);
  margin-bottom: 0;
}

.northstar-table-shell th {
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;  /* tighter small-caps feel */
  color: rgba(165, 180, 252, 0.85);
  background: rgba(255, 255, 255, 0.025);
}

.northstar-table-shell .page-link {
  border-radius: 5px !important;  /* NOT 0.75rem — sharp */
  border: 1px solid rgba(255, 255, 255, 0.07);
  background: rgba(255, 255, 255, 0.03);
  color: #cbd5e1;
  transition: background 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}

.northstar-table-shell .page-item.active .page-link {
  background: #5b6cff;  /* flat colour — not a gradient */
  border-color: transparent;
  box-shadow: 0 4px 12px rgba(91, 108, 255, 0.28);
}

[data-bs-theme="light"] .northstar-table-shell .table {
  --bs-table-color: #1e293b;
  --bs-table-border-color: rgba(15, 23, 42, 0.07);
  --bs-table-striped-bg: rgba(15, 23, 42, 0.018);
  --bs-table-hover-bg: rgba(106, 111, 245, 0.05);
}
[data-bs-theme="light"] .northstar-table-shell th {
  color: #3b4ee0;
  background: rgba(106, 111, 245, 0.05);
}
```

---

## P-14 · Dark-mode form inputs

**Source:** `northstar_ops_dashboard.py` (redesigned)
**Use for:** Filter bars, form cards, search inputs inside dark shells

```css
.northstar-filter-bar .form-select,
.northstar-filter-bar .form-control,
.northstar-data-card .form-select,
.northstar-data-card .form-control {
  border-radius: 5px;  /* NOT 0.95rem — precise */
  border: 1px solid rgba(255, 255, 255, 0.08);
  background: rgba(255, 255, 255, 0.04);
  color: #f0f4ff;
  font-size: 0.875rem;
}

.northstar-filter-bar .form-select:focus,
.northstar-filter-bar .form-control:focus,
.northstar-data-card .form-select:focus,
.northstar-data-card .form-control:focus {
  border-color: rgba(106, 111, 245, 0.4);
  box-shadow: 0 0 0 3px rgba(106, 111, 245, 0.1);
}

.northstar-filter-bar .form-label,
.northstar-data-card .form-label {
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.06em;  /* small-caps, not just uppercase */
  text-transform: uppercase;
  color: rgba(148, 163, 184, 0.78);
}

.northstar-filter-bar .btn,
.northstar-data-card .btn {
  min-height: 2.6rem;
  border-radius: 5px;  /* NOT 0.9rem */
  font-weight: 600;
  font-size: 0.85rem;
}

[data-bs-theme="light"] .northstar-filter-bar .form-select,
[data-bs-theme="light"] .northstar-data-card .form-select,
[data-bs-theme="light"] .northstar-filter-bar .form-control,
[data-bs-theme="light"] .northstar-data-card .form-control {
  border-color: rgba(15, 23, 42, 0.09);
  background: rgba(255, 255, 255, 0.96);
  color: #0f172a;
}
[data-bs-theme="light"] .northstar-filter-bar .form-label,
[data-bs-theme="light"] .northstar-data-card .form-label { color: #64748b; }
```

---

## P-15 · Testimonial cards (dark themes)

**Source:** `novaflow_ai_saas.py`
**Use for:** Dark testimonial sections

```css
.testimonials-section .card {
  position: relative;
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 1.3rem;
  background: rgba(255, 255, 255, 0.06);
  color: #e2e8f0;
  box-shadow: 0 20px 60px rgba(2, 8, 23, 0.18);
}

.testimonials-section .card::before {
  content: "\201C";
  position: absolute;
  top: 1rem; right: 1.25rem;
  font-size: 4rem;
  line-height: 1;
  color: rgba(255, 255, 255, 0.08);
  font-weight: 700;
}

[data-bs-theme="light"] .testimonials-section .card {
  border-color: rgba(15,23,42,0.08);
  background: rgba(255,255,255,0.92);
  color: #0f172a;
  box-shadow: 0 18px 54px rgba(15,23,42,0.08);
}
```

---

## P-16 · CTA glassmorphism card

**Source:** `novaflow_ai_saas.py`
**Use for:** Bottom-of-page CTA with email capture

```css
.cta-card {
  max-width: 56rem;
  margin-inline: auto;
  border: 1px solid rgba(255, 255, 255, 0.10);
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(16px);
  border-radius: 1.4rem;
  box-shadow: 0 24px 70px rgba(0, 0, 0, 0.24);
  padding: 3rem;
}

.cta-card .form-control {
  border-radius: 0.9rem;
  min-height: 3.15rem;
  border-color: rgba(255, 255, 255, 0.10);
  background: rgba(255, 255, 255, 0.95);
}

.cta-card .btn-primary {
  box-shadow: 0 18px 36px rgba(91, 108, 255, 0.26);
  min-height: 3rem;
  font-weight: 700;
}

[data-bs-theme="light"] .cta-card {
  border-color: rgba(15,23,42,0.08);
  background: rgba(255,255,255,0.88);
  box-shadow: 0 24px 70px rgba(15,23,42,0.08);
}
```

---

## P-17 · Pricing cards with hover lift + top bar

**Source:** `novaflow_ai_saas.py`
**Use for:** Wrapping `PricingGroup` / `PricingTier`

```css
.pricing-group .card {
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(15, 23, 42, 0.08);
  border-radius: 1.35rem;
  box-shadow: 0 18px 54px rgba(15, 23, 42, 0.07);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  color: #0f172a;
}
.pricing-group .card::before {
  content: "";
  position: absolute;
  inset: 0 0 auto 0;
  height: 5px;
  background: linear-gradient(90deg, rgba(91,108,255,0.9), rgba(124,92,252,0.35));
}
.pricing-group .card:hover { transform: translateY(-6px); box-shadow: 0 30px 80px rgba(15,23,42,0.10); }
.pricing-group .card.border-primary {
  transform: translateY(-0.35rem);
  border-color: rgba(91,108,255,0.25) !important;
  box-shadow: 0 28px 70px rgba(91,108,255,0.16);
}
```

---

## P-18 · Radial glow blob (decorative background element)

**Source:** `novaflow_ai_saas.py`
**Use for:** Decorative atmospheric depth behind hero or sections

```css
.glow-blob {
  position: absolute;
  border-radius: 999px;
  background: radial-gradient(circle, rgba(91, 108, 255, 0.28), transparent 70%);
  filter: blur(40px);
  pointer-events: none;
  z-index: 0;
}
/* Place sections as z-index: 1 to sit above the blob */
.content-section { position: relative; z-index: 1; }
```

HTML equivalent:
```python
Div(cls="glow-blob", style="width:24rem;height:24rem;inset:8rem auto auto -10rem;")
```

---

## P-19 · Grid mesh overlay (subtle background texture)

**Source:** `novaflow_ai_saas.py`
**Use for:** Dark hero sections — adds cinematic depth

```css
.mesh-overlay {
  position: fixed;
  inset: 0;
  pointer-events: none;
  background-image:
    linear-gradient(rgba(255,255,255,0.04) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.04) 1px, transparent 1px);
  background-size: 32px 32px;
  mask-image: linear-gradient(180deg, rgba(0,0,0,0.45), transparent 70%);
  z-index: 0;
}
```

```python
Div(cls="mesh-overlay")  # place inside app root, behind all content
```

---

## P-20 · Pure SVG sparkline (no external libraries)

**Source:** `northstar_ops_dashboard.py`
**Use for:** TrendCard, MetricCard, inline data visualizations

```python
def sparkline(values: list[float], *, stroke: str = "#6A6FF5") -> str:
    width, height = 180, 58
    min_v, max_v = min(values), max(values)
    spread = max(max_v - min_v, 1)
    step = width / max(len(values) - 1, 1)
    points = [
        f"{i * step:.1f},{height - ((v - min_v) / spread) * (height - 10) - 5:.1f}"
        for i, v in enumerate(values)
    ]
    last_x, last_y = points[-1].split(",")
    return f"""<svg viewBox="0 0 {width} {height}" width="{width}" height="{height}" fill="none">
      <polyline points="{' '.join(points)}" stroke="{stroke}" stroke-width="3"
                fill="none" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="{last_x}" cy="{last_y}" r="4" fill="{stroke}"/>
    </svg>"""

# Usage
TrendCard("ARR", "$2.9M", sparkline=sparkline([1.8,2.1,2.4,2.6,2.8,2.9]), sparkline_safe=True, delta="+12%", delta_type="up")
```

---

## P-21 · Area+line trend chart SVG

**Source:** `northstar_ops_dashboard.py`
**Use for:** Full-width trend charts in dashboard cards

```python
def trend_svg_area(values: list[float], labels: list[str], *, stroke: str, fill: str) -> str:
    width, height, padding = 560, 220, 20
    min_v, max_v = min(values), max(values)
    spread = max(max_v - min_v, 1)
    step = (width - padding * 2) / max(len(values) - 1, 1)
    points = [
        f"{padding + i * step:.1f},{height - padding - ((v - min_v) / spread) * (height - padding * 2):.1f}"
        for i, v in enumerate(values)
    ]
    area_pts = " ".join(points + [f"{width-padding},{height-padding}", f"{padding},{height-padding}"])
    label_nodes = "".join(
        f'<text x="{padding + i * step:.1f}" y="{height-4}" fill="rgba(148,163,184,0.82)" '
        f'font-size="12" text-anchor="middle">{labels[i]}</text>'
        for i in range(len(labels))
    )
    return f"""<svg viewBox="0 0 {width} {height}" width="100%" height="{height}">
      <defs>
        <linearGradient id="areaGrad" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stop-color="{fill}" stop-opacity="0.34"/>
          <stop offset="100%" stop-color="{fill}" stop-opacity="0.03"/>
        </linearGradient>
      </defs>
      <polygon points="{area_pts}" fill="url(#areaGrad)"/>
      <polyline points="{' '.join(points)}" fill="none" stroke="{stroke}" stroke-width="4"
                stroke-linecap="round" stroke-linejoin="round"/>
      {label_nodes}
    </svg>"""
```

---

## P-22 · Health status badge (inline status indicator)

**Source:** `northstar_ops_dashboard.py`
**Use for:** DataTable status columns, list items

```python
def health_badge(status: str) -> Any:
    variant_map = {"Healthy": "success", "Watch": "warning", "At Risk": "danger"}
    icon_map = {"Healthy": "check-circle-fill", "Watch": "exclamation-triangle-fill", "At Risk": "x-circle-fill"}
    v = variant_map.get(status, "secondary")
    i = icon_map.get(status, "circle")
    return Badge(Icon(i, cls=f"me-1"), status, variant=v, cls="rounded-pill")
```

---

## Application rules for these patterns

1. **Geometry first** — Use 4–8px `border-radius` for cards, controls, buttons, and nav items. Reserve `999px` only for semantic pills (badges, status indicators, avatar initials). Bubbly 1rem+ radii on cards and nav links = stock Bootstrap.
2. **Accent lines, not bars** — Use 2px for subtle top-rule accents on cards. Use 3px max for featured/highlighted items. `4–5px` is chunky and heavy.
3. **Left-bar active state in sidebars** — `border-left: 2px solid accent` + subtle background tint. Not a full-bleed gradient bubble.
4. **Always combine with Fx** — a feature card without `Fx.fade_in + Fx.hover_lift` will look static and flat.
5. **Always scope CSS to a root class** — use `.myapp-shell` or `.myapp` on the root `Div` so styles don't bleed.
6. **Always provide light-mode counterparts** — every dark CSS block needs a `[data-bs-theme="light"]` variant.
7. **Bootstrap for space, CSS for surface** — use `p-4`, `gap-3`, `mb-4`, `col-md-6` for layout. Use `.data-card` for the background, blur, and border.
8. **Never invent from scratch** — use P-08 for feature cards, P-09 for dashboard cards, P-03 for navbar, P-10 for sidebar links. Adapt; don't improvise.
