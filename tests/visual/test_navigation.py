from playwright.sync_api import Page, expect


def test_login_visuals(page, assert_snapshot):

    page.goto("https://www.saucedemo.com/")

    expect(page.locator("#login-button")).to_be_visible()

    page.evaluate("document.fonts.ready")

    page.evaluate("""
        document.querySelector("#login-button")
        .style.backgroundColor = "red";
    """)

    assert_snapshot(page,threshold=0.0)