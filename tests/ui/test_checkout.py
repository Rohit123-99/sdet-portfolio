from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_information_page import CheckoutInformationPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.inventory_page import InventoryPage
from tests.ui.inventory_data import EXPECTED_PRODUCTS, ExpectedProduct


TAX_RATE = Decimal("0.08")
CENT = Decimal("0.01")
PRODUCTS_BY_NAME = {product.name: product for product in EXPECTED_PRODUCTS}
BACKPACK = PRODUCTS_BY_NAME["Sauce Labs Backpack"]
BIKE_LIGHT = PRODUCTS_BY_NAME["Sauce Labs Bike Light"]
ONESIE = PRODUCTS_BY_NAME["Sauce Labs Onesie"]


@dataclass(frozen=True)
class CustomerData:
    first_name: str
    last_name: str
    postal_code: str


FICTIONAL_CUSTOMER = CustomerData(
    first_name="Avery",
    last_name="Tester",
    postal_code="10001",
)


def begin_checkout(
    page: Page,
    products: tuple[ExpectedProduct, ...],
) -> CheckoutInformationPage:
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    for product in products:
        inventory_page.add_product(product.name)
    cart_page.open()
    cart_page.checkout()
    return CheckoutInformationPage(page)


def submit_valid_customer(information_page: CheckoutInformationPage) -> None:
    information_page.submit_customer_information(
        FICTIONAL_CUSTOMER.first_name,
        FICTIONAL_CUSTOMER.last_name,
        FICTIONAL_CUSTOMER.postal_code,
    )


def assert_cart_contents(
    cart_page: CartPage,
    expected_products: tuple[ExpectedProduct, ...],
) -> None:
    expect(cart_page.cart_items).to_have_count(len(expected_products))
    for product in expected_products:
        item = cart_page.item(product.name)
        expect(item).to_have_count(1)
        expect(cart_page.item_name(item)).to_have_text(product.name)
        expect(cart_page.item_description(item)).to_have_text(product.description)
        expect(cart_page.item_price(item)).to_have_text(product.price)
        expect(cart_page.item_quantity(item)).to_have_text("1")


def assert_overview_contents(
    overview_page: CheckoutOverviewPage,
    expected_products: tuple[ExpectedProduct, ...],
) -> None:
    expect(overview_page.order_items).to_have_count(len(expected_products))
    for product in expected_products:
        item = overview_page.item(product.name)
        expect(item).to_have_count(1)
        expect(overview_page.item_name(item)).to_have_text(product.name)
        expect(overview_page.item_description(item)).to_have_text(product.description)
        expect(overview_page.item_price(item)).to_have_text(product.price)
        expect(overview_page.item_quantity(item)).to_have_text("1")


def product_price(product: ExpectedProduct) -> Decimal:
    return Decimal(product.price.removeprefix("$"))


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    ("customer", "expected_error"),
    [
        pytest.param(
            CustomerData("", "", ""),
            "Error: First Name is required",
            id="CHECKOUT-01-all-fields-empty",
        ),
        pytest.param(
            CustomerData(
                "", FICTIONAL_CUSTOMER.last_name, FICTIONAL_CUSTOMER.postal_code
            ),
            "Error: First Name is required",
            id="CHECKOUT-02-first-name-empty",
        ),
        pytest.param(
            CustomerData(
                FICTIONAL_CUSTOMER.first_name, "", FICTIONAL_CUSTOMER.postal_code
            ),
            "Error: Last Name is required",
            id="CHECKOUT-03-last-name-empty",
        ),
        pytest.param(
            CustomerData(
                FICTIONAL_CUSTOMER.first_name, FICTIONAL_CUSTOMER.last_name, ""
            ),
            "Error: Postal Code is required",
            id="CHECKOUT-04-postal-code-empty",
        ),
    ],
)
def test_checkout_required_field_validation(
    authenticated_page: Page,
    base_url: str,
    customer: CustomerData,
    expected_error: str,
) -> None:
    """CHECKOUT-01 through CHECKOUT-04: invalid data stays on step one."""
    information_page = begin_checkout(authenticated_page, (BACKPACK,))

    information_page.submit_customer_information(
        customer.first_name,
        customer.last_name,
        customer.postal_code,
    )

    expect(information_page.error_message).to_be_visible()
    expect(information_page.error_message).to_have_text(expected_error)
    expect(authenticated_page).to_have_url(f"{base_url}/checkout-step-one.html")
    expect(information_page.first_name_input).to_be_visible()
    expect(information_page.continue_button).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_checkout_05_cancel_from_customer_information(
    authenticated_page: Page,
    base_url: str,
) -> None:
    """CHECKOUT-05: information cancel returns to cart with items retained."""
    selected_products = (BACKPACK, BIKE_LIGHT)
    information_page = begin_checkout(authenticated_page, selected_products)
    cart_page = CartPage(authenticated_page)

    information_page.cancel()

    expect(authenticated_page).to_have_url(f"{base_url}/cart.html")
    expect(cart_page.cart_badge).to_have_text("2")
    assert_cart_contents(cart_page, selected_products)


@pytest.mark.ui
@pytest.mark.regression
def test_checkout_06_cancel_from_overview(
    authenticated_page: Page,
    base_url: str,
) -> None:
    """CHECKOUT-06: overview cancel returns to inventory with cart retained."""
    selected_products = (BACKPACK, BIKE_LIGHT)
    information_page = begin_checkout(authenticated_page, selected_products)
    submit_valid_customer(information_page)
    expect(authenticated_page).to_have_url(f"{base_url}/checkout-step-two.html")
    overview_page = CheckoutOverviewPage(authenticated_page)
    cart_page = CartPage(authenticated_page)

    overview_page.cancel()

    expect(authenticated_page).to_have_url(f"{base_url}/inventory.html")
    expect(cart_page.cart_badge).to_have_text("2")
    cart_page.open()
    assert_cart_contents(cart_page, selected_products)


@pytest.mark.ui
@pytest.mark.regression
def test_checkout_07_review_multiple_product_order(
    authenticated_page: Page,
    base_url: str,
) -> None:
    """CHECKOUT-07: overview shows exact products and calculated totals."""
    selected_products = (BACKPACK, BIKE_LIGHT, ONESIE)
    information_page = begin_checkout(authenticated_page, selected_products)
    submit_valid_customer(information_page)
    expect(authenticated_page).to_have_url(f"{base_url}/checkout-step-two.html")
    overview_page = CheckoutOverviewPage(authenticated_page)

    expected_subtotal = sum(
        (product_price(product) for product in selected_products),
        Decimal("0.00"),
    )
    expected_tax = (expected_subtotal * TAX_RATE).quantize(
        CENT,
        rounding=ROUND_HALF_UP,
    )
    expected_total = expected_subtotal + expected_tax

    assert_overview_contents(overview_page, selected_products)
    expect(overview_page.subtotal_label).to_have_text(
        f"Item total: ${expected_subtotal:.2f}"
    )
    expect(overview_page.tax_label).to_have_text(f"Tax: ${expected_tax:.2f}")
    expect(overview_page.total_label).to_have_text(f"Total: ${expected_total:.2f}")


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.smoke
def test_checkout_08_complete_purchase_and_return_home(
    authenticated_page: Page,
    base_url: str,
) -> None:
    """CHECKOUT-08: completion clears cart and Back Home resets inventory."""
    selected_products = (BACKPACK, BIKE_LIGHT)
    information_page = begin_checkout(authenticated_page, selected_products)
    submit_valid_customer(information_page)
    expect(authenticated_page).to_have_url(f"{base_url}/checkout-step-two.html")
    overview_page = CheckoutOverviewPage(authenticated_page)
    complete_page = CheckoutCompletePage(authenticated_page)
    cart_page = CartPage(authenticated_page)
    inventory_page = InventoryPage(authenticated_page)

    overview_page.finish()

    expect(authenticated_page).to_have_url(f"{base_url}/checkout-complete.html")
    expect(complete_page.heading).to_have_text("Thank you for your order!")
    expect(complete_page.message).to_have_text(
        "Your order has been dispatched, and will arrive just as fast as the pony "
        "can get there!"
    )
    expect(cart_page.cart_badge).not_to_be_visible()

    complete_page.back_home()

    expect(authenticated_page).to_have_url(f"{base_url}/inventory.html")
    expect(cart_page.cart_badge).not_to_be_visible()
    for product in selected_products:
        expect(inventory_page.add_button(product.name)).to_have_text("Add to cart")

    cart_page.open()
    expect(cart_page.cart_items).to_have_count(0)
    expect(cart_page.cart_badge).not_to_be_visible()
