"""
User Filters Test Suite
This test suite contains test cases related to the user filters functionality in the Infinity AI Admin UI.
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

# ==========================================
# TEST 1: SEARCH FUNCTIONALITY
# ==========================================
@allure.epic("Admin Portal")
@allure.feature("User Management")
@allure.story("Search Functionality")
@allure.title("Verify admin can search for a user by email")
def test_admin_user_search(clean_browser):
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Search for user 'sneh65@gmail.com'"):
        search_box = page.get_by_role("textbox", name="Search for users...")
        search_box.fill("sneh65@gmail.com")
        search_box.press("Enter")
        page.wait_for_timeout(2000) # Wait for search results to load

    with allure.step("Step 3: Verify correct user appears"):
        expect(page.get_by_text("HammoqTech65")).to_be_visible(timeout=5000)

# ==========================================
# TEST 2: FILTER FUNCTIONALITY
# ==========================================
@allure.epic("Admin Portal")
@allure.feature("User Management")
@allure.story("Filter Functionality")
@allure.title("Verify admin can apply various user filters")
def test_admin_user_filters(clean_browser):
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    def open_filters_menu():
        """Helper to open the filter menu and wait for animation."""
        page.get_by_text("Filters", exact=True).first.click()
        page.wait_for_timeout(1000) # Give dropdown time to open

    with allure.step("Step 2: Test 'Exhausted' filter"):
        open_filters_menu()
        page.get_by_role("checkbox", name="Exhausted").check()
        page.get_by_role("button", name="Apply Filters").click()
        page.wait_for_timeout(2000) # Wait for table to filter
        expect(page.get_by_text("Exhausted Credits").first).to_be_visible(timeout=5000)

    with allure.step("Step 3: Test 'Subscribed' filter"):
        open_filters_menu()
        # Uncheck previous
        page.get_by_role("checkbox", name="Exhausted").uncheck()
        page.wait_for_timeout(500)
        # Check new
        page.get_by_role("radio", name="Subscribed", exact=True).check()
        page.get_by_role("button", name="Apply Filters").click()
        page.wait_for_timeout(2000)
        expect(page.get_by_text("Subscribed").first).to_be_visible(timeout=5000)

    with allure.step("Step 4: Test 'Activated User' filter"):
        open_filters_menu()
        page.get_by_text("Clear all filters").click() # Reset all
        page.wait_for_timeout(1000)
        page.get_by_text("Activated User", exact=True).click()
        page.get_by_role("button", name="Apply Filters").click()
        page.wait_for_timeout(2000)
        expect(page.get_by_role("button", name="Deactivate").first).to_be_visible(timeout=5000)

    with allure.step("Step 5: Test 'Deactivated User' filter"):
        open_filters_menu()
        page.get_by_text("Clear all filters").click()
        page.wait_for_timeout(1000)
        page.get_by_text("Deactivated User").click()
        page.get_by_role("button", name="Apply Filters").click()
        page.wait_for_timeout(2000)
        expect(page.get_by_role("button", name="Activate").first).to_be_visible(timeout=5000)

# ==========================================
# TEST 3: SORTING FUNCTIONALITY
# ==========================================
@allure.epic("Admin Portal")
@allure.feature("User Management")
@allure.story("Sorting Functionality")
@allure.title("Verify admin can sort users by different criteria")
def test_admin_user_sorting(clean_browser):
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    sort_dropdown = page.get_by_role("combobox").first

    with allure.step("Step 2: Test sort 'Oldest First'"):
        sort_dropdown.select_option("oldestFirst")
        page.wait_for_timeout(2000) # Wait for table sort
        expect(page.get_by_text("test@hammoq.com")).to_be_visible(timeout=5000)

    with allure.step("Step 3: Test sort 'Credits High to Low'"):
        sort_dropdown.select_option("creditHighToLow")
        page.wait_for_timeout(2000)
        expect(page.get_by_text("2065.5").first).to_be_visible(timeout=5000)

    with allure.step("Step 4: Test sort 'Credits Low to High'"):
        sort_dropdown.select_option("creditLowToHigh")
        page.wait_for_timeout(2000)
        expect(page.get_by_text("250").first).to_be_visible(timeout=5000)