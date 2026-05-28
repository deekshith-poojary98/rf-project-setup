# Roadmap

Public alpha focuses on one golden path. Future work expands carefully — no fake “supports everything” launches.

## In alpha today

- `rfinit create` — interactive and non-interactive
- Golden path: Test automation · Web · Browser · pip (or uv) · GitHub · optional Allure
- Web UI layout (`tests/ui`, `pages`, `locators`, `config`, `data`)
- Custom / None for bring-your-own stacks
- VitePress documentation site

## Next

- `rfinit.yaml` schema and team preset docs
- Harden GitLab / Jenkins CI for Browser (pip and uv)
- Domain-specific layouts for API / mobile
- Interactive conflict resolution (`overwrite-selected`)
- PyPI publish and install smoke tests

## Later

- Plugin runtime (entry points) — contracts exist, loading deferred
- Richer library-specific starter suites
- More reporting backends (only after real E2E validation)

## Not planned for near term

- ReportPortal integration
- Telemetry
- Template hot-reload / marketplace

Contributions aligned with the golden path are welcome — see [Contributing](/contributing).
