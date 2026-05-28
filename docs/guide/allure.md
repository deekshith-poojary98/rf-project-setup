# Allure Integration

Allure reporting is **optional** on the golden path. rfinit wires the listener, output paths, and CI artifacts — you install the Allure CLI separately to view HTML.

## Scaffold with Allure

```bash
rfinit create shop-checkout --non-interactive \
  --intent test-automation --type web --library browser \
  --package-manager pip --ci github --reporting allure
```

## Generated wiring

| Item | What rfinit adds |
|------|------------------|
| `pyproject.toml` | `allure-robotframework` dependency |
| `.gitignore` | `output/allure/` |
| `reporting/ALLURE.md` | Project-specific commands |
| GitHub Actions | Listener flag + artifact upload |

## Run tests with Allure

```bash
cd shop-checkout
python3 -m venv .venv && source .venv/bin/activate
pip install -e .
rfbrowser init
robot --listener allure_robotframework tests/ui/
```

Results land in `output/allure/` by default.

## View HTML report

Install the [Allure CLI](https://allurereport.org/docs/install/) (requires Java):

```bash
allure serve output/allure
```

## Alpha caveat

Scaffold and CI wiring are validated. Fully automated HTML report generation in CI is **not** the default — artifacts are uploaded for download. Treat Allure as **alpha-usable**, not turnkey reporting SaaS.

## Default reporting

Use `--reporting default` (or press Enter in interactive mode) when you do not need Allure yet.
