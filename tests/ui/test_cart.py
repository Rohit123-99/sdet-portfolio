import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetailsPage
from tests.ui.inventory_data import EXPECTED_PRODUCTS, ExpectedProduct


PRODUCTS_BY_NAME = {product.name: product for product in EXPECTED_PRODUCTS}
BACKPACK = PRODUCTS_BY_NAME["Sauce Labs Backpack"]
BIKE_LIGHT = PRODUCTS_BY_NAME["Sauce Labs Bike Light"]
ONESIE = PRODUCTS_BY_NAME["Sauce Labs Onesie"]


def assert_badge_count(cart_page: CartPage, expected_count: int) -> None:
    expect(cart_page.cart_badge).to_have_text(str(expected_count))


def assert_no_badge(cart_page: CartPage) -> None:
    expect(cart_page.cart_badge).not_to_be_visible()


def assert_cart_item(cart_page: CartPage, product: ExpectedProduct) -> None:
    item = cart_page.item(product.name)
    expect(item).to_have_count(1)
    expect(cart_page.item_name(item)).to_have_text(product.name)
    expect(cart_page.item_description(item)).to_have_text(product.description)
    expect(cart_page.item_price(item)).to_have_text(product.price)
    expect(cart_page.item_quantity(item)).to_have_text("1")


def assert_cart_contents(
    cart_page: CartPage,
    expected_products: tuple[ExpectedProduct, ...],
) -> None:
    expect(cart_page.cart_items).to_have_count(len(expected_products))
    for product in expected_products:
        assert_cart_item(cart_page, product)


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.smoke
def test_cart_01_add_one_product_from_inventory(authenticated_page: Page) -> None:
    """CART-01: one inventory product shows exact button, badge, and cart data."""
    inventory_page = InventoryPage(authenticated_page)
    cart_page = CartPage(authenticated_page)

    assert_no_badge(cart_page)
    inventory_page.add_product(BACKPACK.name)

    expect(inventory_page.remove_button(BACKPACK.name)).to_have_text("Remove")
    assert_badge_count(cart_page, 1)

    cart_page.open()
    assert_cart_contents(cart_page, (BACKPACK,))


@pytest.mark.ui
@pytest.mark.regression
def test_cart_02_add_multiple_distinct_products(authenticated_page: Page) -> None:
    """CART-02: multiple products retain exact data and quantity one."""
    inventory_page = InventoryPage(authenticated_page)
    cart_page = CartPage(authenticated_page)
    selected_products = (BACKPACK, BIKE_LIGHT, ONESIE)

    for product in selected_products:
        inventory_page.add_product(product.name)

    assert_badge_count(cart_page, len(selected_products))
    cart_page.open()
    assert_cart_contents(cart_page, selected_products)


@pytest.mark.ui
@pytest.mark.regression
def test_cart_03_remove_selected_product_from_inventory(
    authenticated_page: Page,
) -> None:
    """CART-03: inventory removal restores Add to cart and updates the cart."""
    inventory_page = InventoryPage(authenticated_page)
    cart_page = CartPage(authenticated_page)

    inventory_page.add_product(BACKPACK.name)
    inventory_page.add_product(BIKE_LIGHT.name)
    inventory_page.remove_product(BACKPACK.name)

    expect(inventory_page.add_button(BACKPACK.name)).to_have_text("Add to cart")
    assert_badge_count(cart_page, 1)

    cart_page.open()
    expect(cart_page.item(BACKPACK.name)).to_have_count(0)
    assert_cart_contents(cart_page, (BIKE_LIGHT,))


@pytest.mark.ui
@pytest.mark.regression
def test_cart_04_remove_one_of_multiple_products_from_cart(
    authenticated_page: Page,
) -> None:
    """CART-04: cart removal keeps only the expected remaining products."""
    inventory_page = InventoryPage(authenticated_page)
    cart_page = CartPage(authenticated_page)
    selected_products = (BACKPACK, BIKE_LIGHT, ONESIE)

    for product in selected_products:
        inventory_page.add_product(product.name)
    cart_page.open()

    cart_page.remove_product(BIKE_LIGHT.name)

    expect(cart_page.item(BIKE_LIGHT.name)).to_have_count(0)
    assert_badge_count(cart_page, 2)
    assert_cart_contents(cart_page, (BACKPACK, ONESIE))


@pytest.mark.ui
@pytest.mark.regression
def test_cart_05_remove_final_product_from_cart(authenticated_page: Page) -> None:
    """CART-05: removing the final item clears badge/rows and resets inventory."""
    inventory_page = InventoryPage(authenticated_page)
    cart_page = CartPage(authenticated_page)

    inventory_page.add_product(BACKPACK.name)
    cart_page.open()
    cart_page.remove_product(BACKPACK.name)

    expect(cart_page.cart_items).to_have_count(0)
    assert_no_badge(cart_page)

    cart_page.continue_shopping()
    expect(inventory_page.add_button(BACKPACK.name)).to_have_text("Add to cart")


@pytest.mark.ui
@pytest.mark.regression
def test_cart_06_add_and_remove_from_product_details(authenticated_page: Page) -> None:
    """CART-06: detail-page add/remove state stays synchronized with the cart."""
    inventory_page = InventoryPage(authenticated_page)
    details_page = ProductDetailsPage(authenticated_page)
    cart_page = CartPage(authenticated_page)

    inventory_page.open_product_by_name(BACKPACK.name)
    details_page.add_to_cart()

    expect(details_page.remove_button).to_have_text("Remove")
    assert_badge_count(cart_page, 1)
    cart_page.open()
    assert_cart_contents(cart_page, (BACKPACK,))

    cart_page.continue_shopping()
    inventory_page.open_product_by_name(BACKPACK.name)
    details_page.remove_from_cart()

    expect(details_page.add_to_cart_button).to_have_text("Add to cart")
    assert_no_badge(cart_page)
    cart_page.open()
    expect(cart_page.cart_items).to_have_count(0)
    expect(cart_page.item(BACKPACK.name)).to_have_count(0)


@pytest.mark.ui
@pytest.mark.regression
def test_cart_07_items_persist_through_navigation(authenticated_page: Page) -> None:
    """CART-07: selected items persist through details, cart, and Continue Shopping."""
    inventory_page = InventoryPage(authenticated_page)
    details_page = ProductDetailsPage(authenticated_page)
    cart_page = CartPage(authenticated_page)
    selected_products = (BACKPACK, BIKE_LIGHT)

    for product in selected_products:
        inventory_page.add_product(product.name)

    inventory_page.open_product_by_name(BACKPACK.name)
    expect(details_page.remove_button).to_have_text("Remove")
    assert_badge_count(cart_page, 2)

    cart_page.open()
    assert_cart_contents(cart_page, selected_products)

    cart_page.continue_shopping()
    assert_badge_count(cart_page, 2)
    expect(inventory_page.remove_button(BACKPACK.name)).to_be_visible()
    expect(inventory_page.remove_button(BIKE_LIGHT.name)).to_be_visible()

    cart_page.open()
    assert_cart_contents(cart_page, selected_products)


@pytest.mark.ui
@pytest.mark.regression
def test_cart_08_items_persist_after_same_context_reload(
    authenticated_page: Page,
) -> None:
    """CART-08: cart data persists after reloading within the same context."""
    inventory_page = InventoryPage(authenticated_page)
    cart_page = CartPage(authenticated_page)
    selected_products = (BACKPACK, ONESIE)

    for product in selected_products:
        inventory_page.add_product(product.name)
    cart_page.open()
    assert_cart_contents(cart_page, selected_products)

    cart_page.reload()

    assert_badge_count(cart_page, len(selected_products))
    assert_cart_contents(cart_page, selected_products)
