from playwright.sync_api import Page

class HeaderComponent:

    def __init__(self, page: Page):
        self.page = page

    def click_cart(self):
        self.page.locator(".shopping_cart_link").click