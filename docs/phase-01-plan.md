# Phase 1 - SauceDemo SDET Portfolio Plan

## Purpose

Build the first working, beginner-friendly phase of the SDET portfolio in the existing repository using Python, Playwright, pytest, and SauceDemo.

This is a planning document only. The audit did not change implementation files, stage changes, commit, or push.

## Status language used in this plan

- **Implemented**: code or configuration is present in the current working tree.
- **Verified**: the present behavior was directly checked by collection, execution, inspection, or Git history during this audit.
- **Partial**: some code exists, but integration or coverage is incomplete.
- **Planned**: no complete implementation was found; work remains for Phase 1.

An implemented item is not automatically considered verified.

## Correct repository audit

### Repository and Git

- **Verified repository:** `C:\Users\Killestro\Personal Use\Project\SDET-Portfolio\sdet-portfolio`
- **Verified branch:** `phase_01-login_test`
- **Verified upstream:** `origin/phase_01-login_test`
- No applicable `AGENTS.md` was found in the repository or its checked parent directories.
- Git is initialized and history is available.
- Git status at the time of this audit showed three existing `AM` entries:
  - `fixtures/login.py`
  - `pages/login_page.py`
  - `tests/ui/test_login.py`
- `AM` means each file is staged as a new empty file and also has unstaged working-tree content. These are pre-existing user changes and must be preserved.
- Git emitted a non-blocking permission warning while trying to read `C:\Users\Killestro\.config\git\ignore`; repository status was still available.

### Existing repository organization

The existing layout is the baseline and will be extended rather than replaced:

```text
.
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- README.md
|-- .gitignore
|-- .pre-commit-config.yaml
|-- Dockerfile
|-- docker-compose.yml
|-- fixtures/
|   `-- login.py
|-- pages/
|   |-- __init__.py
|   `-- login_page.py
|-- tests/
|   |-- ui/
|   |   |-- __init__.py
|   |   `-- test_login.py
|   |-- api/
|   |   `-- schemas/
|   `-- mocked/
`-- utils/
```

Phase 1 UI tests will remain under `tests/ui/`. Page objects will remain under `pages/`, reusable fixture modules under `fixtures/`, and shared helpers under `utils/`.

### Verified environment and tooling

- Python `3.12.0` is present in the repository virtual environment.
- Installed packages include Playwright `1.48.0`, pytest `8.3.3`, pytest-playwright `0.5.2`, pytest-xdist `3.6.1`, and allure-pytest `2.13.5`.
- pytest-playwright's built-in fixtures `page`, `context`, and `new_context` are discoverable.
- pytest-playwright's CLI options are available: `--browser`, `--headed`, `--output`, `--tracing`, `--video`, and `--screenshot`.
- pytest-xdist's `-n` / `--numprocesses` option is available.
- `pytest.ini` already defines test discovery and the `smoke`, `regression`, `ui`, `api`, and `mocked` markers.
- `.gitignore` already excludes virtual environments, pytest caches, Playwright outputs, Allure outputs, local environment files, generated reports, and `playwright/.auth/`.
- Requirements already declare pytest-playwright, pytest-xdist, pytest-html, and allure-pytest.

### Implemented and verified test behavior

- **Implemented and verified:** `tests/ui/test_login.py` contains LOGIN-01 plus one parameterized negative-login test covering LOGIN-02 through LOGIN-07 with pytest-playwright's built-in `page` fixture.
- **Verified:** pytest collects exactly seven Chromium login cases.
- **Verified:** LOGIN-01 uses `LoginPage` and `valid_credentials`, opens inventory, and confirms the product list plus its first product are visible.
- **Verified:** LOGIN-02 through LOGIN-07 cover incorrect, empty, locked, and unknown credentials; every case confirms its exact error, visible login form, login URL, and absent inventory.
- **Implemented and verified:** `pages/login_page.py` provides typed login locators plus `open` and `login` interactions, with selector definitions in adjacent `pages/login_page.yaml`; scenario outcome assertions remain in the tests.
- **Implemented and verified:** `fixtures/login.py` provides discoverable `valid_credentials` through `pytest_plugins` in root `conftest.py`.
- **Implemented and verified:** `base_url` now exists only in root `conftest.py`.
- **Implemented and verified:** `InventoryPage` and `ProductDetailsPage` centralize inventory/detail locators and navigation, load selectors from adjacent same-name YAML files, and use `authenticated_page` for fresh function-scoped UI login.
- **Implemented and verified:** the explicit six-product inventory catalog, complete cards, name/image detail navigation, matching details, loaded images, and Back to Products behavior pass on Chromium.
- **Implemented and verified:** one parameterized KAN-9 test covers all four native sorting options using the shared explicit catalog and `Decimal` price ordering.
- **Implemented and verified:** eight isolated KAN-10 cart cases cover inventory/detail add and remove actions, badge state, exact cart data, navigation persistence, and same-context reload persistence.
- **Implemented and verified:** eight KAN-11 checkout cases cover parameterized required fields, both observed cancel destinations, exact multi-product totals, completion, cleared cart state, and Back Home.
- **Implemented and verified:** two KAN-12 cases download and parse SauceDemo's native PDF receipt, validating the file and calculated order content.
- **Implemented and verified:** four KAN-13 cases cover logout, protected navigation, new-context storage-state authentication, and cross-context cart isolation.
- **Implemented and verified:** eight KAN-14 local practice cases cover dialogs, iframe interaction, new tabs, and dynamic element states through a loopback HTTP server.
- **Implemented, partially verified:** KAN-15 reuses one clean authentication state per pytest worker/browser and launches the three Playwright browsers. Smoke passes everywhere, and the complete sequential and repeated two-worker matrices ran; only PDF-01/PDF-02 fail in WebKit because SauceDemo's native PDF code raises before creating a download.
- **Implemented and verified:** KAN-16 retains failure screenshots, videos, and traces through pytest-playwright, links them to Allure results after context teardown, and provides an opt-in two-worker failure demonstration.
- **Implemented and verified:** KAN-17 replaces placeholder portfolio claims with reproducible setup, framework responsibilities, a six-flow learning guide, concept mapping, and implementation-grounded interview questions.
- **Implemented, partial:** dependencies for parallel execution and Allure are declared and installed.
- **Not implemented:** `tests/api/`, `tests/mocked/`, and `tests/api/schemas/` contain only package placeholders.
- **Not implemented:** `Dockerfile` and `docker-compose.yml` are empty placeholders.

### Feature status summary

| Feature | Status | Evidence |
| --- | --- | --- |
| Successful login | Implemented and verified on Chromium | LOGIN-01 passed independently and in the combined run |
| Login page object | Implemented and verified for login milestone | All login cases use `LoginPage`; inventory ownership remains deferred to KAN-8 |
| Login data fixture | Implemented and discoverable | `valid_credentials` is registered through root `conftest.py` |
| Negative login and logout | Partial | Parameterized LOGIN-02 through LOGIN-07 are verified; logout remains planned |
| Inventory and product details | Implemented and verified on Chromium | Four KAN-8 cases cover catalog, cards, both detail navigation paths, matching data, and return navigation |
| Four sorting options | Implemented and verified on Chromium | SORT-01 through SORT-04 passed independently and in the 15-case combined run |
| Cart behavior and persistence | Implemented and verified on Chromium | CART-01 through CART-08 passed independently and in the 23-case combined run |
| Checkout validations and completion | Implemented and verified on Chromium | CHECKOUT-01 through CHECKOUT-08 passed independently and in the 31-case combined run |
| Native PDF receipt | Implemented and verified on Chromium | PDF-01 and PDF-02 validate native downloads and extracted order content |
| Authentication storage state | Implemented and verified on Chromium | AUTH-01 through AUTH-04 plus four state-backed sorting cases passed |
| Cross-browser execution | Partially verified | Full matrix ran with Chromium 45 passed, Firefox 45 passed, and WebKit 43 passed/2 native-PDF failures |
| Parallel execution | Verified with known product-path failures | Two full `-n 2` runs each produced 133 passed/2 WebKit native-PDF failures, with no isolation or collision failures |
| Screenshots, video, and traces | Implemented and verified | Ordinary/state-backed failures retain readable PNG, WebM, and trace ZIP evidence |
| Allure | Implemented and verified with a documented UI boundary | Full rendered overview verified; attachment references/files and direct artifact readability verified; opening attachments inside the Allure UI remains unchecked |
| Dialog/frame/new-tab/dynamic examples | Implemented and verified on Chromium | Eight loopback-only practice cases passed |
| Setup and learning documentation | Implemented and verified | README, setup, reporting, practice, known-issue, and learning guides reflect current code |
| External locator configuration | Implemented and verified on Chromium | Eight page/component objects load validated selectors from adjacent same-name YAML files; 45 Chromium cases passed |

## Login milestone results - December 2, 2026

### Changed files

| File | Milestone change |
| --- | --- |
| `conftest.py` | Kept the only `base_url` fixture and registered `fixtures.login` |
| `fixtures/login.py` | Removed duplicate `base_url`; renamed and typed `valid_credentials` |
| `pages/login_page.py` | Corrected names and type annotations; centralized login locators/interactions |
| `tests/ui/test_login.py` | Refactored LOGIN-01 through `LoginPage`; added independent LOGIN-02 and markers |
| `docs/phase-01-plan.md` | Recorded actual implementation, verification, and Jira contribution status |

### Test and quality results

| Run | Result |
| --- | --- |
| Collection | 2 tests collected |
| LOGIN-01 alone on Chromium | 1 passed in 4.11s |
| LOGIN-02 alone on Chromium | 1 passed in 1.19s |
| Both tests together before failure exercise | 2 passed in 1.58s |
| LOGIN-02 with intentionally wrong expected error | 1 failed in 6.76s for the intended `to_have_text` mismatch; actual text was the exact SauceDemo credentials error |
| Both restored tests together | 2 passed in 1.56s |
| Ruff check | Passed with `--no-cache` |
| Ruff format check | 4 files already formatted |
| `git diff --check` | Passed |

The intentional failure was restored immediately. It is not present in the working tree.

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py --collect-only -q -p no:cacheprovider --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py::test_valid_login_login_01 -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py::test_invalid_password_login_02 -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m ruff check --no-cache conftest.py fixtures\login.py pages\login_page.py tests\ui\test_login.py
.\venv\Scripts\python.exe -m ruff format --check --no-cache conftest.py fixtures\login.py pages\login_page.py tests\ui\test_login.py
git diff --check
```

The LOGIN-02 command was run once with the temporary wrong expectation and once after restoration. The combined command was also run before and after the failure exercise.

### Fixture to page object to test flow

1. Root `conftest.py` supplies `base_url` and registers the fixture module.
2. `fixtures/login.py` supplies `valid_credentials`.
3. pytest-playwright supplies a fresh `page` fixture for each test.
4. The test creates `LoginPage(page)` and calls `open` and `login` for browser interactions.
5. The test uses Playwright `expect` for scenario outcomes; login-state locators come from `LoginPage`, while inventory outcomes remain direct until KAN-8 introduces an inventory page object.

### Jira contribution

- **KAN-5:** LOGIN-01 and LOGIN-02 now automate the requested valid and incorrect-password flows. This milestone contributes evidence but does not mark KAN-5 complete without checking its full Jira acceptance criteria.
- **KAN-7:** the login tests now use the page object, a discoverable credentials fixture, root `base_url`, and pytest-playwright's `page`. This milestone contributes evidence but does not mark KAN-7 complete without checking its full Jira acceptance criteria.

## KAN-6 negative login matrix results - December 3, 2026

### Implemented cases

| ID | Username | Password | Exact expected error |
| --- | --- | --- | --- |
| LOGIN-02 | `standard_user` | `xyz` | `Epic sadface: Username and password do not match any user in this service` |
| LOGIN-03 | `""` | `""` | `Epic sadface: Username is required` |
| LOGIN-04 | `standard_user` | `""` | `Epic sadface: Password is required` |
| LOGIN-05 | `locked_out_user` | `secret_sauce` | `Epic sadface: Sorry, this user has been locked out.` |
| LOGIN-06 | `unknown_user_123` | `secret_sauce` | `Epic sadface: Username and password do not match any user in this service` |
| LOGIN-07 | `""` | `secret_sauce` | `Epic sadface: Username is required` |

### How parameterization and markers work here

- One `test_negative_login` function receives `username`, `password`, and `expected_error` from `pytest.mark.parametrize`; this avoids six copied test bodies while pytest still reports each readable `LOGIN-02` through `LOGIN-07` ID separately.
- Empty fields are represented by the literal empty string `""`.
- The negative test function is marked `ui` and `regression`, so all six parameter cases inherit both markers.
- LOGIN-01 is marked `ui`, `smoke`, and `regression`.
- The LOGIN-02 `pytest.param` carries its own `smoke` mark. Therefore smoke selects LOGIN-01 and LOGIN-02 only, while regression selects all seven cases.
- pytest-playwright creates a new `page` for every parameter case, so the cases remain independent without fixed sleeps.

### Verification results

| Run | Result |
| --- | --- |
| Full login file collection | 7 tests collected |
| Full login file on Chromium | 7 passed in 7.66s |
| Smoke selection on Chromium | 2 passed, 5 deselected in 1.54s |
| Regression selection on Chromium | 7 passed in 3.67s |
| Ruff check | Passed |
| Ruff format check | 4 files already formatted |
| `git diff --check` | Passed |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py --collect-only -q -p no:cacheprovider --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no -m smoke
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no -m regression
.\venv\Scripts\python.exe -m ruff check --no-cache conftest.py fixtures\login.py pages\login_page.py tests\ui\test_login.py
.\venv\Scripts\python.exe -m ruff format --check --no-cache conftest.py fixtures\login.py pages\login_page.py tests\ui\test_login.py
git diff --check
```

KAN-6 implementation and verification were completed, then committed and pushed in `b34ee83`.

## KAN-7 login page-object and fixture review - December 3, 2026

### Acceptance review

| Requirement | Finding |
| --- | --- |
| Login tests use `LoginPage` for login interactions | Complete: all cases call `open` and `login` through `LoginPage` |
| Login locators/actions are centralized | Complete: username, password, button, form, error, navigation, and submission remain in `LoginPage` |
| Tests contain scenario outcome assertions | Complete: URL, inventory, exact error, and form-state assertions remain in tests |
| One authoritative `base_url` | Complete: the only project definition is the session fixture in root `conftest.py`; pytest-base-url's plugin fixture is overridden, not redefined by project code |
| Custom fixtures are discoverable/scoped | Complete: root `pytest_plugins` registers `valid_credentials`; it is function-scoped and returns a fresh dictionary per requesting test |
| pytest-playwright owns lifecycle | Complete: tests request the built-in function-scoped `page`; no custom browser/driver lifecycle exists |
| Tests are independent | Complete: each test/parameter case receives a new page/context and no shared mutable state |
| Data and naming are clear | Complete after renaming LOGIN-01 to `test_login_01_valid_credentials`; readable parameter IDs remain LOGIN-02 through LOGIN-07 |
| No sleeps or unnecessary layers | Complete: no fixed sleeps, custom waits, driver wrapper, logout, storage state, or extra framework layer |

### Genuine gaps fixed

- Removed inventory locators from `LoginPage`; they belong to the future KAN-8 inventory page object.
- Kept inventory checks as direct scenario outcomes in LOGIN-01/negative tests until KAN-8.
- Renamed the duplicated `test_valid_login_login_01` function to `test_login_01_valid_credentials`.
- Left `conftest.py` and `fixtures/login.py` unchanged because their definition, discovery, and scopes already meet KAN-7.

### Verification results

| Run | Result |
| --- | --- |
| Full login file collection | 7 tests collected |
| Fixture discovery | Project `base_url`, `valid_credentials`, and pytest-playwright `page` discovered |
| Full login file on Chromium | 7 passed in 6.60s |
| Smoke selection on Chromium | 2 passed, 5 deselected in 1.58s |
| Ruff check | Passed |
| Ruff format check | 4 files already formatted |
| `git diff --check` | Passed |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py --collect-only -q -p no:cacheprovider --color=no
.\venv\Scripts\python.exe -m pytest --fixtures -q -p no:cacheprovider --color=no | Select-String -SimpleMatch -Pattern 'base_url','valid_credentials','page --' -Context 0,1
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no -m smoke
.\venv\Scripts\python.exe -m ruff check --no-cache conftest.py fixtures\login.py pages\login_page.py tests\ui\test_login.py
.\venv\Scripts\python.exe -m ruff format --check --no-cache conftest.py fixtures\login.py pages\login_page.py tests\ui\test_login.py
git diff --check
```

All supplied KAN-7 acceptance criteria were implemented and verified, then committed and pushed in `1c2b4e3`. Logout and storage-state work were not started.

## KAN-8 inventory and product-details results - December 3, 2026

### Live UI findings used for implementation

- The standard-user inventory contains six products with explicit names, descriptions, prices, image asset stems, and Add to cart buttons.
- Product images were complete with positive `naturalWidth` values during live inspection.
- Both product-name and product-image controls open `/inventory-item.html?id=<id>`.
- Product detail name, description, price, image source/alt, and loaded state match the selected inventory product.
- Back to Products returns to `/inventory.html`.
- SauceDemo exposes product name/image anchors with button roles, so the page object deliberately uses the actual card `<button>` for the action-button locator instead of a broad role locator.

### Implemented structure

| File | KAN-8 change |
| --- | --- |
| `pages/inventory_page.py` | Centralizes inventory list/card fields, action-button locator, and name/image navigation |
| `pages/product_details_page.py` | Centralizes detail fields, image, and Back to Products action |
| `fixtures/login.py` | Adds function-scoped `authenticated_page` using `LoginPage` and `valid_credentials` |
| `tests/ui/test_inventory.py` | Adds explicit six-product data and four inventory/detail scenarios |
| `tests/ui/test_login.py` | Uses `InventoryPage` locators for post-login inventory outcomes |

Login tests do not request `authenticated_page`, so they continue to start unauthenticated. Storage state remains deferred to KAN-13.

### Test scenarios

- **INVENTORY-01 (smoke):** exact product count and ordered names from explicit test data.
- **INVENTORY-02:** every card has exact name, description, price, loaded expected image, and visible Add to cart button without clicking it.
- **INVENTORY-03:** open Backpack through its name, verify exact details/image, and return to inventory.
- **INVENTORY-04:** open Bike Light through its image, verify exact details/image, and return to inventory.

No sorting or cart action behavior was implemented; those remain KAN-9 and KAN-10.

### Verification results

| Run | Result |
| --- | --- |
| Inventory collection | 4 tests collected |
| Auth fixture discovery | `authenticated_page`, `valid_credentials`, and pytest-playwright `page` discovered |
| INVENTORY-01 individually | 1 passed in 1.05s |
| INVENTORY-02 individually | 1 passed in 1.53s |
| INVENTORY-03 name navigation individually | 1 passed in 1.21s |
| INVENTORY-04 image navigation individually | 1 passed in 1.54s |
| Combined login/inventory suite | 11 passed in 6.67s |
| Combined smoke selection | 3 passed, 8 deselected in 2.02s |
| Ruff check | Passed |
| Ruff format check | 7 files already formatted |
| `git diff --check` | Passed |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_inventory.py --collect-only -q -p no:cacheprovider --color=no
.\venv\Scripts\python.exe -m pytest --fixtures -q -p no:cacheprovider --color=no | Select-String -SimpleMatch -Pattern 'authenticated_page','valid_credentials','page --' -Context 0,1
.\venv\Scripts\python.exe -m pytest "tests\ui\test_inventory.py::test_inventory_catalog_matches_expected_products" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_inventory.py::test_inventory_cards_show_complete_product_information" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_inventory.py::test_product_details_match_selected_product[chromium-INVENTORY-03-name-link]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_inventory.py::test_product_details_match_selected_product[chromium-INVENTORY-04-image-link]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no -m smoke
.\venv\Scripts\python.exe -m ruff check --no-cache conftest.py fixtures\login.py pages\login_page.py pages\inventory_page.py pages\product_details_page.py tests\ui\test_login.py tests\ui\test_inventory.py
.\venv\Scripts\python.exe -m ruff format --check --no-cache conftest.py fixtures\login.py pages\login_page.py pages\inventory_page.py pages\product_details_page.py tests\ui\test_login.py tests\ui\test_inventory.py
git diff --check
```

KAN-8 implementation and requested verification were committed and pushed in `4b02d06`.

## KAN-9 product-sorting results - December 3, 2026

### Live UI findings used for implementation

The live standard-user inventory exposes these native dropdown labels and values:

| Label | Value |
| --- | --- |
| Name (A to Z) | `az` |
| Name (Z to A) | `za` |
| Price (low to high) | `lohi` |
| Price (high to low) | `hilo` |

The initial selected value was `az`. These values were observed before they were encoded in the test parameters.

### Implemented structure

| File | KAN-9 change |
| --- | --- |
| `pages/inventory_page.py` | Adds centralized sort-dropdown and product-price locators plus the sort-selection action |
| `tests/ui/inventory_data.py` | Holds the shared explicit six-product catalog used as the independent expectation source |
| `tests/ui/test_inventory.py` | Imports the shared catalog without changing its four existing scenarios |
| `tests/ui/test_sorting.py` | Adds one parameterized test for SORT-01 through SORT-04 |

Each parameter case receives a fresh function-scoped `authenticated_page`. Expected name and price sequences are calculated from `EXPECTED_PRODUCTS`, not from the post-sort UI. Prices are parsed with `Decimal`; Playwright's retrying locator assertions verify the selected dropdown value, complete item count, and complete rendered sequence. No sorting case has the `smoke` marker, so the existing smoke selection remains unchanged. Cart behavior remains deferred to KAN-10.

### Verification results

| Run | Result |
| --- | --- |
| Sorting collection | 4 tests collected |
| SORT-01 individually | 1 passed in 1.21s |
| SORT-02 individually | 1 passed in 1.27s |
| SORT-03 individually | 1 passed in 1.35s |
| SORT-04 individually | 1 passed in 1.18s |
| Combined login/inventory/sorting suite | 15 passed in 8.34s |
| Combined smoke selection | 3 passed, 12 deselected in 2.11s |
| Ruff check | Passed |
| Ruff format check | 4 files already formatted after applying one formatting-only change |
| `git diff --check` | Passed |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_sorting.py --collect-only -q -p no:cacheprovider --browser chromium --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_sorting.py::test_inventory_products_can_be_sorted[chromium-SORT-01-name-a-to-z]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_sorting.py::test_inventory_products_can_be_sorted[chromium-SORT-02-name-z-to-a]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_sorting.py::test_inventory_products_can_be_sorted[chromium-SORT-03-price-low-to-high]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_sorting.py::test_inventory_products_can_be_sorted[chromium-SORT-04-price-high-to-low]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py tests\ui\test_sorting.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py tests\ui\test_sorting.py -q -p no:cacheprovider --browser chromium -m smoke --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m ruff check pages\inventory_page.py tests\ui\inventory_data.py tests\ui\test_inventory.py tests\ui\test_sorting.py
.\venv\Scripts\python.exe -m ruff format --check pages\inventory_page.py tests\ui\inventory_data.py tests\ui\test_inventory.py tests\ui\test_sorting.py
git diff --check
```

KAN-9 implementation and requested Chromium verification were committed and pushed in `093f959`.

## KAN-10 cart-behavior results - December 3, 2026

### Live UI findings used for implementation

- Inventory action controls change from stable per-product `add-to-cart-<slug>` values to `remove-<slug>` values.
- The global cart link and badge expose `shopping-cart-link` and `shopping-cart-badge` data attributes.
- Cart rows expose stable item name, description, price, and quantity fields; each added product showed quantity `1`.
- Product details use `add-to-cart` and `remove` controls.
- Continue Shopping exposes `continue-shopping` and returns from the cart to inventory.

### Implemented structure

| File | KAN-10 change |
| --- | --- |
| `pages/cart_page.py` | Adds cart navigation, badge/items, exact row-field locators, remove, Continue Shopping, and same-context reload actions |
| `pages/inventory_page.py` | Adds name-based Add to cart/Remove locators and actions |
| `pages/product_details_page.py` | Adds detail-page Add to cart/Remove locators and actions |
| `tests/ui/test_cart.py` | Adds eight independent CART-01 through CART-08 scenarios using the shared explicit catalog |

Every cart test receives a fresh function-scoped `authenticated_page`, so browser context and cart state are not shared between cases. Products are located by exact catalog name rather than position. Page interactions remain in page objects, while badge, button-state, exact product-data, count, absence, navigation, and persistence assertions remain in tests. CART-01 alone has the `smoke` marker; all eight cases have `ui` and `regression`. No checkout, logout, storage state, or cross-session persistence behavior was added.

### Test scenarios

- **CART-01 (smoke):** add one inventory product; verify Remove, badge `1`, and exact cart row data.
- **CART-02:** add three distinct products; verify exact badge, rows, details, prices, and quantity `1`.
- **CART-03:** remove one of two products from inventory; verify button reset, badge update, absence, and remaining row.
- **CART-04:** remove one of three products in the cart; verify only that row disappears and remaining data/count stay correct.
- **CART-05:** remove the final cart product; verify zero rows, no badge, and inventory button reset.
- **CART-06:** add and remove from product details; verify button, badge, and cart contents after each action.
- **CART-07:** verify selected items through inventory, details, cart, and Continue Shopping navigation.
- **CART-08:** reload the cart in the same browser context and verify selected items remain. This does not assert persistence across a new context or session.

### Verification results

| Run | Result |
| --- | --- |
| Cart collection | 8 tests collected |
| CART-01 individually | 1 passed in 1.69s |
| CART-02 individually | 1 passed in 2.53s |
| CART-03 individually | 1 passed in 1.68s |
| CART-04 individually | 1 passed in 2.35s |
| CART-05 individually | 1 passed in 2.00s |
| CART-06 individually | 1 passed in 2.28s |
| CART-07 individually | 1 passed in 2.36s |
| CART-08 individually | 1 passed in 2.29s |
| Combined login/inventory/sorting/cart suite | 23 passed in 17.02s |
| Combined smoke selection | 4 passed, 19 deselected in 2.59s |
| Ruff check | Passed |
| Ruff format check | 4 files already formatted |
| `git diff --check` | Passed |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_cart.py --collect-only -q -p no:cacheprovider --browser chromium --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_01_add_one_product_from_inventory[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_02_add_multiple_distinct_products[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_03_remove_selected_product_from_inventory[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_04_remove_one_of_multiple_products_from_cart[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_05_remove_final_product_from_cart[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_06_add_and_remove_from_product_details[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_07_items_persist_through_navigation[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_cart.py::test_cart_08_items_persist_after_same_context_reload[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py tests\ui\test_sorting.py tests\ui\test_cart.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py tests\ui\test_sorting.py tests\ui\test_cart.py -q -p no:cacheprovider --browser chromium -m smoke --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m ruff check pages\inventory_page.py pages\product_details_page.py pages\cart_page.py tests\ui\test_cart.py
.\venv\Scripts\python.exe -m ruff format --check pages\inventory_page.py pages\product_details_page.py pages\cart_page.py tests\ui\test_cart.py
git diff --check
```

KAN-10 implementation and requested Chromium verification were committed and pushed in `88f70b5`.

## KAN-11 checkout results - December 3, 2026

### Live checkout findings and assumptions

- Submitting all empty fields, or an empty first name with otherwise valid data, shows `Error: First Name is required` and remains on `/checkout-step-one.html`.
- An empty last name shows `Error: Last Name is required`; an empty postal code shows `Error: Postal Code is required`.
- Cancel from customer information returns to `/cart.html` and retains the cart.
- Cancel from checkout overview returns to `/inventory.html`, not the cart, while retaining the cart. The tests encode this as observed application behavior rather than assuming both Cancel buttons share a destination.
- Completion shows `Thank you for your order!` and `Your order has been dispatched, and will arrive just as fast as the pony can get there!`.
- Finish clears the cart badge and stored cart rows. Back Home returns to `/inventory.html` with selected-product buttons reset to Add to cart.
- The tests use clearly fictional customer data: Avery Tester, postal code `10001`.

### Tax rule verification

Before implementation, three live overview orders were compared with independently calculated catalog totals:

| Catalog subtotal | Calculated 8% tax with `ROUND_HALF_UP` | Displayed tax | Displayed total |
| --- | --- | --- | --- |
| `$29.99` | `$2.40` | `$2.40` | `$32.39` |
| `$17.98` | `$1.44` | `$1.44` | `$19.42` |
| `$47.97` | `$3.84` | `$3.84` | `$51.81` |

These independent samples support the application rule used by CHECKOUT-07: tax is 8% of the subtotal, rounded to one cent using `Decimal.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`. The expected subtotal comes only from the shared explicit catalog, and expected tax is calculated from that subtotal rather than copied or derived from the displayed tax.

### Implemented structure

| File | KAN-11 change |
| --- | --- |
| `pages/cart_page.py` | Adds the cart-to-checkout action |
| `pages/checkout_information_page.py` | Centralizes customer fields, error, Continue, and Cancel |
| `pages/checkout_overview_page.py` | Centralizes order rows, totals, Cancel, and Finish |
| `pages/checkout_complete_page.py` | Centralizes confirmation content and Back Home |
| `tests/ui/test_checkout.py` | Adds CHECKOUT-01 through CHECKOUT-08 with shared catalog expectations and fictional customer data |

Each collected case receives a fresh function-scoped `authenticated_page` and creates its own cart. CHECKOUT-01 through CHECKOUT-04 are one parameterized test with readable case IDs. All eight cases have `ui` and `regression`; CHECKOUT-08 also has `smoke`. No PDF download, logout, or storage-state behavior was implemented.

### Verification results

| Run | Result |
| --- | --- |
| Checkout collection | 8 tests collected: 4 validation parameters plus 4 focused scenarios |
| CHECKOUT-01 individually | 1 passed in 1.95s |
| CHECKOUT-02 individually | 1 passed in 1.92s |
| CHECKOUT-03 individually | 1 passed in 1.95s |
| CHECKOUT-04 individually | 1 passed in 2.11s |
| CHECKOUT-05 individually | 1 passed in 2.05s |
| CHECKOUT-06 individually | 1 passed in 2.14s |
| CHECKOUT-07 individually | 1 passed in 2.25s |
| CHECKOUT-08 individually | 1 passed in 1.96s |
| Combined login/inventory/sorting/cart/checkout suite | 31 passed in 19.50s |
| Combined smoke selection | 5 passed, 26 deselected in 3.48s |
| Ruff check | Passed |
| Ruff format check | 5 files already formatted after applying two formatting-only changes |
| `git diff --check` | Passed |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_checkout.py --collect-only -q -p no:cacheprovider --browser chromium --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_required_field_validation[chromium-CHECKOUT-01-all-fields-empty]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_required_field_validation[chromium-CHECKOUT-02-first-name-empty]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_required_field_validation[chromium-CHECKOUT-03-last-name-empty]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_required_field_validation[chromium-CHECKOUT-04-postal-code-empty]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_05_cancel_from_customer_information[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_06_cancel_from_overview[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_07_review_multiple_product_order[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_checkout.py::test_checkout_08_complete_purchase_and_return_home[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py tests\ui\test_sorting.py tests\ui\test_cart.py tests\ui\test_checkout.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_login.py tests\ui\test_inventory.py tests\ui\test_sorting.py tests\ui\test_cart.py tests\ui\test_checkout.py -q -p no:cacheprovider --browser chromium -m smoke --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m ruff check pages\cart_page.py pages\checkout_information_page.py pages\checkout_overview_page.py pages\checkout_complete_page.py tests\ui\test_checkout.py
.\venv\Scripts\python.exe -m ruff format --check pages\cart_page.py pages\checkout_information_page.py pages\checkout_overview_page.py pages\checkout_complete_page.py tests\ui\test_checkout.py
git diff --check
```

KAN-11 implementation and requested Chromium verification were committed and pushed in `60018a5`.

## KAN-12 native PDF receipt results - December 3, 2026

### Implementation and native receipt findings

| File | KAN-12 change |
| --- | --- |
| `pages/checkout_complete_page.py` | Adds the native Generate PDF order locator and registers `expect_download()` before clicking |
| `tests/ui/test_pdf_receipt.py` | Adds parameterized PDF-01 and PDF-02 native receipt checks |
| `utils/pdf_receipt.py` | Adds shared `pypdf` extraction and whitespace normalization |
| `requirements.txt` | Pins `pypdf==7.2.0`, the only new dependency |

Each test completes a real order with fictional Morgan Sample customer data, saves the native download under pytest's per-test `tmp_path`, checks `download.failure() is None`, validates the timestamp-shaped filename without fixing its value, checks non-zero size and `%PDF-`, and extracts stable receipt text. Expected subtotal, 8% `ROUND_HALF_UP` tax, and total come from the shared catalog.

The native receipt contains product names and prices but no explicit quantity column. Because SauceDemo supports one of each distinct inventory product, PDF-02 verifies quantity-one semantics by requiring each selected `name + price` line to appear exactly once. This limitation is documented rather than inventing a quantity field. Order timestamps are deliberately not asserted.

### Verification results

| Run | Result |
| --- | --- |
| PDF collection | 2 tests collected |
| PDF-01 individually | 1 passed in 1.87s |
| PDF-02 individually | 1 passed in 1.95s |
| Ruff check | Passed |
| Ruff format check | 3 files already formatted |
| Dependency check | `pip check`: no broken requirements |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_pdf_receipt.py --collect-only -q -p no:cacheprovider --browser chromium --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_pdf_receipt.py::test_native_pdf_receipt_contains_expected_order_information[chromium-PDF-01-single-product-receipt]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_pdf_receipt.py::test_native_pdf_receipt_contains_expected_order_information[chromium-PDF-02-multiple-product-receipt]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m ruff check pages\checkout_complete_page.py utils\pdf_receipt.py tests\ui\test_pdf_receipt.py
.\venv\Scripts\python.exe -m ruff format --check pages\checkout_complete_page.py utils\pdf_receipt.py tests\ui\test_pdf_receipt.py
.\venv\Scripts\python.exe -m pip check
```

KAN-12 implementation and requested Chromium verification were committed and pushed with KAN-13 in `8a71160`.

## KAN-13 logout and authentication-state results - December 3, 2026

### Authentication storage findings and design

- The current application stores authentication in a `session-username` cookie. No authentication key was found in session storage; observed local-storage keys were unrelated telemetry keys.
- Plain Playwright `context.storage_state()` captured the cookie and authenticated a new context that navigated directly to `/inventory.html`; no workaround or custom browser lifecycle was required.
- `generated_auth_state_path` performs a real UI login in a fresh empty-cart context and writes state to that test's pytest `tmp_path`. The file is temporary, function-scoped, worker-safe, and never committed.
- `state_authenticated_page_factory` creates contexts through pytest-playwright's supported `new_context` fixture using the generated state. `state_authenticated_page` provides the simple single-page form.
- State is regenerated for every consuming test, and each call to the factory creates an isolated context from the same unchanged clean file. Later cart changes are not written back to the file or shared between contexts.
- This per-test regeneration is correct but intentionally conservative. KAN-15 will improve it to one immutable clean state per pytest worker and browser where fixture scopes permit, while retaining fresh contexts and isolated carts for every test.
- Login tests and AUTH-01/AUTH-02 retain the UI-login path. AUTH-03/AUTH-04 intentionally exercise generated state. The four sorting parameters now use `state_authenticated_page`, proving a non-authentication suite genuinely consumes the fixture.
- Logout returns to `/`. A direct inventory attempt briefly exposes the requested URL, then the client guard settles on `/` with `Epic sadface: You can only access '/inventory.html' when you are logged in.` and the visible login form. AUTH-02 originally asserted the transient URL, failed for that reason, was corrected to the stable retrying outcome, and passed.
- Authentication-state contents are never printed or attached.

### Implemented structure

| File | KAN-13 change |
| --- | --- |
| `pages/navigation.py` | Adds shared menu and logout actions |
| `pages/inventory_page.py` | Adds direct inventory navigation for access-control checks/state pages |
| `fixtures/authentication.py` | Adds UI-generated temporary state, a managed state-page factory, and `state_authenticated_page` |
| `conftest.py` | Registers the authentication fixtures |
| `tests/ui/test_authentication.py` | Adds AUTH-01 through AUTH-04 |
| `tests/ui/test_sorting.py` | Uses `state_authenticated_page` for all four non-authentication sorting cases |

### Verification results

| Run | Result |
| --- | --- |
| Authentication collection | 4 tests collected |
| AUTH-01 individually | 1 passed in 2.12s |
| AUTH-02 first run | 1 failed because the expected transient URL did not match the stable root URL |
| AUTH-02 corrected rerun | 1 passed in 2.09s |
| AUTH-03 individually | 1 passed in 1.88s |
| AUTH-04 individually | 1 passed in 2.42s |
| Corrected authentication file | 4 passed in 6.19s |
| State-backed sorting file | 4 passed in 4.82s |
| Integrated UI collection | 37 tests collected |
| Integrated Chromium UI suite | 37 passed in 34.38s |
| Integrated smoke selection | 6 passed, 31 deselected in 5.66s |
| Ruff check/format | Passed; final files formatted |
| Dependency check | `pip check`: no broken requirements |
| `git diff --check` | Passed |

Commands executed from the repository root:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\test_authentication.py --collect-only -q -p no:cacheprovider --browser chromium --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_authentication.py::test_auth_01_logout_returns_to_login_form[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_authentication.py::test_auth_02_logged_out_user_cannot_access_inventory[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_authentication.py::test_auth_03_storage_state_authenticates_new_context[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest "tests\ui\test_authentication.py::test_auth_04_cart_is_isolated_between_state_contexts[chromium]" -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_authentication.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\test_sorting.py -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui --collect-only -q -p no:cacheprovider --browser chromium --color=no
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider --browser chromium -m smoke --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m ruff check conftest.py fixtures\authentication.py pages\inventory_page.py pages\navigation.py tests\ui\test_authentication.py tests\ui\test_sorting.py
.\venv\Scripts\python.exe -m ruff format --check conftest.py fixtures\authentication.py pages\inventory_page.py pages\navigation.py tests\ui\test_authentication.py tests\ui\test_sorting.py
.\venv\Scripts\python.exe -m pip check
git diff --check
```

KAN-13 implementation and requested Chromium verification were committed and pushed with KAN-12 in `8a71160`. Firefox, WebKit, and full parallel verification moved to KAN-15.

## KAN-14 browser-interaction practice results - December 3, 2026

### Implemented structure and lifecycle

| File | KAN-14 change |
| --- | --- |
| `tests/ui/practice/conftest.py` | Starts a `ThreadingHTTPServer` on `127.0.0.1` port `0`, then shuts down, closes, and joins its thread during teardown |
| `tests/ui/practice/test_browser_interactions.py` | Adds eight `ui`/`practice` cases without smoke or SauceDemo authentication |
| `tests/ui/practice/assets/*.html` | Adds deterministic local dialog, iframe, new-tab, and dynamic-element pages |
| `docs/browser-practice.md` | Labels the suite as local learning examples and gives one optional exercise per topic |
| `pytest.ini` | Registers the `practice` marker |

Port `0` lets the operating system assign an available loopback port independently for every test and worker. The fixture finalizer raises if the server thread does not stop. The completed Chromium pytest process exited normally after all eight fixture teardowns, providing cleanup evidence. No fixed sleeps exist in tests; dynamic delays exist only inside the deterministic local HTML being observed.

### Scenarios and verification

- **PRACTICE-ALERT-01:** verify message, accept, and check UI outcome.
- **PRACTICE-CONFIRM-01/02:** accept and dismiss with distinct UI outcomes.
- **PRACTICE-PROMPT-01/02:** submit text and dismiss with distinct UI outcomes.
- **PRACTICE-IFRAME-01:** fill and submit inside an iframe.
- **PRACTICE-NEW-TAB-01:** register `expect_page()` before clicking, verify/close the page, and continue on the original.
- **PRACTICE-DYNAMIC-01:** wait for visibility, enabled state, and text change through web-first assertions.

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\practice --collect-only -q -p no:cacheprovider --browser chromium --color=no
.\venv\Scripts\python.exe -m pytest tests\ui\practice -q -p no:cacheprovider --browser chromium --tracing=off --video=off --screenshot=off --color=no
```

Result: 8 tests collected; 8 passed in 5.76s, 0 failed, 0 skipped.

The same eight practice cases also passed under Firefox and WebKit inside the final sequential matrix and both repeated parallel matrices. No server-thread teardown or loopback-port collision failure occurred.

KAN-14 implementation and acceptance verification were finalized, committed,
and pushed in `2b38272`.

## KAN-15 cross-browser and parallel results - December 3, 2026

### Authentication reuse design and evidence

- `worker_auth_state_path` is session-scoped and keyed by pytest-playwright's `browser_name` plus xdist's `worker_id`.
- It performs one real UI login into a clean context, writes one temporary state file under a worker/browser-specific `tmp_path_factory` directory, closes the setup context, and caches that immutable path across fixture re-entry.
- An in-process `(worker_id, browser_name)` generation counter raises if the file itself is generated more than once for the same pair.
- `state_authenticated_page_factory` still uses pytest-playwright's managed function-scoped `new_context`, so every consumer receives a fresh live context and mutable carts/pages are never shared.
- Login tests plus AUTH-01/AUTH-02 continue to use real UI login. AUTH-03/AUTH-04 remain intact.
- A focused Chromium `--setup-show` run covered AUTH-03, AUTH-04, and all four sorting parameters: `worker_auth_state_path` had one session setup/teardown, each of the six tests had a fresh function-scoped `new_context`, and all 6 passed in 5.85s.
- The first parallel audit exposed that pytest can re-enter a session fixture after switching browser parameters on one worker. The original guard correctly stopped 12 sorting cases instead of silently regenerating state. Caching the existing path fixed the framework defect; the focused two-worker, three-browser sorting run then passed all 12 cases in 14.43s.
- Both final parallel runs created exactly six state directories: one for every `gw0`/`gw1` and Chromium/Firefox/WebKit pair. The suffix for each was `0`, which is evidence that no pair generated a second state directory.

### Browser binaries and smoke

Playwright `1.48.0` expected and launched these installed revisions:

| Browser | Runtime version |
| --- | --- |
| Chromium | `130.0.6723.31` |
| Firefox | `131.0` |
| WebKit | `18.0` |

```powershell
.\venv\Scripts\python.exe -m playwright install --dry-run chromium firefox webkit
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider -m smoke --browser chromium --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider -m smoke --browser firefox --tracing=off --video=off --screenshot=off --color=no
.\venv\Scripts\python.exe -m pytest tests\ui -q -p no:cacheprovider -m smoke --browser webkit --tracing=off --video=off --screenshot=off --color=no
```

Each smoke run passed 6 tests with 39 deselected and no failures/skips: Chromium 8.17s, Firefox 8.33s, WebKit 12.12s.

### Full-matrix, parallel, and isolation results

```powershell
.\venv\Scripts\python.exe -m pytest tests/ui/test_sorting.py --browser webkit -q --maxfail=0
.\venv\Scripts\python.exe -m pytest tests/ui --browser chromium --browser firefox --browser webkit --maxfail=0 --basetemp "C:\Users\Killestro\Personal Use\Study\.kan15-sequential-final" -q
.\venv\Scripts\python.exe -m pytest tests/ui --browser chromium --browser firefox --browser webkit -n 2 --dist loadscope --maxfail=0 --basetemp "C:\Users\Killestro\Personal Use\Study\.kan15-parallel-current-1" -q
.\venv\Scripts\python.exe -m pytest tests/ui --browser chromium --browser firefox --browser webkit -n 2 --dist loadscope --maxfail=0 --basetemp "C:\Users\Killestro\Personal Use\Study\.kan15-parallel-current-2" -q
```

The four previously unrun WebKit sorting parameters passed in 4.76s. The current-code sequential matrix ran all 135 cases with fail-fast disabled:

| Browser | Passed | Failed | Skipped |
| --- | ---: | ---: | ---: |
| Chromium | 45 | 0 | 0 |
| Firefox | 45 | 0 | 0 |
| WebKit | 43 | 2 | 0 |
| **Total** | **133** | **2** | **0** |

The failures were WebKit PDF-01 and PDF-02 only. Sequential duration was 213.41s. Both complete two-worker runs reproduced exactly the same outcome with no additional failure:

| Run | Passed | Failed | Skipped | Duration | Failures |
| --- | ---: | ---: | ---: | ---: | --- |
| Parallel 1 | 133 | 2 | 0 | 158.50s | WebKit PDF-01/PDF-02 |
| Parallel 2 | 133 | 2 | 0 | 162.28s | WebKit PDF-01/PDF-02 |

The practice cases passed inside both parallel runs. Their function-scoped servers used loopback port `0`, and pytest exited normally after fixture teardown; no port or thread-cleanup failure occurred. Passing Chromium/Firefox receipts were written to four distinct per-test `tmp_path` directories in each parallel run. No generated PDF or authentication-state file is under the repository, and the explicit external `--basetemp` audit directories were removed after their path layouts were verified.

### WebKit PDF investigation

- PDF-01 and PDF-02 each reproduce independently after checkout reaches `/checkout-complete.html`; each waits 30 seconds and fails because no `download` event occurs.
- `CheckoutCompletePage` follows Playwright's documented ordering: `page.expect_download()` is active before the native button click.
- Instrumented WebKit inspection observed no navigation, popup, download, failed SauceDemo request, or generated `a[download]` element after the click.
- SauceDemo dynamically loads `react-pdf.browser-C0RuLRrd.js` and `OrderReceipt-DL12-p0w.js`. Its public application bundle calls `pdf(<OrderReceipt ...>).toBlob()` and creates/clicks the download anchor only after that promise succeeds.
- WebKit reports an unhandled promise rejection at `index-_YRElQXA.js:573:45101`: `TypeError: Expect an integer argument in the range: [0, 2^32 - 1]`. One diagnostic also observed `RangeError: WebAssembly.Table.prototype.get expects an integer less than the length of the table` at the same bundle location.
- Confirmed cause boundary: SauceDemo's native client-side PDF promise fails before it creates a browser download; the Playwright event registration is not the fault.
- Unconfirmed hypothesis: the embedded React-PDF/Yoga WebAssembly path in the deployed SauceDemo bundle is incompatible with this Playwright WebKit 18.0 runtime. No exact matching upstream primary-source issue was identified, so the library-level root cause is not claimed as confirmed.

No dependency was upgraded, and no substitute PDF, skip, xfail, retry, or weakened assertion was added. The issue is recorded in `docs/known-issues.md`.

KAN-15's browser launching, smoke, complete matrix execution, two-worker repetition, auth reuse, context isolation, temporary-path isolation, and local-server isolation are verified. The work was finalized, committed, and pushed in `2b38272`. KAN-15 remains **partially complete**, not fully complete, because the all-browser acceptance run still has two visible WebKit PDF failures whose library-level cause is unresolved.

## KAN-16 failure evidence and Allure results - December 3, 2026

### Implementation

- `utils/reporting.py` adds an opt-in `--run-artifact-demo` switch, deselects
  intentional failures by default, and attaches retained Playwright PNG, WebM,
  and trace ZIP files to the active Allure result after context teardown.
- The hook reuses pytest-playwright's installed screenshot, video, trace,
  `--output`, and managed `new_context` behavior. It does not implement a second
  browser/context lifecycle.
- Artifact directories are derived from the complete pytest node ID, including
  browser and readable parameter IDs. This keeps browser and parallel cases
  separate.
- `tests/diagnostics/test_failure_evidence.py` contains two explicit diagnostic
  failures: one using the ordinary `page` fixture and one using the existing
  state-backed page fixture. Normal collection deselects both unless the opt-in
  flag is present.
- `docs/reporting.md` documents retention, the diagnostic, trace/report opening,
  external Allure tooling, and the rule against attaching authentication state.

### Focused verification

Normal collection reported `45/47 tests collected (2 deselected)`, proving the
intentional diagnostics are excluded. The explicit Chromium `-n 2 --dist load`
run intentionally reported 2 failed in 7.75s: the ordinary-page case ran on
`gw0` and the state-backed case on `gw1`.

Each diagnostic produced and correctly linked to its own Allure result:

- one readable PNG screenshot;
- one valid trace ZIP containing `trace.trace`; and
- one playable 800x450 WebM. The observed durations were 8.48s and 5.48s.

Chromium rendered the state-backed screenshot successfully, opened both WebM
files with `readyState=4`, and read both trace archives without a corrupt member.
The distinct node-ID directories and Allure sources did not collide.

A passing ordinary login test and passing state-backed authentication test then
reported `2 passed in 2.50s`. With retain-on-failure options enabled, no
Playwright output directory or evidence attachment remained for either pass.

The focused WebKit PDF run stayed red: `2 failed in 66.29s`. Allure recorded two
broken results, each linked to its screenshot, trace, and video. No skip, xfail,
retry, or assertion change was introduced.

### Allure and final matrix

Allure Commandline 2.43.0 generated the local HTML report successfully. A final
complete reporting-enabled run used Chromium, Firefox, WebKit, two xdist workers,
and `--maxfail=0`:

| Result | Count |
| --- | ---: |
| Passed | 133 |
| Failed in pytest | 2 |
| Skipped | 0 |
| Allure passed | 133 |
| Allure broken | 2 |

Duration was 184.64s. The only failures were WebKit PDF-01/PDF-02. The final
Allure HTML summary contains all 135 results and only those two results retain
Playwright evidence.

User-provided screenshots of the rendered full report confirmed 135 executions,
133 passed, 2 broken, 98.51% passed, WebKit PDF-01/PDF-02 as the broken cases,
and 24 passing practice executions. The previously viewed two-case, 0%-passed
report was the separate focused WebKit PDF run, not the complete matrix.

The retained PNGs, WebMs, and trace ZIPs were opened directly and verified for
readability/integrity. The Allure result records reference the corresponding
existing files. Opening those attachments from inside the rendered Allure UI
remains unverified and is not required to finalize this implementation.

KAN-16 is implemented, verified within the boundary above, and reviewed for
finalization.

## KAN-17 portfolio documentation and learning walkthrough - December 3, 2026

### Documentation

- `README.md` now states the real SauceDemo purpose, implemented coverage,
  pinned stack, commands, structure, verified counts, and incomplete WebKit PDF
  acceptance. Placeholder claims for API, Docker, and CI/CD implementation were
  removed.
- `docs/setup.md` now covers prerequisites, clean setup, smoke/regression/practice,
  browser/parallel execution, failure evidence, Allure generation, external CLI
  needs, and the verified clean-environment result.
- `docs/learning-guide.md` walks through successful and negative login,
  inventory/cart/checkout/PDF, authentication state, browser/parallel isolation,
  and artifact-led debugging. It maps actual Python, pytest, and Playwright
  concepts, lists unimplemented learning topics, and includes implementation-
  grounded interview questions with tradeoffs.
- Existing practice, reporting, setup, and known-issue pages are linked rather
  than copied wholesale.

### Clean-environment verification

A new temporary Python 3.12 virtual environment was created outside the
repository. The existing repository `venv` was not modified.

```powershell
python -m venv <temporary-path>
<temporary-path>\Scripts\python.exe -m pip install -r requirements.txt
<temporary-path>\Scripts\python.exe -m playwright install chromium
<temporary-path>\Scripts\python.exe -m pip check
<temporary-path>\Scripts\python.exe -m pytest tests\ui -m "smoke or practice" --browser chromium -q
```

Pinned requirements installed successfully, Chromium resolved successfully,
`pip check` found no broken requirements, and the representative run reported
`14 passed, 31 deselected in 15.63s`. Verified versions were Python 3.12.0,
Playwright 1.48.0, pytest 8.3.3, pytest-playwright 0.5.2, and allure-pytest 2.13.5.

KAN-17 is implemented and verified, and reviewed for finalization. Phase 1 is
not declared fully complete or fully green.

## YAML locator separation - December 8, 2026

This architecture refactor has no supplied Jira ID. It preserves every existing
page-object method and exposed locator attribute while separating selector data
from Python interactions:

- each of the eight files under `pages/` has an adjacent same-name YAML file;
- `utils/locator_loader.py` safely parses and validates the YAML when a page or
  navigation object is constructed;
- supported strategies preserve the existing Playwright `locator`,
  `get_by_placeholder`, and `get_by_role` behavior;
- relative item/card selectors are built from the same YAML definitions against
  a parent `Locator`;
- `PyYAML==6.0.4` is an explicit runtime dependency; and
- tests still own business assertions while Python page classes still own
  browser actions.

Security review on December 8, 2026 found CVE-2026-142207, a medium-severity
CPU-denial-of-service issue in PyYAML's implicit sexagesimal-integer
construction, affecting releases through 6.0.4 with no fixed release listed at
review time. Locator YAML is repository-controlled rather than remote input. The
loader additionally caps files at 64 KiB and removes the implicit integer
resolver because this schema needs only strings and booleans. It also rejects
duplicate keys, anchors, aliases, explicit tags, unknown fields, missing fields,
and unsupported strategies. Track a future fixed PyYAML release even though the
vulnerable construction path is disabled here.

Verification on the current code:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui --browser chromium --maxfail=1 -q
```

Result: `45 passed in 40.52s`. All eight YAML files loaded successfully, no
inline Playwright selector construction remained in `pages/*.py`, and Ruff lint
and format checks passed for the converted code.

After security hardening, seven focused locator-loader tests passed and the full
Chromium suite passed again: `45 passed in 38.71s`.

## Jira mapping

Only known Jira IDs are mapped. Login test-case IDs and branch name `phase_01-login_test` are not treated as Jira IDs.

| Work area | Jira task | Repository evidence | Status |
| --- | --- | --- | --- |
| Ignore virtual environments and generated files | `KAN-3` | Commit `29fb0ef` - `KAN-3: Ignore virtual environment and generated files` | Implemented and verified in Git history |
| Valid and invalid login automation | `KAN-5` | Jira context supplied for this milestone; LOGIN-01/02 test evidence recorded above | Milestone contribution verified; full task acceptance criteria not checked |
| Page objects and fixtures | `KAN-7` | Acceptance review and current verification evidence recorded above | Verified, committed, and pushed in `1c2b4e3` |
| Parameterized negative login matrix | `KAN-6` | LOGIN-02 through LOGIN-07 and marker-selection evidence recorded above | Verified, committed, and pushed in `b34ee83` |
| Inventory and product-details validation | `KAN-8` | Four Chromium cases and live-inspection evidence recorded above | Verified, committed, and pushed in `4b02d06` |
| Product sorting | `KAN-9` | SORT-01 through SORT-04 and live dropdown evidence recorded above | Verified, committed, and pushed in `093f959` |
| Cart behavior | `KAN-10` | CART-01 through CART-08 and live selector evidence recorded above | Verified, committed, and pushed in `88f70b5` |
| Checkout | `KAN-11` | CHECKOUT-01 through CHECKOUT-08, live flow, and tax evidence recorded above | Verified, committed, and pushed in `60018a5` |
| Native PDF receipts | `KAN-12` | PDF-01/PDF-02 native download and text evidence recorded above | Verified, committed, and pushed in `8a71160` |
| Logout and authentication state | `KAN-13` | AUTH-01 through AUTH-04 and state-backed sorting evidence recorded above | Verified, committed, and pushed in `8a71160` |
| Browser interaction practice | `KAN-14` | Eight local Chromium cases and server cleanup evidence recorded above | Verified, committed, and pushed in `2b38272` |
| Cross-browser and parallel execution | `KAN-15` | Browser/smoke evidence and WebKit blocker recorded above | Infrastructure verified; acceptance incomplete; committed and pushed in `2b38272` |
| Failure evidence and Allure reporting | `KAN-16` | Ordinary/state-backed diagnostics, WebKit evidence, and final 135-result report recorded above | Implemented, verified, and reviewed for finalization |
| Portfolio documentation and learning walkthrough | `KAN-17` | README, setup/reporting guides, walkthrough, interview questions, and clean-environment evidence | Implemented, verified, and reviewed for finalization |
| Remaining Phase 1 sections | Not found | No additional Jira IDs are currently known | Planned; map when real task IDs are supplied |

Do not invent Jira task IDs. Update this table when a real Jira ID is known.

## Phase 1 implementation checklist

### 1. Stabilize the existing login work

- [x] **Verified:** retain the current passing successful-login behavior.
- [x] Preserve the three existing `AM` files and leave their index state untouched.
- [x] Correct naming and typing issues for the login milestone.
- [x] Refactor the successful-login test to use `LoginPage` while preserving its assertions.
- [x] Keep one authoritative `base_url` fixture in root `conftest.py`.
- [x] Register `fixtures.login` through root `conftest.py`.
- [x] Provide clearly named `valid_credentials` test data without repeating valid credentials in tests.
- [x] Add `ui` plus appropriate `smoke`/`regression` markers.

### 2. Page objects and reusable fixtures

- [x] Add and use `InventoryPage` and `ProductDetailsPage` for KAN-8.
- [x] Add and use `CartPage` for KAN-10.
- [x] Add and use checkout information, overview, and completion page objects for KAN-11.
- [x] Keep login selector definitions in adjacent `login_page.yaml`, interactions in `LoginPage`, and login outcome assertions in tests.
- [x] Load accessible locators and SauceDemo `data-test` attributes through the shared YAML loader; inventory abstraction remains KAN-8.
- [x] Keep and register the existing `fixtures/login.py` module.
- [x] Use pytest-playwright's built-in `page` fixture directly for login tests; use `context` later only when required.
- [x] Do not create a custom browser/driver fixture for login tests.
- [x] Use pytest-playwright's `new_context` only where KAN-13 storage state or context isolation requires it.
- [x] Use pytest parameters for the LOGIN-02 through LOGIN-07 data/expectation combinations.

### 3. Login, logout, and access control

- [x] **Implemented and verified:** valid standard-user login reaches inventory in Chromium.
- [x] Verify incorrect password `xyz` produces the exact credentials-mismatch error while login remains visible and inventory remains unavailable.
- [x] Parameterize LOGIN-02 through LOGIN-07 for incorrect, empty, unknown, and locked-out credentials.
- [x] Validate the exact visible error for every KAN-6 negative case.
- [ ] Verify error dismissal where supported.
- [x] Mark all login cases `ui` and `regression`, with LOGIN-01 and LOGIN-02 also selected by `smoke`.
- [x] Verify logout returns to the login page.
- [x] Verify a protected URL cannot be accessed after logout and assert the stable root URL plus exact observed error.
- [x] Ensure current login-specific tests perform real UI login rather than using storage state.

### 4. Inventory and product details

- [x] Add `tests/ui/test_inventory.py` while retaining the existing `tests/ui/` organization.
- [x] Verify the explicit expected six-product count and names.
- [x] Verify product cards display exact name, description, price, loaded image, and action button.
- [x] Open detail pages through a product name and product image and compare exact data/image with the selected product.
- [x] Verify Back to Products returns to inventory.
- [x] Verify add/remove behavior from inventory and product details in KAN-10.

### 5. All four sorting options

- [x] Add one parameterized test covering name A-Z, name Z-A, price low-high, and price high-low.
- [x] Collect displayed names/prices after selecting each native option.
- [x] Calculate expected name order in Python from the explicit shared catalog.
- [x] Parse currency into `Decimal` before checking price order.
- [x] Assert selected option, complete count, and complete displayed sequence with retrying Playwright assertions.

### 6. Cart additions, removals, badge count, and persistence

- [x] Add `tests/ui/test_cart.py`.
- [x] Verify adding one product changes its button state and shows badge `1`.
- [x] Verify multiple products produce the exact badge count and correct cart rows.
- [x] Remove products from inventory and cart; verify badge decrement and disappearance at zero.
- [x] Verify cart contents persist across inventory, product details, cart, Continue Shopping navigation, and same-context reload.
- [x] Verify logout separately and confirm new contexts from clean authentication state do not share later cart changes.
- [x] Start every cart test from an isolated function-scoped context/known empty cart state so order does not matter.

### 7. Checkout validation, cancellation, totals, and completion

- [x] Add `tests/ui/test_checkout.py`.
- [x] Parameterize required-field validation for first name, last name, and postal code.
- [x] Verify cancellation from checkout information and overview returns to each observed destination and preserves observed cart state.
- [x] Verify overview products, descriptions, quantities, and prices match selected cart contents.
- [x] Calculate expected subtotal with `Decimal` from the shared explicit catalog.
- [x] Validate subtotal, 8% tax with `ROUND_HALF_UP`, and grand total against independently calculated values.
- [x] Complete checkout and verify exact confirmation heading/message, cleared cart/badge, Back Home, and reset product buttons.
- [x] Keep CHECKOUT-08 as the readable smoke happy path alongside focused validation/cancellation tests.

### 8. Native PDF receipt download and content validation

- [x] **Live flow verified:** SauceDemo provides a native `Generate PDF order` download after checkout completion.
- [x] Add `tests/ui/test_pdf_receipt.py` with PDF-01 and PDF-02.
- [x] Register `page.expect_download()` before clicking the native control.
- [x] Save each download to pytest's per-test, worker-safe `tmp_path`.
- [x] Validate native suggested filename pattern without asserting its timestamp.
- [x] Validate no download failure, non-zero size, and `%PDF-` signature.
- [x] Extract normalized native PDF text and validate stable customer, product, price, subtotal, tax, total, and confirmation content.
- [ ] Attach the receipt to Allure when useful.
- [ ] Do not add a separate PDF-generation extension unless a later requirement explicitly calls for one.

### 9. Authentication and storage state

- [x] Add an explicit UI-login setup path that writes state only to pytest's temporary per-test directory.
- [x] Keep storage-state generation separate from login-behavior and logout tests.
- [x] Load state through pytest-playwright's managed `new_context` fixture for authentication and sorting tests.
- [x] Document one immutable state file per worker/browser, its pytest-run lifetime, and fresh-context isolation.
- [x] Use worker/browser-specific `tmp_path_factory` directories instead of one shared writable file.
- [x] Verify new-context authentication, logout/protected-page behavior, and cart isolation from one clean state.

### 10. Cross-browser and parallel execution

- [x] Keep browser selection on pytest-playwright CLI options rather than custom launch code.
- [x] Verify smoke independently with `--browser chromium`, `--browser firefox`, and `--browser webkit`.
- [x] Complete the matrix using repeated `--browser` options and `--maxfail=0`; retain the two WebKit PDF failures in the reported result.
- [x] Run the full matrix twice with pytest-xdist and keep the WebKit PDF failures visible.
- [x] Verify `-n 2` before recommending `-n auto`.
- [x] Keep PDF downloads under per-test `tmp_path`, practice servers on OS-assigned ports, and auth state in worker/browser temporary directories.
- [x] Document genuine WebKit native-PDF behavior without blanket skips or retries.

### 11. Screenshots, videos, traces, and Allure

- [x] Reuse pytest-playwright CLI options: `--screenshot=only-on-failure`, `--video=retain-on-failure`, `--tracing=retain-on-failure`, and `--output=test-results`.
- [x] Do not duplicate those captures in custom fixtures; add only post-teardown Allure linkage.
- [x] Add a small pytest hook/helper that attaches retained artifacts to Allure after failure.
- [x] Preserve clear function names, readable case IDs, and browser parameters in pytest and Allure results.
- [x] Verify controlled ordinary/state-backed failures produce screenshot, video, trace, and Allure evidence; keep them opt-in.
- [x] Document the Allure CLI prerequisite, report commands, retention, and security boundary.

### 12. Separate practice examples

Keep these under `tests/ui/practice/` and label them as practice rather than SauceDemo coverage.

- [x] **Dialogs:** accept alert, accept/dismiss confirm, submit/dismiss prompt, and assert messages/outcomes.
- [x] **Frames:** locate a frame, interact inside it, and assert content.
- [x] **New tabs:** register `context.expect_page()` before the click, validate/close the new page, and continue on the original page.
- [x] **Dynamic elements:** use locator/web-first state assertions instead of fixed sleeps.
- [x] Use deterministic local HTML served on loopback from a clearly separated practice asset location.
- [x] Give each topic a brief explanation and optional learner exercise in `docs/browser-practice.md`.

### 13. Setup documentation and learning guide

- [x] Expand `README.md` with actual SauceDemo scope, quick start, structure, commands, and current acceptance status.
- [x] Add `docs/setup.md` with Windows PowerShell-first environment, dependency, browser, cross-browser/parallel, failure-evidence, and Allure commands.
- [x] Add `docs/learning-guide.md` describing the implemented framework rather than planned code.
- [x] Walk through login, page objects, inventory/cart/checkout/PDF, storage state, cross-browser/parallel, and reporting.
- [x] Map concepts, tradeoffs, learner exercises, remaining practice topics, and interview questions to actual files and flows.

## Planned additions preserving the existing layout

```text
pages/
|-- inventory_page.py
|-- product_details_page.py
|-- cart_page.py
|-- checkout_information_page.py
|-- checkout_overview_page.py
`-- checkout_complete_page.py

tests/ui/
|-- test_login.py                 # preserve and extend existing file
|-- test_inventory.py
|-- test_sorting.py
|-- test_cart.py
|-- test_checkout.py
|-- test_pdf_receipt.py
`-- practice/
    |-- test_dialogs.py
    |-- test_frames.py
    |-- test_new_tabs.py
    `-- test_dynamic_elements.py

docs/
|-- phase-01-plan.md
|-- setup.md
`-- learning-guide.md
```

Do not move UI tests out of `tests/ui/`, and do not replace the repository with the structure from the earlier Study-folder audit.

## Intended commands using existing plugins

These are documentation targets and should be verified as implementation progresses:

```powershell
python -m pytest tests/ui/test_login.py --browser chromium
python -m pytest tests/ui/test_login.py --browser chromium --headed

python -m pytest tests/ui --browser chromium `
  --screenshot=only-on-failure `
  --video=retain-on-failure `
  --tracing=retain-on-failure `
  --output=test-results

python -m pytest tests/ui -m smoke `
  --browser chromium --browser firefox --browser webkit

python -m pytest tests/ui --browser chromium -n 2
python -m pytest tests/ui --alluredir=allure-results
```

## Recommended implementation order

1. Preserve and stabilize current passing login work.
2. Integrate `LoginPage` and register only fixtures actually needed.
3. Add negative login/logout tests.
4. Add inventory/product page objects and tests.
5. Add all four parameterized sorting checks.
6. Add isolated cart and persistence tests.
7. Add checkout validation, cancellation, totals, and completion.
8. Automate and validate the verified native PDF download.
9. Add storage-state setup/reuse without weakening login tests.
10. Verify Firefox/WebKit and then parallel execution.
11. Enable pytest-playwright failure artifacts and attach them to Allure.
12. Add separate local practice examples.
13. Complete setup and flow-by-flow learning documentation.

## Verification gates

- **Login:** existing Chromium test remains green after page-object refactoring; negative cases and logout pass.
- **Inventory:** data matches across inventory and product details.
- **Sorting:** all four options pass from calculated expected sequences.
- **Cart:** add/remove/count/persistence tests pass independently and in changed order.
- **Checkout:** validations, cancellations, totals, and completion pass without fixed sleeps.
- **PDF:** native download is captured and expected receipt content is extracted and asserted.
- **Authentication:** storage-state tests pass while login tests still exercise the real form.
- **Browsers:** smoke passes separately on Chromium, Firefox, and WebKit.
- **Parallel:** repeated `-n 2` runs show no state or artifact collisions.
- **Reporting:** a controlled failure produces screenshot, video, trace, and readable Allure attachments.
- **Documentation:** a fresh setup can follow documented commands successfully.

## Out of scope for this first implementation pass

- Reorganizing or replacing `tests/ui`, `tests/api`, or `tests/mocked`.
- Completing empty Docker files before the local UI framework is stable.
- CI/CD, cloud grids, mobile emulation, visual regression, accessibility scanning, performance testing, or database validation.
- A custom PDF generator while SauceDemo's verified native receipt flow satisfies the requirement.
- Custom browser/driver lifecycle code that duplicates pytest-playwright.
