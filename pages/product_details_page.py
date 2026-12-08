from playwright.sync_api import Locator, Page

from utils.locator_loader import LocatorLoader


class ProductDetailsPage:
    """Locators and navigation actions for a SauceDemo product detail page."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.product: Locator = self._locators.get(page, "product")
        self.name: Locator = self._locators.get(page, "name")
        self.description: Locator = self._locators.get(page, "description")
        self.price: Locator = self._locators.get(page, "price")
        self.image: Locator = self._locators.get(self.product, "image")
        self.add_to_cart_button: Locator = self._locators.get(
            page, "add_to_cart_button"
        )
        self.remove_button: Locator = self._locators.get(page, "remove_button")
        self.back_button: Locator = self._locators.get(page, "back_button")

    def add_to_cart(self) -> None:
        self.add_to_cart_button.click()

    def remove_from_cart(self) -> None:
        self.remove_button.click()

    def back_to_products(self) -> None:
        self.back_button.click()
