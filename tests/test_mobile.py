# from playwright.sync_api import Page

# def test_mobile(page: Page):

#     page.goto("https://www.saucedemo.com/")
   
#     page.locator("#user-name").fill("standard_user")
#     page.locator("#password").fill("secret_sauce")
   
#     page.locator("#login-button").click()
   

#     page.wait_for_timeout(5000)


# from playwright.sync_api import sync_playwright

# with sync_playwright() as p:
#     for device in p.devices:
#         print(device)


# from playwright.sync_api import Page

# def test_mobile(page: Page):

#     page.goto("https://www.saucedemo.com/")

#     print(page.viewport_size)

#     page.wait_for_timeout(5000)

# from playwright.sync_api import Page

# def test_mobile(page: Page):

#     page.goto("https://www.saucedemo.com/")

#     user_agent = page.evaluate("navigator.userAgent")

#     print("User Agent:", user_agent)

#     page.wait_for_timeout(5000)


# from playwright.sync_api import Page

# def test_mobile(page: Page):

#     page.goto("https://www.saucedemo.com/")

#     # Get User Agent
#     user_agent = page.evaluate("navigator.userAgent")
#     print("User Agent:", user_agent)

#     # Get Browser Language
#     language = page.evaluate("navigator.language")
#     print("Language:", language)

#     # Get Window Width
#     width = page.evaluate("window.innerWidth")
#     print("Width:", width)

#     # Get Window Height
#     height = page.evaluate("window.innerHeight")
#     print("Height:", height)

#     # Get Touch Points
#     touch = page.evaluate("navigator.maxTouchPoints")
#     print("Touch Points:", touch)

#     page.wait_for_timeout(5000)

# from playwright.sync_api import Page

# def test_location(page: Page):

#     page.goto("https://browserleaks.com/geo")

#     page.wait_for_timeout(10000)


#     #13.174661881472947, 80.23930678672197

# from playwright.sync_api import Page

# def test_permission(page: Page):

#     page.context.grant_permissions(["geolocation"])

#     page.goto("https://www.saucedemo.com/")

#     status = page.evaluate("""
#         async () => {
#             const result = await navigator.permissions.query({
#                 name: "geolocation"
#             });
#             return result.state;
#         }
#     """)

#     print("Permission:", status)

#     assert status == "granted"

#     page.context.clear_permissions()

#     status = page.evaluate("""
#         async () => {
#             const result = await navigator.permissions.query({
#                 name: "geolocation"
#             });
#             return result.state;
#         }
#     """)

#     print("Permission:", status)

#     assert status == "prompt"

# from playwright.sync_api import Page

# def test_darkmode(page: Page):

#     page.goto("https://www.wikipedia.org/")

#     page.wait_for_timeout(5000)

# from playwright.sync_api import Page

# def test_darkmode(page: Page):

#     page.goto("https://www.wikipedia.org/")

#     # Light Mode
#     page.emulate_media(color_scheme="light")

#     page.wait_for_timeout(3000)

#     # Dark Mode
#     page.emulate_media(color_scheme="dark")

#     page.wait_for_timeout(3000)

#     # Again Light Mode
#     page.emulate_media(color_scheme="light")

#     page.wait_for_timeout(3000)


from playwright.sync_api import Page

def test_environment(page: Page):

    page.goto("https://www.wikipedia.org/")

    # Verify mobile viewport
    assert page.viewport_size["width"] == 390
    assert page.viewport_size["height"] == 844

    # Verify User Agent
    user_agent = page.evaluate("navigator.userAgent")
    assert "Android" in user_agent

    # Verify Touch Support
    touch = page.evaluate("navigator.maxTouchPoints")
    assert touch > 0

    # Verify Language
    assert page.evaluate("navigator.language") == "en-IN"

    # Verify Dark Mode
    dark = page.evaluate(
        "matchMedia('(prefers-color-scheme: dark)').matches"
    )
    assert dark == True

    # Verify Geolocation
    location = page.evaluate("""
        () => new Promise((resolve, reject) => {
            navigator.geolocation.getCurrentPosition(
                position => resolve({
                    latitude: position.coords.latitude,
                    longitude: position.coords.longitude
                }),
                reject
            );
        })
    """)

    assert location["latitude"] == 13.0827
    assert location["longitude"] == 80.2707

    # Capture Screenshot
    page.screenshot(path="mobile_darkmode.png")

    print("All environment validations passed!")