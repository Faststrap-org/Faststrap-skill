# Faststrap Motion (GSAP)

**Verified against:** Faststrap `0.11.1`, tag `v0.11.1`, commit `b95ecf2cf22578e1ad9f02f761de25520ffb6a90`; PyPI wheel SHA-256 is recorded in [`component-api.md`](component-api.md). The package pins GSAP `3.15.1` by default. Faststrap provides Python declarations, a browser runtime, asset/plugin loading and lifecycle integration; it does not expose all of GSAP's JavaScript API as Python or promise feature parity.

## Setup and first animation

```python
from fasthtml.common import FastHTML, H1, Main, P, serve
from faststrap import Gsap, add_bootstrap, add_gsap

app = FastHTML()
add_bootstrap(app)
add_gsap(app)  # once, at startup

@app.get("/")
def home():
    return Main(
        H1("A useful page, with a gentle entrance", **Gsap.attrs("fade-up", duration=0.55)),
        P("This remains ordinary server-rendered content."),
        cls="container py-5",
    )

serve()
```

`faststrap[gsap]` is currently an empty extra; browser assets are not installed by pip. By default `add_gsap` loads pinned files from jsDelivr and Faststrap's external runtime. HTML remains rendered if JavaScript, GSAP, or an optional plugin is unavailable. Keep essential text and controls visible without animation.

## Choose the right motion layer

Use [`motion-engineering.md`](motion-engineering.md) to decide whether motion helps and how to review it. This document remains the authority for verified Faststrap GSAP APIs, runtime, plugins, and lifecycle behavior.

| Need | API |
|---|---|
| Simple entrance/preset on one element | `Gsap.attrs(...)`, `GsapPreset`, or `Gsap.fade_up_attrs()` |
| Declarative scroll trigger | `Gsap.on_scroll(...)`, `scroll_batch(...)` |
| Ordered sequence, overlap, labels or playback controls | `GsapTimeline`, `Step`, `Label`, `NestedTimeline` |
| Text splitting/animation | `split_attrs`, `type_text`, `scramble_text` |
| SVG drawing/morph or path motion | `draw_svg`, `morph_svg`, `motion_path` |
| Pointer/touch interactions | `draggable`, `observer`, `magnetic`, `quick_to` |
| FLIP layout transition | `flip` plus `FaststrapGsap.flipCapture()` before the DOM change |
| Small CSS-only decorative transitions | `Fx` from [`fx-animations.md`](fx-animations.md) |

### Maturity in Faststrap 0.11.1

Faststrap does not assign one maturity label to the whole integration. In the verified package, `GsapTimeline`, `Step`, `Label`, `NestedTimeline`, `Scroll`, and the advanced methods below report `experimental`; `Gsap.attrs` and the simple preset helpers (`fade_attrs`, `fade_up_attrs`, `pop_attrs`, `scale_attrs`, `reveal_attrs`, `stagger_attrs`, and slide presets) have no maturity marker. A missing marker is not a guarantee of stability. Check `__faststrap_stability__` on the exact callable/type when choosing an API for a long-lived dependency.

The advanced experimental methods include timeline controls, custom effects/ease, scroll triggers and batching, text/SVG/path helpers, FLIP, draggable/observer/magnetic interactions, and quick setters. `Gsap`/`Motion` being exported does not make every method stable.

Use CSS `Fx` for simple hover/entrance effects. Use Motion when animation needs a timeline, ScrollTrigger, explicit timing, interaction or lifecycle cleanup. Avoid animating frequently refreshed data regions. Keep the animation subordinate to content and respect reduced motion.

## Configuration and serialized options

`add_gsap(app, *, version="3.15.1", cdn_url=None, include_init=True, defer=True, plugins=(), asset_base=None, static_url="/static")` configures assets/runtime once. Pass the union of required plugins in this setup call: later calls cannot reliably replace the initial configuration. `gsap_assets(...)` returns the corresponding script tags without mutating app headers. See generated signatures for exact helper parameters.

`Gsap.attrs()` serializes declaration options into HTML. Values for `vars`, `to_vars`, `keyframes`, and `stagger` must be JSON-compatible; Python functions/callbacks cannot be serialized. `Gsap.on_scroll()` and other helpers record required plugin metadata on markup, but the runtime does not fetch plugins by inspecting the page. Configure them explicitly in `add_gsap`.

## Timelines

```python
from fasthtml.common import Button, Div, H1
from faststrap import Gsap, GsapTimeline, Label, NestedTimeline, Step

story = Div(
    GsapTimeline(
        H1("A readable sequence", cls="story-title"),
        Div("Then reveal the action", cls="story-action"),
        steps=[
            Label("intro"),
            Step(".story-title", preset="fade-up", duration=0.6, at="intro"),
            NestedTimeline(
                steps=[Step(".story-action", preset="pop", duration=0.35)],
                at="<0.2",
            ),
        ],
        timeline_id="story",
        paused=True,
    ),
    Button("Play", type="button", **Gsap.control_attrs("story", "play")),
)
```

`Step` selectors are scoped to the timeline container by default. `scope="global"` searches outside and should be used sparingly. Controls address `timeline_id`; documented actions include `play`, `pause`, `resume`, `reverse`, `restart`, `seek`, `progress`, and `timeScale`. `Scroll(...)` configures ScrollTrigger and still requires `plugins=("ScrollTrigger",)` in setup. Timeline/control declarations are experimental in the release; inspect current stability markers before relying on them for long-lived public APIs.

Python callbacks cannot be serialized. For completion, use `on_complete_event="your:event"` and handle the bubbling event in an external JavaScript module. Do not add inline event handlers when strict CSP matters.

## Plugin loading and constraints

| `plugins=` name | Faststrap helper or use | Notes |
|---|---|---|
| `ScrollTrigger` | `on_scroll`, `scroll_batch`, timeline `scroll`, `split_attrs(scroll=...)`, SVG/path scroll options | Explicitly include in setup. |
| `ScrollToPlugin` | `scroll_to` | Selector or numeric Y target. |
| `SplitText` | `split_attrs` | Character, word, line modes; account for accessible text. |
| `ScrambleTextPlugin` | `scramble_text` | Final text is text content, not HTML. |
| `DrawSVGPlugin` | `draw_svg` | Requires suitable SVG stroke markup. |
| `MorphSVGPlugin` | `morph_svg` | Shapes/paths must be compatible. |
| `MotionPathPlugin` | `motion_path` | Selector path or coordinate points. |
| `CustomEase` | `custom_ease` | `Gsap.effect` can also declare plugins. |
| `Flip` | `flip`, runtime `flipCapture` | Capture before mutating the DOM. |
| `Draggable`, `InertiaPlugin` | `draggable`; inertia needs both | Provide a keyboard alternative where relevant. |
| `Observer` | `observer` | Do not make essential content pointer-only. |
| `ScrollSmoother` | `scroll_smoother` | Also requires `ScrollTrigger`; native scrolling is the default. |
| `GSDevTools` | timeline `dev_tools=True` | Development-oriented; workflow not fully verified. |
| Physics plugins, EasePack helpers, MotionPathHelper | browser-side GSAP API | Registry/asset loading only; no dedicated declarative Faststrap helper. |

Faststrap rejects `CSSRulePlugin` and `EaselPlugin`; `PixiPlugin` is deferred. A plugin name being accepted or loaded is not proof that every plugin workflow is supported or tested. Review the official [GSAP license](https://gsap.com/community/standard-license/) for the intended plugin and deployment; Faststrap does not bundle GSAP files or grant redistribution rights.

For self-hosting, `asset_base` must contain `gsap.min.js` and selected plugin filenames from the same distribution. The Faststrap runtime is served under `static_url`. `include_init=False` makes the application responsible for loading/invoking its runtime. Ensure CSP permits the chosen script origin; Faststrap's runtime is an external script and does not use `eval`/`new Function`.

## Browser runtime and lifecycle

The runtime exposes `window.FaststrapGsap` for browser-side code:

| Method | Purpose |
|---|---|
| `init(root=document)` | Mount declarations under a root; repeated mounts are guarded. |
| `destroy(root=document)` | Clean Faststrap-owned contexts, animations/listeners and mount markers for remount. |
| `refresh()` | Schedule `ScrollTrigger.refresh()` when available. |
| `get(id)` | Get a named timeline/instance or `null`. |
| `register(name, factory)` | Register an external custom effect; return cleanup or animation-like object. |
| `flipCapture(root=document)` | Capture FLIP state before application DOM mutation. |
| `utils()` / `defaults(vars)` | Access GSAP utilities or global defaults when GSAP exists. |

These are JavaScript APIs, not Python callbacks. Keep custom effects in an external module, register them before declaration initialization, and return cleanup for resources. The runtime handles supported HTMX 2/4 swap, OOB and selected history events; tests cover selected flows, not every application-specific history/cache pattern. Call `refresh()` after application layout changes that affect scroll positions.

With reduced motion, unavailable GSAP/plugins, malformed JSON or a mount error, the runtime reveals content and skips/fails safely. Some load-triggered effects have a bounded visibility fallback; ScrollTrigger or paused timelines may remain at their configured start state until activation. Test reduced-motion and JavaScript-disabled behavior in the actual page. Do not permanently hide essential content in CSS while waiting for animation.

## Verification limits

The reference signatures are generated from the published `0.11.1` wheel. Runtime statements above are grounded in release-tag docs/source and selected automated browser coverage. This does not certify physical-device performance, every plugin workflow, all HTMX history configurations, or full upstream GSAP parity. Use the release's `examples/motion_demos/` as starting material and verify the chosen page in-browser at target viewports.
