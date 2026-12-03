from playwright.sync_api import Locator, Page, expect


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
