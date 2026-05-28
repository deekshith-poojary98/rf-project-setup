# Custom / None

**Custom / None** is for experienced Robot Framework engineers who bring their own libraries, wrappers, or internal stacks.

## When to use it

- You already have a standard library set
- You use Selenium wrappers, internal keywords, or mixed tooling
- You want layout + CI + packaging **without** opinionated library deps

## Create a project

```bash
rfinit create internal-suite --non-interactive \
  --type web \
  --library custom \
  --package-manager uv \
  --ci github \
  --reporting default
```

`--intent` defaults apply; any automation domain works with `custom`.

## What you get

- `robotframework` in `pyproject.toml` only — no Browser, Selenium, or Appium added
- Generic layout: `tests/smoke.robot`, `resources/keywords.resource`
- **No** web UI folders (`pages/`, `locators/`, `config/`) unless you add them
- Generated README notes this is a generic scaffold

## Starter keywords

`resources/keywords.resource`:

```text
*** Keywords ***
Log Ready
    Log    Project scaffold ready — replace this keyword with your workflow.
```

`tests/smoke.robot` calls `Log Ready` instead of library-specific keywords.

## Add your libraries

Edit `pyproject.toml`:

```toml
dependencies = [
    "robotframework>=7.0.1",
    "your-internal-lib>=1.0.0",
]
```

Then `uv sync` and import in your resources.

## Compatibility

`custom` is allowed for **any** automation domain. Predefined libraries (e.g. `browser` on `api`) are validated and may reject invalid pairs.
