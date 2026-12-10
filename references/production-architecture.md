# Production architecture for Faststrap / FastHTML apps

> Backend mode (FastAPI pairing) and host state model (stateless vs stateful) are covered in `deployment-and-backends.md`; read it first when the target is Vercel or a FastAPI backend.

Read this when the app has real users, real data, logins, money, or runs on more than one process. Faststrap only draws the UI; everything below lives in your FastHTML app and its services. Facts about FastHTML session defaults were read from the installed `python-fasthtml` 0.14.x; the rest is standard practice, not a Faststrap feature.

## 1. Pick the tier first

| Tier | Signs | Shape |
| --- | --- | --- |
| Small | one author, a few pages, one table or none, internal or demo | `app.py` plus `assets/`. Up to roughly 300 lines. SQLite or files are fine. |
| Medium | several resources, forms, a login, a small team | `routes/` per resource, `components/` for repeated UI, `services/` for rules, `db.py`, `settings.py`, tests. |
| Production | untrusted users, multiple workers, payments or personal data, uptime expectations | Medium plus: migrations, a real DB server, a job queue, central auth/authorization, structured logging, CI, secrets management, backups. |

Do not build the Production tier for a Small request, and do not ship a Small design to Production users.

## 2. Layering (Medium and up)

```text
app/
  main.py            # FastHTML(), add_bootstrap(), mount_assets(), include routers
  settings.py        # env-driven config; no secrets in code
  routes/            # parse request -> call service -> return Faststrap markup. No SQL here.
  services/          # business rules and transactions; plain Python, no HTML
  repositories/      # queries; the only place that knows the ORM/SQL
  models.py          # tables / dataclasses
  components/        # your reusable Faststrap compositions (stat row, filter bar, form section)
  jobs/              # worker entrypoints
assets/              # css, images (public)
migrations/          # Alembic or equivalent
tests/
```

Rule of thumb: a route handler reads like a sentence (`user = current_user(); items = items_service.list_for(user, q, page); return items_page(items)`). If it contains SQL or business conditions, move them down.

## 3. Database and migrations

- Use a real server DB (PostgreSQL) once there are concurrent writers. SQLite is fine for one process.
- Model constraints in the database, not only in code: `NOT NULL`, `UNIQUE`, foreign keys with deliberate `ON DELETE`, `CHECK`s, and indexes for every filter/sort column you expose in a `DataTable`.
- Schema changes go through migrations (Alembic with SQLAlchemy/SQLModel). Make additive changes first (add nullable column, backfill, then tighten); never edit an applied migration; apply migrations before the code that needs them is deployed.
- Wrap each user action in one transaction owned by the service layer. Keep transactions short; no network calls inside them.
- Paginate with `LIMIT/OFFSET` for small tables and keyset pagination (`WHERE id < :last`) for large or fast-growing ones. Never `SELECT *` into a table renderer without a limit.
- Avoid N+1: load related rows in one query (`selectinload`/joins), and check with query logging.

## 4. Authentication

FastHTML sessions are **signed cookies** (Starlette `SessionMiddleware`). Defaults in 0.14.x: `secret_key=None` (a key is generated into `.sesskey`), `max_age` one year, `same_site="lax"`, `sess_https_only=False`.

```python
app = FastHTML(
    secret_key=settings.SECRET_KEY,   # from the environment; the same on every worker and every deploy
    max_age=8 * 3600,                 # shorter than the default year for anything with accounts
    sess_https_only=True,             # in production behind HTTPS
    same_site="lax",
)
```

- Set `secret_key` explicitly. With the default, a new container writes a new `.sesskey`, which logs everyone out on each deploy, and a committed `.sesskey` leaks the signing key.
- Session cookies are signed, **not encrypted**: store a user id and a role version, never secrets or large objects.
- Hash passwords with Argon2id or bcrypt (`argon2-cffi`, `bcrypt`). Never SHA-only, never reversible. Compare with the library's verify function. Rate-limit login and password reset; return the same message for unknown user and wrong password.
- Prefer a hosted identity provider or OAuth/OIDC (`authlib`) over hand-rolled email-link or password flows when you can. Clear the old session (`session.clear()`) before storing the user on login.
- Use `Beforeware` to load the current user once per request and redirect anonymous users, with a `skip` list for `/login`, `/assets/...` and health checks. `faststrap.presets.require_auth(login_url="/login", session_key="user")` decorates single routes if you only need a gate.

## 5. Authorization

Authentication says who. Authorization says what they may touch, and it must be checked **on the server for every read and write**, not by hiding buttons.

- Resource ownership: every query for user data filters by owner or tenant (`WHERE tenant_id = :tid AND id = :id`). A 404 (not 403) for other people's ids avoids confirming they exist.
- Roles (RBAC) in one place: a `can(user, action, resource)` function that routes and services call. No scattered `if user.role == "admin"`.
- Multi-tenant apps: put `tenant_id` on every table, enforce it in the repository layer, and consider database row-level security (PostgreSQL RLS) as a second wall.
- Test it: write a test that logs in as user A and requests user B's resource id for every route that takes an id.

## 6. Validation and security

- Validate at the boundary with typed parameters, Pydantic/dataclass models or explicit checks, and again in the domain (`amount > 0`, status transitions). Return field errors through `FormGroupFromErrors` / `FormErrorSummary`.
- **CSRF:** FastHTML has no built-in CSRF token. `SameSite=Lax` cookies stop most cross-site POSTs. For anything sensitive, also verify a per-session token (hidden field or `hx-headers`) on every state-changing request and never change state on `GET`.
- **XSS:** FastHTML escapes strings in elements. The risks are `NotStr(...)`/raw HTML from users, `hx_vals`/inline scripts built from user data, and `href` values (`javascript:`). Sanitize or avoid `NotStr` on user input.
- **SQL injection:** parameterized queries only; never f-string user input into SQL, including `ORDER BY` columns (whitelist them; the ML example does `if sort in RUNS[0]`).
- **Secrets:** environment or a secret manager; never in the repo, the page, or the client. Rotate on exposure.
- Add security headers (CSP, `X-Content-Type-Options`, HSTS, `Referrer-Policy`) in middleware, restrict CORS to known origins, set request body limits, and rate-limit auth and expensive endpoints.
- Uploads and file storage: see `ml-jobs-and-uploads.md` (generated names, bounded reads, content checks, private storage, authorized download route).

## 7. Background work

Anything over a second or two, or that must survive a restart, does not run in the request handler.

- Use a queue and worker process (Celery, RQ, Arq, Dramatiq, or a DB-backed queue) once there is more than one user or one worker. In-process threads and module-level dicts are for demos: they break with several workers, lose state on restart, and cannot be cancelled safely.
- A job has an id, owner, state (`queued/running/succeeded/failed/cancelled`), progress, timestamps, and the last error, stored in the database. The UI polls `GET /jobs/{id}` (authorized by owner) with `PollUntil`, and the endpoint returns non-polling markup when the job is terminal.
- Make jobs idempotent (a retry must not double-charge or double-send), set retries with backoff, a timeout, and a concurrency limit. Cancellation is cooperative: the worker checks a flag between steps.

## 8. Errors, logging, health

- Return friendly Faststrap error pages for 404/403/500 (`ErrorPage`), and an HTMX-aware error fragment for partials; never show tracebacks to users.
- Structured logs with a request id; log auth events and failed authorization; do not log secrets or full personal data.
- `GET /healthz` that checks the DB; use it for the platform health check. Alert on error rate and job failures.

## 9. Testing pyramid

| Level | Tool | What |
| --- | --- | --- |
| Unit | pytest | services, validators, permission function, metric calculations |
| Route | `starlette.testclient.TestClient` | status codes, redirects, partials for HTMX (send `HX-Request: true`), authorization matrix |
| Skill checks | `scripts/check_signatures.py`, `scripts/smoke_render.py` | wrong Faststrap keywords, broken targets and assets |
| Browser | Playwright (`scripts/browser_check.py` is a starting point) | real clicks, HTMX swaps, 375/768/1280 widths, keyboard order, console errors |

Contrast ratios and visual polish still need a human or a dedicated audit tool; none of the scripts here prove them.

## 10. Performance

- Paginate and aggregate in SQL; cache read-heavy fragments with a short TTL; add indexes from the real query plans (`EXPLAIN`).
- Keep response size small: no whole DataFrames in HTML; thin chart series; lazy-load heavy regions with `LazyLoad`.
- Serve `assets/` with long-lived cache headers and fingerprinted names when you add a build step or CDN.
- Watch memory in workers that load models: load once at startup per worker, not per request.
