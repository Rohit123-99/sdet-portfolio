from playwright.sync_api import Locator, Page


class NavigationMenu:
    """Shared SauceDemo navigation-menu controls."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.menu_button: Locator = page.locator("#react-burger-menu-btn")
        self.logout_link: Locator = page.locator("[data-test='logout-sidebar-link']")

    def logout(self) -> None:
        self.menu_button.click()
        self.logout_link.click()
