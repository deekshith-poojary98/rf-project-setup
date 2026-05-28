# Installation

## Requirements

| Requirement | Version |
|-------------|---------|
| Python | 3.10+ |
| `pip` | ships with Python |
| `uv` (optional) | latest, if you prefer it |

## Install rfinit

### From source (today)

```bash
git clone <your-repo-url>
cd rfinit
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e .
rfinit --help
```

### PyPI (when published)

```bash
pip install rfinit
# or
uv tool install rfinit
```

### Development install

```bash
pip install -e ".[dev]"
```

## Verify

```bash
rfinit --help
rfinit create --help
```

## Generated project tooling

rfinit does **not** install Robot Framework globally for you. The generated `pyproject.toml` declares all needed dependencies; install them with your chosen package manager:

```bash
cd my-project

# Default — pip
python3 -m venv .venv && source .venv/bin/activate
pip install -e .

# Or — uv (when --package-manager uv was selected)
uv sync
```

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) only if you opt into it.

## Troubleshooting

**Command not found after pip install**

Ensure your virtualenv is activated, or install with `pip install --user` and check your `PATH`.

**Permission errors on `.vscode`**

Pass a config file that disables VSCode settings:

```yaml
# rfinit.local.yaml
vscode_settings: false
```

```bash
rfinit create my-project --config rfinit.local.yaml
```
