import pytest
import allure
from playwright.sync_api import expect
import re

# --- Constants ---
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = re.compile(r".*/admin/infinity-ai/users")


# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Authentication")
@allure.story("Logout Flow")
@allure.title("Verify that the admin can successfully log out of the portal")
def test_admin_logout(clean_browser):
    """Test to verify that the admin can successfully log out of the portal."""
    
    page = clean_browser
    
    with allure.step("Step 1: Log in to the admin dashboard"):
        page.goto(PORTAL_URL)
        page.get_by_role("textbox", name="User Name").fill("admin")
        page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
        page.get_by_role("button", name="Login").click()
        
        # Wait for dashboard to load completely
        expect(page).to_have_url(DASHBOARD_URL, timeout=10000)
        page.wait_for_timeout(2000)

    with allure.step("Step 2: Initiate logout from the sidebar/menu"):
        page.get_by_role("button", name="Log out").click(force=True)
        page.wait_for_timeout(1000) # Wait for confirmation modal/dropdown to appear
    
    with allure.step("Step 3: Confirm logout action"):
        page.get_by_role("button", name="Logout").click(force=True)
    
    with allure.step("Step 4: Verify successful redirection back to the Login page"):
        # Check 1: URL should contain '/login'
        expect(page).to_have_url(re.compile(r".*/login"), timeout=5000)
        
        # Check 2: The 'Login' button should be visible again
        expect(page.get_by_role("button", name="Login")).to_be_visible()    