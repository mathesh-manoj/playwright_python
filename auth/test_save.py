
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    context = browser.new_context()

    page = context.new_page()

    # Open SauceDemo
    page.goto("https://www.saucedemo.com/")

    # Login
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    # Save authentication state
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    context.storage_state(path="auth/user_state.json")

    print("Authentication state saved successfully!")

    browser.close()
