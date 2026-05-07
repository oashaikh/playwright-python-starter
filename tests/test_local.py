"""Tests that don't need network — useful for verifying the scaffold itself."""
from __future__ import annotations

import pytest
from playwright.sync_api import Page


@pytest.mark.smoke
def test_data_url_loads(page: Page) -> None:
    page.set_content("<h1>hello</h1><p>world</p>")
    assert page.locator("h1").inner_text() == "hello"
    assert page.locator("p").inner_text() == "world"


@pytest.mark.smoke
def test_locator_query(page: Page) -> None:
    page.set_content("""
        <ul>
            <li>apple</li>
            <li>banana</li>
            <li>cherry</li>
        </ul>
    """)
    items = page.locator("li")
    assert items.count() == 3
    assert items.nth(1).inner_text() == "banana"
