# Local browser-interaction practice

These examples are local learning exercises, not SauceDemo features or business regression coverage. Pytest starts a loopback-only HTTP server on an available operating-system port for each case and stops it during fixture teardown. Run them with:

```powershell
.\venv\Scripts\python.exe -m pytest tests\ui\practice -m practice --browser chromium
```

## Alert

Register a dialog handler before clicking, verify the alert message, accept it, and assert the resulting page text.

Optional exercise: add a second alert whose message includes a value entered on the page.

## Confirm

The parameterized examples accept and dismiss the same confirmation, then verify the two different UI outcomes.

Optional exercise: disable a destructive-action button unless the confirmation is accepted.

## Prompt

The examples submit text and dismiss the prompt, verifying both the prompt metadata and resulting page state.

Optional exercise: validate an empty submitted value separately from dismissal.

## Iframe

Use `frame_locator` to fill and submit a form inside a child document, then assert within that frame.

Optional exercise: add a second frame and target it by its accessible title.

## New tab

Register `context.expect_page()` before clicking, verify the new page, close it, and continue asserting on the original page.

Optional exercise: pass a query-string value to the new tab and verify it there.

## Dynamic elements

Playwright's web-first assertions wait for delayed visibility, enabled state, and text changes. The test contains no fixed sleep.

Optional exercise: add an element that is replaced in the DOM and assert through a reusable locator.
