from pathlib import Path

from playwright.sync_api import sync_playwright,expect

users = ["standard_user","problem_user","performance_glitch_user"]

Path("auth/roles").mkdir(parents=True, exist_ok=True)

with sync_playwright() as p :
    browser = p.chromium.launch(headless = False)

    for username in users:

        print(f"\n Logging in :{username}")

        context = browser.new_context()
        page = context.new_page()
        page.goto("https://www.saucedemo.com/")
        page.locator("#user-name").fill(username)
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()
        page.wait_for_url("**/inventory.html")

        expect(page.locator(".inventory_list")).to_be_visible()

        state_path= f"auth/roles/{username}.json"

        context.storage_state(path=state_path)

        cookies = context.cookies()

        print("Username :",username)
        print("current url  :", page.url )
        print("cookies count :", len(cookies))
        print("saved :", state_path)

        context.close()
    browser.close()

print("\n Authentication state saved ! ")

