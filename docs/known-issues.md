# Known issues

## WebKit: native SauceDemo receipt does not download

### Status

Open and reproducible on December 3, 2026. This is not skipped, retried, or marked xfail, so it remains visible in sequential and parallel suite results.

### Environment

- Windows, Python 3.12.0
- Branch: `phase_01-login_test`
- Playwright Python 1.48.0 / pytest-playwright 0.5.2
- WebKit 18.0 (Playwright revision 2083)
- SauceDemo: `https://www.saucedemo.com/`
- Affected tests: PDF-01 and PDF-02 in `tests/ui/test_pdf_receipt.py`
- Chromium 130.0.6723.31 and Firefox 131.0 pass both receipt cases in the same environment.

No dependency version was changed during this investigation.

### Reproduction

```powershell
.\venv\Scripts\python.exe -m pytest tests/ui/test_pdf_receipt.py --browser webkit -k PDF-01 -q --maxfail=0
.\venv\Scripts\python.exe -m pytest tests/ui/test_pdf_receipt.py --browser webkit -k PDF-02 -q --maxfail=0
```

Manual flow:

1. Log in as SauceDemo's standard user.
2. Add one or more products and complete checkout with fictional customer data.
3. On `/checkout-complete.html`, click **Generate PDF order**.

### Expected

The native control starts one PDF download. Playwright should receive the `download` event, after which the tests validate the filename, bytes, and receipt content.

The framework registers `page.expect_download()` before clicking, matching the official [Playwright download pattern](https://playwright.dev/python/docs/downloads).

### Actual

- PDF-01: `1 failed, 1 deselected in 32.39s`.
- PDF-02: `1 failed, 1 deselected in 33.38s`.
- Both time out after 30 seconds waiting for `download`.
- The page remains on `/checkout-complete.html`.
- No download, popup, navigation, failed SauceDemo request, or `a[download]` element is produced.
- The button dynamically loads `react-pdf.browser-C0RuLRrd.js` and `OrderReceipt-DL12-p0w.js`.
- WebKit reports an unhandled promise rejection at `https://www.saucedemo.com/assets/index-_YRElQXA.js:573:45101`:

```text
TypeError: Expect an integer argument in the range: [0, 2^32 - 1]
```

One instrumented run also reported this at the same bundle location:

```text
RangeError: WebAssembly.Table.prototype.get expects an integer less than the length of the table
```

Two Backtrace telemetry requests returned HTTP 401 after the exception. They were not the request that creates the receipt: the deployed application generates the PDF client-side, and no failed SauceDemo application request was observed.

### Investigation findings

Confirmed:

- Checkout reaches its completion page before the receipt action.
- Download waiting is registered before the button click.
- SauceDemo's public bundle dynamically imports its receipt and React-PDF chunks, calls `pdf(<OrderReceipt ...>).toBlob()`, and only creates/clicks a download anchor after that promise succeeds.
- In WebKit, the promise rejects before anchor creation. Therefore no browser download event exists for Playwright to capture.
- The same two failures are isolated and repeatable in the final sequential run and both complete two-worker runs. Every other WebKit case passes.

Not confirmed:

- The exact library or WebKit defect inside the minified React-PDF/Yoga WebAssembly path.
- Whether a newer Playwright/WebKit or application dependency fixes the error. No upgrade comparison was performed because dependencies were not to be changed silently.
- No exact matching primary-source upstream issue was found during the investigation.

Current hypothesis, not a confirmed root cause: the React-PDF/Yoga WebAssembly code in SauceDemo's deployed bundle is incompatible with the WebKit 18.0 runtime bundled with Playwright 1.48.0.

### Matrix impact

| Run | Result |
| --- | --- |
| Final sequential three-browser run | 133 passed, 2 failed, 0 skipped |
| Parallel run 1 (`-n 2`) | 133 passed, 2 failed, 0 skipped |
| Parallel run 2 (`-n 2`) | 133 passed, 2 failed, 0 skipped |

In every row, the failures are WebKit PDF-01 and PDF-02 only.

### Jira bug draft

**Title:** WebKit fails to generate native PDF receipt after completed SauceDemo order

**Description:** On SauceDemo checkout completion, clicking **Generate PDF order** in Playwright WebKit 18.0 produces no download, popup, navigation, or anchor. PDF-01 and PDF-02 time out waiting for the correctly pre-registered download event. WebKit logs an unhandled `TypeError: Expect an integer argument in the range: [0, 2^32 - 1]` at `index-_YRElQXA.js:573:45101` while the native React-PDF `toBlob()` path is running. Chromium and Firefox pass both cases. Reproduced independently, sequentially, and in two repeated `-n 2` runs. Exact React-PDF/Yoga/WebKit root cause remains unconfirmed.
