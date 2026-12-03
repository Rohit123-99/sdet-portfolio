import re
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_information_page import CheckoutInformationPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.inventory_page import InventoryPage
from tests.ui.inventory_data import EXPECTED_PRODUCTS, ExpectedProduct
from utils.pdf_receipt import extract_pdf_text, normalize_pdf_text


TAX_RATE = Decimal("0.08")
CENT = Decimal("0.01")
NATIVE_FILENAME = re.compile(
    r"^swag-labs-order-\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}\.pdf$"
)
PRODUCTS_BY_NAME = {product.name: product for product in EXPECTED_PRODUCTS}
BACKPACK = PRODUCTS_BY_NAME["Sauce Labs Backpack"]
BIKE_LIGHT = PRODUCTS_BY_NAME["Sauce Labs Bike Light"]
ONESIE = PRODUCTS_BY_NAME["Sauce Labs Onesie"]


@dataclass(frozen=True)
class ReceiptCustomer:
    first_name: str
    last_name: str
    postal_code: str


FICTIONAL_RECEIPT_CUSTOMER = ReceiptCustomer(
    first_name="Morgan",
    last_name="Sample",
    postal_code="90210",
)


def product_price(product: ExpectedProduct) -> Decimal:
    return Decimal(product.price.removeprefix("$"))


def complete_order(
    page: Page,
    base_url: str,
    products: tuple[ExpectedProduct, ...],
) -> None:
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    for product in products:
        inventory_page.add_product(product.name)
    cart_page.open()
    cart_page.checkout()

    information_page = CheckoutInformationPage(page)
    information_page.submit_customer_information(
        FICTIONAL_RECEIPT_CUSTOMER.first_name,
        FICTIONAL_RECEIPT_CUSTOMER.last_name,
        FICTIONAL_RECEIPT_CUSTOMER.postal_code,
    )
    expect(page).to_have_url(f"{base_url}/checkout-step-two.html")
    CheckoutOverviewPage(page).finish()
    expect(page).to_have_url(f"{base_url}/checkout-complete.html")


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    "selected_products",
    [
        pytest.param((BACKPACK,), id="PDF-01-single-product-receipt"),
        pytest.param(
            (BACKPACK, BIKE_LIGHT, ONESIE),
            id="PDF-02-multiple-product-receipt",
        ),
    ],
)
def test_native_pdf_receipt_contains_expected_order_information(
    authenticated_page: Page,
    base_url: str,
    tmp_path: Path,
    selected_products: tuple[ExpectedProduct, ...],
) -> None:
    """PDF-01/PDF-02: native receipt download contains calculated order data."""
    complete_order(authenticated_page, base_url, selected_products)
    complete_page = CheckoutCompletePage(authenticated_page)
    expect(complete_page.generate_pdf_button).to_be_visible()

    download = complete_page.download_order_pdf()
    assert download.failure() is None
    assert NATIVE_FILENAME.fullmatch(download.suggested_filename)

    receipt_path = tmp_path / download.suggested_filename
    download.save_as(receipt_path)

    assert receipt_path.is_file()
    assert receipt_path.stat().st_size > 0
    assert receipt_path.read_bytes()[:5] == b"%PDF-"

    receipt_text = normalize_pdf_text(extract_pdf_text(receipt_path))
    expected_subtotal = sum(
        (product_price(product) for product in selected_products),
        Decimal("0.00"),
    )
    expected_tax = (expected_subtotal * TAX_RATE).quantize(
        CENT,
        rounding=ROUND_HALF_UP,
    )
    expected_total = expected_subtotal + expected_tax

    assert "Swag Labs Order Receipt" in receipt_text
    assert "ORDER DETAILS" in receipt_text
    assert "SHIP TO" in receipt_text
    assert (
        f"{FICTIONAL_RECEIPT_CUSTOMER.first_name} "
        f"{FICTIONAL_RECEIPT_CUSTOMER.last_name}"
    ) in receipt_text
    assert FICTIONAL_RECEIPT_CUSTOMER.postal_code in receipt_text
    assert "ITEMS DESCRIPTION PRICE" in receipt_text
    for product in selected_products:
        product_line = f"{product.name} {product.price}"
        assert receipt_text.count(product_line) == 1

    assert f"Item total ${expected_subtotal:.2f}" in receipt_text
    assert f"Tax ${expected_tax:.2f}" in receipt_text
    assert f"Total ${expected_total:.2f}" in receipt_text
    assert "Thank you for your order!" in receipt_text
