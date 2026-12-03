from playwright.sync_api import Locator, Page


class LoginPage:
    """Interactions and locators for the SauceDemo login flow."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_input: Locator = page.get_by_placeholder("Username")
        self.password_input: Locator = page.get_by_placeholder("Password")
        self.login_button: Locator = page.get_by_role(
            "button", name="Login", exact=True
        )
        self.login_form: Locator = page.locator(".login_wrapper")
        self.error_message: Locator = page.locator("[data-test='error']")
        self.inventory_list: Locator = page.locator(".inventory_list")
        self.inventory_items: Locator = page.locator(".inventory_item")

    def open(self, base_url: str) -> None:
        self.page.goto(base_url)

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
