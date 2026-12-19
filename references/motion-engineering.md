# Motion engineering

Use this guide to decide whether motion helps, what it should communicate, and how to review it in a real Faststrap interface. It covers design and engineering judgement; use `fx-animations.md` for CSS/Fx capabilities, `gsap-motion.md` for verified Faststrap GSAP APIs and runtime behavior, `design-principles.md` for the general accessibility gate, and `htmx-recipes.md` for server-driven interaction patterns.

## Decide whether motion earns its cost

Motion is useful when it improves one of these:

- **Feedback:** confirm that an action was received, a control changed, or a request is in progress.
- **Orientation:** show where a drawer, menu, dialog, or panel came from and how to return.
- **Hierarchy:** guide attention to a new or changed element without obscuring the rest of the task.
- **Continuity:** help users understand that content moved, updated, or changed state.
- **Storytelling:** reveal a meaningful sequence or relationship in a presentation or product narrative.

If the user can understand the state and next action just as well without movement, prefer the static treatment. Avoid motion that repeats without new information, delays access to content, decorates dense operational screens, or makes common actions feel slower. Data that refreshes frequently should generally update text or status plainly; animating every value change creates noise and makes comparison harder.

Match intensity and frequency to the product. A one-time narrative can support a deliberate sequence; a frequently used finance or analytics interface should keep feedback short, subtle, and easy to ignore. Avoid autoplaying loops on task surfaces. Do not treat durations, distances, or easing curves as universal standards: select them for the distance, importance, interruption risk, user preference, and device performance, then judge the result in context.

## Choreograph the complete state change

Before implementing an animated element, identify:

1. What user or system event starts it?
2. What visible state exists before and after?
3. What information or control must remain available during the transition?
4. What happens if the request fails, is repeated, or is interrupted?
5. What happens when motion is reduced, JavaScript is unavailable, or an optional plugin fails?

Use entrance motion only when it helps establish hierarchy or continuity. Keep exit motion brief enough that it does not delay navigation, dismissal, or a response. For related elements, sequence only what benefits from a clear reading order; use modest overlap where it makes the transition feel connected. Avoid stagger on long lists or repeated updates if it delays scanning.

An interaction's loading, empty, success, error, and disabled states are part of the choreography. Prefer clear state content (for example, a disabled submit button with progress text and a server-confirmed success message) over using movement as the only confirmation. Preserve entered form values on errors and keep focus and keyboard operation coherent. See `ux-feedback.md` and `form-workflow.md` for state and form patterns.

## Choose the smallest implementation layer

Use this order:

1. Native CSS transitions or no motion when a state change is simple.
2. Faststrap `Fx` when a documented CSS effect fits; see `fx-animations.md`.
3. Faststrap GSAP helpers when sequencing, scroll orchestration, scoped playback, or verified lifecycle behavior provides a real benefit; see `gsap-motion.md`.
4. Custom JavaScript only when those capabilities cannot meet the interaction. Scope it to the owning component, provide cleanup for listeners/observers/tweens, and keep server-rendered content useful without it.

Check the installed Faststrap version and API maturity. Faststrap 0.11.1 pins GSAP 3.15.1 by default. Simple `Gsap.attrs` preset helpers have no maturity marker in that release; a missing marker is not a stability guarantee. `GsapTimeline`, `Step`, `Label`, `NestedTimeline`, `Scroll`, and advanced animation helpers are marked experimental. A configured plugin name or GSAP API is not proof that every related workflow is supported. `gsap-motion.md` records the verified helper and plugin boundaries.

### Example: a frequently refreshed metric

For an HTMX-updated dashboard, make the changed value and its scope clear. A restrained border or text emphasis may help users locate the update; do not animate every digit or make the metric briefly unreadable. The response remains ordinary server-rendered FastHTML:

```python
from fasthtml.common import Div, P, Span
from faststrap import StatCard

def metrics_panel(value: str, updated_at: str):
    return Div(
        StatCard("Jobs running", value),
        P(Span("Updated "), Span(updated_at), cls="text-body-secondary small"),
        id="ops-metrics",
    )
```

If a short emphasis is used, trigger it only when the server response actually changes, remove it after the emphasis, and retain a non-motion cue such as the updated timestamp or status text. Avoid configuring a recurring entrance animation on the whole region. For the HTMX request, polling, and response structure, use `htmx-recipes.md`.

### Example: form feedback

Use the existing HTMX loading and feedback state; motion is optional. The action must remain understandable to keyboard and reduced-motion users:

Use an app-owned status region or the verified `LoadingButton` (`endpoint`, `method`, optional `target`, and `pending`) with the form response wired to a stable target. A server feedback fragment can be ordinary FastHTML:

```python
from fasthtml.common import Div, P

def save_result(message: str, *, success: bool):
    role = "status" if success else "alert"
    return Div(P(message), role=role, cls="save-result")
```

Return the fragment only after the server has determined the outcome, and target a stable region in the form. Do not rely on a button pulse, spinner, or toast animation as the only signal.

### Example: a restrained GSAP sequence

For a short product story, a sequence may clarify the order in which a concept and its supporting action appear. The content remains in server-rendered HTML, and the timeline API is explicitly experimental in Faststrap 0.11.1:

```python
from fasthtml.common import Div, H2, P
from faststrap import GsapTimeline, Label, Step

story = GsapTimeline(
    H2("From field notes to a clear result", cls="story-title"),
    P("Show the evidence before the recommendation.", cls="story-copy"),
    steps=[
        Label("start"),
        Step(".story-title", preset="fade-up", duration=0.45, at="start"),
        Step(".story-copy", preset="fade", duration=0.3, at="<0.12"),
    ],
    timeline_id="story-intro",
)
```

This markup alone does not enable GSAP: the app must configure `add_gsap` once at startup, and any required plugin must be explicitly loaded. Keep the story readable without JavaScript and test plugin failure, reduced motion, and mobile layout. Use this orchestration only if sequence adds meaning beyond a static heading and paragraph.

## Interruption, repetition, and overlapping work

Users can click twice, submit while a request is pending, navigate away, change a filter quickly, or receive a second server update before the first animation ends. Plan for these cases:

- Prefer idempotent feedback: a repeated event should not create a stack of identical tweens or leave stale transforms behind.
- Tie animation ownership to the smallest stable component/root. Avoid broad selectors that can affect unrelated routes or repeated fragments.
- Choose whether a new event replaces, reverses, completes, or ignores the current transition. That choice should match the interaction; do not allow accidental overlap.
- Keep state changes immediate when delay could affect task completion. Motion may follow the state update rather than block it.
- On removal, clean application-owned listeners, observers, and animation instances. Do not assume CSS or custom JavaScript receives Faststrap's cleanup automatically.
- Test rapid repeated activation and interrupted transitions in the browser, including failure and navigation cases.

Faststrap 0.11.1 guards repeated `FaststrapGsap.init(root)` mounts and its `destroy(root)` tears down Faststrap-owned contexts and registered listeners. These guarantees apply to the documented runtime declarations and lifecycle, not arbitrary application animations or every possible DOM mutation. Refer to the lifecycle section in `gsap-motion.md` before relying on a specific method.

## HTMX and dynamic DOM

FastHTML/HTMX applications replace, append, and update server-rendered fragments. Treat each insertion/removal as a possible motion lifecycle boundary. Faststrap 0.11.1's GSAP runtime:

- initializes the initial document after DOM readiness (or immediately if it is already ready);
- handles selected HTMX 2 and HTMX 4 swap events, including root/descendant initialization after swaps and initialization of out-of-band content;
- destroys mounted targets before eligible replacement swaps, while skipping declined swaps and append-style swaps;
- registers selected history snapshot/restore and back-forward-cache hooks, then schedules a ScrollTrigger refresh after relevant changes.

These behaviors are implemented in `static/js/faststrap-gsap.js` and have selected browser coverage in `test_gsap_lifecycle.py` and `test_motion_demo_htmx.py`. The tests exercise representative replacement, repeated initialization, append, morph, OOB/history, and reduced-motion scenarios; they do not prove every HTMX extension, cache strategy, nested swap, or application-specific lifecycle. Do not infer universal HTMX support from the presence of event listeners.

CSS `Fx` entrance classes are CSS effects, not a general component lifecycle manager. Their CSS may animate elements when styles apply, but they do not provide JavaScript cleanup or guarantee that every replacement/append will replay an effect in the intended way. For application-owned JavaScript, explicitly initialize the inserted root and descendants and dispose resources before removal. Do not bind the same event listener again on every swap without removing or deduplicating it.

After a dynamic update, verify focus remains meaningful, scroll position is not unexpectedly reset, and content is visible if the runtime or plugin is missing. Faststrap's GSAP lifecycle behavior does not decide application-level focus restoration, announce updates for assistive technology, preserve filters, or determine whether a history snapshot is semantically correct; those remain app responsibilities.

## Layout stability and visibility

Do not hide essential content while waiting for an animation library. Faststrap's GSAP runtime has a bounded visibility failsafe and reveals content when reduced motion is requested or animation mounting fails; still test JavaScript-disabled and CDN/plugin failure states in the actual page. Scroll-based pinning, late images/fonts, auto-height transitions, and HTMX insertion can move nearby content even when the animated object itself uses transforms.

Reduce avoidable movement at its cause: reserve image/media dimensions, keep stable containers for live regions, avoid animating layout properties on frequently updated content, and use pinned scroll scenes only when they serve the story and remain usable on small screens. Transforms avoid reflow in many cases but can still obscure nearby content, affect focus visibility, or create motion sensitivity. Do not apply `will-change` broadly or assume GPU promotion guarantees smoothness.

## Performance and mobile use

Profile before optimizing. Identify the slow or distracting interaction, reproduce it at realistic content volume and viewport sizes, and use browser performance tools to determine whether the work is scripting, style/layout, paint, compositing, network, or repeated initialization. Remove animation that does not help before adding caching or forcing compositing.

On mobile, account for lower sustained performance, touch input, short viewports, and scroll as a primary navigation method. Avoid pointer-only hover feedback, large pinned sequences, expensive blur/filter effects, and motion that competes with touch. Faststrap GSAP's `mobile="simple"` and `mobile="off"` options apply to its supported declarations; they do not automatically adapt custom CSS or app-owned JavaScript. Test the actual phone-sized layout and a touch-capable browser.

## Reduced motion and alternatives

Treat `prefers-reduced-motion` as a change in interaction design, not merely a shorter duration. Preserve the information and state change while removing nonessential movement. Alternatives include an immediate state change, opacity/color/border cue without spatial travel, visible status text, or a static illustration/state.

Faststrap 0.11.1's core CSS disables its button/theme transitions and simple toast animations under `prefers-reduced-motion`. Its GSAP runtime uses media-query gates, skips GSAP animation for reduced-motion users, reveals hidden content, and keeps split/scramble text content readable. This does not cover arbitrary app CSS, external widgets, or custom JavaScript; provide and test those fallbacks yourself. Verify with an emulated reduced-motion browser context and confirm the final content, focus, and controls remain available.

Keyboard users need the same action and state feedback as pointer users. Never make hover the only trigger for a meaningful animation or information. Keep focus indicators visible during transitions, do not move focus just because content animates, and avoid trapping focus or scroll in a sequence.

## Review and refine

Review the motion in context, at the actual interaction frequency:

- Can the user explain what changed and why the movement helps?
- Does content remain visible and understandable before, during, and after the transition?
- Does the transition respond promptly, and can the user interrupt or repeat the action safely?
- Are related elements sequenced only when sequence clarifies the task or story?
- Do loading, empty, success, error, and disabled states work without motion?
- Does reduced motion preserve information, focus, and function?
- Are mobile, touch, long content, slow responses, rapid updates, and failed assets usable?
- Have console errors, duplicate handlers, stale transforms, layout shifts, and performance bottlenecks been checked in the browser?

Change one cause at a time: remove unnecessary movement, correct timing or sequence, scope the target, or repair the lifecycle. Re-test the user task and report which browser conditions were actually checked. For general route and accessibility evidence, see `testing-and-verification.md`.
