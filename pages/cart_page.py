from playwright.sync_api import Locator, Page

from utils.locator_loader import LocatorLoader


class CartPage:
    """Cart navigation, item locators, and cart actions for SauceDemo."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.cart_link: Locator = self._locators.get(page, "cart_link")
        self.cart_badge: Locator = self._locators.get(page, "cart_badge")
        self.cart_items: Locator = self._locators.get(page, "cart_items")
        self.continue_shopping_button: Locator = self._locators.get(
            page, "continue_shopping_button"
        )
        self.checkout_button: Locator = self._locators.get(page, "checkout_button")

    def open(self) -> None:
        self.cart_link.click()

    def item(self, product_name: str) -> Locator:
        return self.cart_items.filter(has_text=product_name)

    def item_name(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_name")

    def item_description(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_description")

    def item_price(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_price")

    def item_quantity(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_quantity")

    def remove_button(self, item: Locator) -> Locator:
        return self._locators.get(item, "remove_button")

    def remove_product(self, product_name: str) -> None:
        self.remove_button(self.item(product_name)).click()

    def continue_shopping(self) -> None:
        self.continue_shopping_button.click()

    def checkout(self) -> None:
        self.checkout_button.click()

    def reload(self) -> None:
        self.page.reload()
