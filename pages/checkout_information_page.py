from playwright.sync_api import Locator, Page


class CheckoutInformationPage:
    """Customer-information fields and actions for checkout step one."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.first_name_input: Locator = page.locator("[data-test='firstName']")
        self.last_name_input: Locator = page.locator("[data-test='lastName']")
        self.postal_code_input: Locator = page.locator("[data-test='postalCode']")
        self.error_message: Locator = page.locator("[data-test='error']")
        self.continue_button: Locator = page.locator("[data-test='continue']")
        self.cancel_button: Locator = page.locator("[data-test='cancel']")

    def submit_customer_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def cancel(self) -> None:
        self.cancel_button.click()
