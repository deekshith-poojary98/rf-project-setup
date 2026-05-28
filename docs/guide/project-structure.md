# Generated Project Structure

Structure depends on your **domain** and **library** choices.

## Web + Browser (golden path)

When `automation_type=web` and `library=browser`:

```
shop-checkout/
├── pyproject.toml              # robotframework-browser + robotframework
├── tests/ui/smoke.robot        # runnable smoke test
├── resources/common.resource   # shared keywords
├── pages/example_page.robot    # page object starter
├── locators/example.yaml       # locator map (starter, not wired to smoke test)
├── config/environments.yaml    # env config (starter)
├── data/                       # test data
├── robot.toml                  # RobotCode (optional)
├── .github/workflows/robot.yml
├── .vscode/settings.json       # optional
└── README.md
```

### Folder guide

| Path | Purpose |
|------|---------|
| `tests/ui/` | UI test suites |
| `resources/` | Shared Robot keywords |
| `pages/` | Page objects (Browser library) |
| `locators/` | External locator maps — grow as suite expands |
| `config/` | Environment URLs, browser defaults |
| `data/` | Fixtures and test data |

The starter smoke test uses `pages/` and `resources/` directly. `locators/` and `config/` are **examples** to extend into — not imported by the default smoke test.

## Custom / None (generic)

```
my-project/
├── pyproject.toml
├── tests/smoke.robot
├── resources/keywords.resource
└── ...
```

Flat layout — no `pages/` or `locators/` unless you add them.

## RPA intent (non-web-browser)

When intent is `rpa-automation` and not web+browser, suite folder may be `tasks/` instead of `tests/`.

## Inspect before writing

```bash
rfinit create preview --dry-run --non-interactive \
  --intent test-automation --type web --library browser \
  --package-manager uv --ci github
```

Lists all planned files without creating them.
