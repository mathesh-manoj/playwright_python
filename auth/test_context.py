from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    # Create first browser context
    context1 = browser.new_context()

    page1 = context1.new_page()

    page1.goto("https://www.saucedemo.com/")

    page1.locator("#user-name").fill("standard_user")
    page1.locator("#password").fill("secret_sauce")
    page1.locator("#login-button").click()

    print("Context 1 URL:", page1.url)

    # Create second browser context
    context2 = browser.new_context()

    page2 = context2.new_page()

    page2.goto("https://www.saucedemo.com/")

    print("Context 2 URL:", page2.url)

    browser.close()