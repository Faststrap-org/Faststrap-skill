"""ILLUSTRATIVE UI DEMO: zero-custom-CSS ML dashboard built only from Faststrap components and Bootstrap utilities.

*** Every number here is SIMULATED (seeded random predictions). The training job is a timer, not a real
*** trainer, and its state lives in process memory. This is not a production job runner: see
*** references/ml-jobs-and-uploads.md and references/ml-scientific-integrity.md before copying it.

What it demonstrates
  /        model evaluation: confusion matrix, metrics and ROC curve all computed from ONE set of
           predictions per split, with a baseline model scored on the SAME samples
  /runs    experiment runs: server-side sort, search and pagination via DataTable
  /train   training monitor UI: job id, PollUntil progress, cancel, polling stops when the server
           returns markup without PollUntil

Run:  python ml_dashboard.py      (requires faststrap and python-fasthtml)
Everything is theme-aware (Bootstrap CSS variables), so light and dark both work with mode="auto".
Replace simulate() with your real model outputs: y_true and class probabilities per split. With
scikit-learn installed, prefer sklearn.metrics.roc_curve / auc / confusion_matrix over the helpers below.
"""
from __future__ import annotations

import math
import os
import random
import secrets
import time

from fasthtml.common import (A, Div, FastHTML, H2, NotStr, P, Small, Span, Table, Tbody, Td, Th,
                             Thead, Title, Tr, serve)
from faststrap import (Alert, Button, Card, Container, DataTable, ExportButton, FilterBar,
                       MetricCard, Navbar, PageHeader, Progress, Row, Col, Select, StatusBadge,
                       ToastContainer, add_bootstrap, mount_assets)
from faststrap.presets import ActiveSearch, LoadingButton, PollUntil

app = FastHTML(secret_key=os.environ.get("SECRET_KEY", "demo-only-secret-change-me-0123456789"))  # real apps: required env var
add_bootstrap(app, mode="auto")
try:  # only needed if you add ./assets files; harmless if the folder is absent
    mount_assets(app, "assets")
except Exception:
    pass

# ---------------------------------------------------------------- simulated data (replace) -------
CLASSES = ["cat", "dog", "bird"]
N_SAMPLES = 600
SPLITS = {"val": 11, "test": 12}  # split name -> seed


def _softmax_rows(labels, sharpness, seed):
    rnd = random.Random(seed)
    rows = []
    for y in labels:
        z = [rnd.gauss(0, 1) + (sharpness if k == y else 0.0) for k in range(len(CLASSES))]
        peak = max(z)
        e = [math.exp(v - peak) for v in z]
        total = sum(e)
        rows.append([v / total for v in e])
    return rows


def simulate(split: str) -> dict:
    """One labeled sample set per split; the model and the baseline are scored on the SAME samples."""
    seed = SPLITS[split]
    rnd = random.Random(seed)
    y = [rnd.randrange(len(CLASSES)) for _ in range(N_SAMPLES)]
    return {"y": y, "model": _softmax_rows(y, 2.3, seed * 10 + 1), "baseline": _softmax_rows(y, 1.2, seed * 10 + 2)}


def confusion(y, probs):
    n = len(CLASSES)
    cm = [[0] * n for _ in range(n)]
    for truth, p in zip(y, probs):
        cm[truth][max(range(n), key=p.__getitem__)] += 1
    return cm


def roc_curve(y_bin, scores):
    """ROC points (fpr, tpr) from labels and scores, handling tied scores. Needs both classes present."""
    pos = sum(y_bin)
    neg = len(y_bin) - pos
    pts, tp, fp, prev = [(0.0, 0.0)], 0, 0, None
    for score, label in sorted(zip(scores, y_bin), key=lambda t: -t[0]):
        if prev is not None and score != prev:
            pts.append((fp / neg, tp / pos))
        tp += label
        fp += 1 - label
        prev = score
    pts.append((fp / neg, tp / pos))
    return pts


def micro_roc(y, probs):
    """Pooled one-vs-rest ROC computed from the actual predictions; returns (thinned points, exact AUC)."""
    yb, sc = [], []
    for truth, p in zip(y, probs):
        for k, v in enumerate(p):
            yb.append(1 if truth == k else 0)
            sc.append(v)
    pts = roc_curve(yb, sc)
    auc = sum((pts[i + 1][0] - pts[i][0]) * (pts[i][1] + pts[i + 1][1]) / 2 for i in range(len(pts) - 1))
    step = max(1, len(pts) // 150)  # draw fewer points; AUC above used all of them
    return pts[::step] + ([pts[-1]] if (len(pts) - 1) % step else []), auc


def metrics(cm):
    n = len(cm)
    total = sum(map(sum, cm))
    correct = sum(cm[i][i] for i in range(n))
    per_class = []
    for i, name in enumerate(CLASSES):
        tp = cm[i][i]
        fp = sum(cm[r][i] for r in range(n)) - tp
        fn = sum(cm[i]) - tp
        p = tp / (tp + fp) if tp + fp else 0.0
        r = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * p * r / (p + r) if p + r else 0.0
        per_class.append({"class": name, "precision": p, "recall": r, "f1": f1, "support": sum(cm[i])})
    macro = lambda k: sum(c[k] for c in per_class) / n  # noqa: E731
    return {"accuracy": correct / total, "precision": macro("precision"), "recall": macro("recall"),
            "f1": macro("f1"), "n": total, "per_class": per_class}


DATA = {}
for _split in SPLITS:
    _d = simulate(_split)
    _cm, _bcm = confusion(_d["y"], _d["model"]), confusion(_d["y"], _d["baseline"])
    _roc, _auc = micro_roc(_d["y"], _d["model"])
    DATA[_split] = {"cm": _cm, "m": metrics(_cm), "base": metrics(_bcm), "roc": _roc, "auc": _auc}


def make_runs(n=47):
    rnd = random.Random(7)
    rows = []
    for i in range(1, n + 1):
        acc = 0.78 + rnd.random() * 0.17
        rows.append({"run": f"run-{i:03d}", "model": rnd.choice(["resnet18", "resnet50", "vit-small"]),
                     "lr": rnd.choice([1e-4, 3e-4, 1e-3]), "batch": rnd.choice([32, 64, 128]),
                     "val_acc": round(acc, 4), "val_loss": round(1.1 - acc + rnd.random() * 0.05, 4),
                     "minutes": round(4 + rnd.random() * 40, 1)})
    return rows


RUNS = make_runs()

# ---------------------------------------------------------------- small presentation helpers ----
pct = lambda x: f"{x:.1%}"  # noqa: E731


def shell(title: str, *content):
    nav = Navbar(  # links go in items=; positional children are not wrapped in .navbar-nav and run together
        items=[A("Evaluation", href="/", cls="nav-link"), A("Runs", href="/runs", cls="nav-link"),
               A("Training", href="/train", cls="nav-link")],
        brand="ML Console", expand="md", container="fluid",
    )
    banner = Alert("Demo data: predictions and the training job are simulated. Nothing here measures a real model.",
                   variant="warning", cls="py-2 small")
    return (Title(title), nav, Container(banner, *content, fluid=True, cls="py-4"), ToastContainer())


def confusion_matrix(cm):
    """HTML table; cell shade follows the theme's primary color via CSS variables (no custom CSS)."""
    peak = max(max(r) for r in cm)
    head = Tr(Th("actual \\ predicted", cls="text-body-secondary small"),
              *[Th(c, scope="col", cls="text-center") for c in CLASSES])
    body = []
    for i, row in enumerate(cm):
        total = sum(row)
        cells = [Th(CLASSES[i], scope="row")]
        for j, v in enumerate(row):
            alpha = 0.08 + 0.5 * v / peak
            cells.append(Td(Div(str(v), Small(pct(v / total), cls="d-block text-body-secondary")),
                            cls="text-center", style=f"background: rgba(var(--bs-primary-rgb), {alpha:.2f})",
                            title=f"actual {CLASSES[i]}, predicted {CLASSES[j]}: {v} ({pct(v / total)} of row)"))
        body.append(Tr(*cells))
    return Div(Table(Thead(head), Tbody(*body), cls="table table-bordered align-middle mb-0"),
               cls="table-responsive")


def roc_svg(points, auc):
    """Dependency-free SVG line chart: labeled axes, direct label, chance diagonal, theme colors."""
    w, h, l, b, t, r = 420, 300, 46, 40, 12, 12
    X = lambda v: l + v * (w - l - r)  # noqa: E731
    Y = lambda v: t + (1 - v) * (h - t - b)  # noqa: E731
    grid = "".join(
        f'<line x1="{X(g)}" x2="{X(g)}" y1="{Y(0)}" y2="{Y(1)}" stroke="var(--bs-border-color)"/>'
        f'<line x1="{X(0)}" x2="{X(1)}" y1="{Y(g)}" y2="{Y(g)}" stroke="var(--bs-border-color)"/>'
        f'<text x="{X(g)}" y="{Y(0) + 16}" text-anchor="middle" font-size="11" fill="var(--bs-secondary-color)">{g:g}</text>'
        f'<text x="{X(0) - 8}" y="{Y(g) + 4}" text-anchor="end" font-size="11" fill="var(--bs-secondary-color)">{g:g}</text>'
        for g in (0, 0.25, 0.5, 0.75, 1))
    path = " ".join(f"{'M' if i == 0 else 'L'}{X(x):.1f},{Y(y):.1f}" for i, (x, y) in enumerate(points))
    return NotStr(
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="ROC curve, AUC {auc:.3f}" '
        f'style="width:100%;height:auto;max-width:520px">{grid}'
        f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(1)}" y2="{Y(1)}" stroke="var(--bs-secondary-color)" stroke-dasharray="4 4"/>'
        f'<path d="{path}" fill="none" stroke="var(--bs-primary)" stroke-width="2.5"/>'
        f'<text x="{X(0.3)}" y="{Y(0.8)}" font-size="12" fill="var(--bs-primary)">model (AUC {auc:.3f})</text>'
        f'<text x="{X(0.58)}" y="{Y(0.36)}" font-size="11" fill="var(--bs-secondary-color)">chance</text>'
        f'<text x="{(X(0) + X(1)) / 2}" y="{h - 4}" text-anchor="middle" font-size="12" fill="var(--bs-body-color)">False positive rate</text>'
        f'<text transform="rotate(-90)" x="{-(Y(0) + Y(1)) / 2}" y="13" text-anchor="middle" font-size="12" fill="var(--bs-body-color)">True positive rate</text>'
        f"</svg>")


# ---------------------------------------------------------------- pages -------------------------
def eval_body(split: str):
    d = DATA[split]
    m, base, cm = d["m"], d["base"], d["cm"]
    delta = lambda k: f"{(m[k] - base[k]) * 100:+.1f} pts"  # noqa: E731
    direction = lambda k: "up" if m[k] > base[k] else ("down" if m[k] < base[k] else "neutral")  # noqa: E731
    return Div(
        Row(*[Col(MetricCard(label, pct(m[k]), delta=delta(k), delta_type=direction(k)))
              for label, k in (("Accuracy", "accuracy"), ("Macro precision", "precision"),
                               ("Macro recall", "recall"), ("Macro F1", "f1"))],
            cols=1, cols_sm=2, cols_xl=4, cls="g-3 mb-2"),
        Small(f"Deltas compare the model with the baseline model on the same {m['n']} {split} samples. "
              "Point estimates without confidence intervals; differences of a point or two may be noise.",
              cls="text-body-secondary d-block mb-4"),
        Row(Col(Card(confusion_matrix(cm), title="Confusion matrix",
                     subtitle=f"{m['n']} samples, rows are actual classes"), md=12, xl=6),
            Col(Card(roc_svg(d["roc"], d["auc"]), title="ROC curve",
                     subtitle=f"Micro-averaged one-vs-rest, computed from this split's {m['n']} predictions"),
                md=12, xl=6),
            cls="g-3 mb-4"),
        Card(Div(DataTable([{**c, "precision": pct(c["precision"]), "recall": pct(c["recall"]),
                         "f1": pct(c["f1"])} for c in m["per_class"]],
                       columns=["class", "precision", "recall", "f1", "support"], striped=False),
                 cls="table-responsive"),  # lets the table scroll sideways inside the card on phones
             title="Per-class results"),
        id="eval-body",
    )


@app.get("/")
def home(split: str = "val", htmx=None):
    if split not in DATA:
        split = "val"
    if htmx and htmx.request:  # FilterBar swaps just the body
        return eval_body(split)
    return shell(
        "Model evaluation",
        PageHeader("Model evaluation", subtitle="resnet18, image classifier v3", eyebrow="Evaluation",
                   badge=StatusBadge("Healthy", status="success"),
                   actions=[ExportButton("Export CSV", endpoint="/runs/export")]),
        FilterBar(Select("split", ("val", "Validation"), ("test", "Test"), label="Split"),
                  endpoint="/", hx_target="#eval-body", hx_swap="outerHTML", push_url=True),
        eval_body(split),
    )


def runs_table(sort=None, direction="asc", q="", page=1, per_page=10):
    rows = [r for r in RUNS if q.lower() in " ".join(map(str, r.values())).lower()] if q else list(RUNS)
    if sort in RUNS[0]:
        rows.sort(key=lambda r: r[sort], reverse=(direction == "desc"))
    start = (page - 1) * per_page
    return DataTable(rows[start:start + per_page], sortable=True, sort=sort, direction=direction,
                     search=q, pagination=True, page=page, per_page=per_page,
                     total_rows=len(rows), endpoint="/runs/table", hx_target="#runs-table",
                     table_id="runs-table", empty_text="No runs match this search.")


@app.get("/runs/table")
def runs_fragment(sort: str = None, direction: str = "asc", q: str = "", page: int = 1, per_page: int = 10):
    return runs_table(sort, direction, q, page, per_page)


@app.get("/runs")
def runs():
    # DataTable(searchable=True) renders a search box with a placeholder only and no accessible name (0.10.1),
    # so the search lives outside the table in ActiveSearch, which passes aria_label through to the <input>.
    return shell("Runs", PageHeader("Experiment runs", subtitle=f"{len(RUNS)} runs", eyebrow="Tracking"),
                 Card(Div(ActiveSearch(endpoint="/runs/table", target="#runs-table", hx_swap="outerHTML",
                                       placeholder="Search runs", aria_label="Search runs"), cls="mb-3"),
                      runs_table()))


@app.get("/runs/export")
def runs_export():
    from starlette.responses import Response
    head = list(RUNS[0])
    body = "\n".join(",".join(str(r[k]) for k in head) for r in RUNS)
    return Response(",".join(head) + "\n" + body, media_type="text/csv",
                    headers={"Content-Disposition": 'attachment; filename="runs.csv"'})


# Demo only: one in-memory dict, no auth, no persistence, one worker. A real system needs a queue or
# worker process, per-user authorization, durable state and real cancellation (ml-jobs-and-uploads.md).
JOBS: dict[str, dict] = {}  # stateless-ok: demo only (see comment above)
DURATION = 12  # seconds, simulated


def job_view(jid: str | None):
    job = JOBS.get(jid) if jid else None
    if job is None:
        return Div(P("No run in progress.", cls="text-body-secondary mb-0"), id="job")
    if job["state"] == "cancelled":
        return Div(Alert(f"Run {jid} was cancelled.", variant="secondary"), id="job")
    elapsed = time.time() - job["start"]
    pctdone = min(100, int(elapsed / DURATION * 100))
    epoch = min(10, int(elapsed / DURATION * 10) + 1)
    if pctdone < 100:  # still running: return another poller; it replaces itself every second
        return PollUntil(f"/train/status/{jid}", interval=1000, id="job", content=Div(
            Progress(pctdone, label=f"{pctdone}%", animated=True),
            Small(f"Run {jid}: epoch {epoch}/10 (simulated)", cls="text-body-secondary d-block mt-2"),
            Button("Cancel", variant="danger", outline=True, size="sm", cls="mt-2",
                   hx_post=f"/train/cancel/{jid}", hx_target="#job", hx_swap="outerHTML")))
    job["state"] = "done"  # finished: markup without polling attributes ends the loop
    return Div(Alert(f"Run {jid} finished (simulated).", variant="success", heading="Done"),
               A("View runs", href="/runs", cls="btn btn-outline-primary btn-sm"), id="job")


@app.get("/train/status/{jid}")
def train_status(jid: str):
    return job_view(jid)


@app.post("/train/cancel/{jid}")
def train_cancel(jid: str):
    if jid in JOBS and JOBS[jid]["state"] == "running":
        JOBS[jid]["state"] = "cancelled"
    return job_view(jid)


@app.post("/train/start")
def train_start():
    jid = secrets.token_hex(3)
    JOBS[jid] = {"start": time.time(), "state": "running"}
    return job_view(jid)


@app.get("/train")
def train():
    return shell("Training", PageHeader("Training monitor (simulated)", subtitle="12 second timer, not a trainer",
                                        eyebrow="Jobs"),
                 Card(Div(LoadingButton("Start training run", endpoint="/train/start", target="#job"),
                          cls="mb-3"), job_view(None), title="Current run"))


if __name__ == "__main__":
    serve()
