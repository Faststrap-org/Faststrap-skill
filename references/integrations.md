# Optional integrations (verified against Faststrap 0.10.2+)

The installed package ships three opt-in CDN-first integrations: **Chart.js**, **GSAP**, and **Three.js** (`@experimental`). KaTeX (`Math`), Mermaid (`Mermaid`), `Markdown`, and `MapView` are ordinary components, not integrations. Signatures are generated into the last section of `component-api.md`; this file says how to use them. After a Faststrap upgrade run `python scripts/dump_signatures.py > references/component-api.md` and re-check this file.

All integrations load scripts from a CDN at runtime (jsDelivr by default). Offline or air-gapped deployments need `cdn_url=` pointing at your own copy under `assets/`. Say this in your delivery notes.

## Chart.js

```python
from faststrap import add_bootstrap, add_chartjs
from faststrap.integrations import ChartJS

app = FastHTML()
add_bootstrap(app, mode="auto")
add_chartjs(app)                       # once; version 4.4.7, deferred
```

`ChartJS(chart_id, *, type="line", data=None, options=None, height=None, width=None, responsive=True, **kwargs)`

| Rule | Detail |
| --- | --- |
| Canonical call | `ChartJS("loss-chart", type="line", data={...}, options={...})`. `chart_id=` as a keyword is the same parameter. `type` is keyword-only. |
| Types | `line, bar, pie, doughnut, radar, polarArea, bubble, scatter`. Not `chart_type`. |
| Size | `height`/`width` are **ints** (canvas pixels). For a CSS height give the wrapper a style and turn off the aspect ratio: `ChartJS("c", type="bar", data=d, style="height:320px", options={"maintainAspectRatio": False})`. `style=`/`cls=` land on the wrapper `<div>`. |
| Unique ids | `chart_id` becomes the canvas `id`. Two charts with one id on a page break; an HTMX-swapped chart needs a stable id, and `add_chartjs` must already be in the page head (it is added once at startup, not by the swapped fragment). Swapped-in charts were not browser-tested for this skill, so check one. |
| Theme | Chart.js paints on a canvas, so values in `options` are literal colors and do **not** follow Bootstrap's light/dark switch. Use mid-tone greys for grids (`rgba(128,128,128,0.25)`), leave tick and legend colors at their defaults unless you have viewed both themes in a browser, and pick series colors that pass contrast on both backgrounds. |
| Data volume | Never send raw rows. Aggregate or downsample on the server (a few hundred points per series). |
| Accessibility | A canvas is opaque to screen readers. Put the key numbers in text or a `DataTable` next to the chart. |

Live-updating charts: render the chart once and push data through a small endpoint plus your own script, or re-render the whole `ChartJS` fragment with an HTMX swap and the same `chart_id`. Do not poll faster than the data changes.

## GSAP

```python
from faststrap import add_gsap
from faststrap.integrations import GsapReveal   # Motion is an alias with the same signature

add_gsap(app)                                   # once; version 3.12.5, deferred, reduced-motion aware
GsapReveal(Card(...), preset="fade-up", delay=0.1, stagger=0.08)
```

Presets: `fade, fade-down, fade-up, pop, scale, slide-left, slide-right`. It renders a `<div data-fs-gsap="...">`. The bundled init script checks `prefers-reduced-motion`; keep it enabled (`include_init=True`). Use motion for entrance and state change, not for data regions that refresh.

## Three.js (`@experimental`)

```python
from faststrap.integrations import SceneCamera, SceneObject, SimulationScene, SimulationSpec, ThreeCanvas, add_three

add_three(app)  # once; ESM importmap + FaststrapThree module
```

Use `ThreeCanvas(scene_id, scene_config=spec)` or `SimulationScene(...)`. Store scene config via `SimulationSpec` / `SceneObject` / `SceneCamera` / `SceneLight`, and use `data_fs_three_target` + `data_fs_three_param` on inputs for live client-side updates. When swapping a 3D scene via HTMX, give each swapped specimen a distinct `scene_id`.

## What is not an integration

- `Math(latex, display_mode=...)` (KaTeX) and `Mermaid(diagram, ...)` are components in the main namespace; they also fetch their libraries from a CDN.
- `Chart(figure)` renders matplotlib, Plotly or Altair figures; it is separate from `ChartJS`.
