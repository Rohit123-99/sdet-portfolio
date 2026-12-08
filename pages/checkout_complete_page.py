from playwright.sync_api import Download, Locator, Page

from utils.locator_loader import LocatorLoader


class CheckoutCompletePage:
    """Confirmation content and navigation after a completed checkout."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.heading: Locator = self._locators.get(page, "heading")
        self.message: Locator = self._locators.get(page, "message")
        self.back_home_button: Locator = self._locators.get(page, "back_home_button")
        self.generate_pdf_button: Locator = self._locators.get(
            page, "generate_pdf_button"
        )

    def back_home(self) -> None:
        self.back_home_button.click()

    def download_order_pdf(self) -> Download:
        with self.page.expect_download() as download_info:
            self.generate_pdf_button.click()
        return download_info.value
