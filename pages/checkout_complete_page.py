from playwright.sync_api import Download, Locator, Page


class CheckoutCompletePage:
    """Confirmation content and navigation after a completed checkout."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading: Locator = page.locator("[data-test='complete-header']")
        self.message: Locator = page.locator("[data-test='complete-text']")
        self.back_home_button: Locator = page.locator("[data-test='back-to-products']")
        self.generate_pdf_button: Locator = page.locator(
            "[data-test='generate-pdf-order']"
        )

    def back_home(self) -> None:
        self.back_home_button.click()

    def download_order_pdf(self) -> Download:
        with self.page.expect_download() as download_info:
            self.generate_pdf_button.click()
        return download_info.value
