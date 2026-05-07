"""Smoke tests against playwright.dev — replace with your app's URL/flows."""
from __future__ import annotations

import re

import pytest
from playwright.sync_api import expect

from pages import HomePage


@pytest.mark.smoke
def test_home_loads(home_page: HomePage) -> None:
    home_page.open()
    home_page.expect_loaded()


@pytest.mark.smoke
def test_title_contains_playwright(home_page: HomePage) -> None:
    home_page.open()
    expect(home_page.page).to_have_title(re.compile(r"Playwright", re.IGNORECASE))


@pytest.mark.regression
def test_get_started_navigates_to_docs(home_page: HomePage) -> None:
    home_page.open()
    home_page.click_get_started()
    expect(home_page.page).to_have_url(re.compile(r"(intro|docs)"))
