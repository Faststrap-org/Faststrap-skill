# Fx Animations Reference

Zero-JS CSS animations and effects via the `Fx` helper class. All effects are pure CSS — no JavaScript required.

For choosing whether motion is useful, choreography, dynamic-content review, and reduced-motion alternatives, see [`motion-engineering.md`](motion-engineering.md). This reference documents the available CSS/Fx classes and their implementation requirements.

---

## Usage

```python
from faststrap import Fx

# Apply to any component via cls
Card("Hello", cls=[Fx.base, Fx.fade_in, Fx.hover_lift])

# Combine entrance + hover + delay
Feature(
    title="Fast",
    description="Lightning quick",
    cls=[Fx.base, Fx.slide_up, Fx.hover_lift, Fx.delay_sm],
)
```

**Rule:** Always include `Fx.base` when using any animation class. It enables the transition properties.

---

## All Fx Classes

### Base (Required)

| Constant | Class | Purpose |
|----------|-------|---------|
| `Fx.base` | `fx` | Enables transitions. Required for all animations. |

### Entrance Animations

These play when the element first appears or after an HTMX swap.

| Constant | Class | Effect |
|----------|-------|--------|
| `Fx.fade_in` | `fx-fade-in` | Opacity fade in |
| `Fx.slide_up` | `fx-slide-up` | Fade in from below |
| `Fx.slide_down` | `fx-slide-down` | Fade in from above |
| `Fx.slide_left` | `fx-slide-left` | Fade in from left |
| `Fx.slide_right` | `fx-slide-right` | Fade in from right |
| `Fx.zoom_in` | `fx-zoom-in` | Scale up from small |
| `Fx.bounce_in` | `fx-bounce-in` | Bounce in effect |

Aliases: `Fx.fade_in_up` = `Fx.slide_up`, `Fx.fade_in_down` = `Fx.slide_down`

### Hover Interactions

These trigger on mouseover/touch.

| Constant | Class | Effect |
|----------|-------|--------|
| `Fx.hover_lift` | `fx-hover-lift` | Subtle upward float |
| `Fx.hover_scale` | `fx-hover-scale` | Slight scale increase |
| `Fx.hover_glow` | `fx-hover-glow` | Glow effect |
| `Fx.hover_tilt` | `fx-hover-tilt` | 3D tilt on hover |
| `Fx.hover_colorize` | `fx-hover-colorize` | Color shift on hover |

### Loading States

Use with `hx_indicator` for HTMX loading states.

| Constant | Class | Effect |
|----------|-------|--------|
| `Fx.spin` | `fx-spin` | Continuous rotation |
| `Fx.pulse` | `fx-pulse` | Pulsing opacity |
| `Fx.shimmer` | `fx-shimmer` | Shimmer/skeleton loading |

### Visual Effects

| Constant | Class | Effect |
|----------|-------|--------|
| `Fx.glass` | `fx-glass` | Glassmorphism backdrop blur |
| `Fx.shadow_soft` | `fx-shadow-soft` | Soft box shadow |
| `Fx.shadow_sharp` | `fx-shadow-sharp` | Sharp/rigid box shadow |
| `Fx.gradient_shift` | `fx-gradient-shift` | Animated gradient background |

### Speed Modifiers

| Constant | Class | Duration |
|----------|-------|----------|
| `Fx.fast` | `fx-fast` | 150ms |
| (default) | — | 300ms |
| `Fx.slow` | `fx-slow` | 500ms |
| `Fx.slower` | `fx-slower` | 1000ms |

### Delay Modifiers

| Constant | Class | Delay |
|----------|-------|-------|
| `Fx.delay_xs` | `fx-delay-xs` | 100ms |
| `Fx.delay_sm` | `fx-delay-sm` | 200ms |
| `Fx.delay_md` | `fx-delay-md` | 300ms |
| `Fx.delay_lg` | `fx-delay-lg` | 500ms |
| `Fx.delay_xl` | `fx-delay-xl` | 1000ms |

---

## Common Patterns

### Staggered Feature Cards

```python
features = [
    Feature(icon="lightning", title="Fast", description="...", cls=[Fx.base, Fx.fade_in, Fx.delay_xs]),
    Feature(icon="shield", title="Secure", description="...", cls=[Fx.base, Fx.fade_in, Fx.delay_sm]),
    Feature(icon="graph", title="Scalable", description="...", cls=[Fx.base, Fx.fade_in, Fx.delay_md]),
]
```

### Dashboard Cards with Hover

```python
StatCard("Revenue", "$12K", cls=[Fx.base, Fx.hover_lift, Fx.shadow_soft])
```

### Loading Indicator

```python
Spinner(cls=[Fx.base, Fx.spin])
```

### Glassmorphism Panel

```python
Card("Premium content", cls=[Fx.base, Fx.glass, Fx.shadow_soft])
```

### Hero Entrance

```python
Hero(
    title="Welcome",
    cls=[Fx.base, Fx.slide_up, Fx.slow],
)
```
