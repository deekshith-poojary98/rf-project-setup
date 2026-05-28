# Introduction

**rfinit** is a CLI that scaffolds Robot Framework projects — like `cargo new` or `npm create vite`, but for test automation.

## Who is it for?

- Engineers starting a **web UI test** project with Robot Framework
- Teams standardizing on **RF Browser library** (Playwright-powered)
- Anyone tired of copy-pasting `pyproject.toml`, CI YAML, and folder layouts

## What it does

```bash
rfinit create my-project
```

You answer a short questionnaire (or pass flags). rfinit generates:

- Project layout (`tests/ui`, `pages`, `resources`, …)
- Dependencies (`robotframework-browser`, `robotframework`, …)
- GitHub Actions workflow
- Starter smoke test that **runs** on the golden path
- README with commands for your stack

## What it does not do

- Run your tests in production
- Replace Robot Framework learning
- Promise every library × CI × domain combo is production-ready

rfinit is in **public alpha** with one fully validated path. Other combinations may generate files but are labeled **preview**.

## Next

- [Getting Started](/guide/getting-started) — your first project in 5 minutes
- [Supported Alpha Stack](/guide/alpha-stack) — what is validated vs preview
