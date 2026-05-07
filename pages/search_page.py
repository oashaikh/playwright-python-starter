"""Search dialog page object."""
from __future__ import annotations

from playwright.sync_api import Locator, Page, expect

from pages.base_page import BasePage


class SearchPage(BasePage):
    """The search overlay on playwright.dev."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.search_input: Locator = page.get_by_role("searchbox")
        self.results: Locator = page.locator("[class*='SearchResults']")

    def search_for(self, query: str) -> None:
        self.search_input.fill(query)

    def expect_results_visible(self) -> None:
        expect(self.results.first).to_be_visible(timeout=10_000)
