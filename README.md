# rfinit

**Scaffold production-ready Robot Framework projects in minutes.**

`rfinit` is a CLI for automation engineers who want a focused, ecosystem-native project bootstrap — not another generic folder generator.

```bash
pip install rfinit    # PyPI alpha (when published)
# or: pip install -e .   from source
```

📖 **Documentation:** run `npm run docs:dev` locally, or visit the deployed site (see [docs](docs/index.md)).

---

## Why rfinit

Robot Framework projects grow messy fast: inconsistent layouts, missing CI, wrong library wiring, and copy-pasted boilerplate.

`rfinit` gives you:

- A **guided CLI** with sensible defaults
- **Browser (Playwright)** via the official RF Browser library (`robotframework-browser`)
- A **web UI project layout** (`tests/ui`, `pages`, `resources`, `locators`, `config`)
- **pip** (default) or **uv**, **GitHub Actions**, **RobotCode**, and optional **Allure** — wired, not just mentioned

**Opinionated where it helps. Flexible where it matters.**

---

## Demo

![rfinit demo — scaffold, install, run, pass](assets/rfinit-alpha.gif)

[Watch MP4](assets/rfinit-alpha.mp4) · [Recording script](docs/guide/demo-recording.md) · Re-render: `./scripts/render-demo.sh`

Golden path in ~65 seconds: `rfinit create` → `uv sync` → `rfbrowser init` → `robot tests/ui/` (1 passed).

---

## Installation

**Requirements:** Python 3.10+

### From source (today)

```bash
git clone <your-repo-url>
cd rfinit
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .
rfinit --help
```

### With uv (optional)

```bash
uv tool install rfinit   # when published to PyPI
```

uv is fully supported — pass `--package-manager uv` at create time.

---

## Quick start (supported alpha stack)

This is the **fully validated** path:

| Choice | Value |
|--------|--------|
| Intent | Test automation |
| Domain | Web |
| Library | Browser (Playwright) |
| Package manager | **pip** (default) — `uv` also supported |
| CI | GitHub Actions |
| Reporting | default or allure |

### Non-interactive (fastest)

```bash
rfinit create shop-checkout \
  --non-interactive \
  --intent test-automation \
  --type web \
  --library browser \
  --package-manager pip \
  --ci github \
  --reporting default

cd shop-checkout
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
rfbrowser init
robot tests/ui/
```

Prefer uv? Pass `--package-manager uv` and use `uv sync` / `uv run rfbrowser init` / `uv run robot tests/ui/`.

### Interactive

```bash
rfinit create shop-checkout
```

Press **Enter** to accept defaults shown in parentheses. You only need to type values you want to change.

---

## What gets generated

Golden-path web + Browser layout:

```
shop-checkout/
├── pyproject.toml              # robotframework-browser + robotframework
├── tests/ui/smoke.robot        # runnable starter test
├── resources/common.resource
├── pages/example_page.robot    # page-object style starter
├── locators/example.yaml
├── config/environments.yaml
├── data/
├── robot.toml                  # RobotCode (optional)
├── .github/workflows/robot.yml
└── README.md
```

---

## Supported in alpha

### Production-ready (golden path)

- Test automation · Web · **Browser (Playwright)** · **pip** (default, `uv` supported) · **GitHub Actions**
- Optional **Allure** reporting (listener + CI artifact + docs)
- **RobotCode** / VSCode settings (optional toggles)

### Also supported (generic scaffold)

- **Custom / None** library — Robot Framework core only; you add your own libraries
- Any automation domain with `custom` (structure + CI + packaging, no opinionated library deps)

### Preview / not fully validated

Other predefined combinations (e.g. Selenium, GitLab CI, mobile, API presets) may generate files but are **not** guaranteed runnable without manual fixes.

See [Supported Alpha Stack](docs/guide/alpha-stack.md) in the docs.

---

## Philosophy

| Principle | What it means |
|-----------|----------------|
| **Ecosystem-native** | Browser means RF Browser library, not a raw Playwright pip package |
| **Opinionated defaults** | Web + Browser + pip is the happy path — uv when you want it |
| **Not restrictive** | Custom / None for internal stacks, wrappers, and niche libraries |
| **Honest alpha** | We document what works today, not a fake “supports everything” matrix |

---

## Library options

| Prompt label | CLI `--library` | Dependency added |
|--------------|-----------------|------------------|
| Browser (Playwright) | `browser` | `robotframework-browser` |
| Selenium | `selenium` | `robotframework-seleniumlibrary` |
| RequestsLibrary | `requestslibrary` | `robotframework-requests` |
| AppiumLibrary | `appiumlibrary` | `robotframework-appiumlibrary` |
| RPA Framework | `rpaframework` | `rpaframework` |
| Custom / None | `custom` | `robotframework` only |

---

## Roadmap

- Harden additional CI providers (GitLab, Jenkins) for the golden stack
- Domain-specific layouts for API / mobile
- `rfinit.yaml` schema and reproducible team presets
- Plugin runtime (entry points) — contracts exist, loading deferred

Details: [Roadmap](docs/roadmap.md) · full docs via `npm run docs:dev`

---

## Contributing

Contributions welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md).

Run checks before opening a PR:

```bash
ruff check .
mypy src
pytest
```

---

## License

Licensed under the [Apache License, Version 2.0](LICENSE).
