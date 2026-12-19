# Faststrap API Baseline and Source of Truth

The current stable skill target is Faststrap `0.11.1`. Check each application's installed version and import path before using APIs; projects can pin older releases.

| Lane | Version | Source | Use |
|---|---|---|---|
| Current stable | `0.11.1` | tag `v0.11.1`, commit `b95ecf2cf22578e1ad9f02f761de25520ffb6a90`; PyPI wheel SHA-256 `b2ac3591c4a78882363e512ce26c67cc36be0cc7a5d5e1735a43f166e2870fdf` | Current released API. |
| Compatibility reference | `0.10.3` | tag `v0.10.3`, commit `d34854c2129452cba61a77ceb7e811dbd7ba04ab`; locally built wheel SHA-256 `1339be359bb809a92efc7f9acb050339fb5cff51532823098348775dbba590ed` | Historical compatibility baseline only. |

The current signature inventory was generated from the published PyPI wheel and imported from an isolated extraction path: [`component-api.md`](component-api.md). The older signature inventory remains at [`component-api-stable-0.10.3.md`](component-api-stable-0.10.3.md). Faststrap `0.11.0a1` is a historical prerelease; it is no longer the current skill target.

## Source links

- [Faststrap v0.11.1 source tag](https://github.com/Faststrap-org/Faststrap/tree/v0.11.1)
- [v0.11.1 public exports](https://github.com/Faststrap-org/Faststrap/blob/v0.11.1/src/faststrap/__init__.py)
- [v0.11.1 changelog](https://github.com/Faststrap-org/Faststrap/blob/v0.11.1/CHANGELOG.md)
- [v0.11.1 Motion guide](https://github.com/Faststrap-org/Faststrap/blob/v0.11.1/docs/integrations/gsap.md)
- [v0.11.1 Motion plugin matrix](https://github.com/Faststrap-org/Faststrap/blob/v0.11.1/docs/integrations/gsap/plugins.md)
- [v0.11.1 mobile query/table implementation](https://github.com/Faststrap-org/Faststrap/blob/v0.11.1/src/faststrap/components/display/data_table.py)
- [v0.11.1 stability guide](https://github.com/Faststrap-org/Faststrap/blob/v0.11.1/docs/guides/stability.md)

## Installed-version and stability checks

```powershell
python -m pip show faststrap
python -c "import faststrap; print(faststrap.__version__); print(faststrap.__file__)"
```

For registered components, inspect `__faststrap_stability__`; do not assign a single maturity level to a whole feature area. In the `0.11.1` wheel, the mobile component group remains `beta`; `DataTableState` and `datatable_from_query` are exported helpers without a component stability marker. Modern toast, offline, and mobile components are beta as well. Motion helpers have varying maturity; consult their marker/source and the dedicated guide before selecting long-lived dependencies.

## API facts

- Faststrap requires Python `>=3.10`; the audited package metadata requires `python-fasthtml>=0.14.13`.
- `Row` defines responsive equal-width column parameters; `Col` defines span and offset parameters. Neither declares a `g` gutter argument; use Bootstrap gutter classes such as `cls="g-3"`.
- `Stack` is vertical; `Cluster` is horizontal and wraps according to its parameters. `Input` uses `input_type=`; `FormGroup` takes the input first and its label through `label=`.
- `DataTableState.from_params()` only restricts `sort` when the caller supplies `allowed_sort`; allow-list sort fields in server-owned code. It does not implement authorization or database policy.
- `datatable_from_query()` supports the query shapes stated in source: SQLAlchemy 1.x/SQLModel `Query` and SQLAlchemy 2.x `Select` with a session. SQLAlchemy is lazily imported, not a Faststrap core dependency.
- `MobileFilterSheet` composes a trigger and `Sheet`. If `add_bootstrap(..., components=[...])` receives an explicit JS-detection list, include `Sheet` or otherwise load Bootstrap JS.
- `add_bootstrap(..., components=...)` takes component callables for JS detection, not asset paths. `mount_assets(app, directory, url_path="/assets")` mounts application-owned files.
- `OfflineBanner`, queue/status badges, and `PendingChangesList` are UI primitives; they do not provide a persistence-backed offline mutation queue or conflict resolution system.
- `faststrap.agents` builds/export schemas and route manifests. It does not provide authorization, consent, confirmation enforcement, or a general autonomous-agent runtime; secure every route as ordinary application API.
- GSAP Motion is a Faststrap integration layer over GSAP 3.15.1, not full upstream API parity. See [`gsap-motion.md`](gsap-motion.md).

## Regeneration

Refresh release tags and PyPI metadata, obtain the exact wheel, verify its SHA-256, install/extract it in an isolated target, then generate:

```powershell
python scripts/dump_signatures.py `
  --source-tag v0.11.1 `
  --source-commit b95ecf2cf22578e1ad9f02f761de25520ffb6a90 `
  --artifact faststrap-0.11.1-py3-none-any.whl `
  --artifact-sha256 b2ac3591c4a78882363e512ce26c67cc36be0cc7a5d5e1735a43f166e2870fdf > references/component-api.md
```

Package version metadata does not prove source commit identity. Keep the current artifact's version, import path, tag, commit and hash together. Run `scripts/selftest.py` and `scripts/check_signatures.py --strict-fences references assets`; a clean check applies only to its printed parser coverage.
