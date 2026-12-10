from playwright.async_api import Page 

class Base_page:

    def __init__(self,page:Page):
        self.page=page

    def navigation(self,url):
        self.page.goto(url)

    def click(self,locator):
        self.page.locator(locator).click()

    def fill(self,locator,value):
        self.page.locator(locator).fill(value)