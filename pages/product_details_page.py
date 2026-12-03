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
        self.back_button: Locator = page.get_by_role(
            "button", name="Back to products", exact=True
        )

    def back_to_products(self) -> None:
        self.back_button.click()
