.DEFAULT_GOAL := help
PYTHON ?= python

.PHONY: help install browsers test test-smoke test-headed test-debug test-parallel report clean

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?##' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}; {printf "  %-14s %s\n", $$1, $$2}'

install:  ## Install dev deps
	$(PYTHON) -m pip install -r requirements-dev.txt

browsers:  ## Install Playwright browser binaries
	$(PYTHON) -m playwright install --with-deps

test:  ## Run all tests
	pytest

test-smoke:  ## Smoke subset only
	pytest -m smoke

test-headed:  ## Run headed (visible browser)
	HEADED=1 pytest

test-debug:  ## Run with PWDEBUG inspector
	PWDEBUG=1 pytest -s

test-parallel:  ## Run across N workers
	pytest -n auto

report:  ## Open the latest HTML report
	$(PYTHON) -m webbrowser report.html

clean:  ## Remove caches and reports
	rm -rf .pytest_cache test-results playwright-report report.html junit.xml
