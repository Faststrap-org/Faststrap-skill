# Full-Page Architectural Blueprints

Use these end-to-end page archetypes to build complete, production-ready Faststrap applications. Each blueprint combines page layout, custom theme tokens, HTMX handlers, component defaults, and responsiveness in one coherent mental model.

> **Direction note.** These four blueprints are written in the Dark Glass direction. For data science and ML
> tools prefer `ml-dashboard-archetypes.md` (Quiet Utility, light/auto, no custom CSS). Archetypes 2 and 4 below
> use adaptive Bootstrap classes so they also work in light mode; Archetypes 1 and 3 stay deliberately dark.

---

## Archetype 1: Modern AI / SaaS Workspace

**Best for:** AI assistants, prompt studios, LLM playgrounds, copilot workspaces.  
**Key Features:** Radial page atmosphere, sticky glass header, sidebar project list, live streaming response canvas, token counters, prompt composer with submit loading states.

```python
"""Modern AI Studio Workspace — Full-Page Archetype."""
from fasthtml.common import (
    Div, Form, H4, H6, Main, P, Script, Small, Span, Style, Textarea, Title,
    FastHTML, serve,
)
from faststrap import (
    add_bootstrap, set_component_defaults, Container, Row, Col, Stack,
    Card, Badge, Button, Icon, Spinner, ThemeToggle, Fx, SSETarget,
)
from faststrap.presets import LoadingButton, SSEStream, sse_event

app = FastHTML()
add_bootstrap(app, mode="dark", font_family="Inter", font_weights=[400, 500, 600, 700])

# Configure consistent global defaults
set_component_defaults("Button", size="sm", css_vars={"--bs-btn-border-radius": "8px"})
set_component_defaults("Card", css_vars={"--bs-card-border-radius": "12px"})

CUSTOM_CSS = """
:root {
  --app-bg: #070c18;
  --panel-bg: rgba(15, 23, 42, 0.75);
  --border-subtle: rgba(255, 255, 255, 0.07);
  --accent-glow: rgba(99, 102, 241, 0.18);
}
body {
  background:
    radial-gradient(circle at 0% 0%, rgba(99, 102, 241, 0.22), transparent 30%),
    radial-gradient(circle at 100% 10%, rgba(56, 189, 248, 0.15), transparent 28%),
    linear-gradient(180deg, #070c18 0%, #0b1329 100%);
  color: #e2e8f0;
  min-height: 100vh;
}
.workspace-card {
  background: var(--panel-bg);
  border: 1px solid var(--border-subtle);
  backdrop-filter: blur(16px);
}
.prompt-box {
  background: rgba(11, 19, 38, 0.95);
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  color: #f8fafc;
}
.prompt-box:focus {
  background: rgba(15, 23, 42, 1);
  border-color: #6366f1;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.25);
  color: #fff;
}
"""

@app.get("/")
def ai_workspace():
    return (
        Title("NovaAI — Studio Workspace"),
        Style(CUSTOM_CSS),
        Container(
            # Top Glass Navigation Bar
            Row(
                Col(
                    Cluster(
                        Span("⚡", cls="fs-4 me-2"),
                        H4("NovaAI Studio", cls="mb-0 fw-bold tracking-tight text-white"),
                        Badge("v2.4 Pro", variant="primary", pill=True, cls="ms-2"),
                        align="center",
                    ),
                    span=12, md=6, cls="mb-2 mb-md-0",
                ),
                Col(
                    Cluster(
                        ThemeToggle(current_theme="dark"),
                        Button(Icon("gear"), variant="secondary", outline=True),
                        Button("Deploy Agent", variant="primary", cls="fw-semibold px-3"),
                        gap=2, justify="end",
                    ),
                    span=12, md=6,
                ),
                cls="py-3 mb-4 border-bottom border-secondary border-opacity-25 align-items-center",
            ),
            # Main Workspace Split (Sidebar + Canvas)
            Row(
                # Left Sidebar (Models & History)
                Col(
                    Card(
                        H6("Workspace Models", cls="fw-bold text-uppercase text-muted fs-7 mb-3"),
                        Stack(
                            Button("🤖 Claude 3.7 Sonnet", variant="dark", cls="w-100 text-start py-2 mb-1 active border-primary"),
                            Button("⚡ DeepSeek R1", variant="dark", outline=True, cls="w-100 text-start py-2 mb-1"),
                            Button("🧠 Gemini 2.0 Pro", variant="dark", outline=True, cls="w-100 text-start py-2"),
                            gap=1,
                        ),
                        H6("Recent Sessions", cls="fw-bold text-uppercase text-muted fs-7 mt-4 mb-2"),
                        Stack(
                            P("📄 FastStrap Component Audit", cls="small mb-1 text-truncate cursor-pointer text-light"),
                            P("📊 Fintech Dashboard SSE", cls="small mb-1 text-truncate cursor-pointer text-muted"),
                            P("🛡️ Auth & RBAC Flow", cls="small mb-0 text-truncate cursor-pointer text-muted"),
                            gap=1,
                        ),
                        cls="workspace-card p-3 mb-3",
                    ),
                    span=12, md=3,
                ),
                # Right Execution Canvas
                Col(
                    # Output Stream Region
                    Card(
                        Cluster(
                            Span("Active Session", cls="fw-semibold text-light"),
                            Badge("Ready", variant="success", pill=True),
                            justify="between", align="center", cls="mb-3 border-bottom border-secondary border-opacity-10 pb-2",
                        ),
                        Div(
                            P("Welcome to NovaAI Studio. Enter a prompt below to execute agent reasoning.", cls="text-muted mb-0"),
                            id="generation-canvas",
                            cls="p-3 rounded-3 mb-3",
                            style="min-height: 280px; background: rgba(0,0,0,0.25); border: 1px dashed rgba(255,255,255,0.08);",
                        ),
                        # Prompt Input Form with Loading & HTMX submission
                        Form(
                            Textarea(
                                name="prompt",
                                placeholder="Describe the task or question...",
                                rows=3,
                                cls="form-control prompt-box mb-3",
                                required=True,
                            ),
                            Row(
                                Col(
                                    Small("Tokens: ~0 | Temp: 0.7", cls="text-muted align-middle"),
                                    span=6,
                                ),
                                Col(
                                    LoadingButton(
                                        "Generate Response",
                                        endpoint="/api/generate",
                                        method="post",
                                        target="#generation-canvas",
                                        variant="primary",
                                        cls="px-4 fw-semibold",
                                    ),
                                    span=6, cls="text-end",
                                ),
                                cls="align-items-center",
                            ),
                            hx_post="/api/generate",
                            hx_target="#generation-canvas",
                            hx_swap="innerHTML",
                        ),
                        cls="workspace-card p-4",
                    ),
                    span=12, md=9,
                ),
                cls="g-3",
            ),
        ),
    )

@app.post("/api/generate")
def handle_generate(prompt: str):
    return Div(
        Div(
            Badge("Reasoning Output", variant="info", cls="mb-2"),
            P(f"Processed prompt: \"{prompt}\"", cls="text-light fw-medium mb-2"),
            P("Generated component tree with pure Python FastHTML + Faststrap primitives. Zero client-side JavaScript required.", cls="text-slate-300 mb-0"),
            cls="p-3 bg-dark bg-opacity-50 rounded border border-primary border-opacity-25 " + Fx.fade_in,
        )
    )

if __name__ == "__main__":
    serve()
```

---

## Archetype 2: High-Density Analytics Command Center

**Best for:** FinTech dashboards, Cloud infrastructure monitoring, Sales CRM, Logistics ops.  
**Key Features:** Global KPI grid with delta badges, interactive date range filter, paginated data table with live search and CSV export.

```python
"""High-Density Analytics Command Center — Full-Page Archetype."""
from fasthtml.common import (
    Div, H3, H5, Main, P, Span, Style, Title, FastHTML, serve,
)
from faststrap import (
    add_bootstrap, set_component_defaults, Container, Row, Col, Stack,
    Card, StatCard, Badge, Button, Icon, DataTable, DateRangePicker,
    FilterBar, ExportButton, StatusBadge,
)
from faststrap.presets import AutoRefresh, toast_response

app = FastHTML()
add_bootstrap(app, mode="auto", font_family="Inter")

set_component_defaults("Button", size="sm")
set_component_defaults("Card", cls="shadow-sm border-0")

MOCK_TRANSACTIONS = [
    {"id": "TX-901", "customer": "Stripe Inc", "amount": "$14,250", "status": "Completed", "date": "2026-08-20"},
    {"id": "TX-902", "customer": "Vercel Labs", "amount": "$8,100", "status": "Processing", "date": "2026-08-20"},
    {"id": "TX-903", "customer": "Linear App", "amount": "$19,400", "status": "Completed", "date": "2026-08-19"},
    {"id": "TX-904", "customer": "Retool Co", "amount": "$4,320", "status": "Failed", "date": "2026-08-18"},
]

@app.get("/")
def analytics_dashboard():
    return Container(
        # Page Title + Actions Header
        Row(
            Col(
                H3("Financial Operations", cls="fw-bold mb-1"),
                P("Real-time settlement telemetry & volume metrics", cls="text-body-secondary mb-0 small"),
                span=12, md=6, cls="mb-3 mb-md-0",
            ),
            Col(
                Cluster(
                    DateRangePicker(start_name="from", end_name="to", auto=True),
                    ExportButton(endpoint="/api/export/csv", export_format="csv"),
                    Button(Icon("arrow-clockwise"), variant="secondary", outline=True, hx_get="/api/metrics", hx_target="#kpi-grid"),
                    gap=2, justify="end",
                ),
                span=12, md=6,
            ),
            cls="py-4 border-bottom border align-items-center mb-4",
        ),
        # 4-Column KPI Grid (Mobile-First: 1 col on mobile, 2 on tablet, 4 on desktop)
        Div(
            Row(
                Col(StatCard("Gross Volume", "$438,920", trend="+14.2%", trend_type="up", icon="cash-stack"), span=12, sm=6, lg=3),
                Col(StatCard("Active Accounts", "3,482", trend="+8.1%", trend_type="up", icon="people"), span=12, sm=6, lg=3),
                Col(StatCard("Settlement Rate", "99.4%", trend="+0.2%", trend_type="up", icon="check2-circle"), span=12, sm=6, lg=3),
                Col(StatCard("Dispute Volume", "0.04%", trend="-1.5%", trend_type="down", icon="shield-exclamation"), span=12, sm=6, lg=3),
                cls="g-3",
            ),
            id="kpi-grid",
            cls="mb-4",
        ),
        # Data Section: Table with Built-In Search & Pagination
        Card(
            Cluster(
                H5("Recent Settlements", cls="fw-bold mb-0"),
                Badge("Live Ledger", variant="info", pill=True),
                justify="between", align="center", cls="mb-3",
            ),
            DataTable(
                data=MOCK_TRANSACTIONS,
                searchable=True,
                sortable=True,
                pagination=True,
                per_page=5,
            ),
            cls="p-4 bg-body-tertiary border border",
        ),
        fluid=False,
    )

if __name__ == "__main__":
    serve()
```

---

## Archetype 3: Multi-Step Onboarding / Settings Portal

**Best for:** KYC verification, customer onboarding, complex multi-section forms, profile settings.  
**Key Features:** `FormWizard` with step progression, inline live validation feedback (`LiveValidationField`), file upload preview (`FileInput` + `FilePreview`), error summaries.

```python
"""Multi-Step Account Onboarding — Full-Page Archetype."""
from fasthtml.common import Div, H4, P, Title, FastHTML, serve
from faststrap import (
    add_bootstrap, set_component_defaults, Container, Row, Col,
    Card, FormWizard, WizardStep, FormGroup, Input, FileInput,
    FilePreview, LiveValidationField, FormErrorSummary,
)
from faststrap.presets import LoadingButton

app = FastHTML()
add_bootstrap(app, mode="dark", font_family="Inter")

set_component_defaults("Input", size="md")
set_component_defaults("Button", size="md")

@app.get("/")
def onboarding_page():
    return Container(
        Row(
            Col(
                Card(
                    H4("Entity Registration", cls="fw-bold text-white text-center mb-1"),
                    P("Complete your organizational profile in 3 simple steps", cls="text-muted text-center small mb-4"),
                    FormWizard(
                        WizardStep(
                            "Account Details",
                            FormGroup(Input(name="org_name", placeholder="e.g. Acme Health Corp", required=True), label="Organization Name"),
                            FormGroup(
                                LiveValidationField(
                                    Input(name="work_email", input_type="email", placeholder="admin@acme.com", required=True),
                                    validate_url="/api/validate/email",
                                ),
                                label="Work Email Address",
                            ),
                            description="Basic organization identifier",
                            icon="building",
                        ),
                        WizardStep(
                            "Identity Verification",
                            FormGroup(
                                Input(name="tax_id", placeholder="XX-XXXXXXX", required=True),
                                label="Tax Identification Number (EIN/VAT)",
                            ),
                            FormGroup(
                                FileInput(name="id_document", accept=".pdf,.png,.jpg", helper_text="Upload Certificate of Incorporation"),
                                label="Verification Document",
                            ),
                            description="Regulatory compliance docs",
                            icon="shield-check",
                        ),
                        WizardStep(
                            "Review & Confirm",
                            P("Please verify that all submitted documentation is accurate prior to final underwriting.", cls="text-muted small"),
                            description="Final signature",
                            icon="check2-all",
                        ),
                        current_step=0,
                        endpoint="/onboarding/step",
                        finish_label="Submit Verification",
                    ),
                    cls="p-4 p-md-5 bg-dark bg-opacity-75 border border-secondary border-opacity-25 shadow-lg",
                ),
                span=12, md=8, lg=6,
            ),
            cls="py-5 justify-content-center",
        )
    )

@app.post("/api/validate/email")
def validate_email(work_email: str = ""):
    if "@" not in work_email or "." not in work_email:
        return Div("Please provide a valid corporate domain email.", cls="text-danger small mt-1", id="email-feedback")
    return Div("Email domain verified.", cls="text-success small mt-1", id="email-feedback")

if __name__ == "__main__":
    serve()
```

---

## Archetype 4: CRUD Resource Management Portal

**Best for:** Admin panels, inventory management, user directory, member directories.  
**Key Features:** Top `FilterBar` with instant live search (`ActiveSearch`), action buttons, modal edit forms, item deletion with `ConfirmDialog`, and instant out-of-band `toast_response` feedback.

```python
"""Resource Management Portal — Full-Page Archetype."""
from fasthtml.common import Div, H4, P, Span, FastHTML, serve
from faststrap import (
    add_bootstrap, Container, Row, Col, Stack, Card, Badge, Button,
    Icon, ConfirmDialog, Modal, FormGroup, Input, ToastContainer,
)
from faststrap.presets import ActiveSearch, toast_response

app = FastHTML()
add_bootstrap(app, mode="auto")

ITEMS = [
    {"id": "usr-1", "name": "Sarah Connor", "role": "Security Lead", "status": "Active"},
    {"id": "usr-2", "name": "Miles Dyson", "role": "Lead Architect", "status": "Active"},
    {"id": "usr-3", "name": "John Connor", "role": "Operations", "status": "Pending"},
]

def render_item(item):
    return Col(
        Card(
            Cluster(
                Div(
                    H4(item["name"], cls="h6 fw-bold mb-1"),
                    P(item["role"], cls="small text-body-secondary mb-0"),
                ),
                Badge(item["status"], variant="success" if item["status"] == "Active" else "warning", pill=True),
                justify="between", align="start",
            ),
            Div(
                Button(Icon("pencil"), variant="secondary", outline=True, size="sm", cls="me-2"),
                Button(Icon("trash"), variant="danger", outline=True, size="sm",
                       data_bs_toggle="modal", data_bs_target=f"#del-{item['id']}"),
                ConfirmDialog(
                    f"Are you sure you want to remove {item['name']}?",
                    title="Confirm Deletion",
                    dialog_id=f"del-{item['id']}",
                    hx_confirm_method="post",
                    hx_confirm_url=f"/api/users/delete?id={item['id']}",
                    hx_target=f"#card-{item['id']}",
                    hx_swap="outerHTML",
                ),
                cls="mt-3 text-end",
            ),
            cls="p-3 bg-body-tertiary border border",
        ),
        span=12, md=4,
        id=f"card-{item['id']}",
    )

@app.get("/")
def user_directory():
    return Container(
        ToastContainer(id="toast-container"),
        Row(
            Col(H4("Team Directory", cls="fw-bold mb-0"), span=12, md=6),
            Col(
                ActiveSearch(
                    endpoint="/api/users/search",
                    target="#user-grid",
                    placeholder="Search members by name or role...",
                    debounce=200,
                ),
                span=12, md=6,
            ),
            cls="py-4 align-items-center border-bottom border mb-4",
        ),
        Row(*[render_item(i) for i in ITEMS], id="user-grid", cls="g-3"),
    )

@app.get("/api/users/search")
def search_users(q: str = ""):
    filtered = [i for i in ITEMS if q.lower() in i["name"].lower() or q.lower() in i["role"].lower()]
    if not filtered:
        return Div(P("No matching team members found.", cls="text-body-secondary text-center py-4"), cls="col-12")
    return [render_item(i) for i in filtered]

@app.post("/api/users/delete")
def delete_user(id: str):
    # Returns empty replacement for card + out-of-band success toast
    return toast_response(
        Div(), # outerHTML swaps into card target, removing it from DOM
        message="Member removed successfully.",
        variant="success",
        toast_id="toast-container",
    )

if __name__ == "__main__":
    serve()
```
