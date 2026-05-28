# Contributing

Thanks for helping improve rfinit.

## Alpha scope

Align PRs with the current focus:

- Golden path: Test automation · Web · Browser · pip (or uv) · GitHub
- Docs, CLI polish, tests, template quality
- Bug fixes for supported combinations

Avoid large feature matrices or plugin runtime unless discussed in an issue first.

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Checks

```bash
ruff check .
mypy src
pytest
```

## Documentation

Docs live in `docs/` (VitePress):

```bash
npm install
npm run docs:dev
```

Update docs when CLI behavior or the supported stack changes.

## Pull requests

- One logical change per PR when possible
- Add or adjust tests for golden path and `custom` library path
- Keep copy honest about alpha / preview status
