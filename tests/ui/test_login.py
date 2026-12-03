import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


CREDENTIALS_MISMATCH_ERROR = (
    "Epic sadface: Username and password do not match any user in this service"
)
USERNAME_REQUIRED_ERROR = "Epic sadface: Username is required"
PASSWORD_REQUIRED_ERROR = "Epic sadface: Password is required"
LOCKED_OUT_ERROR = "Epic sadface: Sorry, this user has been locked out."


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.regression
def test_login_01_valid_credentials(
    page: Page,
    base_url: str,
    valid_credentials: dict[str, str],
) -> None:
    """LOGIN-01: valid credentials open the product inventory."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open(base_url)
    login_page.login(**valid_credentials)

    expect(page).to_have_url(f"{base_url}/inventory.html")
    expect(inventory_page.inventory_list).to_be_visible()
    expect(inventory_page.product_cards.first).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    ("username", "password", "expected_error"),
    [
        pytest.param(
            "standard_user",
            "xyz",
            CREDENTIALS_MISMATCH_ERROR,
            id="LOGIN-02",
            marks=pytest.mark.smoke,
        ),
        pytest.param("", "", USERNAME_REQUIRED_ERROR, id="LOGIN-03"),
        pytest.param(
            "standard_user",
            "",
            PASSWORD_REQUIRED_ERROR,
            id="LOGIN-04",
        ),
        pytest.param(
            "locked_out_user",
            "secret_sauce",
            LOCKED_OUT_ERROR,
            id="LOGIN-05",
        ),
        pytest.param(
            "unknown_user_123",
            "secret_sauce",
            CREDENTIALS_MISMATCH_ERROR,
            id="LOGIN-06",
        ),
        pytest.param(
            "",
            "secret_sauce",
            USERNAME_REQUIRED_ERROR,
            id="LOGIN-07",
        ),
    ],
)
def test_negative_login(
    page: Page,
    base_url: str,
    username: str,
    password: str,
    expected_error: str,
) -> None:
    """LOGIN-02 through LOGIN-07: invalid input keeps the user on login."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open(base_url)
    login_page.login(username, password)

    expect(login_page.error_message).to_have_text(expected_error)
    expect(login_page.login_form).to_be_visible()
    expect(login_page.username_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.login_button).to_be_visible()
    expect(page).to_have_url(f"{base_url}/")
    expect(inventory_page.inventory_list).not_to_be_visible()
