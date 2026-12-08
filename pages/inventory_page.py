from playwright.sync_api import Locator, Page

from utils.locator_loader import LocatorLoader


class InventoryPage:
    """Locators and navigation actions for the SauceDemo inventory."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.inventory_list: Locator = self._locators.get(page, "inventory_list")
        self.product_cards: Locator = self._locators.get(page, "product_cards")
        self.product_names: Locator = self._locators.get(page, "product_names")
        self.product_prices: Locator = self._locators.get(page, "product_prices")
        self.sort_dropdown: Locator = self._locators.get(page, "sort_dropdown")

    def product_card(self, product_name: str) -> Locator:
        return self.product_cards.filter(has_text=product_name)

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/inventory.html")

    def product_name(self, card: Locator) -> Locator:
        return self._locators.get(card, "product_name")

    def product_description(self, card: Locator) -> Locator:
        return self._locators.get(card, "product_description")

    def product_price(self, card: Locator) -> Locator:
        return self._locators.get(card, "product_price")

    def product_image(self, card: Locator) -> Locator:
        return self._locators.get(card, "product_image")

    def product_action_button(self, card: Locator) -> Locator:
        return self._locators.get(card, "product_action_button")

    def add_button(self, product_name: str) -> Locator:
        return self._locators.get(self.product_card(product_name), "add_button")

    def remove_button(self, product_name: str) -> Locator:
        return self._locators.get(self.product_card(product_name), "remove_button")

    def add_product(self, product_name: str) -> None:
        self.add_button(product_name).click()

    def remove_product(self, product_name: str) -> None:
        self.remove_button(product_name).click()

    def open_product_by_name(self, product_name: str) -> None:
        self.product_name(self.product_card(product_name)).click()

    def open_product_by_image(self, product_name: str) -> None:
        self.product_image(self.product_card(product_name)).click()

    def select_sort_option(self, option_value: str) -> None:
        self.sort_dropdown.select_option(option_value)
