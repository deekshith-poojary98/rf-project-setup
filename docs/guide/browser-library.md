# Browser Library Setup

In rfinit, **Browser** means the official [Robot Framework Browser](https://marketsquare.github.io/robotframework-browser/Browser.html) library — Playwright-powered, installed as `robotframework-browser`.

It is **not** a standalone `playwright` pip dependency.

## What rfinit generates

**Dependency** in `pyproject.toml`:

```toml
robotframework-browser = ">=18.0.0"
robotframework = ">=7.0.1"
```

**Starter test** opens `https://example.com` in headless Chromium:

```text
*** Test Cases ***
Smoke Test
    Open Example Application
    Get Title    equals    Example Domain
    Close Example Page
```

**CI** (GitHub Actions) runs `rfbrowser init` before `robot tests/ui/`.

## Local setup

After scaffolding (default — pip):

```bash
cd my-project
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
rfbrowser init    # downloads browser binaries (one-time per env)
robot tests/ui/
```

Or with uv (`--package-manager uv` at create time):

```bash
cd my-project
uv sync
uv run rfbrowser init
uv run robot tests/ui/
```

Without `rfbrowser init`, Browser library tests fail with missing browser errors.

## Page object pattern

rfinit places page keywords in `pages/example_page.robot`:

```text
*** Keywords ***
Open Example Page
    New Browser    chromium    headless=true
    New Page    https://example.com
```

Shared flow lives in `resources/common.resource`.

## Legacy `playwright` id

Config files using `library: playwright` are normalized to `browser` automatically.

## Learn more

- [RF Browser docs](https://marketsquare.github.io/robotframework-browser/Browser.html)
- [Generated structure](/guide/project-structure)
