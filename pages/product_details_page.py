from playwright.sync_api import Locator, Page


class ProductDetailsPage:
    """Locators and navigation actions for a SauceDemo product detail page."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.product: Locator = page.locator("[data-test='inventory-item']")
        self.name: Locator = page.locator("[data-test='inventory-item-name']")
        self.description: Locator = page.locator("[data-test='inventory-item-desc']")
        self.price: Locator = page.locator("[data-test='inventory-item-price']")
        self.image: Locator = self.product.locator("img")
        self.add_to_cart_button: Locator = page.locator("[data-test='add-to-cart']")
        self.remove_button: Locator = page.locator("[data-test='remove']")
        self.back_button: Locator = page.get_by_role(
            "button", name="Back to products", exact=True
        )

    def add_to_cart(self) -> None:
        self.add_to_cart_button.click()

    def remove_from_cart(self) -> None:
        self.remove_button.click()

    def back_to_products(self) -> None:
        self.back_button.click()
