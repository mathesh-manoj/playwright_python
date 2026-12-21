from playwright.sync_api import Page, expect
from axe_playwright_python.sync_playwright import Axe


def test_accessibility_scan(page: Page):

    page.goto("https://www.saucedemo.com/")

    axe = Axe()

    results = axe.run(page)

    data = results.response

    high_violations = []

    print("\n===== ACCESSIBILITY REPORT =====")

    print("Website:", data["url"])
    print("Passed Rules:", len(data["passes"]))
    print("Total Violations:", len(data["violations"]))
    print("Incomplete:", len(data["incomplete"]))
    print("Inapplicable:", len(data["inapplicable"]))

    for violation in data["violations"]:

        print("\nRule ID:", violation["id"])
        print("Impact:", violation["impact"])
        print("Issue:", violation["help"])
        print("Description:", violation["description"])
        print("Reference:", violation["helpUrl"])

        for node in violation["nodes"]:

            print("Affected Element:", node["html"])
            print("Selector:", node["target"])
            print("Fix:", node.get("failureSummary"))

        if violation["impact"] in ["critical", "serious"]:

            high_violations.append(violation)

    print("\nHigh Severity Violations:", len(high_violations))

    assert len(high_violations) == 0, "Accessibility issues found!"


def test_accessibility_structure(page: Page):

    page.goto("https://www.saucedemo.com/")

    expect(page.locator("body")).to_match_aria_snapshot("""
        - textbox "Username"
        - button "Login"
    """)

    print("\nAccessibility structure validated successfully")
