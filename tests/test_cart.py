
def test_cart(page):

    page.goto("https://www.saucedemo.com/")

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    page.locator("#login-button").click()

    page.locator("#add-to-cart-sauce-labs-backpack").click()

    assert page.locator(".shopping_cart_badge").inner_text() == "1"

    print("Cart Test Passed")
