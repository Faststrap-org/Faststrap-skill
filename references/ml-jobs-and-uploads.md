# Jobs, streaming, uploads and large data

Patterns for ML apps that compute, wait and ingest. Keep the HTTP layer thin: handlers start work and render state; the work runs elsewhere.

## Long-running work

Never run training or heavy inference inside a request handler. Start it in a thread, process pool or queue and return immediately with a job id.

```python
import threading, time, uuid
from fasthtml.common import Div
from faststrap import Alert, Progress
from faststrap.presets import PollUntil

JOBS: dict[str, dict] = {}          # replace with Redis/DB when more than one worker

def start_job(fn, *args):
    job_id = uuid.uuid4().hex[:8]
    JOBS[job_id] = {"state": "running", "progress": 0, "error": None}
    def run():
        try:
            fn(JOBS[job_id], *args)               # fn updates job["progress"]
            JOBS[job_id]["state"] = "done"
        except Exception as exc:                 # surface failures; never swallow them
            JOBS[job_id].update(state="failed", error=str(exc))
    threading.Thread(target=run, daemon=True).start()
    return job_id

def job_view(job_id):
    job = JOBS.get(job_id)
    if job is None:
        return Alert("This job no longer exists.", variant="warning", id="job")
    if job["state"] == "running":                # keep polling: the poller replaces itself
        return PollUntil(f"/jobs/{job_id}", interval=1000, id="job",
                         content=Progress(job["progress"], label=f"{job['progress']}%"))
    if job["state"] == "failed":                 # markup without PollUntil ends polling
        return Alert(f"Failed: {job['error']}", variant="danger", id="job")
    return Alert("Finished.", variant="success", id="job")
```

Choose the update mechanism by need:

| Need | Use |
| --- | --- |
| Progress that ends | `PollUntil` (stops when the server returns non-poll markup) |
| A dashboard that refreshes forever | `AutoRefresh(endpoint, target="this", interval=...)` |
| Streaming logs or token output | `SSETarget(endpoint="/stream", target="#log", swap="inner")` with `SSEStream(events)` and `sse_event(data)` on the server |
| Heavy panel on page load | `LazyLoad(endpoint)` |
| Search as you type | `ActiveSearch(endpoint, target="#results", debounce=300)` |

All of these are in `faststrap.presets`. Offer cancel (set a flag the worker checks), show elapsed time, keep the last error line visible, and make runs resumable or at least re-startable. On multi-worker deployments keep job state outside process memory.

## Uploads

- Validate before processing: extension and content type, size limit (check `Content-Length` and the actual bytes), row/column limits for CSV.
- Parse with a bounded reader (`pandas.read_csv(..., nrows=...)`); report parsing errors with the line or column, not a stack trace.
- Store under a generated name in a dedicated directory outside the web-served `assets/` folder; never use the client's filename for a path.
- Show progress for large files and a preview (first rows plus detected schema) before the expensive step.

```python
MAX_BYTES = 20 * 1024 * 1024

async def read_upload(upload):
    data = await upload.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("File is larger than 20 MB.")
    if not (upload.filename or "").lower().endswith((".csv", ".parquet")):
        raise ValueError("Upload a .csv or .parquet file.")
    return data
```

## Security for model and data apps

- **Never unpickle or `torch.load` untrusted files.** Pickle executes code. Accept data formats (CSV, Parquet, JSON, safetensors); if you must load torch weights use `torch.load(path, weights_only=True)` and only from trusted sources.
- Treat all user text as data: do not build SQL, shell commands or file paths from it. Use parameterized queries.
- Escape by default: FastHTML escapes strings; use `NotStr` only for content you generated yourself (inline SVG from your own code). Never `NotStr` user input.
- Do not show stack traces or file paths to users; log them. Show a request id they can quote.
- Secrets (API keys, model credentials) come from the environment, never from templates or committed files.
- Gate admin and model-management routes with `require_auth` (`faststrap.presets`) or your own session check.
- Rate-limit expensive endpoints (inference, export) and cap concurrent jobs per user.

## Large data and performance

- Aggregate, sample or paginate on the server; the browser receives at most a page of rows and pre-binned chart data (a few hundred points, not millions).
- Downsample time series (min/max per bucket) before plotting; state when you have.
- Cache expensive summaries keyed by dataset version (`functools.lru_cache`, or Redis/disk). Recompute on version change.
- Load models once at startup, not per request. Warm up on boot and expose a health route.
- Prefer a columnar format (Parquet) and lazy engines (Polars/DuckDB) for exploration over repeated full DataFrame copies.
- Matplotlib: use the `Agg` backend, create figures per request, `plt.close(fig)` after `Chart(fig)` to avoid leaks.

## Notebook-to-app translation

1. Move computation into functions that take parameters and return data (no globals, no plotting inside).
2. Replace widgets with the matching controls: sliders -> `Range`/`RangeSlider`, dropdowns -> `Select`, dates -> `DateRangePicker`, checkboxes -> `Switch`/`Checkbox`.
3. Replace `display(df)` with `DataTable` and `plt.show()` with `Chart(fig)`.
4. Cache the loaded model and dataset at module level.
5. Add states: loading, empty, error. The notebook never needed them; users do.
