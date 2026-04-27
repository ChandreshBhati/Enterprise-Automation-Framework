"""
This test case verifies that the Photographer Mode toggles in the admin dashboard work correctly. 
"""
import pytest
import allure
from playwright.sync_api import expect
import re

# --- Configurations ---
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = re.compile(r".*/admin/infinity-ai/users")

def login_to_admin(page):
    """Helper function to perform login on the admin portal."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").click()
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Organisation Settings")
@allure.story("Photographer Mode")
@allure.title("Verify that Photographer Mode toggles work correctly in the UI")
def test_admin_photographer_toggles(clean_browser):
    """Test to verify that Photographer Mode toggles work correctly in the UI.""" 
    
    page = clean_browser
    
    with allure.step("Step 1: Log in to the admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Navigate to Organisations -> HammoqTech65"):
        page.locator("div").filter(has_text=re.compile(r"^🏢Organisations$")).first.click()
        page.wait_for_timeout(2000)
        
        page.get_by_text("HammoqTech65Admin:").click()
        page.wait_for_timeout(2000)

    with allure.step("Step 3: Turn ON Photographer Mode toggles"):
        # Clicking the first toggle (nth 3)
        page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(3).click(force=True)
        page.wait_for_timeout(1500)
        
        # Clicking the second toggle (nth 4)
        page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(4).click(force=True)
        page.wait_for_timeout(1500)
        
        blue_toggle_locator = ".relative.inline-flex.h-6.w-11.items-center.rounded-full.transition-colors.focus\\:outline-none.bg-blue-600"
        if page.locator(blue_toggle_locator).is_visible():
            page.locator(blue_toggle_locator).click(force=True)
            page.wait_for_timeout(1500)

    with allure.step("Step 4: Revert toggles back to their original state (Teardown)"):
        page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(3).click(force=True)
        page.wait_for_timeout(1500)
        
        page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(4).click(force=True)
        page.wait_for_timeout(1500)
        
        # Reverting the final toggle from the table row
        page.locator("tr:nth-child(3) > td:nth-child(4) > .relative").click(force=True)
        page.wait_for_timeout(2000)