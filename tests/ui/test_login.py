import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


CREDENTIALS_MISMATCH_ERROR = (
    "Epic sadface: Username and password do not match any user in this service"
)


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login_login_01(
    page: Page,
    base_url: str,
    valid_credentials: dict[str, str],
) -> None:
    """LOGIN-01: valid credentials open the product inventory."""
    login_page = LoginPage(page)

    login_page.open(base_url)
    login_page.login(**valid_credentials)

    expect(page).to_have_url(f"{base_url}/inventory.html")
    expect(login_page.inventory_list).to_be_visible()
    expect(login_page.inventory_items.first).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_invalid_password_login_02(
    page: Page,
    base_url: str,
    valid_credentials: dict[str, str],
) -> None:
    """LOGIN-02: an incorrect password keeps the user on login."""
    login_page = LoginPage(page)

    login_page.open(base_url)
    login_page.login(valid_credentials["username"], "xyz")

    expect(login_page.error_message).to_have_text(CREDENTIALS_MISMATCH_ERROR)
    expect(login_page.login_form).to_be_visible()
    expect(login_page.username_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.login_button).to_be_visible()
    expect(page).to_have_url(f"{base_url}/")
    expect(login_page.inventory_list).not_to_be_visible()
