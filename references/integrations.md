# Optional integrations (verified against Faststrap 0.11.1)

The installed package ships opt-in integrations for **Chart.js**, **GSAP Motion**, and **Three.js** (`@experimental`). KaTeX (`Math`), Mermaid (`Mermaid`), `Markdown`, and `MapView` are ordinary components, not integrations. Signatures are generated into `component-api.md`; this file routes to the task guides. The current generated reference is from the published `0.11.1` wheel and exact tag. After an upgrade, refresh the API baseline and regenerate signatures from the intended installed artifact.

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

## GSAP Motion

Faststrap 0.11.1 ships a declared Python helper/runtime layer over GSAP 3.15.1; it is not full GSAP API parity. Start with [`gsap-motion.md`](gsap-motion.md) for setup, helper coverage, plugins, runtime lifecycle, accessibility, CSP, and verified limits. The older `GsapReveal` shortcut remains an integration component, but the 0.11 motion system uses `Gsap`/`Motion` helpers and the external runtime.

## Three.js (`@experimental`)

```python
from faststrap.integrations import SceneCamera, SceneObject, SimulationScene, SimulationSpec, ThreeCanvas, add_three

add_three(app)  # once; ESM importmap + FaststrapThree module
```

Use `ThreeCanvas(scene_id, scene_config=spec)` or `SimulationScene(...)`. Store scene config via `SimulationSpec` / `SceneObject` / `SceneCamera` / `SceneLight`, and use `data_fs_three_target` + `data_fs_three_param` on inputs for live client-side updates. When swapping a 3D scene via HTMX, give each swapped specimen a distinct `scene_id`.

## What is not an integration

- `Math(latex, display_mode=...)` (KaTeX) and `Mermaid(diagram, ...)` are components in the main namespace; they also fetch their libraries from a CDN.
- `Chart(figure)` renders matplotlib, Plotly or Altair figures; it is separate from `ChartJS`.
