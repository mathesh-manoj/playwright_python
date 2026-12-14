# # # # from playwright.sync_api import Page
# # # # from axe_playwright_python.sync_playwright import Axe

# # # # def test_accessibility(page: Page):

# # # #     page.goto("https://playwright.dev/")

# # # #     axe = Axe()

# # # #     results = axe.run(page)

# # # #     data = results.response

# # # #     print("Website:", data["url"])
# # # #     print("Passed Rules:", len(data["passes"]))
# # # #     print("Violations:", len(data["violations"]))
# # # #     print("Incomplete:", len(data["incomplete"]))
# # # #     print("Inapplicable:", len(data["inapplicable"]))

# # # #     # Display violation details
# # # #     for violation in data["violations"]:

# # # #         print("\n------------------------------")

# # # #         print("Rule ID:", violation["id"])
# # # #         print("Impact:", violation["impact"])
# # # #         print("Issue:", violation["help"])
# # # #         print("Description:", violation["description"])
# # # #         print("Reference:", violation["helpUrl"])

# # # #         # Display affected elements
# # # #         for node in violation["nodes"]:

# # # #             print("Affected Element:", node["html"])
# # # #             print("Selector:", node["target"])
# # # #             print("Fix:", node.get("failureSummary"))
# # # from playwright.sync_api import Page
# # # from axe_playwright_python.sync_playwright import Axe

# # # def test_accessibility(page: Page):

# # #     page.goto("https://www.saucedemo.com/")

# # #     axe = Axe()

# # #     results = axe.run(page)

# # #     data = results.response

# # #     for violation in data["violations"]:

# # #         if violation["impact"] == "serious":

# # #             print("Rule ID:", violation["id"])
# # #             print("Impact:", violation["impact"])
# # #             print("Issue:", violation["help"])

# # #             print("------------------------")


# # from playwright.sync_api import Page
# # from axe_playwright_python.sync_playwright import Axe

# # def test_accessibility(page: Page):

# #     page.goto("https://www.saucedemo.com/")

# #     axe = Axe()

# #     results = axe.run(page)

# #     data = results.response

# #     filtered_violations = []

# #     for violation in data["violations"]:

# #         if violation["impact"] in ["critical", "serious"]:

# #             filtered_violations.append(violation)

# #             print("\nRule ID:", violation["id"])
# #             print("Impact:", violation["impact"])
# #             print("Issue:", violation["help"])

# #             for node in violation["nodes"]:

# #                 print("Affected Element:", node["html"])
# #                 print("Selector:", node["target"])
# #                 print("Fix:", node.get("failureSummary"))

# #     print("\nTotal Violations:", len(data["violations"]))
# #     print("High Severity Violations:", len(filtered_violations))


# from playwright.sync_api import Page
# from axe_playwright_python.sync_playwright import Axe

# def test_accessibility(page: Page):

#     page.goto("https://www.saucedemo.com/")

#     axe = Axe()

#     results = axe.run(page)

#     data = results.response

#     violations = data["violations"]

#     print("Total Violations:", len(violations))

#     assert len(violations) == 0, "Accessibility violations found!"

from playwright.sync_api import Page
from axe_playwright_python.sync_playwright import Axe

def test_accessibility(page: Page):

    page.goto("https://www.saucedemo.com/")

    axe = Axe()

    results = axe.run(page)

    data = results.response

    high_violations = []

    for violation in data["violations"]:

        if violation["impact"] in ["critical", "serious"]:

            high_violations.append(violation)

            print("Rule ID:", violation["id"])
            print("Impact:", violation["impact"])
            print("Issue:", violation["help"])
            print("-------------------------")

    print("Total Violations:", len(data["violations"]))
    print("High Severity Violations:", len(high_violations))

    assert len(high_violations) == 0, "High severity accessibility issues found!"