import re
from dataclasses import dataclass

import pytest
from playwright.sync_api import Locator, Page, expect

from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetailsPage


@dataclass(frozen=True)
class ExpectedProduct:
    name: str
    description: str
    price: str
    image_asset: str


EXPECTED_PRODUCTS = (
    ExpectedProduct(
        name="Sauce Labs Backpack",
        description=(
            "carry.allTheThings() with the sleek, streamlined Sly Pack that "
            "melds uncompromising style with unequaled laptop and tablet protection."
        ),
        price="$29.99",
        image_asset="sauce-backpack-1200x1500",
    ),
    ExpectedProduct(
        name="Sauce Labs Bike Light",
        description=(
            "A red light isn't the desired state in testing but it sure helps when "
            "riding your bike at night. Water-resistant with 3 lighting modes, 1 "
            "AAA battery included."
        ),
        price="$9.99",
        image_asset="bike-light-1200x1500",
    ),
    ExpectedProduct(
        name="Sauce Labs Bolt T-Shirt",
        description=(
            "Get your testing superhero on with the Sauce Labs bolt T-shirt. From "
            "American Apparel, 100% ringspun combed cotton, heather gray with red bolt."
        ),
        price="$15.99",
        image_asset="bolt-shirt-1200x1500",
    ),
    ExpectedProduct(
        name="Sauce Labs Fleece Jacket",
        description=(
            "It's not every day that you come across a midweight quarter-zip fleece "
            "jacket capable of handling everything from a relaxing day outdoors to a "
            "busy day at the office."
        ),
        price="$49.99",
        image_asset="sauce-pullover-1200x1500",
    ),
    ExpectedProduct(
        name="Sauce Labs Onesie",
        description=(
            "Rib snap infant onesie for the junior automation engineer in development. "
            "Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom "
            "won't unravel."
        ),
        price="$7.99",
        image_asset="red-onesie-1200x1500",
    ),
    ExpectedProduct(
        name="Test.allTheThings() T-Shirt (Red)",
        description=(
            "This classic Sauce Labs t-shirt is perfect to wear when cozying up to your "
            "keyboard to automate a few tests. Super-soft and comfy ringspun combed "
            "cotton."
        ),
        price="$15.99",
        image_asset="red-tatt-1200x1500",
    ),
)


def assert_loaded_product_image(image: Locator, product: ExpectedProduct) -> None:
    expected_source = re.compile(rf"^/assets/{re.escape(product.image_asset)}-.*\.jpg$")
    expect(image).to_be_visible()
    expect(image).to_have_attribute("alt", product.name)
    expect(image).to_have_attribute("src", expected_source)
    expect(image).to_have_js_property("complete", True)
    assert image.evaluate("element => element.naturalWidth") > 0


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.smoke
def test_inventory_catalog_matches_expected_products(
    authenticated_page: Page,
    base_url: str,
) -> None:
    """INVENTORY-01: inventory has the explicit expected count and names."""
    inventory_page = InventoryPage(authenticated_page)
    expected_names = [product.name for product in EXPECTED_PRODUCTS]

    expect(authenticated_page).to_have_url(f"{base_url}/inventory.html")
    expect(inventory_page.inventory_list).to_be_visible()
    expect(inventory_page.product_cards).to_have_count(len(EXPECTED_PRODUCTS))
    expect(inventory_page.product_names).to_have_text(expected_names)


@pytest.mark.ui
@pytest.mark.regression
def test_inventory_cards_show_complete_product_information(
    authenticated_page: Page,
) -> None:
    """INVENTORY-02: every product card displays complete expected information."""
    inventory_page = InventoryPage(authenticated_page)

    for product in EXPECTED_PRODUCTS:
        card = inventory_page.product_card(product.name)
        expect(card).to_have_count(1)
        expect(inventory_page.product_name(card)).to_have_text(product.name)
        expect(inventory_page.product_description(card)).to_have_text(
            product.description
        )
        expect(inventory_page.product_price(card)).to_have_text(product.price)
        assert_loaded_product_image(inventory_page.product_image(card), product)
        expect(inventory_page.product_action_button(card)).to_be_visible()
        expect(inventory_page.product_action_button(card)).to_have_text("Add to cart")


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    ("product", "navigation"),
    [
        pytest.param(EXPECTED_PRODUCTS[0], "name", id="INVENTORY-03-name-link"),
        pytest.param(EXPECTED_PRODUCTS[1], "image", id="INVENTORY-04-image-link"),
    ],
)
def test_product_details_match_selected_product(
    authenticated_page: Page,
    base_url: str,
    product: ExpectedProduct,
    navigation: str,
) -> None:
    """Product details match the card opened through its name or image."""
    inventory_page = InventoryPage(authenticated_page)
    card = inventory_page.product_card(product.name)
    selected_image_source = inventory_page.product_image(card).get_attribute("src")

    if navigation == "name":
        inventory_page.open_product_by_name(product.name)
    else:
        inventory_page.open_product_by_image(product.name)

    details_page = ProductDetailsPage(authenticated_page)
    expect(authenticated_page).to_have_url(
        re.compile(rf"^{re.escape(base_url)}/inventory-item\.html\?id=\d+$")
    )
    expect(details_page.name).to_have_text(product.name)
    expect(details_page.description).to_have_text(product.description)
    expect(details_page.price).to_have_text(product.price)
    assert_loaded_product_image(details_page.image, product)
    expect(details_page.image).to_have_attribute("src", selected_image_source or "")

    details_page.back_to_products()

    expect(authenticated_page).to_have_url(f"{base_url}/inventory.html")
    expect(inventory_page.inventory_list).to_be_visible()
