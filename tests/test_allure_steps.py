import allure
from playwright.sync_api import Page, expect


@allure.epic("E-Commerce Application")
@allure.feature("Authentication")
@allure.story("Valid Login")
@allure.title("Verify Successful Login")
@allure.description("Validate login using valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
def test_valid_login(page: Page):

    with allure.step("Navigate to SauceDemo website"):
        page.goto("https://www.saucedemo.com/")

    with allure.step("Enter username"):
        page.locator("#user-name").fill("standard_user")

    with allure.step("Enter password"):
        page.locator("#password").fill("secret_sauce")

    with allure.step("Click the login button"):
        page.locator("#login-button").click()

    with allure.step("Verify successful login"):
        expect(page.locator(".title")).to_have_text("Pro")