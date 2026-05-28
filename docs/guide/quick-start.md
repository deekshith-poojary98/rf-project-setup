# Quick Start

The fastest path to a passing test — copy, paste, run.

## One-liner scaffold

```bash
rfinit create shop-checkout --non-interactive \
  --intent test-automation \
  --type web \
  --library browser \
  --package-manager pip \
  --ci github \
  --reporting default
```

## Run tests

```bash
cd shop-checkout
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
rfbrowser init
robot tests/ui/
```

## Interactive mode

```bash
rfinit create shop-checkout
```

Defaults in parentheses — press **Enter** to accept:

| Prompt | Default |
|--------|---------|
| What are you building? | Test Automation |
| Automation domain | web |
| Library | Browser (Playwright) |
| Package manager | pip |
| Reporting | default |
| CI provider | github |

## Using uv instead

uv is fully supported — opt in at create time:

```bash
rfinit create shop-checkout --non-interactive \
  --intent test-automation --type web --library browser \
  --package-manager uv --ci github --reporting default

cd shop-checkout
uv sync && uv run rfbrowser init && uv run robot tests/ui/
```

## Dry run

Preview files without writing:

```bash
rfinit create shop-checkout --dry-run --non-interactive \
  --intent test-automation --type web --library browser \
  --package-manager pip --ci github
```

## Config file

Reuse team defaults:

```yaml
# team.yaml
project_intent: test-automation
automation_type: web
library: browser
package_manager: pip
ci: github
reporting: default
vscode_settings: false
```

```bash
rfinit create shop-checkout --config team.yaml --non-interactive
```

Values in `--config` or CLI flags skip the matching interactive prompts.

## Optional: Allure reporting

```bash
rfinit create shop-checkout --non-interactive \
  --intent test-automation --type web --library browser \
  --package-manager pip --ci github --reporting allure
```

See [Allure Integration](/guide/allure).
