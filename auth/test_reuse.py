
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    # Load previously saved authentication state
    context = browser.new_context(
        storage_state="auth/user_state.json"
    )

    page = context.new_page()

    # Open authenticated page directly
    page.goto("https://www.saucedemo.com/inventory.html")

    # Verify authenticated access
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    print("Reused Authentication Successfully!")

    browser.close()
