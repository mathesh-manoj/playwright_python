
# import pytest
# from playwright.sync_api import sync_playwright


# @pytest.fixture(scope="session")
# def browser():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False,slow_mo=1000)
#         yield browser
#         browser.close()


# # @pytest.fixture
# # def authenticated_page(browser):
# #     context = browser.new_context(
# #         storage_state="auth/user_state.json"
# #     )

# #     page = context.new_page()

# #     yield page

# #     context.close()


# # @pytest.fixture(scope="session")

# # def auth_state(browser):
# #     context = browser.new_context()

# #     page = context.new_page()

# #     # Open SauceDemo
# #     page.goto("https://www.saucedemo.com/")

# #     # Login
# #     page.locator("#user-name").fill("standard_user")
# #     page.locator("#password").fill("secret_sauce")
# #     page.locator("#login-button").click()

# #     page.wait_for_url("https://www.saucedemo.com/inventory.html")

# #     # Save authentication state
# #     context.storage_state(path="auth/user_state.json")

# #     print("Authentication state saved successfully!")
# #     context.close()

# #     return "auth/user_state.json"



# # @pytest.fixture
# # def authenticated_page(browser, auth_state):
# #     context = browser.new_context(
# #         storage_state=auth_state
# #     )

# #     page = context.new_page()

# #     yield page

# #     context.close()


# @pytest.fixture
# def role_page(request,browser):
#     username = request.param

#     state_path = f"auth/roles/{username}.json"

#     context= browser.new_context(storage_state=state_path)

#     page = context.new_page()

#     print(f"Authenticate user {username}")

#     yield page

#     context.close()

# import pytest
# from playwright.sync_api import sync_playwright


# @pytest.fixture(scope="function")
# def page():

#     with sync_playwright() as p:

#         browser = p.chromium.launch(headless=False)

#         context = browser.new_context()

#         page = context.new_page()

#         yield page

#         context.close()
#         browser.close()
# import pytest

# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args):
#     return {
#         **browser_context_args,
#         "viewport": {
#             "width": 390,
#             "height": 844
#         },
#         "is_mobile": True,
#         "has_touch": True
#     }

# import pytest

# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args, playwright):
#     return {
#         **browser_context_args,
#         **playwright.devices["iPhone 13"]
#     }

# import pytest

# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args, playwright):
#     return {
#         **browser_context_args,
#         **playwright.devices["iPhone 13"],
#         "viewport": {
#             "width": 360,
#             "height": 800
#         }
#     }


# import pytest

# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args, playwright):
#     return {
#         **browser_context_args,
#         **playwright.devices["Pixel 7"],
#         "viewport": {
#             "width": 360,
#             "height": 800
#         },
#         "user_agent": "MyCustomBrowser/1.0"
#     }

# import pytest

# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args):
#     return {
#         **browser_context_args,
#         "geolocation": {
#             "latitude": 13.0827,
#             "longitude": 80.2707
#         },
#         "permissions": ["geolocation"]
#     }


# import pytest

# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args):
#     return {
#         **browser_context_args,
#         "geolocation": {
#             "latitude": 13.0827,
#             "longitude": 80.2707
#         }
#     }

# import pytest

# @pytest.fixture(scope="session")
# def browser_context_args(browser_context_args):
#     return {
#         **browser_context_args,
#         "color_scheme": "dark"
#     }

import pytest

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, playwright):
    return {
        **browser_context_args,
        **playwright.devices["Pixel 7"],

        "viewport": {
            "width": 390,
            "height": 844
        },

        "locale": "en-IN",

        "geolocation": {
            "latitude": 13.0827,
            "longitude": 80.2707
        },

        "permissions": ["geolocation"],

        "color_scheme": "dark"
    }