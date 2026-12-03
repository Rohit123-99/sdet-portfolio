from collections.abc import Callable
from pathlib import Path

import pytest
from playwright.sync_api import BrowserContext, Page

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


NewContext = Callable[..., BrowserContext]
StateAuthenticatedPageFactory = Callable[[], Page]


@pytest.fixture
def generated_auth_state_path(
    new_context: NewContext,
    base_url: str,
    valid_credentials: dict[str, str],
    tmp_path: Path,
) -> Path:
    """Generate clean Playwright storage state through one successful UI login."""
    setup_context = new_context()
    setup_page = setup_context.new_page()
    login_page = LoginPage(setup_page)
    login_page.open(base_url)
    login_page.login(**valid_credentials)

    setup_page.wait_for_url(f"{base_url}/inventory.html")
    InventoryPage(setup_page).inventory_list.wait_for(state="visible")
    if CartPage(setup_page).cart_badge.count() != 0:
        raise RuntimeError("Authentication state must be generated with an empty cart")

    state_path = tmp_path / "playwright-auth-state.json"
    setup_context.storage_state(path=str(state_path))
    return state_path


@pytest.fixture
def state_authenticated_page_factory(
    new_context: NewContext,
    generated_auth_state_path: Path,
    base_url: str,
) -> StateAuthenticatedPageFactory:
    """Create isolated pages from the same clean generated authentication state."""

    def create_page() -> Page:
        context = new_context(storage_state=str(generated_auth_state_path))
        page = context.new_page()
        InventoryPage(page).open(base_url)
        return page

    return create_page


@pytest.fixture
def state_authenticated_page(
    state_authenticated_page_factory: StateAuthenticatedPageFactory,
) -> Page:
    """Provide a fresh page authenticated from generated Playwright state."""
    return state_authenticated_page_factory()
