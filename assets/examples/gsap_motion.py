"""Minimal Faststrap Motion v2 example; browser assets load through add_gsap."""

from fasthtml.common import FastHTML, H1, H2, Main, P

from faststrap import Gsap, GsapTimeline, Scroll, Step, add_bootstrap, add_gsap

app = FastHTML()
add_bootstrap(app)
# Declare the complete plugin union once during app setup.
add_gsap(app, plugins=("ScrollTrigger",))


@app.get("/")
def home():
    return Main(
        H1("A product story", **Gsap.on_scroll("fade-up", start="top 85%")),
        P("This server-rendered content stays available without animation."),
        GsapTimeline(
            H2("A deliberate sequence", cls="motion-title"),
            steps=[Step(".motion-title", preset="fade-up", duration=0.6)],
            timeline_id="product-story",
            scroll=Scroll(start="top 85%"),
        ),
        cls="container py-5",
    )
