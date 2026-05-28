# CLI Reference

```bash
rfinit [OPTIONS] COMMAND [ARGS]...
```

## Commands

### `rfinit create`

Create a new Robot Framework project scaffold.

```bash
rfinit create PROJECT_NAME [OPTIONS]
```

#### Arguments

| Argument | Description |
|----------|-------------|
| `PROJECT_NAME` | Name of the project (used for folder name and package name) |

#### Options

| Option | Values | Description |
|--------|--------|-------------|
| `--intent` | `test-automation`, `rpa-automation`, `hybrid` | What you are building |
| `--type` | `web`, `api`, `mobile`, `desktop` | Automation domain |
| `--library` | `browser`, `selenium`, `requestslibrary`, `appiumlibrary`, `rpaframework`, `custom` | Automation library (`playwright` → `browser`) |
| `--package-manager` | `uv`, `poetry`, `pip` | Python dependency tool |
| `--reporting` | `default`, `allure` | Reporting mode |
| `--ci` | `github`, `gitlab`, `jenkins`, `none` | CI provider |
| `--non-interactive` | flag | Skip prompts; requires all core values via CLI or config |
| `--config` | path | YAML file with defaults / overrides |
| `--destination` | path | Parent directory (default: current directory) |
| `--dry-run` | flag | Show planned files without writing |
| `--force` | flag | Allow creating into existing directory |
| `--conflict-mode` | `abort`, `skip-existing` | Behavior when files exist |

#### Config file keys

Same names as CLI flags, plus:

| Key | Type | Description |
|-----|------|-------------|
| `robotcode` | bool | Generate `robot.toml` |
| `vscode_settings` | bool | Generate `.vscode/settings.json` |
| `include_examples` | bool | Include starter tests |

Example:

```yaml
project_intent: test-automation
automation_type: web
library: browser
package_manager: uv
reporting: default
ci: github
robotcode: true
vscode_settings: false
include_examples: true
conflict_mode: abort
```

#### Golden path example

```bash
rfinit create shop-checkout \
  --non-interactive \
  --intent test-automation \
  --type web \
  --library browser \
  --package-manager uv \
  --ci github \
  --reporting default
```

#### Exit codes

| Code | Meaning |
|------|---------|
| `0` | Success |
| `1` | Configuration error, compatibility error, or file conflict |

## Library labels (interactive)

| CLI value | Prompt label |
|-----------|--------------|
| `browser` | Browser (Playwright) |
| `selenium` | Selenium |
| `requestslibrary` | RequestsLibrary |
| `appiumlibrary` | AppiumLibrary |
| `rpaframework` | RPA Framework |
| `custom` | Custom / None |
