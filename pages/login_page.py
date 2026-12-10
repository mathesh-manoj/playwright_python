from pages.base_page import Base_page

class Login_page (Base_page):

    def __init__(self, page):
        super().__init__(page)

    def login(self,username,password):
        self.fill("#user-name",username)
        self.fill("#password",password)
        self.click("#login-button")

    def get_error(self):
        return self.page.locator("[data-test='error']")
