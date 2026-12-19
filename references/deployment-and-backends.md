# Backend modes and deployment targets

Decide these two things **before writing code**, state them in one line each, and design to them. They change where state lives, how the UI reaches data, and which files exist.

1. **Backend mode:** full-stack FastHTML, FastAPI + FastHTML in one process, or FastAPI and FastHTML deployed separately.
2. **State model of the host:** stateless (Vercel Functions or any serverless host) or stateful (a VM or long-running container). If unsure, design **stateless first**; it also runs fine on a stateful host.

The local hybrid example evidence was historically tested against Faststrap 0.10.1, python-fasthtml 0.14.x, FastAPI 0.165 and httpx 0.28 (see `assets/examples/hybrid/main.py`); re-run it against a project's pinned package before relying on current framework behavior. Vercel facts were read from its documentation in Nov 2026; re-check them because hosting limits can change.

## 1. Backend modes

| Mode | Shape | Choose when | Cost |
| --- | --- | --- | --- |
| **A. Full-stack FastHTML** | one `FastHTML()` app; routes call application services; DB access in infrastructure | one team, one deployable, UI is the main client | no public JSON API unless you add routes |
| **B. FastAPI + FastHTML, one process** | `api = FastAPI()` owns `/api/*`; `ui = FastHTML()` mounted at `/` last; `app = api` | you want a real documented API (mobile app, partners, scripts) and the web UI in one deploy | two route styles in one codebase |
| **C. Split deployments** | FastAPI service and FastHTML service; the UI server calls the API over HTTP | different scaling, teams or hosts; API shared by several frontends | network hop, two deploys, API auth between them |

Rules for B (*tested*):

- Declare API routes, then `api.mount("/", ui)` **last**; the mount catches everything else.
- **Mount the UI at `/`, never at a prefix such as `/admin`.** Faststrap and FastHTML emit root-absolute URLs (`/static/...`, `href="/part"`, `hx-get="/part"`). Under `/admin` they returned 404 in the test. Keep the API under `/api/...` instead. If a prefix is unavoidable, every link, `hx_*` path, asset URL and `static_url` must be prefixed by hand; avoid it.
- Sessions work through the mount (`session[...]` persisted across requests); give the UI its own explicit `secret_key`.
- Use an absolute base for assets so the app does not depend on the process working directory: `mount_assets(ui, "assets", base_dir=Path(__file__).resolve().parent)`.
- The host runs one object: `app = api`. FastAPI's `/api/docs` stays available.

Rules for C (backend-for-frontend, *tested* with httpx):

- The **browser talks only to the FastHTML server**; that server calls the API with `httpx.AsyncClient(base_url=os.environ["API_URL"], timeout=5.0)`. No CORS, no tokens in browser JavaScript, and HTMX stays same-origin.
- Create one client per process; set timeouts; catch `httpx.HTTPStatusError` and `httpx.HTTPError` and map them to a friendly `Alert`, never a traceback.
- Authentication: the session cookie is signed, **not encrypted**. Prefer an opaque session id and keep tokens in a server-side store; if you do keep a short-lived access token in the session, treat it as readable by that user. Send it to the API as `Authorization: Bearer ...`; protect the API itself (it is not private just because the UI is the only caller).
- Avoid chatty pages: fetch independent data with `asyncio.gather`, or add one aggregate endpoint per screen.
- Version the API (`/api/v1`) and keep response models in the API; the UI maps them to view data.

**Make the mode a switch, not a rewrite.** In the application layer define a small port for what the UI needs (`ItemsGateway.list_items(user)`). Provide two adapters in `infrastructure/`: an in-process one that calls the application service, and an HTTP one that calls the API. Presentation code depends only on the port. The example picks in-process (ASGI) or HTTP from one env var, `API_URL`. In pure mode A/B, prefer calling the service directly (no serialization); use the HTTP adapter only when the API is remote.

## 2. Stateless vs stateful hosting

State is anything that must still exist on the next request. A stateless host may run any request on a fresh or different instance.

| Concern | Stateless (Vercel Functions, serverless) | Stateful (VM or long-running container) |
| --- | --- | --- |
| Sessions | signed cookie with `secret_key` from the environment; never the auto-generated `.sesskey` file | same cookie works; add a server-side store only if you need revocation |
| User data, job state, counters | external only: database, Redis, queue | external when you run more than one worker or instance; memory is fine for a single-process demo |
| Files and uploads | object storage; do not write durable files to local disk | local disk or a mounted volume works for one instance |
| In-memory caches and module globals | read-only config and lazily created clients only. An instance may be reused, so a global can look fine in dev and fail in production | allowed per process; remember each worker has its own copy |
| Background work | a queue or scheduled call (Vercel documents Queues, Celery/Dramatiq integrations and Cron Jobs); no threads or `asyncio.create_task` that must outlive the request | worker process or in-process tasks for light work |
| Streaming, SSE, WebSockets | streaming responses are supported; connections are bound by the function's max duration, so clients must reconnect; cross-instance messaging needs Redis | long-lived connections are natural |
| Database connections | use a pooler or serverless-friendly driver, small pools; the function shares **1,024 file descriptors** across concurrent executions (*docs*) | a normal pool |
| Assets | `add_bootstrap(use_cdn=True)` so Bootstrap files are not served by the function; app assets from the platform CDN (below) | `/static` and `/assets` from the app are fine |
| Cold start and size | lazy-import heavy libraries; Python bundle limit **500 MB** uncompressed, so keep ML models and large dependencies out of the function (*docs*) | no practical limit |

### Vercel facts that shape the design (*docs*, Nov 2026)

- **Entry point:** a top-level `app` (ASGI/WSGI) in `app.py`, `index.py`, `server.py`, `main.py`, `wsgi.py` or `asgi.py`, at the root or inside `src/` or `app/`; or set `[tool.vercel] entrypoint = "package.module:app"` in `pyproject.toml`. The docs name FastAPI, Flask and Django explicitly. A FastHTML app is an ASGI app, so export it as `app`, keep `serve()` behind `if __name__ == "__main__":`, and **confirm with a preview deployment** (not run here).
- **Python version:** `.python-version` or `pyproject.toml`; supported 3.12 (default), 3.13, 3.14. Dependencies from `pyproject.toml`, `requirements.txt` or Pipfile.
- **Limits:** request body **4.5 MB** by default (20 MiB in beta with extra settings), non-streamed response **4.5 MB**, default duration **300 s** (Hobby max 300 s; Pro up to 800 s), memory 2 GB default. Dataset or model **uploads must go straight to object storage** (pre-signed URL), not through the function; large exports must stream or be written to storage and linked.
- **Static files:** for a FastAPI app, files in `public/` are served from the CDN at root paths, and `StaticFiles` mounts are promoted to the CDN at build time (unless middleware or dependency guards are present). That is documented for FastAPI. For a FastHTML app mounted in FastAPI, check in a preview deployment whether `/assets/...` is served from the CDN or from the function, and use `excludeFiles` in `vercel.json` to keep tests, `screenshots/`, `data/` and `docs/` out of the bundle (`.vercelignore` helps too).
- **Relative paths:** the working directory is the project root, not the file's directory; still prefer `base_dir=Path(__file__)...`.
- **Shutdown** logic gets about 500 ms after SIGTERM; do not rely on it to flush state.
- **Services:** Vercel Services can deploy a FastAPI backend and a separate frontend in one project (mode C on one platform).

### Stateless rules to apply by default

1. `FastHTML(secret_key=os.environ["SECRET_KEY"], sess_https_only=True)` in production; fail fast if it is missing.
2. No `JOBS = {}`, `CACHE = {}` or counters for real work. The ML example's in-memory job dict is a **demo**; the production version stores jobs in a table or queue (`ml-jobs-and-uploads.md`).
3. Put every adapter that holds state behind an interface in `infrastructure/` with a memory implementation for tests and local runs and a durable one for production, selected by settings (`STATE_BACKEND=memory|db|redis`).
4. Keep sessions small (a user id, a role version, flash messages); they ride on every request in a cookie.
5. Use short polling (`PollUntil`) against a stored job row instead of holding a connection open.
6. Cache with HTTP headers and CDN rules before in-process caches.
7. Health route `/api/healthz` (or `/healthz`) that checks the database.

### When stateful is the better choice

Long training or inference jobs, WebSocket collaboration, large local files, heavy models, or a workload that holds warm caches. Then use a container host, keep the same layering, and still avoid assuming one process: another worker or a restart must not corrupt anything.

## 3. Quick decision guide

| Situation | Pick |
| --- | --- |
| Internal admin, CRUD, one team, deploy on Vercel | Mode A, stateless rules, Postgres via pooler, uploads to object storage |
| Admin plus a public or mobile JSON API | Mode B (one process), `/api/v1` under FastAPI, UI at `/` |
| Existing FastAPI service you must not touch, new web UI | Mode C, UI as a BFF with `API_URL` |
| ML dashboard with real training or large models | Mode C or a stateful host for the heavy part; the UI stays stateless and polls job rows |
| Offline-first field PWA | Mode C; the FastHTML shell is static-ish, the API handles sync, do not store sync state in the UI server |

## 4. Environment and project files

- `app/config.py` (or `settings.py`) is the **only** module that reads `os.environ`. Everything else imports settings.
- Commit `.env.example` and `.env.production.example`; never commit `.env`. Keep `SECRET_KEY`, `DATABASE_URL`, `API_URL`, `ENV`, `USE_CDN`, `STATE_BACKEND` documented in them.
- Host files: `.python-version`, `.vercelignore` (tests, `screenshots/`, `data/`, `docs/`, caches), a root `main.py` or `app/main.py` that exports `app`.
- Local checks that mirror production: run with two workers (`uvicorn main:app --workers 2`) to expose in-memory state bugs, and run the app with the repository's working directory changed to catch relative-path bugs.

## 5. Before the first deploy

- [ ] Backend mode and state model stated.
- [ ] `secret_key` from the environment; session cookie flags set.
- [ ] No durable data in memory or on local disk.
- [ ] Uploads and exports respect body and response limits.
- [ ] Heavy libraries are lazily imported; bundle excludes tests, data, screenshots.
- [ ] `add_bootstrap(use_cdn=True)` (or assets proven to be served) on serverless.
- [ ] One preview deployment clicked through: login, a form post, an HTMX swap, an upload, and a polling screen.

Sources: Vercel docs, [Deploy a FastAPI app](https://vercel.com/docs/frameworks/backend/fastapi) (updated 2026-11-14), [Python runtime](https://vercel.com/docs/functions/runtimes/python) (2026-08-12), [Functions limits](https://vercel.com/docs/functions/limitations) (2026-08-24).
