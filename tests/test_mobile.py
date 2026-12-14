from playwright.sync_api import Page, expect

def test_mobile(page: Page):
    page.goto("https://www.wikipedia.org/")
    dark = page.evaluate("window.matchMedia('(prefers-color-scheme: dark)').matches")

    print(dark)

    page.wait_for_timeout(10000)  # Wait for 10 seconds to simulate mobile behavior