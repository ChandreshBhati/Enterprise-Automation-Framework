"""This test case verifies the functionality of the Auto Drafter Products section in the Infinity AI Client portal."""
import pytest
import allure
from playwright.sync_api import expect, sync_playwright
import re

# --- Constants ---
CLIENT_LOGIN_URL = "https://inifiniy-ai-ui-1.onrender.com/login"

def login_to_client(page):
    """Helper function to perform login on the client portal."""
    page.goto(CLIENT_LOGIN_URL)
    page.get_by_role("textbox", name="User Name").fill("sneh65@gmail.com")
    page.get_by_role("textbox", name="Password").fill("123")
    page.get_by_role("button", name="Login").click()
    
    # Wait for dashboard to load
    expect(page).not_to_have_url(CLIENT_LOGIN_URL, timeout=10000)
    page.wait_for_timeout(2000)


# --- Allure Decorators ---
@allure.epic("Client Portal")
@allure.feature("Dashboard UI")
@allure.story("Auto Drafter Dashboard")
@allure.title("Verify filtering, sorting, tabs, and pagination on Auto Drafter Dashboard")
def test_client_autodrafter_dashboard():
    """Test to verify Auto Drafter Dashboard filtering, sorting, tabs, and pagination."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Navigate to 'Auto Drafter Dashboard' tab"):
            page.get_by_role("button", name="Auto Drafter Dashboard").click(force=True)
            page.wait_for_timeout(2000)
            
            expect(page.get_by_role("heading", name="Autodrafter Dashboard")).to_be_visible(timeout=5000)

        with allure.step("Step 3: Test main dropdown filters (Users/Categories)"):
            page.get_by_role("combobox").first.select_option("67d2d6c8df2ad952e5a09a66")
            page.wait_for_timeout(1000)
            page.get_by_role("combobox").first.select_option("67d2d706f261a49c3068bfd2")
            page.wait_for_timeout(1000)
            page.get_by_role("combobox").first.select_option("698aeb1ca64cc8c470627e66")
            page.wait_for_timeout(1000)

        with allure.step("Step 4: Test 'Not Drafted' tab & Sorting (Oldest vs Newest)"):
            page.get_by_role("combobox").first.select_option("67d2d6c8df2ad952e5a09a66")
            page.wait_for_timeout(1000)
            
            # Added ^ to ensure it ONLY matches text starting with "Not Drafted"
            page.get_by_role("button", name=re.compile(r"^Not Drafted", re.IGNORECASE)).click(force=True)
            page.wait_for_timeout(2000) 

            expect(page.get_by_role("heading", name="adidas shoes").first).to_be_visible()
            expect(page.get_by_role("heading", name="mouse ebay").first).to_be_visible()
            
            page.get_by_role("combobox").nth(1).select_option("oldest")
            page.wait_for_timeout(1500)
            expect(page.get_by_role("heading", name="mouse ebay").first).to_be_visible()
            expect(page.get_by_role("heading", name="adidas shoes").first).to_be_visible()

        with allure.step("Step 5: Test 'Failed' tab & Sorting"):
            # Added ^ to ensure it ONLY matches text starting with "Failed"
            page.get_by_role("button", name=re.compile(r"^Failed", re.IGNORECASE)).click(force=True)
            page.wait_for_timeout(2000)
            
            expect(page.get_by_role("heading", name="Shoes").first).to_be_visible()
            expect(page.get_by_role("heading", name="eNay watch").first).to_be_visible()

            page.get_by_role("combobox").nth(1).select_option("newest")
            page.wait_for_timeout(1500)
            expect(page.get_by_role("heading", name="eNay watch").first).to_be_visible()
            expect(page.get_by_role("heading", name="Shoes").first).to_be_visible()

        with allure.step("Step 6: Test 'Drafted' tab & Pagination logic"):
            # Added ^ to ensure it ONLY matches text starting with "Drafted" and NOT "Not Drafted"
            page.get_by_role("button", name=re.compile(r"^Drafted", re.IGNORECASE)).click(force=True)
            page.wait_for_timeout(2000)
            
            expect(page.get_by_role("heading", name="jackettt").first).to_be_visible()

            page.get_by_role("contentinfo").get_by_role("combobox").select_option("24")
            page.wait_for_timeout(1000)
            page.get_by_role("contentinfo").get_by_role("combobox").select_option("48")
            page.wait_for_timeout(1000)
            page.get_by_role("contentinfo").get_by_role("combobox").select_option("100")
            page.wait_for_timeout(1000)

        with allure.step("Step 7: Additional filter changes and sort in Drafted tab"):
            page.get_by_role("combobox").first.select_option("67d2d706f261a49c3068bfd2")
            page.wait_for_timeout(2000)
            
            expect(page.get_by_role("heading", name="product").first).to_be_visible()
            expect(page.get_by_role("heading", name="seiko watch").first).to_be_visible()
            
            page.get_by_role("combobox").nth(1).select_option("oldest")
            page.wait_for_timeout(1500)
            
            expect(page.get_by_role("heading", name="seiko watch").first).to_be_visible()
            expect(page.get_by_role("heading", name="product").first).to_be_visible()

            # Resetting to 'all' and 'newest'
            page.get_by_role("combobox").first.select_option("all")
            page.wait_for_timeout(1000)
            page.get_by_role("combobox").nth(1).select_option("newest")
            page.wait_for_timeout(1000)
        
        # Close context and browser safely
        context.close()
        browser.close()