"""Sauce Demo logout and session scenarios (test-plan.md, section 5.5).

Every test gets a fresh browser context from the ``page`` fixture, which
avoids the stale route guard error kept in ``history.state``.
"""

import json
import time
from urllib.parse import urlsplit

import pytest
from playwright.sync_api import Page, expect

from pages.sauce_login_page import SESSION_COOKIE

PROTECTED_PATHS = [
    "/inventory.html",
    "/inventory-item.html?id=4",
    "/cart.html",
    "/checkout-step-one.html",
    "/checkout-step-two.html",
    "/checkout-complete.html",
]


def forge_session_cookie(page: Page, app_url: str, username: str) -> None:
    page.context.add_cookies(
        [
            {
                "name": SESSION_COOKIE,
                "value": username,
                "domain": urlsplit(app_url).hostname,
                "path": "/",
            }
        ]
    )


@pytest.mark.smoke
@pytest.mark.session
def test_logout(logged_in):
    """TC-SESSION-001: Logout."""
    logged_in.logout()

    expect(logged_in.username).to_have_value("")
    expect(logged_in.password).to_have_value("")
    expect(logged_in.get_error()).to_have_count(0)
    assert logged_in.session_cookie() is None


@pytest.mark.negative
@pytest.mark.session
@pytest.mark.security
def test_back_after_logout_blocked(page: Page, logged_in):
    """TC-SESSION-002: Browser Back after logout."""
    logged_in.logout()

    page.go_back()

    logged_in.expect_blocked("/inventory.html")


@pytest.mark.negative
@pytest.mark.session
def test_protected_page_after_logout(page: Page, logged_in):
    """TC-SESSION-003: Direct URL after logout."""
    logged_in.logout()

    page.goto(logged_in.inventory_url)

    logged_in.expect_blocked("/inventory.html")


@pytest.mark.negative
@pytest.mark.session
@pytest.mark.security
@pytest.mark.parametrize("path", PROTECTED_PATHS)
def test_protected_pages_require_login(
    page: Page, login_page, app_url, path
):
    """TC-SESSION-004: Protected pages without login.

    The first response is HTTP 404 before the client-side redirect, so only
    the final URL and message are asserted.
    """
    page.goto(f"{app_url}{path}")

    login_page.expect_blocked(urlsplit(path).path)


@pytest.mark.session
def test_session_persists_across_navigation(page: Page, logged_in):
    """TC-SESSION-005: Session survives reload and direct navigation."""
    # reload() behaviour was assumed in the plan, not observed.
    page.reload()
    logged_in.expect_inventory()

    logged_in.open()
    expect(logged_in.login_button).to_be_visible()
    expect(page).to_have_url(logged_in.login_url)

    page.goto(logged_in.inventory_url)
    logged_in.expect_inventory()


@pytest.mark.edge
@pytest.mark.session
def test_cleared_session_redirects_to_login(page: Page, logged_in):
    """TC-SESSION-006: Removed or expired session cookie."""
    page.context.clear_cookies()

    # Cart link locator inferred in the plan.
    page.locator('[data-test="shopping-cart-link"]').click()

    logged_in.expect_blocked("/cart.html")


@pytest.mark.edge
@pytest.mark.session
def test_session_cookie_attributes(logged_in):
    """TC-SESSION-007: Cookie attributes."""
    cookie = logged_in.session_cookie()

    assert cookie is not None
    assert cookie["path"] == "/"
    assert cookie["sameSite"] == "Lax"
    assert cookie["secure"] is False
    remaining = cookie["expires"] - time.time()
    assert 9 * 60 <= remaining <= 10 * 60, f"expires in {remaining:.1f} s"


@pytest.mark.edge
@pytest.mark.security
@pytest.mark.parametrize("account", ["unknown", "locked"])
def test_invalid_session_cookie_rejected(
    page: Page, login_page, app_url, creds, account
):
    """TC-SESSION-008: Forged cookie for an unknown or locked-out user."""
    username = "nobody" if account == "unknown" else creds.locked
    forge_session_cookie(page, app_url, username)

    page.goto(login_page.inventory_url)

    login_page.expect_blocked("/inventory.html")


@pytest.mark.security
@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason=(
        "Known defect: authentication is client-side only, so a forged "
        "session-username cookie for a valid user opens the inventory "
        "without a password."
    ),
)
def test_forged_session_cookie_is_rejected(
    page: Page, login_page, app_url, creds
):
    """TC-SESSION-009: Forged cookie for a valid user must be blocked."""
    forge_session_cookie(page, app_url, creds.standard)

    page.goto(login_page.inventory_url)

    login_page.expect_blocked("/inventory.html")


@pytest.mark.edge
@pytest.mark.session
def test_login_after_redirect_lands_on_inventory(
    page: Page, login_page, app_url, creds
):
    """TC-SESSION-010: No redirect back to the requested page."""
    page.goto(f"{app_url}/cart.html")
    login_page.expect_blocked("/cart.html")

    login_page.login(creds.standard, creds.password)

    expect(page).to_have_url(login_page.inventory_url)


@pytest.mark.edge
@pytest.mark.session
def test_cart_persists_after_relogin(page: Page, logged_in, creds):
    """TC-SESSION-011: Cart persists across logout."""
    # Cart badge locator inferred in the plan.
    badge = page.locator('[data-test="shopping-cart-badge"]')
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    expect(badge).to_have_text("1")

    logged_in.logout()
    logged_in.login(creds.standard, creds.password)
    logged_in.expect_inventory()

    expect(badge).to_have_text("1")
    stored = page.evaluate("() => localStorage.getItem('cart-contents')")
    assert stored is not None
    assert json.loads(stored) == [4]
