from playwright.sync_api import Locator, Page


class CartPage:
    """Cart navigation, item locators, and cart actions for SauceDemo."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_link: Locator = page.locator("[data-test='shopping-cart-link']")
        self.cart_badge: Locator = page.locator("[data-test='shopping-cart-badge']")
        self.cart_items: Locator = page.locator("[data-test='inventory-item']")
        self.continue_shopping_button: Locator = page.locator(
            "[data-test='continue-shopping']"
        )
        self.checkout_button: Locator = page.locator("[data-test='checkout']")

    def open(self) -> None:
        self.cart_link.click()

    def item(self, product_name: str) -> Locator:
        return self.cart_items.filter(has_text=product_name)

    def item_name(self, item: Locator) -> Locator:
        return item.locator("[data-test='inventory-item-name']")

    def item_description(self, item: Locator) -> Locator:
        return item.locator("[data-test='inventory-item-desc']")

    def item_price(self, item: Locator) -> Locator:
        return item.locator("[data-test='inventory-item-price']")

    def item_quantity(self, item: Locator) -> Locator:
        return item.locator("[data-test='item-quantity']")

    def remove_button(self, item: Locator) -> Locator:
        return item.locator("button[data-test^='remove-']")

    def remove_product(self, product_name: str) -> None:
        self.remove_button(self.item(product_name)).click()

    def continue_shopping(self) -> None:
        self.continue_shopping_button.click()

    def checkout(self) -> None:
        self.checkout_button.click()

    def reload(self) -> None:
        self.page.reload()
