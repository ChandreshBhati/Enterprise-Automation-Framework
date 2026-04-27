import pytest
import allure  # <-- Allure import kiya
from playwright.sync_api import expect

# Log in page URLs
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/infinity-ai/users"

@allure.epic("Admin Portal")
@allure.feature("Authentication")
@allure.story("Invalid Login Flow")
@allure.title("Admin gets an error with wrong password")
@allure.epic("Admin Portal")
@allure.feature("Authentication")
@allure.story("Valid Login Flow")
@allure.title("Admin can login with correct credentials")
def test_admin_successful_login(clean_browser):
    page = clean_browser

    # print() ki jagah with allure.step() use kiya
    with allure.step("Navigate to login page"):
        page.goto(PORTAL_URL)
        page.wait_for_load_state("load")
    
    with allure.step("Fill correct username and password"):
        page.get_by_role("textbox", name="User Name").fill("admin")
        page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    
    with allure.step("Click Login button"):
        page.get_by_role("button", name="Login").click()
    
    with allure.step("Verify URL changes to dashboard"):
        expect(page).to_have_url(DASHBOARD_URL, timeout=10000)

def test_admin_invalid_login(clean_browser):
    page = clean_browser
    
    with allure.step("Navigate to login page"):
        page.goto(PORTAL_URL)
        page.wait_for_load_state("load")
    
    with allure.step("Fill correct username but WRONG password"):
        page.get_by_role("textbox", name="User Name").fill("admin")
        page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt51") # Intentionally wrong
    
    with allure.step("Click Login button"):
        page.get_by_role("button", name="Login").click()
    
    with allure.step("Verify that error message is displayed"):
        expect(page.get_by_text("credentials not matched")).to_be_visible(timeout=5000)
    
    with allure.step("Confirm that invalid login does not navigate to dashboard"):
        expect(page).not_to_have_url(DASHBOARD_URL)