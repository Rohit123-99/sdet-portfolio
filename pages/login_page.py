from playwright.sync_api import Locator, Page

from utils.locator_loader import LocatorLoader


class LoginPage:
    """Interactions and locators for the SauceDemo login flow."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.username_input: Locator = self._locators.get(page, "username_input")
        self.password_input: Locator = self._locators.get(page, "password_input")
        self.login_button: Locator = self._locators.get(page, "login_button")
        self.login_form: Locator = self._locators.get(page, "login_form")
        self.error_message: Locator = self._locators.get(page, "error_message")

    def open(self, base_url: str) -> None:
        self.page.goto(base_url)

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
