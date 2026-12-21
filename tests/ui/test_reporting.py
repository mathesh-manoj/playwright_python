import pytest
import allure
from playwright.sync_api import Page, expect


@allure.epic("E-Commerce Application")
@allure.feature("Authentication")
@allure.story("Login Page")
@allure.title("Verify Login Button Visibility")
@allure.description("Validate whether the login button is visible")
@allure.severity(allure.severity_level.CRITICAL)

def test_login_button(page: Page):

    page.goto("https://www.saucedemo.com/")

    expect(page.locator("#login-button")).to_be_visible()


@allure.epic("E-Commerce Application")
@allure.feature("Authentication")
@allure.story("Page Validation")
@allure.title("Verify Application Page Title")
@allure.description("Validate the application page title")
@allure.severity(allure.severity_level.NORMAL)
def test_page_title(page: Page):

    page.goto("https://www.saucedemo.com/")

    expect(page).to_have_title("Amazon")


@allure.title("Verify Registration Functionality")
@allure.feature("Registration")
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.skip(reason="Feature under development")
def test_registration(page: Page):

    page.goto("https://www.saucedemo.com/")