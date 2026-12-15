# from playwright.sync_api import Page,expect
# from axe_playwright_python.sync_playwright import Axe

# def test_accessibility_scan(page: Page):
#     page.goto("https://www.saucedemo.com/")

#     axe=Axe()

#     results=axe.run(page)

#     data =results.response

#     print("\n===== ACCESSIBILITY REPORT =====")

#     for violation in data["violations"]:
#         if vioslotn["impact"] == "high"
#             print("\nRule ID:", violation["id"])
#             print("Description:", violation["description"])
#             print("Impact:", violation["impact"])
#             print("Help URL:", violation["helpUrl"])
#             print("Nodes:")
#                 for node in violation["nodes"]:
#                  print("  - HTML:", node["html"])
#               print("    Target:", node["target"])
#             print("    Failure Summary:", node["failureSummary"])   