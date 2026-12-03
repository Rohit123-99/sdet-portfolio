from collections.abc import Callable

import pytest
from playwright.sync_api import Dialog, Page, expect


pytestmark = [pytest.mark.ui, pytest.mark.practice]


def open_practice_page(page: Page, server_url: str, asset_name: str) -> None:
    page.goto(f"{server_url}/{asset_name}")


def capture_dialog(
    observed: dict[str, str],
    action: Callable[[Dialog], None],
) -> Callable[[Dialog], None]:
    def handler(dialog: Dialog) -> None:
        observed["type"] = dialog.type
        observed["message"] = dialog.message
        observed["default_value"] = dialog.default_value
        action(dialog)

    return handler


def test_practice_alert_01_accept_message(
    page: Page,
    practice_server_url: str,
) -> None:
    """PRACTICE-ALERT-01: capture the alert message and accept it."""
    open_practice_page(page, practice_server_url, "dialogs.html")
    observed: dict[str, str] = {}
    page.once("dialog", capture_dialog(observed, lambda dialog: dialog.accept()))

    page.locator("[data-test='show-alert']").click()

    assert observed == {
        "type": "alert",
        "message": "Practice alert message",
        "default_value": "",
    }
    expect(page.locator("[data-test='result']")).to_have_text("Alert accepted")


@pytest.mark.parametrize(
    ("should_accept", "expected_result"),
    [
        pytest.param(True, "Confirm accepted", id="PRACTICE-CONFIRM-01-accept"),
        pytest.param(False, "Confirm dismissed", id="PRACTICE-CONFIRM-02-dismiss"),
    ],
)
def test_practice_confirm_accept_and_dismiss(
    page: Page,
    practice_server_url: str,
    should_accept: bool,
    expected_result: str,
) -> None:
    """Confirm examples verify both accepted and dismissed UI outcomes."""
    open_practice_page(page, practice_server_url, "dialogs.html")
    observed: dict[str, str] = {}

    def respond(dialog: Dialog) -> None:
        dialog.accept() if should_accept else dialog.dismiss()

    page.once("dialog", capture_dialog(observed, respond))
    page.locator("[data-test='show-confirm']").click()

    assert observed["type"] == "confirm"
    assert observed["message"] == "Continue with practice confirmation?"
    expect(page.locator("[data-test='result']")).to_have_text(expected_result)


@pytest.mark.parametrize(
    ("submitted_text", "expected_result"),
    [
        pytest.param(
            "Playwright learner",
            "Prompt submitted: Playwright learner",
            id="PRACTICE-PROMPT-01-submit-text",
        ),
        pytest.param(None, "Prompt dismissed", id="PRACTICE-PROMPT-02-dismiss"),
    ],
)
def test_practice_prompt_submit_and_dismiss(
    page: Page,
    practice_server_url: str,
    submitted_text: str | None,
    expected_result: str,
) -> None:
    """Prompt examples verify submitted text and dismissal outcomes."""
    open_practice_page(page, practice_server_url, "dialogs.html")
    observed: dict[str, str] = {}

    def respond(dialog: Dialog) -> None:
        dialog.accept(
            submitted_text
        ) if submitted_text is not None else dialog.dismiss()

    page.once("dialog", capture_dialog(observed, respond))
    page.locator("[data-test='show-prompt']").click()

    assert observed["type"] == "prompt"
    assert observed["message"] == "Enter a practice value"
    assert observed["default_value"] == "Starter value"
    expect(page.locator("[data-test='result']")).to_have_text(expected_result)


def test_practice_iframe_01_interact_inside_frame(
    page: Page,
    practice_server_url: str,
) -> None:
    """PRACTICE-IFRAME-01: interact with content inside a local iframe."""
    open_practice_page(page, practice_server_url, "iframe_parent.html")
    frame = page.frame_locator("[data-test='practice-frame']")

    frame.locator("[data-test='frame-input']").fill("Inside the iframe")
    frame.locator("[data-test='frame-submit']").click()

    expect(frame.locator("[data-test='frame-result']")).to_have_text(
        "Frame received: Inside the iframe"
    )


def test_practice_new_tab_01_verify_close_and_continue(
    page: Page,
    practice_server_url: str,
) -> None:
    """PRACTICE-NEW-TAB-01: expect the tab before clicking and return safely."""
    open_practice_page(page, practice_server_url, "new_tab.html")

    with page.context.expect_page() as new_page_info:
        page.locator("[data-test='open-new-tab']").click()
    new_page = new_page_info.value
    new_page.wait_for_load_state()

    expect(new_page).to_have_title("Practice New Tab Target")
    expect(new_page.locator("[data-test='new-tab-heading']")).to_have_text(
        "New tab opened"
    )
    new_page.close()

    expect(page).to_have_title("Practice New Tab")
    expect(page.locator("[data-test='open-new-tab']")).to_be_visible()


def test_practice_dynamic_01_wait_for_state_changes(
    page: Page,
    practice_server_url: str,
) -> None:
    """PRACTICE-DYNAMIC-01: use web-first assertions for delayed state changes."""
    open_practice_page(page, practice_server_url, "dynamic.html")
    delayed_panel = page.locator("[data-test='delayed-panel']")
    delayed_button = page.locator("[data-test='delayed-button']")
    changing_text = page.locator("[data-test='changing-text']")

    expect(delayed_panel).to_be_visible()
    expect(delayed_button).to_be_enabled()
    expect(changing_text).to_have_text("Dynamic text ready")

    delayed_button.click()
    expect(page.locator("[data-test='dynamic-result']")).to_have_text(
        "Enabled button clicked"
    )
