"""Fixtures and markers for the Sauce Demo login and session tests."""

import os
from types import SimpleNamespace

import pytest
from playwright.sync_api import Page

from config.settings import BASE_URL, CREDENTIALS
from pages.sauce_login_page import SauceLoginPage

MARKERS = ("smoke", "positive", "negative", "edge", "session", "security")


def pytest_configure(config):
    for marker in MARKERS:
        config.addinivalue_line("markers", f"{marker}: {marker} scenarios")


@pytest.fixture(scope="session")
def creds() -> SimpleNamespace:
    return SimpleNamespace(
        **{
            key: os.environ.get(variable) or default
            for key, (variable, default) in CREDENTIALS.items()
        }
    )


@pytest.fixture(scope="session")
def app_url(base_url) -> str:
    """Use --base-url / BASE_URL when set."""
    return (base_url or BASE_URL).rstrip("/")


@pytest.fixture
def login_page(page: Page, app_url: str) -> SauceLoginPage:
    """A login page that has not been opened yet, in a fresh context."""
    return SauceLoginPage(page, app_url)


@pytest.fixture
def logged_in(login_page: SauceLoginPage, creds) -> SauceLoginPage:
    """Logged in as the standard user, on the inventory page."""
    login_page.open()
    login_page.login(creds.standard, creds.password)
    login_page.expect_inventory()
    return login_page
