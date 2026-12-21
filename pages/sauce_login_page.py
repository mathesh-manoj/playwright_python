"""Sauce Demo login helpers that extend the existing Login_page."""

from playwright.sync_api import Page, expect

from pages.login_page import Login_page

SESSION_COOKIE = "session-username"

USER_REQUIRED = "Epic sadface: Username is required"
PASS_REQUIRED = "Epic sadface: Password is required"
MISMATCH = (
    "Epic sadface: Username and password do not match any user in this service"
)
LOCKED = "Epic sadface: Sorry, this user has been locked out."


def protected_message(path: str) -> str:
    """Return the route guard error for a pathname."""
    return f"Epic sadface: You can only access '{path}' when you are logged in."


class SauceLoginPage(Login_page):
    """Login page, plus the logout and session checks the tests repeat."""

    def __init__(self, page: Page, app_url: str):
        super().__init__(page)
        self.login_url = f"{app_url}/"
        self.inventory_url = f"{app_url}/inventory.html"
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.get_by_role("button", name="Login")
        self.inventory_items = page.locator('[data-test="inventory-item"]')

    def open(self) -> None:
        self.navigation(self.login_url)

    def logout(self) -> None:
        self.page.get_by_role("button", name="Open Menu").click()
        self.page.get_by_role("button", name="Logout").click()
        expect(self.page).to_have_url(self.login_url)
        expect(self.login_button).to_be_visible()

    def session_cookie(self):
        """Return the session cookie dict, or None when it does not exist."""
        return next(
            (
                cookie
                for cookie in self.page.context.cookies()
                if cookie["name"] == SESSION_COOKIE
            ),
            None,
        )

    def expect_inventory(self, timeout=None) -> None:
        expect(self.page).to_have_url(self.inventory_url, timeout=timeout)
        expect(self.inventory_items).to_have_count(6, timeout=timeout)

    def expect_login_error(self, message: str) -> None:
        """Expect the error banner on the login page."""
        expect(self.get_error()).to_have_text(message)
        expect(self.page).to_have_url(self.login_url)
        expect(self.login_button).to_be_visible()

    def expect_stays_on_login(self, message: str) -> None:
        """Plan's "stays on login": error shown and no session cookie."""
        self.expect_login_error(message)
        assert self.session_cookie() is None, (
            f"unexpected {SESSION_COOKIE} cookie after a refused login"
        )

    def expect_blocked(self, path: str) -> None:
        """Expect the route guard to have sent the visitor to the login page."""
        self.expect_login_error(protected_message(path))
        expect(self.inventory_items).to_have_count(0)
