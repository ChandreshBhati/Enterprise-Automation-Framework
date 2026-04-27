"""This test suite contains test cases related to the user status functionality in the Infinity AI Admin UI."""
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
    expect(page).to_have_url(DASHBOARD_URL, timeout=5000)


# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("User Management")
@allure.story("User Status")
@allure.title("Verify that an admin can successfully deactivate and reactivate a user")
def test_admin_user_activation_toggle(clean_browser):
    """Test to verify that an admin can successfully deactivate and reactivate a user."""
    page = clean_browser
    
    with allure.step("Step 1: Log in to the admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Search for target user 'sneh666' and verify details"):
        search_box = page.get_by_role("textbox", name="Search for users...")
        search_box.fill("sneh666")
        
        # Pressing Enter is usually more reliable than clicking a dynamic button index
        search_box.press("Enter") 
        page.wait_for_timeout(2000) # Wait for the table to filter the results

        # Verifying user details in the table
        expect(page.get_by_text("sneh666@gmail.com")).to_be_visible(timeout=5000)
        expect(page.get_by_text("HammoqTech65")).to_be_visible()

    with allure.step("Step 3: Test user deactivation"):
        page.get_by_role("button", name="Deactivate").click()
        
        # Verifying deactivation success message
        deactivate_toast = page.get_by_text("User deactivated successfully")
        expect(deactivate_toast).to_be_visible(timeout=5000)
        
        # Wait for the toast message to disappear before clicking the next button
        page.wait_for_timeout(2000) 

    with allure.step("Step 4: Test user activation"):
        page.get_by_role("button", name="Activate").click()
        page.wait_for_timeout(2000)
        
        # Verifying activation success message
        activate_toast = page.get_by_text("User activated successfully")
        expect(activate_toast).to_be_visible(timeout=5000)