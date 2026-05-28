# Contributing to rfinit

Thanks for helping improve `rfinit`.

## Scope for alpha

Please align PRs with the current alpha focus:

- Golden path: Test automation · Web · Browser · pip (or uv) · GitHub
- Docs, CLI polish, tests, template quality
- Bug fixes for supported combinations

Avoid large new feature matrices or plugin runtime unless discussed in an issue first.

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Documentation

```bash
npm install
npm run docs:dev    # http://localhost:5173
npm run docs:build
```

## Checks

```bash
ruff check .
mypy src
pytest
```

## Pull requests

- One logical change per PR when possible
- Update docs if CLI behavior or supported stack changes
- Add or adjust tests for golden path and `custom` library path
