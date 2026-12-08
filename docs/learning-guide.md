# Framework learning walkthrough

This guide follows the code that exists in the repository. It is intended for a
learner who knows basic Python and wants to explain the framework confidently in
an SDET interview.

## 1. Successful login: test to fixture to page object

Start at `tests/ui/test_login.py::test_login_01_valid_credentials`.

1. pytest creates a fresh Playwright `page` for the test.
2. Root `conftest.py` supplies `base_url` and loads the fixture plugins.
3. `fixtures/login.py` supplies the session-scoped `valid_credentials` mapping.
4. The test constructs `LoginPage(page)` and calls `open` and `login`.
5. `LoginPage` creates `LocatorLoader(__file__)`, which loads the adjacent
   `pages/login_page.yaml` file as soon as the page object is constructed.
6. YAML owns selector definitions, while `LoginPage` owns interactions and
   exposes the resulting Playwright locators.
7. The test owns URL, inventory, and visibility outcomes through Playwright's
   retrying `expect` assertions.

Why this split matters: selectors can change without rewriting every scenario,
while business expectations remain readable in the test that defines them.

Exercise: add a successful-login assertion for the application title without
moving that assertion into `LoginPage`.

## 2. Parameterized negative login

The same file uses `pytest.mark.parametrize` for LOGIN-02 through LOGIN-07.
Every row supplies a username, password, and exact error. Readable `id` values
make each row a separate pytest and Allure scenario even though one Python
function implements the shared steps.

Markers answer different selection questions:

- `ui`: requires a browser;
- `regression`: belongs to the business regression suite; and
- `smoke`: a small critical path containing LOGIN-01 and LOGIN-02.

Tradeoff: parameterization removes duplicated mechanics, but unrelated flows
should remain separate tests so one function does not become a large conditional
script.

Exercise: add a case for a whitespace-only username only after confirming the
real application's expected behavior.

## 3. Inventory, cart, checkout, and PDF flow

The test data in `tests/ui/inventory_data.py` is an explicit independent catalog.
Tests do not calculate their expectation from the same UI they are checking.

Flow ownership:

```text
InventoryPage -> ProductDetailsPage -> CartPage
             -> CheckoutInformationPage
             -> CheckoutOverviewPage
             -> CheckoutCompletePage
```

- Inventory tests validate six expected products, complete card content, image
  loading, and both detail-navigation paths.
- Sorting uses one parameterized test and Python ordering. Prices become
  `Decimal` values so currency is not compared as text or binary floats.
- Cart tests locate products by name, then verify exact rows, quantity, price,
  badge state, removal, navigation persistence, and same-context reload.
- Checkout validation is parameterized. The happy path calculates subtotal,
  8% tax with `ROUND_HALF_UP`, and total from explicit catalog data.
- PDF tests register `expect_download()` before clicking SauceDemo's native
  button, save to pytest's per-test `tmp_path`, check the `%PDF-` signature,
  and use `pypdf` plus whitespace normalization to validate stable content.

Tradeoff: page objects expose locators so tests can make precise business
assertions. They do not hide whole scenarios behind one opaque production
page-object method.

Exercise: add a two-product cart total assertion using the existing `Decimal`
conversion rather than copying a displayed total.

## 4. Authentication state and fresh contexts

`worker_auth_state_path` performs one UI login for each pytest worker/browser
pair. It verifies the cart is empty, writes state beneath pytest's temporary
directory, closes the setup context, and caches the immutable path.

`state_authenticated_page_factory` calls pytest-playwright's managed
`new_context(storage_state=...)` for every consumer. Therefore tests reuse the
login snapshot but do not reuse a live context, page, local storage mutation, or
cart.

AUTH-03 proves a new context is authenticated without submitting its form.
AUTH-04 proves cart changes in one context do not leak into another context made
from the same clean state. Login and logout behavior tests still use the real UI
login path because storage state would bypass the behavior they need to test.

Tradeoff: one state file per worker/browser is faster than logging in for every
business test, while fresh contexts preserve test independence.

Exercise: use `--setup-show` on AUTH-03, AUTH-04, and sorting to trace fixture
scope and teardown order.

## 5. Cross-browser and parallel execution

Browser selection remains a pytest-playwright concern:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui -m smoke `
  --browser chromium --browser firefox --browser webkit
```

pytest-xdist adds process workers:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui -n 2 --dist loadscope `
  --maxfail=0 --browser chromium --browser firefox --browser webkit
```

Isolation mechanisms are deliberately different:

- auth state: one immutable temporary path per worker/browser;
- pages and contexts: fresh for each consuming test;
- downloads: per-test `tmp_path`;
- practice servers: loopback port `0`, assigned by the operating system; and
- Playwright artifacts: directory based on the complete parameterized node ID.

The verified infrastructure runs all cases in parallel. KAN-15 remains
acceptance-incomplete because WebKit still fails PDF-01/PDF-02; parallel success
does not mean ignoring a consistent browser-specific product-path failure.

Exercise: run smoke with `-n 2 -vv` and identify which worker receives each
browser-parameterized case.

## 6. Debugging with screenshot, trace, video, and Allure

Use retain-on-failure options rather than capturing large artifacts for every
passing test. pytest-playwright closes each managed context first, which finalizes
video and trace data. `utils/reporting.py` then finds retained files for that
node ID and attaches them to the active Allure result.

Suggested debugging order:

1. Read the pytest assertion and exact Playwright call log.
2. Open the screenshot to inspect final UI state.
3. Open `trace.zip` with `playwright show-trace` to inspect actions, DOM
   snapshots, console messages, and network activity.
4. Use the video when timing or a multi-step transition matters.
5. Use Allure to keep the failure, parameters, browser, and evidence together.

The opt-in diagnostic file deliberately fails one ordinary page and one
state-backed page. It is excluded unless `--run-artifact-demo` is supplied. See
[Reporting and failure evidence](reporting.md) for its command and expected
result.

Exercise: run the diagnostic, explain which evidence is most useful for each
failure, then delete the generated ignored directories.

## Python, pytest, and Playwright concept map

| Concept | Where it appears |
| --- | --- |
| Type hints and aliases | page objects and fixture callback types |
| YAML parsing and validation | adjacent page locator files and `LocatorLoader` |
| Immutable dataclasses | catalog and checkout customer data |
| `Decimal` and rounding | sorting and checkout totals |
| `Path`, regex, and file bytes | PDF download and validation |
| Closures | page factory, dialog handlers, and managed callbacks |
| Context managers | download, popup, and dialog event registration |
| Fixtures and scopes | base URL, credentials, auth state, pages, local server |
| Parameterization and IDs | login, sorting, checkout validation, PDF, dialogs |
| Markers | smoke, regression, UI, practice, artifact demo |
| Hooks | demo deselection and post-teardown Allure attachments |
| Locators and web-first assertions | every UI flow |
| Browser contexts and storage state | authentication reuse and isolation |
| Downloads, frames, dialogs, tabs | PDF and local practice suite |
| xdist workers | repeated two-worker, three-browser matrix |

## Topics still needing practice

- API testing and JSON-schema examples are not implemented yet.
- Network mocking has package placeholders but no portfolio scenarios.
- CI/CD and the empty Docker placeholders are outside this batch.
- Accessibility, visual regression, cloud grids, mobile emulation, performance,
  and database checks are not covered.
- The exact React-PDF/Yoga/WebKit root cause remains unconfirmed.
- TypeScript and Selenium are intentionally outside this Python Playwright phase.

## Interview questions grounded in this project

### Why use page objects if tests still access exposed locators?

The page-object layer centralizes ownership without mixing responsibilities:
same-name YAML files store selector definitions, Python page classes store
actions, and exposed domain locators let tests keep business assertions explicit
instead of hiding every expectation inside a large workflow method.

### Why is storage state not used for login tests?

It would bypass the login form and make those tests incapable of validating
credentials, errors, and logout behavior. It is used only for unrelated business
flows where login is setup rather than the subject.

### How do you prevent shared cart state in parallel runs?

The saved state is generated with an empty cart and treated as immutable. Every
test gets a new managed browser context loaded from that state, so later cart
mutations stay inside that context.

### Why use `Decimal` for prices?

Binary floating-point can introduce rounding errors. `Decimal` represents the
displayed base-10 values and lets the test state the application's tax rounding
rule explicitly.

### Why register download or popup expectations before clicking?

Those events may fire immediately. Registering first prevents a race where the
test starts waiting after the event has already happened.

### What did cross-browser testing find here?

Chromium and Firefox generate native receipts, while WebKit 18.0 raises inside
SauceDemo's client-side PDF path before a download exists. The suite keeps both
failures visible and distinguishes the confirmed failure boundary from the
unconfirmed library-level hypothesis.

### Why not add a retry or xfail for the WebKit PDF tests?

The failure is deterministic and meaningful. A retry adds cost without changing
the outcome, while an xfail would change acceptance reporting. The current goal
is transparent evidence, not a cosmetically green suite.

### How are artifacts made safe for xdist?

pytest-playwright derives the directory from the full parameterized node ID.
Each browser case therefore has a unique path, and the Allure hook attaches only
files found in that test's directory after teardown.
