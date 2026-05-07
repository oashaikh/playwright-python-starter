# playwright-python-starter

A drop-in Playwright + pytest scaffold built around the page-object model
that I find scales best on real test suites.

## What this repo does

- Wires up `pytest-playwright` with sane defaults: trace + video + screenshot
  retained only on failure (no junk on green runs), HTML report, JUnit XML.
- Sets up the page-object model in `pages/` so selectors aren't scattered
  through the test files.
- Reads `BASE_URL`, `HEADED`, `SLOW_MO` and credentials from a `.env` file.
- Includes UI tests, API tests (Playwright's `APIRequestContext`) and
  network-free local-content tests so you can verify the scaffold without
  hitting the public internet.
- CI matrix runs across Chromium, Firefox and WebKit.

## Project layout

- `pages/` - page objects, one per page. `BasePage` provides shared helpers.
- `fixtures/` - reusable session helpers (e.g. `auth.py` for storage_state).
- `tests/e2e/` - browser-driven tests.
- `tests/api/` - HTTP-only tests (no browser launch).
- `conftest.py` - top-level fixtures: `base_url`, page-object factories,
  browser launch overrides.
- `pytest.ini` - pytest config including trace/video retention policy.
- `.env.example` - copy to `.env` and fill in.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate          # or .venv\Scripts\activate on Windows
pip install -r requirements-dev.txt
playwright install                 # downloads browser binaries
cp .env.example .env               # edit if you want a different BASE_URL
pytest
```

Or with Docker (uses Microsoft's official Playwright image — no browser
download needed):

```bash
docker compose run --rm test
```

## Common commands

| Command | Description |
|---|---|
| `pytest` | Run everything. |
| `pytest -m smoke` | Smoke subset only. |
| `pytest --browser firefox` | Run against Firefox. |
| `pytest --headed` | Show the browser. |
| `pytest -n auto` | Run in parallel across CPUs. |
| `pytest --tracing on` | Always capture a trace (default: on failure only). |
| `PWDEBUG=1 pytest -s` | Step through with the Playwright Inspector. |
| `playwright codegen <url>` | Record a flow into source code. |

## Adding a new page object

1. Create `pages/my_page.py` extending `BasePage`.
2. Export it from `pages/__init__.py`.
3. Add a fixture in `conftest.py` so tests can request it directly:
   ```python
   @pytest.fixture
   def my_page(page: Page) -> MyPage:
       return MyPage(page)
   ```

## Authenticated tests

`fixtures/auth.py` shows the storage-state pattern: log in once at session
start, save cookies/localStorage to `.auth/state.json`, and have authenticated
tests reuse that file via `browser_context_args`. Replace `_perform_login`
with your real login flow.

## Switchee-style: why this layout

Page objects are the boring-but-correct answer when:
- Selectors change frequently and you don't want to grep-and-replace across
  20 test files.
- You have multiple suites (smoke, regression, release-gate) that re-use the
  same flows.
- You want test code to read like requirements ("user clicks Get Started"),
  not implementation ("user clicks `[data-test-id=get-started-link]`").

Skip page objects when you have a handful of throwaway scripts. The setup
overhead isn't worth it for fewer than ~10 tests.
