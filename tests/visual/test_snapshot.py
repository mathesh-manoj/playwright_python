from playwright.sync_api import Page,expect


def test_visual_threshold(page,Page,assert_snapshot):
    page.goto("https://www.saucedemo.com/")
    page.evaluate("document.font.ready")
    assert_snapshot(Page,threshold=0.1)