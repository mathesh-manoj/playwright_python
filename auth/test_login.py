from playwright.sync_api import Page, expect

def test_login_authentication(page: Page):

    # Open login page
    page.goto("https://www.saucedemo.com/")

    # Enter username
    page.locator("#user-name").fill("standard_user")

    # Enter password
    page.locator("#password").fill("secret_sauce")

    # Click login
    page.locator("#login-button").click()

    # Verify successful login
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    print("Login Authentication Successful")