import allure 
from playwright.sync_api import Page, expect

@allure.title("Verify Successful Login")
@allure.feature("Authentication")
@allure.story("Valid Login")
def test_login(page: Page):    
    with allure.step("Open application"):        
        page.goto("https://www.saucedemo.com/")    
        
    with allure.step("Perform login"):        
        page.locator("#user-name").fill("standard_user")        
        page.locator("#password").fill("secret_sauce")        
        page.locator("#login-button").click()    
    
    with allure.step("Verify products page"):
        expect(page.locator(".title")).to_have_text("Products")

