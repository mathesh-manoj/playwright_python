
def test_navigation(page):

    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    page.locator("#login-button").click()

    page.locator("#react-burger-menu-btn").click()

    assert page.locator("#logout_sidebar_link").is_visible()

    print("Navigation Test Passed")
