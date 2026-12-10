# Real-Time Telemetry & Data Visualization

This guide covers real-time streaming, Chart.js graphs, KaTeX math formulas, and Mermaid diagrams in Faststrap.

---

## 1. Server-Sent Events (SSE) Streaming

Faststrap provides built-in primitives for zero-JS real-time updates over HTTP streaming using `SSETarget`, `SSEStream`, and `sse_event`.

### UI Component: `SSETarget`

```python
from faststrap import SSETarget, Card, Badge, Cluster, Span

def live_telemetry_card():
    return Card(
        Cluster(
            Span("Cluster Health Stream", cls="fw-bold"),
            Badge("Live", variant="success", pill=True),
            justify="between", align="center", cls="mb-3",
        ),
        # Connects to SSE endpoint and swaps incoming HTML events
        SSETarget(
            endpoint="/api/sse/cluster",
            target="#cluster-metrics",
            swap="inner",
            id="cluster-metrics",
        ),
        cls="p-3",
    )
```

### Server Endpoint: `SSEStream`

```python
import asyncio
from faststrap.presets import SSEStream, sse_event
from faststrap import Row, Col, StatCard

@app.get("/api/sse/cluster")
async def sse_cluster_feed():
    async def event_generator():
        while True:
            # Generate or fetch real-time state
            content = Row(
                Col(StatCard("CPU Load", "48%", trend="+2%", trend_type="up"), span=6),
                Col(StatCard("Memory", "3.2 GB", trend="-1%", trend_type="down"), span=6),
                cls="g-2",
            )
            yield sse_event(content, event="message")
            await asyncio.sleep(2)

    return SSEStream(event_generator())
```

---

## 2. Interactive Charts with Chart.js

Faststrap includes native integration with Chart.js via `add_chartjs` and the `ChartJS` component. Signature (0.10.1): `ChartJS(chart_id, *, type="line", data=None, options=None, height=None, width=None, responsive=True, **kwargs)`; `height`/`width` are ints (canvas pixels) and extra kwargs such as `style=` and `cls=` go to the wrapper `<div>`. Chart.js draws on a canvas, so colors inside `options` are literal values and do not follow Bootstrap's light/dark switch. Use mid-tone greys for grids, leave tick and legend colors at their defaults unless you have checked both themes in a browser, and use `references/integrations.md` for the full integration notes.

> The snippets in this file use theme-aware Bootstrap classes. If you adopt the Technical Dark direction, add `bg-dark text-white` deliberately in your own CSS or `cls`.

### Setup

```python
from fasthtml.common import FastHTML
from faststrap import add_bootstrap, add_chartjs, Container, Card
from faststrap.integrations import ChartJS

app = FastHTML()
add_bootstrap(app, mode="auto")
add_chartjs(app)  # injects the Chart.js script (CDN, deferred), so it needs internet access
```

### Rendering Charts

```python
@app.get("/charts")
def render_analytics():
    sales_data = {
        "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "datasets": [
            {
                "label": "2026 Revenue ($k)",
                "data": [65, 59, 80, 81, 96, 120],
                "borderColor": "#6366f1",
                "backgroundColor": "rgba(99, 102, 241, 0.15)",
                "fill": True,
                "tension": 0.4,
            },
            {
                "label": "2025 Baseline ($k)",
                "data": [45, 48, 55, 60, 70, 75],
                "borderColor": "#94a3b8",
                "borderDash": [5, 5],
                "fill": False,
            }
        ]
    }

    return Container(
        Card(
            ChartJS(
                "revenue-chart",              # chart_id: positional or chart_id="..." both work
                type="line",                  # keyword-only
                data=sales_data,
                style="height:320px",         # wrapper height; `height=` is an int of canvas pixels, not CSS
                options={
                    "responsive": True,
                    "maintainAspectRatio": False,   # needs the wrapper height above
                    "scales": {
                        # mid-tone grid works on light and dark backgrounds
                        "y": {"grid": {"color": "rgba(128,128,128,0.25)"}},
                        "x": {"grid": {"color": "rgba(128,128,128,0.15)"}},
                    },
                },
            ),
            cls="p-3",
        )
    )
```

---

## 3. Scientific LaTeX Math with KaTeX

Render LaTeX formulas with full server-side/client KaTeX support:

```python
from faststrap import Math, Card, P

@app.get("/math-demo")
def math_view():
    return Card(
        P("Standard Normal Distribution Probability Density Function:"),
        Math(r"f(x) = \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}", display_mode=True),
        cls="p-4",
    )
```

---

## 4. Mermaid Diagrams

Render flowcharts, sequence diagrams, and architecture maps in pure Python:

```python
from faststrap import Mermaid, Card

@app.get("/architecture")
def architecture_diagram():
    diagram_code = """
    graph TD
        Client[FastHTML Browser Client] -->|HTTP / HTMX| Server[FastHTML + FastStrap App]
        Server -->|DB Query| PostgreSQL[(PostgreSQL Database)]
        Server -->|Async SSE| Stream[SSETarget Feed]
        Stream -->|Live DOM Swap| Client
    """
    return Card(
        Mermaid(diagram_code),
        cls="p-4",
    )
```
