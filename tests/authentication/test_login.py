"""Sauce Demo login scenarios (test-plan.md, sections 5.1 to 5.4).

Several expectations were only "Observed (JS)" or "Assumed" during planning.
They are exercised here with real fill/click and are confirmed only by a run.
"""

import pytest
from playwright.sync_api import Page, expect

from pages.sauce_login_page import (
    LOCKED,
    MISMATCH,
    PASS_REQUIRED,
    USER_REQUIRED,
    protected_message,
)


@pytest.fixture
def on_login(login_page):
    login_page.open()
    return login_page


def assert_rejected_without_dialog(login_page, username, password):
    """Edge inputs: MISMATCH, stays on login, no JavaScript dialog."""
    dialogs = []

    def record(dialog):
        dialogs.append(dialog.message)
        dialog.dismiss()

    login_page.page.on("dialog", record)
    login_page.login(username, password)
    login_page.expect_stays_on_login(MISMATCH)
    assert dialogs == []


# 5.1 Page and positive login

@pytest.mark.positive
def test_login_page_renders(page: Page, on_login):
    """TC-LOGIN-001: Login page renders."""
    expect(page).to_have_title("Swag Labs")
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()
    password = page.get_by_role("textbox", name="Password")
    expect(password).to_be_visible()
    expect(password).to_have_attribute("type", "password")
    expect(on_login.login_button).to_be_visible()
    expect(on_login.username).to_have_value("")
    expect(on_login.password).to_have_value("")
    expect(page.get_by_role("alert")).to_have_count(0)
    expect(page.locator('[data-test="login-credentials"]')).to_be_visible()
    expect(page.locator('[data-test="login-password"]')).to_be_visible()


@pytest.mark.smoke
@pytest.mark.positive
def test_standard_user_login_success(page: Page, on_login, creds):
    """TC-LOGIN-002: Standard user logs in by click."""
    on_login.login(creds.standard, creds.password)

    on_login.expect_inventory()
    # Locator inferred in the plan, not executed during exploration.
    expect(page.locator('[data-test="title"]')).to_have_text("Products")
    cookie = on_login.session_cookie()
    assert cookie is not None
    assert cookie["value"] == creds.standard


@pytest.mark.positive
def test_login_with_enter_key(page: Page, on_login, creds):
    """TC-LOGIN-003: Submit with Enter key."""
    on_login.username.fill(creds.standard)
    on_login.password.fill(creds.password)
    on_login.password.press("Enter")

    expect(page).to_have_url(on_login.inventory_url)


@pytest.mark.positive
@pytest.mark.parametrize("account", ["problem", "error", "visual"])
def test_other_accounts_login_success(on_login, creds, account):
    """TC-LOGIN-004: Other valid accounts can log in."""
    username = getattr(creds, account)
    on_login.login(username, creds.password)

    on_login.expect_inventory()
    cookie = on_login.session_cookie()
    assert cookie is not None
    assert cookie["value"] == username


@pytest.mark.edge
def test_performance_glitch_user_login(on_login, creds):
    """TC-LOGIN-005: Slow account logs in."""
    on_login.login(creds.glitch, creds.password)

    on_login.expect_inventory(timeout=15_000)


@pytest.mark.positive
def test_login_keyboard_tab_order(page: Page, on_login):
    """TC-LOGIN-006: Keyboard tab order."""
    on_login.username.click()
    page.keyboard.press("Tab")
    expect(on_login.password).to_be_focused()
    page.keyboard.press("Tab")
    expect(on_login.login_button).to_be_focused()


# 5.2 Negative login

@pytest.mark.negative
def test_login_empty_fields(on_login):
    """TC-LOGIN-101: Both empty."""
    on_login.login("", "")
    on_login.expect_stays_on_login(USER_REQUIRED)


@pytest.mark.negative
def test_login_missing_password(on_login, creds):
    """TC-LOGIN-102: Password empty."""
    on_login.login(creds.standard, "")
    on_login.expect_stays_on_login(PASS_REQUIRED)


@pytest.mark.negative
def test_login_missing_username(on_login, creds):
    """TC-LOGIN-103: Username empty."""
    on_login.login("", creds.password)
    on_login.expect_stays_on_login(USER_REQUIRED)


@pytest.mark.negative
def test_login_wrong_password(on_login, creds):
    """TC-LOGIN-104: Wrong password."""
    on_login.login(creds.standard, "wrong")
    on_login.expect_stays_on_login(MISMATCH)


@pytest.mark.negative
def test_login_unknown_user(on_login, creds):
    """TC-LOGIN-105: Unknown user."""
    on_login.login("bad_user", creds.password)
    on_login.expect_stays_on_login(MISMATCH)


@pytest.mark.negative
def test_locked_out_user_cannot_login(on_login, creds):
    """TC-LOGIN-106: Locked-out user.

    The plan's "stays on login" includes "no session cookie" for this case,
    while its observations say the app writes one anyway. A failure on the
    cookie assertion is that application behaviour, not a script error.
    """
    on_login.login(creds.locked, creds.password)
    on_login.expect_stays_on_login(LOCKED)


@pytest.mark.negative
def test_locked_user_wrong_password(on_login, creds):
    """TC-LOGIN-108: Locked user, wrong password (lock not disclosed)."""
    on_login.login(creds.locked, "wrong")
    on_login.expect_stays_on_login(MISMATCH)


@pytest.mark.negative
@pytest.mark.security
def test_locked_out_user_has_no_access(page: Page, on_login, creds):
    """TC-LOGIN-107: Locked-out user gets no access."""
    on_login.login(creds.locked, creds.password)
    on_login.expect_login_error(LOCKED)

    page.goto(on_login.inventory_url)

    expect(page).to_have_url(on_login.login_url)
    expect(on_login.get_error()).to_have_text(
        protected_message("/inventory.html")
    )
    expect(on_login.inventory_items).to_have_count(0)


# 5.3 Edge cases

@pytest.mark.edge
@pytest.mark.negative
def test_username_is_case_sensitive(on_login, creds):
    """TC-LOGIN-201: Username is case-sensitive."""
    assert_rejected_without_dialog(
        on_login, creds.standard.upper(), creds.password
    )


@pytest.mark.edge
@pytest.mark.negative
def test_password_is_case_sensitive(on_login, creds):
    """TC-LOGIN-202: Password is case-sensitive."""
    assert_rejected_without_dialog(
        on_login, creds.standard, creds.password.upper()
    )


@pytest.mark.edge
@pytest.mark.negative
def test_username_leading_space_rejected(on_login, creds):
    """TC-LOGIN-203: Leading space in username."""
    assert_rejected_without_dialog(
        on_login, f" {creds.standard}", creds.password
    )


@pytest.mark.edge
@pytest.mark.negative
def test_username_trailing_space_rejected(on_login, creds):
    """TC-LOGIN-204: Trailing space in username."""
    assert_rejected_without_dialog(
        on_login, f"{creds.standard} ", creds.password
    )


@pytest.mark.edge
@pytest.mark.negative
def test_password_trailing_space_rejected(on_login, creds):
    """TC-LOGIN-205: Trailing space in password."""
    assert_rejected_without_dialog(
        on_login, creds.standard, f"{creds.password} "
    )


@pytest.mark.edge
@pytest.mark.negative
def test_whitespace_only_credentials(on_login):
    """TC-LOGIN-206: Whitespace-only fields are not treated as empty."""
    assert_rejected_without_dialog(on_login, "   ", "   ")


@pytest.mark.edge
@pytest.mark.negative
@pytest.mark.security
def test_sql_injection_rejected(on_login):
    """TC-LOGIN-207: SQL-injection string."""
    payload = "' OR '1'='1"
    assert_rejected_without_dialog(on_login, payload, payload)


@pytest.mark.edge
@pytest.mark.negative
@pytest.mark.security
def test_script_input_not_executed(on_login):
    """TC-LOGIN-208: Script string."""
    assert_rejected_without_dialog(on_login, "<script>alert(1)</script>", "x")


@pytest.mark.edge
@pytest.mark.negative
def test_very_long_input(on_login):
    """TC-LOGIN-209: 5000-character inputs are kept in full and rejected."""
    username, password = "a" * 5000, "b" * 5000
    on_login.username.fill(username)
    on_login.password.fill(password)
    expect(on_login.username).to_have_value(username)
    expect(on_login.password).to_have_value(password)

    assert_rejected_without_dialog(on_login, username, password)


@pytest.mark.edge
@pytest.mark.negative
def test_unicode_username(on_login, creds):
    """TC-LOGIN-210: Unicode username."""
    assert_rejected_without_dialog(on_login, "usér_ü_测试", creds.password)


# 5.4 Error banner behaviour

@pytest.mark.positive
def test_dismiss_login_error(page: Page, on_login):
    """TC-LOGIN-301: Dismiss error."""
    on_login.login_button.click()
    expect(on_login.get_error()).to_have_text(USER_REQUIRED)

    page.get_by_role("button", name="Dismiss error").click()

    expect(on_login.get_error()).to_have_count(0)
    expect(on_login.username).not_to_contain_class("error")
    expect(on_login.password).not_to_contain_class("error")
    expect(page.locator(".error_icon")).to_have_count(0)


@pytest.mark.negative
def test_error_highlights_inputs(page: Page, on_login):
    """TC-LOGIN-302: Error highlighting."""
    on_login.login_button.click()

    expect(on_login.username).to_contain_class("error")
    expect(on_login.password).to_contain_class("error")
    # The icons have no accessible alternative, so CSS is the only option.
    expect(page.locator(".error_icon")).to_have_count(2)


@pytest.mark.edge
def test_error_persists_while_typing(on_login):
    """TC-LOGIN-303: Typing does not clear the error."""
    on_login.login_button.click()
    expect(on_login.get_error()).to_have_text(USER_REQUIRED)

    on_login.username.press_sequentially("abc")

    expect(on_login.username).to_have_value("abc")
    expect(on_login.get_error()).to_have_text(USER_REQUIRED)


@pytest.mark.edge
def test_error_message_updates(on_login, creds):
    """TC-LOGIN-304: Error message updates on resubmit."""
    banner = on_login.get_error()

    on_login.login_button.click()
    expect(banner).to_have_count(1)
    expect(banner).to_have_text(USER_REQUIRED)

    on_login.username.fill(creds.standard)
    on_login.login_button.click()
    expect(banner).to_have_count(1)
    expect(banner).to_have_text(PASS_REQUIRED)

    on_login.password.fill("wrong")
    on_login.login_button.click()
    expect(banner).to_have_count(1)
    expect(banner).to_have_text(MISMATCH)


@pytest.mark.edge
def test_login_succeeds_after_failed_attempt(page: Page, on_login, creds):
    """TC-LOGIN-305: Successful login after a failure (flow assumed)."""
    on_login.login(creds.standard, "wrong")
    expect(on_login.get_error()).to_have_text(MISMATCH)

    on_login.login(creds.standard, creds.password)

    expect(page).to_have_url(on_login.inventory_url)
