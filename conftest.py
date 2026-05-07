"""Top-level conftest — visible to every test.

`pytest-playwright` already provides `page`, `browser`, `context` fixtures.
We layer on:
  - base URL from env (.env or environment)
  - browser launch options (headed, slow_mo)
  - page-object factories
  - per-test base-url helper
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

# Make the repo root importable so `from pages...` works without `src/`.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from pages import HomePage, SearchPage  # noqa: E402

load_dotenv()


# --- Base URL --------------------------------------------------------------


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.environ.get("BASE_URL", "https://playwright.dev")


# --- Browser launch tweaks -------------------------------------------------


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args: dict[str, Any]) -> dict[str, Any]:
    """Override pytest-playwright's launch args from env."""
    headed = os.environ.get("HEADED", "0") in {"1", "true", "yes"}
    slow_mo_raw = os.environ.get("SLOW_MO", "")
    args = {**browser_type_launch_args, "headless": not headed}
    if slow_mo_raw.strip():
        args["slow_mo"] = int(slow_mo_raw)
    return args


@pytest.fixture(scope="session")
def browser_context_args(
    browser_context_args: dict[str, Any], base_url: str
) -> dict[str, Any]:
    return {
        **browser_context_args,
        "base_url": base_url,
        "viewport": {"width": 1280, "height": 800},
        "ignore_https_errors": True,
    }


# --- Page-object factories -------------------------------------------------


@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def search_page(page: Page) -> SearchPage:
    return SearchPage(page)
