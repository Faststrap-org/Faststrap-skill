"""FastAPI backend + FastHTML/Faststrap frontend in ONE deployable app (tested pattern).

Layout of responsibilities
  api  = FastAPI()   owns /api/v1/*  (JSON, validation, auth, docs at /api/docs)
  ui   = FastHTML()  owns every page and HTMX fragment, mounted at "/" LAST
  app  = api         the single top-level ASGI object a host runs (Vercel, uvicorn, gunicorn+uvicorn)

Two ways for the UI to reach the backend, chosen by one env var, with no change to page code:
  API_URL unset  -> in-process ASGI call (embedded mode: one deployment, no network hop)
  API_URL=https://api.example.com -> HTTP call (split mode: UI and API deployed separately)
The browser never talks to the API directly; the UI server does (a "backend for frontend"), so there is no
CORS, and tokens stay on the server side of the session.

Run:  uvicorn main:app --reload      (from this folder; needs fastapi, httpx, faststrap, python-fasthtml)
"""
from __future__ import annotations

import os
from pathlib import Path

import httpx
from fastapi import FastAPI, Header, HTTPException
from fasthtml.common import A, FastHTML, Link, P, Titled
from faststrap import Alert, Card, add_bootstrap, mount_assets

HERE = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------- API (FastAPI)
api = FastAPI(title="Items API", docs_url="/api/docs", openapi_url="/api/openapi.json")
ITEMS = [{"id": 1, "name": "Alpha"}, {"id": 2, "name": "Beta"}]  # stand-in for a real database


@api.get("/api/v1/items")
def list_items(authorization: str | None = Header(None)):
    if authorization != f"Bearer {os.environ.get('DEMO_TOKEN', 'demo')}":
        raise HTTPException(status_code=401, detail="invalid token")
    return ITEMS


@api.get("/api/healthz")
def healthz():
    return {"ok": True}


# ----------------------------------------------------------------------------- UI (FastHTML + Faststrap)
ui = FastHTML(
    hdrs=(Link(rel="stylesheet", href="/assets/css/app.css"),),
    secret_key=os.environ.get("SECRET_KEY", "dev-only-change-me-0123456789abcdef"),  # set a real one in production
    sess_https_only=os.environ.get("ENV") == "production",
)
add_bootstrap(ui, mode="auto", use_cdn=os.environ.get("USE_CDN") == "1")  # use_cdn=1 on serverless hosts
mount_assets(ui, "assets", base_dir=HERE)  # absolute base: independent of the process working directory


def backend() -> httpx.AsyncClient:
    """One client per process. Embedded mode calls the FastAPI app directly, split mode calls API_URL."""
    global _client
    if _client is None:
        url = os.environ.get("API_URL")
        _client = httpx.AsyncClient(base_url=url, timeout=5.0) if url else httpx.AsyncClient(
            transport=httpx.ASGITransport(app=api), base_url="http://api", timeout=5.0)
    return _client


_client: httpx.AsyncClient | None = None


@ui.get("/")
async def home(session):
    token = session.get("token", os.environ.get("DEMO_TOKEN", "demo"))
    try:
        r = await backend().get("/api/v1/items", headers={"Authorization": f"Bearer {token}"})
        r.raise_for_status()
        body = [P(i["name"], cls="mb-1") for i in r.json()]
    except httpx.HTTPStatusError as e:  # map backend errors to friendly UI, never a traceback
        body = [Alert(f"The service refused the request ({e.response.status_code}).", variant="warning")]
    except httpx.HTTPError:
        body = [Alert("The service is unavailable. Try again shortly.", variant="danger")]
    return Titled("Items", Card(*body, title="Items"), A("API docs", href="/api/docs"))


# Mount order matters: API routes are declared first, and the UI catches everything else, so it goes LAST.
api.mount("/", ui)
app = api  # the one object a host runs
