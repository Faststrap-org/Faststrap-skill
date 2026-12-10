# Faststrap Quickstart

Copy-paste these templates to start building with Faststrap immediately.

---

## Minimal App

```python
from fasthtml.common import FastHTML, serve
from faststrap import add_bootstrap, Container, Hero, Button, Card, FooterModern

app = FastHTML()
add_bootstrap(app, mode="dark")

@app.get("/")
def home():
    return Container(
        Hero(
            title="My App",
            subtitle="Built with Faststrap + FastHTML",
            cta=Button("Get Started", variant="primary", size="lg"),
        ),
        FooterModern(brand="MyApp"),
    )

serve(port=5000)
```

---

## App with Auth + Dashboard

```python
from fasthtml.common import FastHTML, serve, RedirectResponse
from faststrap import (
    add_bootstrap, AuthLayout, DashboardLayout, SidebarNavItem,
    StatCard, Card, Button, FormGroup, Input, ThemeToggle,
)
from faststrap.presets import require_auth

app = FastHTML()
add_bootstrap(app, mode="dark")

# ── Auth ─────────────────────────────────────────────
@app.get("/login")
def login_page():
    return AuthLayout(
        FormGroup(Input(name="email", input_type="email"), label="Email"),
        FormGroup(Input(name="password", input_type="password"), label="Password"),
        Button("Sign In", type="submit", variant="primary", cls="w-100"),
        title="Welcome Back",
        brand_name="MyApp",
        footer_text="Don't have an account?",
        footer_link="/register",
        footer_link_text="Sign up",
    )

@app.post("/login")
def login(email: str, password: str, req):
    # Add your auth logic here
    req.session["user"] = {"email": email}
    return RedirectResponse("/dashboard", status_code=303)

# ── Dashboard ────────────────────────────────────────
@app.get("/dashboard")
@require_auth()
def dashboard(req):
    return DashboardLayout(
        StatCard("Revenue", "$12.4K", trend="+8%", trend_type="up"),
        StatCard("Users", "1,234", trend="+12%", trend_type="up"),
        StatCard("Orders", "89", trend="-3%", trend_type="down"),
        title="Dashboard",
        sidebar_items=[
            SidebarNavItem("Overview", icon="speedometer2", href="/dashboard", active=True),
            SidebarNavItem("Users", icon="people", href="/users"),
            SidebarNavItem("Settings", icon="gear", href="/settings"),
        ],
        user=ThemeToggle(),
        footer="© 2026 MyApp",
    )

serve(port=5000)
```

---

## Landing Page

```python
from fasthtml.common import FastHTML
from faststrap import (
    add_bootstrap, LandingLayout, Hero, Feature, FeatureGrid,
    PricingTier, PricingGroup, Testimonial, TestimonialSection,
    NavbarModern, FooterModern, Button, Container,
)
from faststrap import Fx

app = FastHTML()
add_bootstrap(app, mode="dark")

navbar = NavbarModern(
    brand="NovaFlow",
    items=[
        ("Features", "#features"),
        ("Pricing", "#pricing"),
        ("Testimonials", "#testimonials"),
    ],
)

@app.get("/")
def home():
    return LandingLayout(
        navbar=navbar,
        content=[
            # Hero
            Hero(
                title="Build faster with AI",
                subtitle="The platform that powers the next generation of apps",
                cta=Button("Start Free Trial", variant="primary", size="lg"),
            ),

            # Features
            FeatureGrid(
                Feature(icon="lightning-charge", title="Lightning Fast", description="Deploy in seconds, not hours."),
                Feature(icon="shield-check", title="Secure by Default", description="Enterprise-grade security built in."),
                Feature(icon="graph-up-arrow", title="Real-time Analytics", description="Monitor everything that matters."),
                columns=3,
                cls="py-5",
            ),

            # Pricing
            PricingGroup(
                PricingTier("Starter", 0, features=["5 projects", "1GB storage", "Community support"]),
                PricingTier("Pro", 29, features=["Unlimited projects", "100GB storage", "Priority support"], highlighted=True),
                PricingTier("Enterprise", 99, features=["Everything in Pro", "Custom integrations", "Dedicated support"]),
                title="Simple Pricing",
                subtitle="No hidden fees. Cancel anytime.",
                cls="py-5",
            ),

            # Testimonials
            TestimonialSection(
                Testimonial(quote="This changed how we build products.", author="Sarah Chen", role="CTO, TechCorp", rating=5),
                Testimonial(quote="Best developer experience I've had.", author="Mike Johnson", role="Lead Dev, StartupXYZ", rating=5),
                Testimonial(quote="We shipped 3x faster after switching.", author="Alex Rivera", role="Founder, AppCo", rating=5),
                cls="py-5",
            ),
        ],
        footer=FooterModern(
            brand="NovaFlow",
            tagline="Building the future of development.",
            columns=[
                {"title": "Product", "links": [{"text": "Features", "href": "/features"}, {"text": "Pricing", "href": "/pricing"}]},
                {"title": "Company", "links": [{"text": "About", "href": "/about"}, {"text": "Blog", "href": "/blog"}]},
            ],
            social_links=[
                {"icon": "twitter", "href": "https://twitter.com"},
                {"icon": "github", "href": "https://github.com"},
            ],
        ),
    )
```

---

## Form with HTMX Validation

```python
from fasthtml.common import FastHTML, Div
from faststrap import (
    add_bootstrap, Container, Card, FormGroup, Input, Button,
)
from faststrap.presets import toast_response

app = FastHTML()
add_bootstrap(app)

def signup_form(errors=None, values=None):
    errors = errors or {}
    values = values or {}
    return Div(
        Card(
            FormGroup(
                Input("name", value=values.get("name", ""), placeholder="Full name"),
                label="Name", error=errors.get("name"), is_invalid="name" in errors,
            ),
            FormGroup(
                Input("email", input_type="email", value=values.get("email", ""),
                      placeholder="you@example.com",
                      hx_post="/validate/email", hx_trigger="blur",
                      hx_target="#email-feedback", hx_swap="outerHTML"),
                label="Email", error=errors.get("email"), is_invalid="email" in errors,
            ),
            Div(id="email-feedback"),
            Button("Sign Up", type="submit", variant="primary"),
            hx_post="/signup", hx_target="#signup-card",
            title="Create Account",
        ),
        id="signup-card",
    )

@app.get("/")
def home():
    return Container(signup_form(), cls="py-5")

@app.post("/validate/email")
def validate_email(email: str = ""):
    if not email or "@" not in email:
        return Div("Enter a valid email.", id="email-feedback", cls="invalid-feedback d-block")
    return Div("Looks good!", id="email-feedback", cls="valid-feedback d-block")

@app.post("/signup")
def signup(name: str = "", email: str = ""):
    errors = {}
    if not name.strip(): errors["name"] = "Name is required."
    if not email.strip(): errors["email"] = "Email is required."
    if errors:
        return signup_form(errors=errors, values={"name": name, "email": email})
    return toast_response(Div("Welcome!"), message="Account created", variant="success")
```

---

## Data Dashboard with Live Metrics

```python
from fasthtml.common import FastHTML
from faststrap import (
    add_bootstrap, DashboardLayout, SidebarNavItem, ThemeToggle,
    DashboardGrid, StatCard, DataTable, FilterBar, Select,
)
from faststrap.presets import AutoRefresh

app = FastHTML()
add_bootstrap(app, mode="dark")

# Sample data
USERS = [
    {"name": "Alice", "email": "alice@example.com", "status": "Active"},
    {"name": "Bob", "email": "bob@example.com", "status": "Inactive"},
    {"name": "Carol", "email": "carol@example.com", "status": "Active"},
]

@app.get("/")
def dashboard():
    return DashboardLayout(
        # Metrics row (auto-refreshes every 10s)
        AutoRefresh(
            endpoint="/api/metrics",
            target="#metrics-row",
            interval=10000,
            content=Div(id="metrics-row", cls="mb-4"),
        ),
        # Data table
        FilterBar(
            Select(["All", "Active", "Inactive"], name="status"),
            endpoint="/api/users", hx_target="#user-table",
        ),
        DataTable(USERS, searchable=True, sortable=True, pagination=True, per_page=10),
        title="Admin Dashboard",
        sidebar_items=[
            SidebarNavItem("Dashboard", icon="speedometer2", href="/", active=True),
            SidebarNavItem("Users", icon="people", href="/users"),
        ],
        user=ThemeToggle(),
    )

@app.get("/api/metrics")
def metrics():
    return Div(
        id="metrics-row",
        cls="row g-3",
    )  # Return fresh StatCard row
```

---

## Custom CSS Theme File

Create `assets/css/custom.css`:

```css
@import url("./_brand.css");

:root {
  --brand-primary: #6366f1;
  --brand-accent: #22d3ee;
  --brand-danger: #ef4444;
  --radius-sm: 0.375rem;
  --radius-md: 0.5rem;
  --radius-lg: 0.75rem;
  --space-sm: 0.75rem;
  --space-md: 1.5rem;
  --space-lg: 2.25rem;
}

[data-bs-theme="light"] {
  --brand-shell: #f8fafc;
  --brand-surface: rgba(255, 255, 255, 0.9);
  --brand-border: rgba(15, 23, 42, 0.08);
  --brand-text: #0f172a;
  --brand-muted: #64748b;
}

[data-bs-theme="dark"] {
  --brand-shell: #0b1120;
  --brand-surface: rgba(15, 23, 42, 0.6);
  --brand-border: rgba(148, 163, 184, 0.1);
  --brand-text: #e2e8f0;
  --brand-muted: #94a3b8;
}

body {
  background: var(--brand-shell);
  color: var(--brand-text);
}

.btn-primary {
  background: linear-gradient(135deg, var(--brand-primary), #4f46e5);
  border: none;
  box-shadow: 0 4px 14px rgba(99, 102, 241, 0.3);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
}
```

Mount it:

```python
from fasthtml.common import FastHTML, Link
from faststrap import add_bootstrap

app = FastHTML(hdrs=[])
add_bootstrap(app, mode="dark")
app.hdrs.append(Link(rel="stylesheet", href="/assets/css/custom.css"))
```

---

## Import Cheat Sheet

```python
# Core
from fasthtml.common import FastHTML, serve
from faststrap import add_bootstrap

# Layout
from faststrap import Container, Row, Col, Stack, Cluster, Center
from faststrap import Hero, PageHeader, DashboardGrid, AspectRatio, Separator

# Layouts (full page shells)
from faststrap import AuthLayout, DashboardLayout, LandingLayout

# Forms
from faststrap import (
    Button, Input, Select, MultiSelect, Checkbox, Radio, Switch, Range,
    Form, FormGroup, FormSection, FormErrorSummary, FormWizard, WizardStep,
    FloatingLabel, InputGroup, InputGroupText, FileInput,
    SearchableSelect, ToggleGroup, ThemeToggle,
    DateRangePicker, CalendarDatePicker, ExportButton,
    OTPInput, OTPInputGroup,
)

# Display
from faststrap import (
    Card, Badge, StatusBadge, BadgeGroup, Tag, Kbd,
    Avatar, AvatarGroup,
    Table, THead, TBody, TRow, TCell, DataTable,
    StatCard, MetricCard, TrendCard, KPICard, ResultCard,
    Image, Figure, Chart, Markdown, Mermaid, Svg,
    EmptyState, TextClamp, Sheet, SSETarget,
    CodeBlock, JsonViewer, KeyValueList, RecordDetail,
    Stepper, StepperStep, Timeline, TimelineItem,
)

# Feedback
from faststrap import (
    Alert, Toast, SimpleToast, ToastContainer,
    ModernToast, ModernToastStack,
    Modal, ConfirmDialog,
    Spinner, Progress, ProgressBar,
    Placeholder, PlaceholderCard, PlaceholderButton,
    ErrorPage,
)

# Navigation
from faststrap import (
    Navbar, GlassNavbar, SidebarNavbar, SidebarNavItem,
    Tabs, TabPane, Accordion, AccordionItem,
    Dropdown, DropdownItem, DropdownDivider,
    Breadcrumb, Pagination, Drawer,
    BottomNav, BottomNavItem,
    Scrollspy, CommandPalette, CommandItem,
)

# Patterns
from faststrap import (
    Feature, FeatureGrid,
    PricingTier, PricingGroup,
    Testimonial, TestimonialSection,
    FooterModern,
)

# Visual Effects
from faststrap import Fx

# Presets
from faststrap.presets import (
    ActiveSearch, AutoRefresh, InfiniteScroll, LazyLoad,
    LoadingButton, PollUntil,
)
from faststrap.presets import toast_response, require_auth
```
