# Getting Started

This page walks through the **supported alpha golden path** from zero to a passing smoke test.

## Prerequisites

- Python **3.10+**
- `pip` (ships with Python) — or [uv](https://docs.astral.sh/uv/) if you prefer it
- rfinit installed:

```bash
git clone <your-repo-url>
cd rfinit
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
```

Verify:

```bash
rfinit --help
```

## Step 1 — Create a project

**Interactive** (press Enter for defaults — pip is the default):

```bash
rfinit create shop-checkout
```

**Non-interactive** (golden path):

```bash
rfinit create shop-checkout \
  --non-interactive \
  --intent test-automation \
  --type web \
  --library browser \
  --package-manager pip \
  --ci github \
  --reporting default
```

The CLI prints created files and next steps.

## Step 2 — Install dependencies

```bash
cd shop-checkout
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
```

::: tip Prefer uv?
Pass `--package-manager uv` at create time, then run `uv sync` instead.
:::

## Step 3 — Initialize RF Browser

Browser library requires a one-time browser install:

```bash
rfbrowser init
```

## Step 4 — Run tests

```bash
robot tests/ui/
```

Expected: **1 test, 1 passed** (opens [example.com](https://example.com) in headless Chromium).

## What you have now

- A runnable smoke test in `tests/ui/smoke.robot`
- Page object starter in `pages/example_page.robot`
- GitHub Actions workflow in `.github/workflows/robot.yml`
- Project README with your stack choices

## Go deeper

- [Project structure](/guide/project-structure) — what each folder is for
- [Browser library setup](/guide/browser-library) — RF Browser specifics
- [CLI reference](/reference/cli) — all flags
