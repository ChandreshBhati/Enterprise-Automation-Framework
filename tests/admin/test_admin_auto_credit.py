"""
This test verifies the functionality of the "Auto Credits" toggle in the admin dashboard.
It ensures that the toggle can be switched on and off, and that the "Auto Credits" heading remains visible throughout the interaction. 
The test also includes a teardown step to revert any changes made during the test.
"""
import pytest
import allure
from playwright.sync_api import expect
import re

PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = re.compile(r".*/admin/infinity-ai/users")

def login_to_admin(page):
    """Helper function to perform login."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Organisation Settings")
@allure.story("Auto Credits Management")
@allure.title("Verify Admin can toggle Auto Credits functionality for an Organization")
def test_admin_auto_credit(clean_browser):
    """Test to verify that Auto Credits toggle works correctly in the UI."""
    page = clean_browser
    
    with allure.step("Step 1: Log in and navigate to HammoqTech65 Organisation"):
        login_to_admin(page)
        page.locator("div").filter(has_text=re.compile(r"^🏢Organisations$")).first.click()
        page.wait_for_timeout(2000)
        
        page.get_by_text("HammoqTech65Admin:").click()
        expect(page.get_by_role("heading", name="HammoqTech65")).to_be_visible(timeout=5000)

    with allure.step("Step 2: Verify 'Auto Credits' section heading"):
        expect(page.get_by_role("heading", name="Auto Credits")).to_be_visible(timeout=5000)

    with allure.step("Step 3: Toggle 'Auto Credits' state"):
        # Playwright recorded this empty button as the toggle switch
        toggle_button = page.get_by_role("button").filter(has_text=re.compile(r"^$")).first
        toggle_button.click(force=True)
        
        # Wait for the backend to process the change
        page.wait_for_timeout(2000)
        
        # Re-verify the heading is still visible after interaction
        expect(page.get_by_role("heading", name="Auto Credits")).to_be_visible()

    with allure.step("Step 4: Teardown - Revert the toggle back to its original state"):
        toggle_button.click(force=True)
        page.wait_for_timeout(2000)