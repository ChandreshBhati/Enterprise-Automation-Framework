import pytest
import allure
from playwright.sync_api import expect, sync_playwright
import re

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
@allure.story("Price Per Credit")
@allure.title("Verify the Price Per Credit update functionality")
def test_admin_price_per_credit():
    """Test to verify the Price Per Credit update functionality."""
    
    with sync_playwright() as p:
        # Launching a fresh browser in Maximized (Full Screen) mode for this specific test
        browser = p.chromium.launch(headless=False, slow_mo=200, args=['--start-maximized'])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to admin dashboard"):
            login_to_admin(page)

        with allure.step("Step 2: Navigate to Organisations -> HammoqTech65"):
            page.locator("div").filter(has_text=re.compile(r"^🏢Organisations$")).first.click()
            page.wait_for_timeout(2000)
            
            page.get_by_text("HammoqTech65Admin:").click()
            page.wait_for_timeout(2000)

        with allure.step("Step 3: Edit price per credit to 1"):
            page.get_by_role("button", name="Edit", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_placeholder("Enter price per credit").fill("1")
            page.get_by_role("button", name="Save").click()
            page.wait_for_timeout(2000) # Wait for backend save

        with allure.step("Step 4: Edit price to 0.8 and verify success toast"):
            page.get_by_role("button", name="Edit", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_placeholder("Enter price per credit").fill("0.8")
            page.get_by_role("button", name="Save").click()
            
            # Verify the success toast message appears
            expect(page.get_by_text("Price per credit updated to ₹")).to_be_visible(timeout=5000)
            page.wait_for_timeout(2000)

        with allure.step("Step 5: Edit price back to 1 and verify success toast"):
            page.get_by_role("button", name="Edit", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_placeholder("Enter price per credit").fill("1")
            page.get_by_role("button", name="Save").click()
            
            # Verify the success toast message appears
            expect(page.get_by_text("Price per credit updated to ₹")).to_be_visible(timeout=5000)
            page.wait_for_timeout(2000)

        with allure.step("Step 6: Teardown - Revert price back to 0.8"):
            page.get_by_role("button", name="Edit", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_placeholder("Enter price per credit").fill("0.8")
            page.get_by_role("button", name="Save").click()
            
            # Verify the final success toast message
            expect(page.get_by_text("Price per credit updated to ₹")).to_be_visible(timeout=5000)
            page.wait_for_timeout(2000)
        
        # Close the browser context safely
        context.close()
        browser.close()