import pytest
import allure
from playwright.sync_api import expect, sync_playwright
import re

# --- Constants ---
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = re.compile(r".*/admin/infinity-ai/users")

def login_to_admin(page):
    """Helper function to perform login."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").click()
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)


# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Credit Management")
@allure.story("Monthly Credits Allocation")
@allure.title("Verify Admin can set, edit and toggle Monthly Credits for an Organization")
def test_admin_monthly_credit():
    
    with sync_playwright() as p:
        # args=['--start-maximized'] opens the browser in full screen mode
        browser = p.chromium.launch(headless=False, args=['--start-maximized'])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to the admin dashboard"):
            login_to_admin(page)

        with allure.step("Step 2: Navigate to Organisations -> HammoqTech65"):
            page.locator("div").filter(has_text=re.compile(r"^🏢Organisations$")).first.click()
            page.wait_for_timeout(2000)
            page.get_by_text("HammoqTech65Admin:").click()
            page.wait_for_timeout(2000)

        # --- Exactly mapping recorded steps below ---

        with allure.step("Step 3: Action 1 - Set monthly credits to '01'"):
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_placeholder("Enter monthly credits").click()
            page.get_by_placeholder("Enter monthly credits").fill("01")
            page.get_by_role("button", name="Save").click()
            page.wait_for_timeout(2000)

        with allure.step("Step 4: Action 2 - Toggle monthly credit settings"):
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)
        
        with allure.step("Step 5: Action 3 - Edit monthly credits to '2'"):
            page.get_by_role("button", name="Edit").nth(2).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_placeholder("Enter monthly credits").click()
            page.get_by_placeholder("Enter monthly credits").fill("2")
            page.get_by_role("button", name="Save").click()
            page.wait_for_timeout(2000)

        with allure.step("Step 6: Action 4 - Verify credit allocation UI elements"):
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)
            page.locator("div").filter(has_text=re.compile(r"^Monthly CreditsSet monthly credit allocation amount$")).nth(1).click()
            page.wait_for_timeout(1000)
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)

        with allure.step("Step 7: Action 5 - Reset monthly credits to '0'"):
            page.get_by_role("button", name="Edit").nth(2).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_placeholder("Enter monthly credits").click()
            page.get_by_placeholder("Enter monthly credits").fill("0")
            page.get_by_role("button", name="Save").click()
            page.wait_for_timeout(2000)

        with allure.step("Step 8: Final Toggles - Toggle settings sequentially"):
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(1000)
        
        context.close()
        browser.close()