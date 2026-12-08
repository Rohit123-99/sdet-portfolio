from playwright.sync_api import Locator, Page

from utils.locator_loader import LocatorLoader


class NavigationMenu:
    """Shared SauceDemo navigation-menu controls."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self._locators = LocatorLoader(__file__)
        self.menu_button: Locator = self._locators.get(page, "menu_button")
        self.logout_link: Locator = self._locators.get(page, "logout_link")

    def logout(self) -> None:
        self.menu_button.click()
        self.logout_link.click()
