"""Authentication helpers — placeholder pattern for storage_state reuse.

The pattern: log in once at session start, save cookies/localStorage to
`.auth/state.json`, and have authenticated tests reuse that state instead of
logging in every time. Replace `_perform_login` with your real login flow.
"""
from __future__ import annotations

import os
from pathlib import Path

from playwright.sync_api import BrowserContext, Page

AUTH_DIR = Path(".auth")
STATE_FILE = AUTH_DIR / "state.json"


def _perform_login(page: Page, base_url: str) -> None:
    """Replace this with your application's login flow."""
    email = os.environ.get("TEST_USER_EMAIL", "")
    password = os.environ.get("TEST_USER_PASSWORD", "")
    if not (email and password):
        raise RuntimeError("Set TEST_USER_EMAIL and TEST_USER_PASSWORD in env or .env")
    page.goto(f"{base_url}/login")
    page.get_by_label("Email").fill(email)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Sign in").click()
    page.wait_for_url(f"{base_url}/")


def ensure_logged_in(context: BrowserContext, base_url: str) -> Path:
    """Create or refresh the session state file. Returns the path to use."""
    AUTH_DIR.mkdir(exist_ok=True)
    page = context.new_page()
    _perform_login(page, base_url)
    context.storage_state(path=str(STATE_FILE))
    page.close()
    return STATE_FILE
