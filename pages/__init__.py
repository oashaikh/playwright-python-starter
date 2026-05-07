"""Page objects encapsulate selectors and interactions for a single page."""
from pages.base_page import BasePage
from pages.home_page import HomePage
from pages.search_page import SearchPage

__all__ = ["BasePage", "HomePage", "SearchPage"]
