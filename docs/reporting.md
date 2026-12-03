# Reporting and failure evidence

## Retention policy

The framework uses pytest-playwright's installed artifact support:

```powershell
--screenshot=only-on-failure
--video=retain-on-failure
--tracing=retain-on-failure
--output=test-results
```

Passing tests delete their temporary recordings. Failed tests retain a PNG,
WebM video, and Playwright trace ZIP under a directory derived from the complete
pytest node ID. Browser parameter IDs are part of that node ID, so the paths are
safe for multiple browsers and pytest-xdist workers.

`utils/reporting.py` runs after managed context teardown, when
pytest-playwright has finished moving the retained files. If `--alluredir` is
enabled, it attaches each retained file to the currently active Allure test
result. It never reads or attaches storage-state files.

This works for pytest-playwright's ordinary `page` fixture, pages created from
the project's `state_authenticated_page` fixture, and every context created
through pytest-playwright's managed `new_context` callback.

## Run with Allure results

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui --browser chromium `
  --screenshot=only-on-failure `
  --video=retain-on-failure `
  --tracing=retain-on-failure `
  --output=test-results `
  --alluredir=allure-results --clean-alluredir
```

`allure-pytest` writes result JSON and attachments. Generating or opening the
HTML report requires the separate Allure Commandline application and Java; they
are not Python packages in `requirements.txt`.

```powershell
allure.cmd --version
allure.cmd generate allure-results -o allure-report --clean
allure.cmd open allure-report
```

If your PowerShell policy blocks `allure.ps1`, call `allure.cmd` explicitly.
The verified local environment used Allure Commandline 2.43.0 and successfully
served the generated report on loopback.

Generated `test-results/`, `allure-results/`, and `allure-report/` directories
are ignored by Git.

## Opt-in intentional failure demonstration

The diagnostic cases prove evidence capture for an ordinary page and a
state-backed page. They are deselected unless `--run-artifact-demo` is present,
so they cannot fail a normal suite accidentally.

```powershell
.\venv\Scripts\python.exe -m pytest `
  tests\diagnostics\test_failure_evidence.py `
  --run-artifact-demo --browser chromium `
  -n 2 --dist load --maxfail=0 `
  --screenshot=only-on-failure `
  --video=retain-on-failure `
  --tracing=retain-on-failure `
  --output=test-results `
  --alluredir=allure-results --clean-alluredir
```

Expected diagnostic result: two intentional failures. Keep this count separate
from product-suite results.

Verified evidence for each diagnostic failure:

- one readable PNG;
- one trace ZIP with a valid `trace.trace` entry;
- one WebM that Chromium opened with valid metadata; and
- three matching attachments on the correct Allure result.

The PNGs, WebMs, and trace ZIPs were opened directly and checked for
readability/integrity. The final Allure result JSON also references each file,
and every referenced attachment exists. Opening those attachments through the
rendered Allure test-case UI has not been manually verified.

A focused `--dist load` run placed the ordinary-page case on `gw0` and the
state-backed case on `gw1`; their artifact directories and Allure sources did
not collide.

## Inspect evidence

```powershell
# Open a Playwright trace
.\venv\Scripts\python.exe -m playwright show-trace `
  test-results\<test-node-id>\trace.zip

# Generate and open the report
allure.cmd generate allure-results -o allure-report --clean
allure.cmd open allure-report
```

Screenshots and videos can be opened with local image/video viewers. The Allure
test result links all three files next to the failure details.

## Verified full-report boundary

The reporting-enabled three-browser matrix generated a separate result set with
135 executions: 133 passed and 2 broken (98.51% passed). User-provided rendered
overview screenshots confirmed those totals, identified WebKit PDF-01/PDF-02 as
the two broken cases, and showed 24 passing practice executions across the three
browsers. A different two-case, 0%-passed screenshot came from the focused
WebKit PDF evidence run; it was not the complete matrix report.

Artifact verification has three distinct levels:

- the retained PNG, WebM, and trace ZIP files were opened directly and verified;
- the full Allure results reference the correct existing files; and
- opening or playing those attachments inside the Allure UI remains an optional
  manual check and is not claimed as verified.

## Known WebKit product-path failure

WebKit PDF-01 and PDF-02 remain real failures. With reporting enabled, pytest
reports two failures and Allure reports two broken results, each with a
screenshot, video, and trace. See [Known issues](known-issues.md) for the
captured application exception and cause boundary.
