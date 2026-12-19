# FastHTML & Faststrap Idiomatic Integration

This guide clarifies the integration patterns between **FastHTML** request handlers and **Faststrap** components to eliminate common agent misconceptions and runtime errors.

---

## 1. Request, Session, and Parameter Binding

FastHTML automatically injects parameters based on type annotations in your route handler:

```python
from fasthtml.common import FastHTML, RedirectResponse, Request
from faststrap import add_bootstrap, AuthLayout, FormGroup, Input
from faststrap.presets import require_auth

app = FastHTML()
add_bootstrap(app, mode="dark")

# 1. Accessing Form Fields Directly
@app.post("/login")
def handle_login(email: str, password: str, session):
    if email == "admin@example.com" and password == "secret":
        session["user"] = {"email": email, "role": "admin"}
        return RedirectResponse("/dashboard", status_code=303)
    return AuthLayout(..., footer_text="Invalid credentials")

# 2. Accessing Query Parameters & Starlette Request
@app.get("/items")
def list_items(req: Request, q: str = "", page: int = 1):
    user = req.session.get("user")
    return Div(...)

# 3. Route Protection with @require_auth decorator
@app.get("/dashboard")
@require_auth(login_url="/login", session_key="user")
def dashboard(session):
    user_email = session["user"]["email"]
    return Div(f"Welcome {user_email}")
```

---

## 2. HTMX Partials vs. Full Page Returns

When serving HTMX requests, return **only the inner component subtree** rather than re-rendering the full page layout.

```python
from fasthtml.common import Div, P
from faststrap import Card, StatCard, Badge

# Full Page Route
@app.get("/analytics")
def analytics_page():
    return Container(
        H3("Analytics"),
        Div(id="live-stats", hx_get="/api/stats", hx_trigger="load"),
    )

# HTMX Partial Endpoint (returns ONLY the inner Card or Row)
@app.get("/api/stats")
def live_stats():
    return Row(
        Col(StatCard("Active Users", "1,420", trend="+12%", trend_type="up"), span=6),
        Col(StatCard("Error Rate", "0.02%", trend="-5%", trend_type="down"), span=6),
    )
```

---

## 3. Multi-Target & Out-of-Band (OOB) Updates

To update a target AND trigger a toast or notification in a single server response, use Faststrap's `toast_response`:

```python
from faststrap.presets import toast_response
from faststrap import Badge, Div

@app.post("/api/toggle-status")
def toggle_status(item_id: str):
    # Update state
    new_status = "Active"
    
    # Return main replacement content + out-of-band Toast notification
    return toast_response(
        Badge(new_status, variant="success", pill=True),
        message=f"Item {item_id} marked as Active.",
        variant="success",
        toast_id="global-toast-container",
    )
```

When you also need to swap one or more additional regions out-of-band alongside the primary response and toast, use `multi_response(primary, *oob_elements, toast=..., toast_variant="success")` from `faststrap.presets`.

---

## 4. Response Header Presets (HX-Redirect, HX-Refresh, HX-Trigger)

When an HTMX action needs to trigger a client-side event or full navigation:

```python
from faststrap.presets import hx_redirect, hx_refresh, hx_trigger

# Trigger client-side page reload via HTMX
@app.post("/api/reset")
def handle_reset():
    return hx_refresh()

# Client-side redirect without full browser reload
@app.post("/api/checkout")
def handle_checkout():
    return hx_redirect("/order-confirmed")

# Emit custom DOM event for other components to listen to
@app.post("/api/items/add")
def add_item():
    return hx_trigger("itemAdded", detail={"count": 5})
```

---

## 5. Assets: four kinds, four places

Historical verification against Faststrap 0.10.1 (`inspect.getdoc(add_bootstrap)`, `inspect.getdoc(mount_assets)`); check the installed version and generated signatures for current parameters.

| Kind | Where it lives | How it is served |
| --- | --- | --- |
| Framework assets (Bootstrap CSS/JS, icons, Faststrap CSS, favicon) | inside the installed package | `add_bootstrap(app)` mounts them at `/static` (default). `use_cdn=True` serves all of them from a CDN instead and mounts nothing. Required on serverless hosts. |
| App-owned static files (your CSS, images, fonts, JS) | `./assets/` in your project | `mount_assets(app, "assets")` serves them at `/assets/...` |
| Third-party CDN assets (Chart.js, GSAP, Google Fonts) | remote | `add_chartjs(app)`, `add_gsap(app)`, `font_family="Inter"`. All need internet access at runtime; say so in the delivery notes. |
| User uploads and private files | outside any mounted folder | store under a private directory or object storage with generated names; serve through an authorized route, never through `mount_assets` |

```python
from fasthtml.common import FastHTML, Link
from faststrap import add_bootstrap, mount_assets

app = FastHTML(hdrs=(Link(rel="stylesheet", href="/assets/css/app.css"),))
add_bootstrap(app, mode="auto", font_family="Inter")   # once, at startup
mount_assets(app, "assets")                            # ./assets -> /assets
```

Rules that follow from the real signatures:

- **`components=` is not a list of CSS paths.** It takes Faststrap component functions that the app uses (for example `components=[Modal, Toast]`) so Bootstrap JS is only injected when one of them needs it. Leave it unset unless you want that optimization; unset always injects the JS.
- **Do not mount your own files at `/static`** while Faststrap owns it. `mount_assets` raises `ValueError` on a conflict. If you really want `/static` for your files, move Faststrap: `add_bootstrap(app, static_url="/faststrap-static")`, then `mount_assets(app, "static", url_path="/static")`.
- `mount_assets` raises `FileNotFoundError` when the folder is missing, so create `assets/` (or guard the call) before first run.
- Link your CSS after Faststrap's so your token overrides win (`hdrs=` entries load after the Faststrap headers added by `add_bootstrap`; confirm with the rendered `<head>` if order matters).
- For HTMX 4 (`FastHTML(htmx4=True)`), `add_bootstrap(app, htmx4=True, htmx_compat=True)` configures Faststrap's cross-version bridge (`FaststrapHtmx`) and optional HTMX 2 compatibility script.

---

## 6. Composition Rules: FastHTML Elements + Faststrap Components

- **Never nest interactive elements inside Button or A**: e.g., do not place `Button` inside an `A` tag; use `Button("Text", as_="a", href="/url")`.
- **Always pass `cls` (not `class`)**: FastHTML uses `cls="custom-class"`.
- **Booleans for boolean HTML attributes**: e.g., `disabled=True`, `required=True`, `checked=True`.
- **HTMX attribute syntax**: FastHTML translates underscores to hyphens (`hx_get` → `hx-get`, `hx_target` → `hx-target`, `hx_swap_oob` → `hx-swap-oob`).
