import pytest
from playwright.sync_api import Page, expect

from fixtures.authentication import StateAuthenticatedPageFactory
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.navigation import NavigationMenu
from tests.ui.inventory_data import EXPECTED_PRODUCTS


BACKPACK = next(
    product for product in EXPECTED_PRODUCTS if product.name == "Sauce Labs Backpack"
)


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.smoke
def test_auth_01_logout_returns_to_login_form(
    authenticated_page: Page,
    base_url: str,
) -> None:
    """AUTH-01: logout returns to the visible login form."""
    navigation = NavigationMenu(authenticated_page)
    login_page = LoginPage(authenticated_page)

    navigation.logout()

    expect(authenticated_page).to_have_url(f"{base_url}/")
    expect(login_page.username_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.login_button).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_auth_02_logged_out_user_cannot_access_inventory(
    authenticated_page: Page,
    base_url: str,
) -> None:
    """AUTH-02: direct protected navigation after logout shows the observed error."""
    navigation = NavigationMenu(authenticated_page)
    inventory_page = InventoryPage(authenticated_page)
    login_page = LoginPage(authenticated_page)

    navigation.logout()
    inventory_page.open(base_url)

    expect(authenticated_page).to_have_url(f"{base_url}/")
    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_have_text(
        "Epic sadface: You can only access '/inventory.html' when you are logged in."
    )
    expect(login_page.username_input).to_be_visible()
    expect(login_page.login_button).to_be_visible()
    expect(inventory_page.inventory_list).not_to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_auth_03_storage_state_authenticates_new_context(
    state_authenticated_page: Page,
    base_url: str,
) -> None:
    """AUTH-03: generated state opens inventory without login in the new context."""
    inventory_page = InventoryPage(state_authenticated_page)
    login_page = LoginPage(state_authenticated_page)

    expect(state_authenticated_page).to_have_url(f"{base_url}/inventory.html")
    expect(inventory_page.inventory_list).to_be_visible()
    expect(inventory_page.product_cards).to_have_count(len(EXPECTED_PRODUCTS))
    expect(login_page.login_button).not_to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_auth_04_cart_is_isolated_between_state_contexts(
    state_authenticated_page_factory: StateAuthenticatedPageFactory,
) -> None:
    """AUTH-04: contexts from one clean state do not share later cart changes."""
    first_page = state_authenticated_page_factory()
    second_page = state_authenticated_page_factory()
    first_inventory = InventoryPage(first_page)
    second_inventory = InventoryPage(second_page)
    first_cart = CartPage(first_page)
    second_cart = CartPage(second_page)

    first_inventory.add_product(BACKPACK.name)

    expect(first_inventory.remove_button(BACKPACK.name)).to_have_text("Remove")
    expect(first_cart.cart_badge).to_have_text("1")
    expect(second_inventory.add_button(BACKPACK.name)).to_have_text("Add to cart")
    expect(second_cart.cart_badge).not_to_be_visible()

    second_cart.open()
    expect(second_cart.cart_items).to_have_count(0)
