# SauceDemo SDET portfolio

![Python](https://img.shields.io/badge/python-3.12-blue)
![Playwright](https://img.shields.io/badge/playwright-1.48-green)
![Pytest](https://img.shields.io/badge/pytest-8.3.3-yellow)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

This repository is a beginner-friendly UI automation portfolio for
[SauceDemo](https://www.saucedemo.com/). It demonstrates a maintainable Python,
pytest, and Playwright framework with page objects, isolated browser contexts,
parallel execution, native download validation, and failure reporting.

Phase 1 is not fully green: Chromium and Firefox pass all implemented cases,
while WebKit currently fails the two native PDF receipt cases. The failure is
kept visible and documented in [Known issues](docs/known-issues.md).

## Implemented coverage

- Valid login plus six parameterized negative-login cases.
- Logout, protected-route behavior, and reusable authentication state.
- Inventory catalog, product cards, and product details.
- All four inventory sorting options.
- Cart additions, removals, badge state, navigation persistence, and reload.
- Checkout validation, cancellation, totals, completion, and native PDF receipt.
- Local practice examples for dialogs, frames, new tabs, and dynamic elements.
- Chromium, Firefox, WebKit, and repeated two-worker execution.
- Failure screenshots, videos, traces, Allure results, and local HTML reports.

The implemented suite has 37 SauceDemo regression cases and 8 local practice
cases per browser. API, mocked-service, Docker, and CI/CD work are placeholders
or future scope; this README does not claim they are implemented.

## Stack

- Python 3.12
- pytest 8.3.3 and pytest-xdist 3.6.1
- Playwright 1.48.0 and pytest-playwright 0.5.2
- PyYAML 6.0.4 for external page-locator definitions
- pypdf for receipt text extraction
- allure-pytest 2.13.5; Allure Commandline is an optional external tool
- Ruff for linting and formatting checks

## Quick start on Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
python -m pytest tests\ui -m smoke --browser chromium
```

SauceDemo publishes its standard demo credentials on the login page. The
framework keeps them in a session-scoped test-data fixture; it does not commit a
private credential or authentication-state file.

## Common commands

```powershell
# Chromium regression and local practice examples
python -m pytest tests\ui -m regression --browser chromium
python -m pytest tests\ui\practice -m practice --browser chromium

# Smoke on all installed browsers
python -m pytest tests\ui -m smoke `
  --browser chromium --browser firefox --browser webkit

# Complete matrix with two workers; keep all failures visible
python -m pytest tests\ui -n 2 --dist loadscope --maxfail=0 `
  --browser chromium --browser firefox --browser webkit
```

Generate failure evidence and Allure results:

```powershell
python -m pytest tests\ui --browser chromium `
  --screenshot=only-on-failure `
  --video=retain-on-failure `
  --tracing=retain-on-failure `
  --output=test-results `
  --alluredir=allure-results --clean-alluredir

allure.cmd generate allure-results -o allure-report --clean
allure.cmd open allure-report
```

`allure.cmd` is shown because PowerShell execution policy may prevent the npm
`allure.ps1` shim from running. See [Reporting and failure evidence](docs/reporting.md)
for the opt-in failure demonstration and artifact lifecycle.

## Framework structure

```text
conftest.py                 root URL and fixture-plugin registration
fixtures/                   UI login and worker/browser authentication state
pages/                      Python page actions plus same-name YAML locators
tests/ui/                   SauceDemo regression tests and explicit catalog data
tests/ui/practice/          loopback-only browser-interaction examples
tests/diagnostics/          opt-in intentional reporting failures
utils/                      locator loading, PDF parsing, and Allure attachment
docs/                       setup, walkthrough, practice, plan, and known issues
```

pytest-playwright owns browser, context, page, screenshot, video, and trace
lifecycle. Project fixtures add business setup without implementing a second
browser manager. Assertions stay in tests except for interaction synchronization
inside page-object actions. Each page object loads its adjacent same-name YAML
file through `utils/locator_loader.py`; YAML owns selector definitions while the
Python class owns actions and exposes the resulting Playwright locators.

## Current verified status

| Run | Result |
| --- | --- |
| Chromium full suite | 45 passed |
| Firefox full suite | 45 passed |
| WebKit full suite | 43 passed, 2 failed |
| Three browsers with `-n 2`, repeated twice | 133 passed, 2 failed each run |

The two failures are WebKit PDF-01 and PDF-02. No skip, xfail, retry, or weaker
assertion hides them.

## Documentation

- [Clean setup and execution commands](docs/setup.md)
- [Framework learning walkthrough](docs/learning-guide.md)
- [Reporting and failure evidence](docs/reporting.md)
- [Browser-interaction practice](docs/browser-practice.md)
- [Known WebKit PDF issue](docs/known-issues.md)
- [Phase 1 implementation and acceptance plan](docs/phase-01-plan.md)
