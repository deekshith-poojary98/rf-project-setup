# Supported Alpha Stack

rfinit is in **public alpha**. We document what is validated, not what sounds good on a feature matrix.

## Golden path (validated)

Use this combination for demos, CI, and production onboarding:

| Setting | Value |
|---------|--------|
| Intent | `test-automation` |
| Domain | `web` |
| Library | `browser` (RF Browser / Playwright) |
| Package manager | `pip` (default) — `uv` also supported |
| CI | `github` |
| Reporting | `default` or `allure` |

```bash
rfinit create my-app --non-interactive \
  --intent test-automation --type web --library browser \
  --package-manager pip --ci github --reporting default
```

**Validated:** `pip install -e .` → `rfbrowser init` → `robot tests/ui/` passes.  
**Also validated:** `uv sync` → `uv run rfbrowser init` → `uv run robot tests/ui/`.

## Also supported

### Custom / None

Any domain with `--library custom`. Generic layout, `robotframework` only in deps. See [Custom / None](/guide/custom-none).

## Preview (generate with caution)

These combinations **may** scaffold files but are **not** end-to-end tested:

| Area | Notes |
|------|--------|
| Selenium, RequestsLibrary, Appium, RPA presets | Deps added; starters not validated |
| GitLab / Jenkins CI | Templates not aligned with Browser golden path |
| Hybrid / RPA intent | Shallow differences (e.g. `tasks/` vs `tests/`) |
| API / mobile / desktop domains | Generic layout unless web + browser |

Generated README includes a preview warning for non-golden combinations.

## Not in alpha

- ReportPortal
- Plugin runtime / marketplace
- Telemetry
- Template hot-reload

## Versioning

SemVer `0.x` until install + golden path are stable across macOS, Linux, and Windows CI.
