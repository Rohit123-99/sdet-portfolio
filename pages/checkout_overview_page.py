from playwright.sync_api import Locator, Page


class CheckoutOverviewPage:
    """Order rows, totals, and actions for checkout step two."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.order_items: Locator = page.locator("[data-test='inventory-item']")
        self.subtotal_label: Locator = page.locator("[data-test='subtotal-label']")
        self.tax_label: Locator = page.locator("[data-test='tax-label']")
        self.total_label: Locator = page.locator("[data-test='total-label']")
        self.cancel_button: Locator = page.locator("[data-test='cancel']")
        self.finish_button: Locator = page.locator("[data-test='finish']")

    def item(self, product_name: str) -> Locator:
        return self.order_items.filter(has_text=product_name)

    def item_name(self, item: Locator) -> Locator:
        return item.locator("[data-test='inventory-item-name']")

    def item_description(self, item: Locator) -> Locator:
        return item.locator("[data-test='inventory-item-desc']")

    def item_price(self, item: Locator) -> Locator:
        return item.locator("[data-test='inventory-item-price']")

    def item_quantity(self, item: Locator) -> Locator:
        return item.locator("[data-test='item-quantity']")

    def cancel(self) -> None:
        self.cancel_button.click()

    def finish(self) -> None:
        self.finish_button.click()
