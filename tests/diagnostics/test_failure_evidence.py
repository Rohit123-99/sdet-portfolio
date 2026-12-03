import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


pytestmark = [pytest.mark.ui, pytest.mark.artifact_demo]


def test_artifact_demo_01_ordinary_page_failure(
    page: Page,
    base_url: str,
) -> None:
    """Intentional failure proving artifacts for pytest-playwright's page."""
    login_page = LoginPage(page)
    login_page.open(base_url)
    expect(login_page.login_button).to_be_visible()

    expect(page).to_have_title("Intentional artifact demo title")


def test_artifact_demo_02_state_backed_page_failure(
    state_authenticated_page: Page,
) -> None:
    """Intentional failure proving artifacts for a managed new_context page."""
    inventory_page = InventoryPage(state_authenticated_page)
    expect(inventory_page.inventory_list).to_be_visible()

    expect(inventory_page.inventory_list).to_contain_text(
        "Intentional artifact demo product"
    )
