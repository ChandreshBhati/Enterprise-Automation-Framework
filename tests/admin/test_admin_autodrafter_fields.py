"""This test suite contains test cases related to AutoDrafter Fields functionality in the Infinity AI Admin UI."""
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
@allure.story("AutoDrafter Dynamic Fields")
@allure.title("Verify Admin can toggle and set required constraints for AutoDrafter Fields")
def test_admin_autodrafter_fields(clean_browser):
    """Test to verify AutoDrafter Fields visibility toggles and mandatory constraints."""
    page = clean_browser
    
    with allure.step("Step 1: Log in and navigate to Organisation details"):
        login_to_admin(page)
        page.get_by_text("Organisations").first.click()
        page.wait_for_timeout(2000)
        page.get_by_text("HammoqTech65").click()
        expect(page.get_by_role("heading", name="HammoqTech65")).to_be_visible(timeout=5000)

    with allure.step("Step 2: Flow 1 - Turn OFF all 9 AutoDrafter toggles"):
        page.get_by_role("button", name="AutoDrafter Fields").click()
        page.wait_for_timeout(2000)
        
        fields = ["Starting Price", "Height", "Width", "Length", "Weight", 
                  "Shopgoodwill Category", "Supplier", "Shipping Box", "Inventory Location"]
        
        for field in fields:
            page.locator("div").filter(has_text=re.compile(f"^{field}$")).get_by_role("button").click(force=True)
            
        page.get_by_role("button", name="Save").click()
        page.wait_for_timeout(3000)

    with allure.step("Step 3: Flow 2 - Turn ON all 9 AutoDrafter toggles"):
        page.get_by_role("button", name="AutoDrafter Fields").click()
        page.wait_for_timeout(2000)
        
        for field in fields:
            page.locator("div").filter(has_text=re.compile(f"^{field}$")).get_by_role("button").click(force=True)
            
        page.get_by_role("button", name="Save").click()
        page.wait_for_timeout(3000)

    with allure.step("Step 4: Flow 3 - Check all 'Is Required Field' checkboxes"):
        page.get_by_role("button", name="AutoDrafter Fields").click()
        page.wait_for_timeout(2000)
        
        for field in fields:
            page.locator("div").filter(has_text=re.compile(f"^{field}Is Required Field$")).get_by_role("checkbox").check(force=True)
            
        page.get_by_role("button", name="Save").click()
        page.wait_for_timeout(3000)

    with allure.step("Step 5: Flow 4 - Verify Modal UI elements and Close"):
        page.get_by_role("button", name="AutoDrafter Fields").click()
        page.wait_for_timeout(2000)
        
        expect(page.get_by_role("heading", name="Manage Dynamic Fields for")).to_be_visible(timeout=5000)
        
        close_button = page.locator(".rounded-full.p-2")
        expect(close_button).to_be_visible(timeout=5000)
        
        close_button.click(force=True)
        page.wait_for_timeout(1000)