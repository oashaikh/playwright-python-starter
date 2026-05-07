"""Shared base class for page objects.

Page objects bundle selectors and interactions for one page so that selectors
live in one place. Tests describe *what* to do, page objects describe *how*.
"""
from __future__ import annotations

from playwright.sync_api import Page, expect


class BasePage:
    """All page objects inherit from this."""

    URL: str = "/"

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, path: str | None = None) -> None:
        self.page.goto(path or self.URL)

    def wait_until_loaded(self) -> None:
        self.page.wait_for_load_state("networkidle")

    def expect_title(self, contains: str) -> None:
        import re
        expect(self.page).to_have_title(re.compile(re.escape(contains), re.IGNORECASE))

    def screenshot(self, name: str) -> bytes:
        return self.page.screenshot(path=f"test-results/{name}.png", full_page=True)
