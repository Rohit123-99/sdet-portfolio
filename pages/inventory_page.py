from playwright.sync_api import Locator, Page


class InventoryPage:
    """Locators and navigation actions for the SauceDemo inventory."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.inventory_list: Locator = page.locator("[data-test='inventory-list']")
        self.product_cards: Locator = page.locator("[data-test='inventory-item']")
        self.product_names: Locator = page.locator("[data-test='inventory-item-name']")
        self.product_prices: Locator = page.locator(
            "[data-test='inventory-item-price']"
        )
        self.sort_dropdown: Locator = page.locator(
            "[data-test='product-sort-container']"
        )

    def product_card(self, product_name: str) -> Locator:
        return self.product_cards.filter(has_text=product_name)

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/inventory.html")

    def product_name(self, card: Locator) -> Locator:
        return card.locator("[data-test='inventory-item-name']")

    def product_description(self, card: Locator) -> Locator:
        return card.locator("[data-test='inventory-item-desc']")

    def product_price(self, card: Locator) -> Locator:
        return card.locator("[data-test='inventory-item-price']")

    def product_image(self, card: Locator) -> Locator:
        return card.locator("img")

    def product_action_button(self, card: Locator) -> Locator:
        return card.locator("button")

    def add_button(self, product_name: str) -> Locator:
        return self.product_card(product_name).locator(
            "button[data-test^='add-to-cart-']"
        )

    def remove_button(self, product_name: str) -> Locator:
        return self.product_card(product_name).locator("button[data-test^='remove-']")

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
