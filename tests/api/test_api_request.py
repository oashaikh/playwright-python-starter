"""Demonstrates pure HTTP testing via Playwright's APIRequestContext.

This is fast and headless — no browser needed. Useful for backend smoke tests
that you want sharing fixtures with your UI suite.
"""
from __future__ import annotations

import pytest
from playwright.sync_api import APIRequestContext, Playwright


@pytest.fixture
def api(playwright: Playwright) -> APIRequestContext:
    request = playwright.request.new_context(
        base_url="https://httpbin.org",
        timeout=15_000,
    )
    yield request
    request.dispose()


@pytest.mark.smoke
def test_get_returns_200(api: APIRequestContext) -> None:
    response = api.get("/get")
    assert response.ok
    body = response.json()
    assert body["url"].endswith("/get")


@pytest.mark.smoke
def test_post_echoes_body(api: APIRequestContext) -> None:
    # `form=` sends application/x-www-form-urlencoded so httpbin echoes the
    # values under `form`. Use `data=` for raw JSON bodies (echoed under `json`).
    response = api.post("/post", form={"hello": "world"})
    assert response.ok
    assert response.json()["form"] == {"hello": "world"}
