# Sauce Demo UI Automation

Playwright (Python, sync API) with Pytest against https://www.saucedemo.com.

## Layout

```
config/            settings and environment overrides
pages/             page objects (components/ for shared widgets)
tests/
  authentication/  login, logout and session
  ui/              general UI checks
  accessibility/   axe and ARIA checks
  visual/          screenshot comparisons
scripts/           standalone utilities (scripts/auth is git-ignored)
__snapshots__/     visual baselines
reports/           all generated output (git-ignored)
archive/           old loose artifacts, safe to review and delete
test-plan.md       login test plan
```

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

## Run

```
pytest                        # everything
pytest tests/authentication   # one area
pytest -m smoke --headed      # by marker
allure serve reports/allure-results
```

Each run clears `reports/allure-results`, `reports/test-results` and `reports/snapshot_failures`.
