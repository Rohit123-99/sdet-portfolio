# Project setup and verified execution commands

## Prerequisites

- Python 3.12 and Git.
- Network access to install packages, browser binaries, and reach SauceDemo.
- Optional for HTML reports: Java plus Allure Commandline. The verified local
  CLI was 2.43.0. It is external to `requirements.txt`.

## Windows PowerShell setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
```

SauceDemo login behavior remains covered through real UI-login tests. Non-authentication state consumers use one temporary, immutable authentication-state file per pytest worker and browser, while every test still receives a fresh browser context. State files live only under pytest temporary directories.

To inspect fixture reuse directly:

```powershell
.\venv\Scripts\python.exe -m pytest "tests\ui\test_authentication.py::test_auth_03_storage_state_authenticates_new_context" "tests\ui\test_authentication.py::test_auth_04_cart_is_isolated_between_state_contexts" tests\ui\test_sorting.py -q -p no:cacheprovider --browser chromium --setup-show --tracing=off --video=off --screenshot=off --color=no
```

The verified run showed one session setup/teardown for `worker_auth_state_path`, six separate function-scoped `new_context` fixtures, and 6 passing tests. In the complete two-worker runs, each pytest worker created one state file for each browser it used. The fixture caches that immutable path across browser-parameter re-entry; every consuming test still asks pytest-playwright's `new_context` for a fresh context.

## Local practice suite

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\practice -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
```

## Smoke on each browser

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider -m smoke --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider -m smoke --browser firefox --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider -m smoke --browser webkit --tracing=off --video=off --screenshot=off --color=no
```

## Full three-browser suite

Sequential:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider --browser chromium --browser firefox --browser webkit --maxfail=0 --tracing=off --video=off --screenshot=off --color=no
```

Parallel with two workers:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider --browser chromium --browser firefox --browser webkit -n 2 --dist loadscope --maxfail=0 --tracing=off --video=off --screenshot=off --color=no
```

Repeat the parallel command once to audit isolation. Each practice server binds to `127.0.0.1` with port `0`, each PDF uses pytest `tmp_path`, and each worker/browser authentication state has its own temporary directory. An optional explicit `--basetemp` outside the repository makes those paths easy to audit after the run; use a different directory for each concurrent or repeated run.

## Failure evidence and Allure

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui --browser chromium `
  --screenshot=only-on-failure `
  --video=retain-on-failure `
  --tracing=retain-on-failure `
  --output=test-results `
  --alluredir=allure-results --clean-alluredir

allure.cmd generate allure-results -o allure-report --clean
allure.cmd open allure-report
```

The retain-on-failure policy removes Playwright recordings for passing tests.
For failed tests, `utils/reporting.py` attaches the retained screenshot, trace,
and video to the matching Allure result after managed context teardown. This
works for the ordinary `page` fixture and state-backed pages created through
`new_context`.

Use `allure.cmd` when PowerShell execution policy blocks the npm `allure.ps1`
shim. Generated artifacts and reports are ignored by Git. Storage-state files
are never attached. Detailed commands, including the opt-in intentional failure
demo, are in [Reporting and failure evidence](reporting.md).

## Verified clean-environment reproduction

The following check used a new temporary Python 3.12 virtual environment outside
the repository. It did not modify the existing `venv`.

```powershell
python -m venv <temporary-path>
<temporary-path>\Scripts\python.exe -m pip install -r requirements.txt
<temporary-path>\Scripts\python.exe -m playwright install chromium
<temporary-path>\Scripts\python.exe -m pip check
<temporary-path>\Scripts\python.exe -m pytest tests\ui `
  -m "smoke or practice" --browser chromium -q
```

Actual result on December 3, 2026: pinned requirements installed successfully,
`pip check` reported no broken requirements, and pytest reported `14 passed, 31
deselected in 15.63s`. The environment contained Python 3.12.0, Playwright
1.48.0, pytest 8.3.3, pytest-playwright 0.5.2, and allure-pytest 2.13.5.

## Verification status and current limitation

The Chromium practice suite passed 8 tests. Smoke passed 6 tests independently on Chromium, Firefox, and WebKit.

The final sequential run used `--maxfail=0` and executed all 135 cases: Chromium 45 passed, Firefox 45 passed, and WebKit 43 passed/2 failed. The two failures are PDF-01 and PDF-02 only.

The complete `-n 2` command was run twice. Both runs produced 133 passed, 2 failed, 0 skipped; only WebKit PDF-01/PDF-02 failed. No authentication regeneration, context-sharing, local-server cleanup, port collision, or download-path collision occurred. See `docs/known-issues.md` for the captured browser error and confirmed/unconfirmed cause boundary. The failures remain intentionally visible; no skip, xfail, retry, substitute PDF, or weakened assertion is configured.
