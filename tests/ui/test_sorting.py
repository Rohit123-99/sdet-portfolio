from decimal import Decimal

import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from tests.ui.inventory_data import EXPECTED_PRODUCTS


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    ("option_value", "sort_field", "reverse"),
    [
        pytest.param("az", "name", False, id="SORT-01-name-a-to-z"),
        pytest.param("za", "name", True, id="SORT-02-name-z-to-a"),
        pytest.param("lohi", "price", False, id="SORT-03-price-low-to-high"),
        pytest.param("hilo", "price", True, id="SORT-04-price-high-to-low"),
    ],
)
def test_inventory_products_can_be_sorted(
    state_authenticated_page: Page,
    option_value: str,
    sort_field: str,
    reverse: bool,
) -> None:
    """SORT-01 through SORT-04: all products follow the selected ordering."""
    inventory_page = InventoryPage(state_authenticated_page)

    if sort_field == "name":
        expected_values = [
            product.name
            for product in sorted(
                EXPECTED_PRODUCTS,
                key=lambda product: product.name,
                reverse=reverse,
            )
        ]
        displayed_values = inventory_page.product_names
    else:
        expected_values = [
            product.price
            for product in sorted(
                EXPECTED_PRODUCTS,
                key=lambda product: Decimal(product.price.removeprefix("$")),
                reverse=reverse,
            )
        ]
        displayed_values = inventory_page.product_prices

    inventory_page.select_sort_option(option_value)

    expect(inventory_page.sort_dropdown).to_have_value(option_value)
    expect(displayed_values).to_have_count(len(expected_values))
    expect(displayed_values).to_have_text(expected_values)
