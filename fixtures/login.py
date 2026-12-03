import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def valid_credentials() -> dict[str, str]:
    """Credentials for SauceDemo's standard user."""
    return {
        "username": "standard_user",
        "password": "secret_sauce",
    }


@pytest.fixture
def authenticated_page(
    page: Page,
    base_url: str,
    valid_credentials: dict[str, str],
) -> Page:
    """Return a fresh page authenticated through the SauceDemo login form."""
    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(**valid_credentials)
    return page
