"""Home page object — example targeting playwright.dev."""
from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "/"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.get_started_link: Locator = page.get_by_role("link", name="Get started")
        self.search_button: Locator = page.get_by_role("button", name="Search")

    def click_get_started(self) -> None:
        self.get_started_link.click()

    def expect_loaded(self) -> None:
        expect(self.get_started_link).to_be_visible()

    def open_search(self) -> None:
        self.search_button.click()
