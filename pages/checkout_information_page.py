from playwright.sync_api import Locator, Page, expect

from utils.locator_loader import LocatorLoader


class CheckoutInformationPage:
    """Customer-information fields and actions for checkout step one."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.first_name_input: Locator = self._locators.get(page, "first_name_input")
        self.last_name_input: Locator = self._locators.get(page, "last_name_input")
        self.postal_code_input: Locator = self._locators.get(page, "postal_code_input")
        self.error_message: Locator = self._locators.get(page, "error_message")
        self.continue_button: Locator = self._locators.get(page, "continue_button")
        self.cancel_button: Locator = self._locators.get(page, "cancel_button")

    def submit_customer_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        customer_fields = (
            (self.first_name_input, first_name),
            (self.last_name_input, last_name),
            (self.postal_code_input, postal_code),
        )
        for field, value in customer_fields:
            field.fill("")
            if value:
                field.press_sequentially(value)

        expect(self.first_name_input).to_have_value(first_name)
        expect(self.last_name_input).to_have_value(last_name)
        expect(self.postal_code_input).to_have_value(postal_code)
        self.continue_button.click()

    def cancel(self) -> None:
        self.cancel_button.click()
