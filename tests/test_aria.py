# # from playwright.sync_api import Page

# # def test_aria_snapshot(page: Page):

# #     page.goto("https://www.saucedemo.com/")

# #     snapshot = page.locator("body").aria_snapshot()

# #     print(snapshot)

# # from playwright.sync_api import Page

# # def test_aria_snapshot(page: Page):

# #     page.goto("https://www.saucedemo.com/")

# #     snapshot = page.get_by_role("button", name="Login").aria_snapshot()

# #     print(snapshot)

# # from playwright.sync_api import Page, expect

# # def test_aria_snapshot(page: Page):

# #     page.goto("https://www.saucedemo.com/")

# #     login_button = page.get_by_role("button", name="Login")

# #     expect(login_button).to_match_aria_snapshot(""" - button "submit" """)

# # from playwright.sync_api import Page, expect

# # def test_aria_snapshot(page: Page):

# #     page.goto("https://www.saucedemo.com/")

# #     expect(page.locator("body")).to_match_aria_snapshot("""
# #         - textbox "Username"
# #         - button "Login"
# #     """)

# from playwright.sync_api import Page, expect
# from axe_playwright_python.sync_playwright import Axe


# def test_accessibility_scan(page: Page):

#     page.goto("https://www.saucedemo.com/")

#     axe = Axe()

#     results = axe.run(page)

#     data = results.response

#     high_violations = []

#     print("\n===== ACCESSIBILITY REPORT =====")

#     print("Website:", data["url"])
#     print("Passed Rules:", len(data["passes"]))
#     print("Total Violations:", len(data["violations"]))

#     for violation in data["violations"]:

#         print("\nRule ID:", violation["id"])
#         print("Impact:", violation["impact"])
#         print("Issue:", violation["help"])

#         for node in violation["nodes"]:

#             print("Affected Element:", node["html"])
#             print("Fix:", node.get("failureSummary"))

#         if violation["impact"] in ["critical", "serious"]:

#             high_violations.append(violation)

#     print("\nHigh Severity Violations:", len(high_violations))

#     assert len(high_violations) == 0, "Accessibility issues found!"


# def test_accessibility_structure(page: Page):

#     page.goto("https://www.saucedemo.com/")

#     expect(page.locator("body")).to_match_aria_snapshot("""
#         - textbox "Username"
#         - button "Login"
#     """)

#     print("\nAccessibility structure validated successfully")