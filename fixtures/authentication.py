from collections.abc import Callable
from pathlib import Path

import pytest
from _pytest.tmpdir import TempPathFactory
from playwright.sync_api import Browser, BrowserContext, Page

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


NewContext = Callable[..., BrowserContext]
StateAuthenticatedPageFactory = Callable[[], Page]
_AUTH_STATE_GENERATIONS: dict[tuple[str, str], int] = {}
_AUTH_STATE_PATHS: dict[tuple[str, str], Path] = {}


@pytest.fixture(scope="session")
def worker_auth_state_path(
    browser: Browser,
    browser_name: str,
    base_url: str,
    valid_credentials: dict[str, str],
    tmp_path_factory: TempPathFactory,
    worker_id: str,
) -> Path:
    """Generate one immutable clean auth state per pytest worker and browser."""
    generation_key = (worker_id, browser_name)
    cached_state_path = _AUTH_STATE_PATHS.get(generation_key)
    if cached_state_path is not None and cached_state_path.is_file():
        return cached_state_path

    generation_count = _AUTH_STATE_GENERATIONS.get(generation_key, 0) + 1
    _AUTH_STATE_GENERATIONS[generation_key] = generation_count
    if generation_count != 1:
        raise RuntimeError(
            f"Authentication state regenerated for worker/browser {generation_key}"
        )

    state_directory = tmp_path_factory.mktemp(
        f"auth-{worker_id}-{browser_name}",
        numbered=True,
    )
    state_path = state_directory / "playwright-auth-state.json"
    setup_context = browser.new_context()
    try:
        setup_page = setup_context.new_page()
        login_page = LoginPage(setup_page)
        login_page.open(base_url)
        login_page.login(**valid_credentials)

        setup_page.wait_for_url(f"{base_url}/inventory.html")
        InventoryPage(setup_page).inventory_list.wait_for(state="visible")
        if CartPage(setup_page).cart_badge.count() != 0:
            raise RuntimeError(
                "Authentication state must be generated with an empty cart"
            )

        setup_context.storage_state(path=str(state_path))
    finally:
        setup_context.close()
    _AUTH_STATE_PATHS[generation_key] = state_path
    return state_path


@pytest.fixture
def state_authenticated_page_factory(
    new_context: NewContext,
    worker_auth_state_path: Path,
    base_url: str,
) -> StateAuthenticatedPageFactory:
    """Create isolated pages from the same clean generated authentication state."""

    def create_page() -> Page:
        context = new_context(storage_state=str(worker_auth_state_path))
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
