from playwright.sync_api import Locator, Page

from utils.locator_loader import LocatorLoader


class CheckoutOverviewPage:
    """Order rows, totals, and actions for checkout step two."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.order_items: Locator = self._locators.get(page, "order_items")
        self.subtotal_label: Locator = self._locators.get(page, "subtotal_label")
        self.tax_label: Locator = self._locators.get(page, "tax_label")
        self.total_label: Locator = self._locators.get(page, "total_label")
        self.cancel_button: Locator = self._locators.get(page, "cancel_button")
        self.finish_button: Locator = self._locators.get(page, "finish_button")

    def item(self, product_name: str) -> Locator:
        return self.order_items.filter(has_text=product_name)

    def item_name(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_name")

    def item_description(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_description")

    def item_price(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_price")

    def item_quantity(self, item: Locator) -> Locator:
        return self._locators.get(item, "item_quantity")

    def cancel(self) -> None:
        self.cancel_button.click()

    def finish(self) -> None:
        self.finish_button.click()
