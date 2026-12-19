# UX Feedback Patterns

Use this reference whenever a Faststrap action can fail, succeed, or take noticeable time. User feedback is not optional — every mutation, submit, or long-running action needs visible system state.

---

## Core Rule

> **Every state-changing action needs an understandable outcome.** Show loading when waiting is perceptible or the user could repeat the action; communicate success or failure in a way appropriate to the consequence and interaction.

If the user acts and cannot tell whether the request is pending, complete, or failed, the app feels broken. Choose feedback proportional to the action; a tiny synchronous toggle may need only its updated state, not a spinner and toast. Faststrap provides primitives, while the application owns server outcomes and state consistency.

For interactions with multiple possible outcomes, define the transitions before building: idle → loading → success, empty, validation/error, or interrupted/cancelled as applicable. Avoid adding states a feature cannot reach. For repeated or overlapping requests, decide whether to disable, serialize, cancel, or accept the latest response; ensure stale responses cannot misrepresent current server state. A client-side disabled state does not replace server idempotency or authorization.

---

## Feedback Layer Decision Tree

```
User action
├─ Takes < 300ms?
│  └─ Usually no loading indicator needed
│     Still show success/error feedback if it mutates state
├─ Takes 300ms–5s?
│  └─ Show loading state on the trigger element
│     Disable the trigger during the request
├─ Takes > 5s?
│  └─ Show loading state + progress indicator or Spinner
│     Consider AsyncOperation or SSE for long tasks
└─ Can fail?
   └─ Always have an error path (Toast, Alert, or inline)
```

---

## 1. Button Loading State

### Built-in Button loading

`Button` has first-class loading parameters:

```python
from faststrap import Button

Button(
    "Save",
    variant="primary",
    loading=True,           # Shows spinner, sets aria-busy, disables
    spinner=True,           # Show spinner (default True)
    loading_text="Saving...",  # Optional text override
    spinner_pos="start",    # "start" or "end"
)
```

### HTMX-driven loading with `LoadingButton`

For HTMX requests, use `LoadingButton` — it wires `hx-indicator="this"` and `hx-disabled-elt="this"` automatically:

```python
from faststrap.presets import LoadingButton

LoadingButton(
    "Save",
    endpoint="/api/save",
    method="post",
    target="#form",
    variant="primary",
)
```

`LoadingButton` disables itself during the HTMX request and shows a spinner. No custom JavaScript needed.

### Manual HTMX loading with plain Button

If you need full control:

```python
Button(
    "Save",
    variant="primary",
    hx_post="/api/save",
    hx_target="#form",
    hx_swap="outerHTML",
    hx_indicator="#save-spinner",  # ID of a Spinner elsewhere
    hx_disabled_elt="this",         # Disable this button during request
)
```

```python
from faststrap import Spinner

# Hidden by default, shown during request
Spinner(size="sm", id="save-spinner", cls="d-none")
```

---

## 2. Form Submission Feedback

### Full form flow with loading + success + error

```python
from fasthtml.common import FastHTML, Div, Form, Textarea
from faststrap import (add_bootstrap, Container, FormGroup, FormErrorSummary, Input, PageMeta)
from faststrap.presets import LoadingButton

app = FastHTML()
add_bootstrap(app, mode="auto")   # once at startup, never in a handler or hook
rt = app.route

@rt("/")
def get():
    return (
        PageMeta(title="Contact", description="Get in touch"),
        Container(
            Form(
                FormErrorSummary(errors),
                FormGroup(Input("name", required=True), label="Name"),
                FormGroup(Input("email", input_type="email"), label="Email"),
                FormGroup(Textarea(name="message", rows=4, cls="form-control"), label="Message"),
                # LoadingButton handles loading state automatically
                LoadingButton(
                    "Send Message",
                    endpoint="/contact",
                    method="post",
                    target="#form-feedback",
                    variant="primary",
                ),
                id="contact-form",
            ),
            Div(id="form-feedback"),
            cls="py-5",
        ),
    )

@rt("/contact")
def post(name: str, email: str, message: str):
    errors = validate_contact(name, email, message)
    if errors:
        return FormErrorSummary(errors)

    save_contact(name, email, message)
    return Toast("Message sent successfully!", variant="success", delay=3000)
```

### Non-HTMX form with redirect

```python
@rt("/login")
def post(email: str, password: str):
    errors = validate_login(email, password)
    if errors:
        return (
            FormErrorSummary(errors),
            LoginForm(email=email),
        )

    login_user(email)
    return Toast("Welcome back!", variant="success", delay=3000), Redirect("/dashboard")
```

---

## 3. Inline Validation Feedback

### Live validation on blur

```python
from faststrap import LiveValidationField

LiveValidationField(
    Input("email", input_type="email"),
    validate_url="/validate/email",
    label="Email",
    help_text="We'll send a confirmation link.",
)
```

### Server-side validation errors

```python
from faststrap import FormErrorSummary, FormGroupFromErrors

@app.post("/register")
def register(username: str, email: str, password: str):
    errors = validate(username, email, password)
    if errors:
        return (
            FormErrorSummary(errors, title="Please fix the following:"),
            FormGroupFromErrors(Input("username", value=username), "username", errors=errors),
            FormGroupFromErrors(Input("email", value=email, input_type="email"), "email", errors=errors),
            FormGroupFromErrors(Input("password", input_type="password"), "password", errors=errors),
        )
    return RedirectResponse("/welcome")
```

---

## 4. Toast & Notification Feedback Ecosystem

The `0.11.1` wheel exports all of the APIs below. Choose the close behavior intentionally: `Toast` uses Bootstrap JavaScript for dismissal/autohide; `SimpleToast` is zero-JS and intentionally does not render a close button; modern toasts use Faststrap's separate `modern-toast.js` runtime. Do not diagnose an absent close control as a click-handler failure until the chosen component's markup and runtime requirements are checked.

Faststrap provides a complete suite of toast and notification primitives tailored for every feedback scenario:

### 1. High-Polish Modern Toasts (`ModernToast`)
Use for flagship apps, SaaS platforms, and rich feedback with custom action buttons (e.g. "Undo", "View Record"):

```python
from faststrap import ModernToast, ModernToastStack, ToastPlacement

# Modern Toast with Glassmorphism + Action Button
ModernToast(
    title="Invoice Dispatched",
    message="Settlement invoice #INV-204 sent to accounting.",
    intent="success", # "success" | "info" | "warning" | "error" | "loading"
    visual_style="glass", # "glass" | "solid" | "soft" | "flat"
    duration=5000,
    placement=ToastPlacement(position="bottom-right"),
    action={"label": "View Invoice", "onClick": "window.location='/invoices/204'"},
    cancel={"label": "Dismiss"},
    dismissible=True,
)
```

`ModernToast`/`ModernToastStack` need the ModernToast runtime. `add_bootstrap` includes it when it detects these components in the provided component list; when composing a response that bypasses detection, use the supported explicit asset option from the installed version. Its dismiss button and action behavior are implemented by `static/js/modern-toast.js`. Verify generated markup includes a close button when `dismissible=True`, the runtime is served, and no overlay intercepts the click. Use the generated signatures and `component-api.md` for current parameters.

### 2. Convenience Toast Presets (`SuccessToast`, `ErrorToast`, `WarningToast`, `InfoToast`)
Use for immediate, standardized toast responses:

```python
from faststrap import SuccessToast, ErrorToast, WarningToast, InfoToast, ToastContainer

# In page layout:
ToastContainer(container_id="toast-container", position="top-end")

# In route handlers:
SuccessToast("Account changes applied successfully.", title="Updated")
ErrorToast("Payment authorization failed. Check card details.", title="Payment Error")
WarningToast("API rate limit reached. Retrying in 12s...", title="Throttled")
InfoToast("New product features available in v2.4.", title="Changelog")
```

### 3. Pure Zero-JS CSS Toasts (`SimpleToast`)
Use when JavaScript is disabled or when you need zero client-side dependencies:

```python
from faststrap import SimpleToast

# Auto-fades out using pure CSS keyframes after 4000ms
SimpleToast("Profile updated!", variant="success", duration=4000, position="top-right")
```

`SimpleToast` deliberately omits an interactive close control because it works without JavaScript; its CSS animation handles timed fade-out. Set `duration=0` for a persistent no-JS notice and pair it with an explicit page-level dismissal/navigation path if users need to clear it.

### 4. Out-of-Band (OOB) HTMX Responses with `toast_response`
Use when an HTMX action updates a specific page element AND shows a toast notification in one server response:

```python
from faststrap.presets import toast_response
from faststrap import Button

@app.post("/api/subscribe")
def handle_subscribe(email: str):
    # Returns the replacement button for the form + OOB toast into #toast-container
    return toast_response(
        Button("Subscribed ✓", variant="success", disabled=True),
        message=f"Confirmation sent to {email}",
        variant="success",
        toast_id="toast-container",
    )
```

`toast_response` is exported from `faststrap.presets`, not the top-level `faststrap` namespace. It returns the main content plus an out-of-band `Toast`; it does not automatically choose `ModernToast`. Ensure the page has the matching toast container and Bootstrap JS. The `modern=True` parameter selects ModernToast in the current implementation; check its actual `toast_id`/container expectations before using that option.

### 5. Persistent Drawer Activity Feed (`NotificationCenter`)
Use for notifications drawers, activity streams, and historical event logs:

```python
from faststrap import NotificationCenter, ModernToast

NotificationCenter(
    ModernToast("Deployment Succeeded", "Commit #82f1b deployed to production.", intent="success"),
    ModernToast("Database Backup", "Weekly snapshot completed (4.2 GB).", intent="info"),
    ModernToast("Storage Alert", "Disk volume at 88% capacity.", intent="warning"),
    title="System Activity",
)
```

---

## 5. Inline Alert & Notice Feedback

```python
from faststrap import Alert, NoticeAlert

# Standard Bootstrap Alert
Alert(
    "Your trial period expires in 3 days. Please upgrade your billing plan.",
    variant="warning",
    dismissible=True,
    heading="Action Required",
)

# Quick Notice Alert preset
NoticeAlert("Database synchronized.", kind="success")
```

### Error dialog (modal)

```python
from faststrap import ErrorDialog

ErrorDialog(
    "The item could not be deleted because it has dependencies.",
    title="Delete Failed",
    variant="danger",
)
```

### Error page (404/500)

```python
from faststrap import ErrorPage

ErrorPage(
    code=404,
    title="Page Not Found",
    message="The page you're looking for doesn't exist.",
    action_href="/",
)
```

---

## 6. Loading States

### Button with spinner

```python
Button(
    "Processing...",
    variant="primary",
    loading=True,
    spinner=True,
    spinner_pos="start",
)
```

### Inline spinner

```python
from faststrap import Spinner

Spinner(size="sm", variant="primary")
Spinner(size="lg", variant="success", label="Loading...")
```

### Skeleton / placeholder

```python
from faststrap import Placeholder, PlaceholderCard

Placeholder(
    PlaceholderCard(height="200px"),
    PlaceholderCard(height="100px"),
    PlaceholderCard(height="150px"),
)
```

### Loaders

```python
from faststrap import DotsLoader, PulseLoader, RingLoader

DotsLoader(label="Loading data...")
PulseLoader(label="Processing...")
RingLoader(label="Please wait...")
```

### HTMX indicator pattern

```python
Button(
    "Save",
    variant="primary",
    hx_post="/save",
    hx_target="#result",
    hx_indicator="#saving",
)

Spinner(size="sm", id="saving", cls="d-none")
# HTMX shows the indicator during request automatically
```

---

## 7. Optimistic UI

```python
from faststrap.presets import OptimisticAction

OptimisticAction(
    Button("Like", variant="secondary", outline=True),
    endpoint="/api/like",
    method="post",
    target="#like-count",
)
```

---

## 8. UX Checklist

Before shipping any interactive page, verify:

- [ ] Requests that take long enough to wait or could be repeated show an appropriate pending state; simple immediate state changes are not burdened with unnecessary spinners
- [ ] Form submissions prevent accidental duplicate interaction where appropriate, preserve values on validation failure, and show server-confirmed outcomes
- [ ] Success actions show a `Toast` or `Alert` with `variant="success"`
- [ ] Errors show a `Toast` with `variant="danger"` or inline `Alert`
- [ ] Validation errors use `FormErrorSummary` at the top of the form
- [ ] Long-running actions show a `Spinner` or `Placeholder`
- [ ] Disabled state is visually clear (grayed out, reduced opacity)
- [ ] `aria-busy="true"` is set on loading elements
- [ ] Keyboard users can still see loading state (not just color-based)
- [ ] Empty/error states have clear recovery paths
- [ ] Repeated, overlapping, interrupted, or cancelled requests have a defined outcome when the interaction can encounter them
- [ ] HTMX targets exist and stable root IDs are preserved when the chosen swap strategy needs them; focus and announcements are checked after replacement
- [ ] Mobile layout is explicitly designed (not just desktop collapsed)
- [ ] Cards use `Row(cols=1, cols_md=2, cols_lg=4)` for equal grids, or `Col(span=12, md=6, lg=3)` to size columns individually
- [ ] Standard responsive structure uses Bootstrap/Faststrap utilities where they fit; app-specific media rules are scoped to a real content/layout need
- [ ] Bootstrap display utilities (`d-none`, `d-md-block`) used for show/hide

---

## 9. Responsive UX

Mobile-first is not optional. A dashboard that works on desktop but is unusable on mobile is broken.

### Card grid responsiveness

```python
Row(
    Col(Card("A"), span=12, md=6, lg=3),
    Col(Card("B"), span=12, md=6, lg=3),
    Col(Card("C"), span=12, md=6, lg=3),
    Col(Card("D"), span=12, md=6, lg=3),
    cls="g-3",
)
```

- Mobile: 1 per row
- Tablet: 2 per row
- Desktop: 4 per row

### Sidebar on desktop, drawer on mobile

```python
Row(
    Col(
        SidebarNavbar(...),
        span=12, md=3,
        cls="d-none d-md-block",
    ),
    Col(
        ...,  # main content
        span=12, md=9,
    ),
    cls="g-3",
)
```

Use `Drawer` or `BottomNav` for mobile navigation. Never force a desktop sidebar onto mobile.

### Responsive spacing

```python
# More padding on desktop
Card("Content", cls="p-2 p-lg-4")

# More margin on larger screens
Div("Content", cls="mb-3 mb-md-4")
```

---

## 10. Common Mistakes

| Mistake | Fix |
| --- | --- |
| Plain `Button` on form submit | Use `LoadingButton` |
| No feedback after save | Return `Toast("Saved!", variant="success")` |
| Error swallowed silently | Return `Toast("Failed", variant="danger")` or re-render form with errors |
| Loading state only on button | Also show `Spinner` in target area for long operations |
| No disabled state during request | Use `hx-disabled-elt="this"` or `LoadingButton` |
| Success message too subtle | Use `Toast` with `delay=3000` (and `autohide=True`) or `Alert` with `variant="success"` |
| Forgetting `aria-busy` | `Button(loading=True)` sets it automatically |
| Custom CSS media queries for layout | Use `Row(cols_md=..., cols_lg=...)` or `Col(md=..., lg=...)` |
| Sidebar visible on mobile | Use `cls="d-none d-md-block"` on sidebar `Col` |
| Cards not equal height in row | Use `cls="h-100"` on `Col` or `Card` |

---

## See Also

- [Form Workflow](form-workflow.md)
- [HTMX Recipes](htmx-recipes.md)
- [Faststrap API Reference](component-api.md)
