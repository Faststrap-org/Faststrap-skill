# Faststrap API baseline and source of truth

This skill's checked API baseline is **Faststrap 0.10.2+** (starting from release tag `v0.10.2` through current `main`).
The baseline is deliberately versioned: an installed project may use an older or newer release.
Always inspect the project's installed package before using APIs introduced after its pinned version.

## Verified release metadata

- Faststrap release: `0.10.1` (PyPI release dated 2026-10-20).
- Python requirement: `>=3.10`.
- FastHTML dependency in the release `pyproject.toml`: `python-fasthtml>=0.14.13`.
- The source tag's `pyproject.toml` is the authority for package metadata and dependencies.
- PyPI release provenance identifies the Faststrap repository and release commit `2a9c58aca56a088151fc6bcf347f0685dc27aa87`.

## Source links

- [Faststrap v0.10.1 source tag](https://github.com/Faststrap-org/Faststrap/tree/v0.10.1)
- [v0.10.1 pyproject.toml](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/pyproject.toml)
- [Public exports](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/__init__.py)
- [Auth layout](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/layouts/auth.py)
- [Dashboard layout](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/layouts/dashboard.py)
- [Landing layout](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/layouts/landing.py)
- [Form compatibility wrapper and FormBuilder](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/forms/form.py)
- [Grid implementation](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/layout/grid.py)
- [Flex primitives](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/layout/primitives.py)
- [Input implementation](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/forms/input.py)
- [FormGroup implementation](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/forms/formgroup.py)
- [Form validation helpers](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/forms/errors.py)
- [DataTable implementation](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/display/data_table.py)
- [Toast implementation](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/feedback/toast.py)
- [ConfirmDialog implementation](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/components/feedback/confirm.py)
- [Asset manager](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/core/assets.py)
- [Chart.js integration](https://github.com/Faststrap-org/Faststrap/blob/v0.10.1/src/faststrap/integrations/chartjs.py)
- [HTMX presets](https://github.com/Faststrap-org/Faststrap/tree/v0.10.1/src/faststrap/presets)

## Verified API facts used by this skill

### Grid

- `Row` accepts `cols`, `cols_sm`, `cols_md`, `cols_lg`, `cols_xl`, `cols_xxl` for equal-width row columns.
- `Col` accepts `span`, `sm`, `md`, `lg`, `xl`, `xxl`, and responsive offsets.
- Neither `Row` nor `Col` declares a `g` gutter parameter. Use Bootstrap gutter classes, e.g. `Row(..., cls="g-3")`.

### Flex primitives

- `Stack(*children, gap=..., align=..., justify=..., **kwargs)` always renders a vertical flex stack.
- `Cluster(*children, gap=..., align=..., justify=..., wrap=..., **kwargs)` renders a horizontal wrapping cluster.
- `Center(*children, min_height=..., max_width=..., text_center=..., **kwargs)` uses `text_center`, not `text`.
- In 0.10.1, `Stack`, `Cluster`, and `Center` are marked beta in source stability metadata. `DashboardLayout`, `LandingLayout`, and `SSETarget` are also marked beta. Check stability before treating them as long-term public contracts.

### Forms

- `Input(name, input_type=..., ...)`: `name` is the first argument; `input_type` is the explicit Faststrap parameter. A raw HTML `type=` passed through `**kwargs` may also be forwarded to the underlying input, but use `input_type=` for a clear, documented Faststrap call.
- `FormGroup(input_element, label=None, ...)`: the first argument is the input element; supply the label as `label="..."`.
- `LiveValidationField(input_element, validate_url, ...)` already returns a `FormGroup`; do not wrap it in another `FormGroup` unless nested grouping is intentional.
- `FormGroupFromErrors(input_element, field, errors=None, **kwargs)` takes the input first, then field name.
- Faststrap exports `Form` as a compatibility wrapper whose `__new__` delegates to FastHTML's native `<form>` element. `FormBuilder.from_pydantic()` is the preferred API for generating forms from Pydantic models.

### DataTable and feedback

- `DataTable(data, ..., pagination=False, page=1, per_page=25, total_rows=None, endpoint=None, table_id=None, mobile_mode="scroll", ...)`; there is no `df=` or `page_size=` parameter.
- `Toast(..., autohide=..., delay=..., ...)` uses `delay` in milliseconds. `SimpleToast` is a separate no-JavaScript component with a `duration` parameter.
- `ConfirmDialog(message, *, dialog_id=..., hx_confirm_method=..., hx_confirm_url=..., hx_target=..., hx_swap=..., ...)`; it has no `trigger` or `confirm_endpoint` parameter.

### Assets and integrations

- `add_bootstrap(app, ..., components: list[Any] | None = None, ...)` initializes Faststrap assets once. `components` is a list of Faststrap component callables for JS-requirement detection, **not** a list of asset paths.
- `add_bootstrap` defaults to Faststrap's static mount at `/static` (unless configured otherwise).
- `mount_assets(app, directory, url_path="/assets", ...)` mounts application-owned static files. The directory must exist. Do not reuse Faststrap's active static URL.
- `ChartJS(chart_id, *, type="line", data=None, options=None, height=None, width=None, responsive=True, **kwargs)` belongs to `faststrap.integrations`; call `add_chartjs(app)` once to attach Chart.js assets.
- `add_gsap(app, ...)` is a separate opt-in integration; core Faststrap does not require GSAP.
- `AuthLayout`, `DashboardLayout`, and `LandingLayout` are exported from `faststrap`; the latter two are beta in this release. See `component-api.md` for their signatures.

## Updating the baseline

When Faststrap changes:

1. Read the installed version with `python -m pip show faststrap` (or inspect `faststrap.__version__`).
2. Run `python scripts/dump_signatures.py > references/component-api.md` in that environment.
3. Run `python scripts/check_signatures.py` against the skill's Python examples and the target project.
4. Review source for setup APIs and integrations; the component registry alone does not cover all exported helpers.
5. Re-render representative examples and update this file's source tag/version.
6. Never change the baseline label just because a newer version is mentioned in online docs.
