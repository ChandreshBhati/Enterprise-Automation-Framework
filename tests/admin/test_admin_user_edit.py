"""This test suite contains test cases related to editing user details functionality in the Infinity AI Admin UI."""
import pytest
import allure
from playwright.sync_api import expect
import re

PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = re.compile(r".*/admin/infinity-ai/users")

# --- Test Data ---
# Storing data in dictionaries makes it easy to manage and change later.
ORIGINAL_DATA = {
    "email": "sneh666@gmail.com",
    "username": "sneh666",
    "password": "123",
    "phone": "1234567889"
}

MODIFIED_DATA = {
    "email": "sneh6666@gmail.com",
    "username": "sneh6666",
    "password": "1234", 
    "phone": "12345678899"
}

def login_to_admin(page):
    """Helper function to perform login."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)


# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("User Management")
@allure.story("Edit User Details")
@allure.title("Verify user details can be edited and successfully reverted")
def test_admin_edit_user_details(clean_browser):
    """Test to verify user details can be edited and successfully reverted."""
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    with allure.step(f"Step 2: Search for target user '{ORIGINAL_DATA['username']}'"):
        search_box = page.get_by_role("textbox", name="Search for users...")
        search_box.fill(ORIGINAL_DATA["username"])
        search_box.press("Enter")
        page.wait_for_timeout(2000) # Wait for table to filter

        # Verify user is found before proceeding
        expect(page.get_by_text(ORIGINAL_DATA["username"], exact=True)).to_be_visible(timeout=5000)

    with allure.step("Step 3: Open Edit User modal and verify fields"):
        page.get_by_role("button", name="Edit User Details").click()

        # Assert that all required fields are visible in the modal
        expect(page.get_by_role("textbox", name="Email *")).to_be_visible()
        expect(page.get_by_role("textbox", name="User Name *")).to_be_visible()
        expect(page.get_by_role("textbox", name="Password *")).to_be_visible()
        expect(page.get_by_role("textbox", name="Phone Number")).to_be_visible()

    with allure.step("Step 4: Fill and save modified user data"):
        page.get_by_role("textbox", name="Email *").fill(MODIFIED_DATA["email"])
        page.get_by_role("textbox", name="User Name *").fill(MODIFIED_DATA["username"])
        page.get_by_role("textbox", name="Password *").fill(MODIFIED_DATA["password"])
        page.get_by_role("textbox", name="Phone Number").fill(MODIFIED_DATA["phone"])
        
        page.get_by_role("button", name="Save Changes").click()
        page.wait_for_timeout(2000) # Wait for API request to complete and modal to close

    with allure.step("Step 5: Assert modified data appears in the table"):
        try:
            expect(page.get_by_text(MODIFIED_DATA["email"])).to_be_visible(timeout=5000)
            expect(page.get_by_text(MODIFIED_DATA["username"], exact=True)).to_be_visible()
            expect(page.get_by_text(MODIFIED_DATA["password"], exact=True)).to_be_visible()
            expect(page.get_by_text(MODIFIED_DATA["phone"])).to_be_visible()
        except AssertionError as e:
            pytest.fail(f"❌ Failed to verify modified data in the table. Error: {e}")

    with allure.step("Step 6: Revert to original data (Teardown)"):
        page.get_by_role("button", name="Edit User Details").click()

        page.get_by_role("textbox", name="Email *").fill(ORIGINAL_DATA["email"])
        page.get_by_role("textbox", name="User Name *").fill(ORIGINAL_DATA["username"])
        page.get_by_role("textbox", name="Password *").fill(ORIGINAL_DATA["password"])
        page.get_by_role("textbox", name="Phone Number").fill(ORIGINAL_DATA["phone"])
        
        page.get_by_role("button", name="Save Changes").click()
        page.wait_for_timeout(2000)

    with allure.step("Step 7: Assert original data is restored"):
        try:
            expect(page.get_by_text(ORIGINAL_DATA["email"])).to_be_visible(timeout=5000)
            expect(page.get_by_text(ORIGINAL_DATA["username"], exact=True)).to_be_visible()
            expect(page.get_by_text(ORIGINAL_DATA["password"], exact=True)).to_be_visible()
            expect(page.get_by_text(ORIGINAL_DATA["phone"])).to_be_visible()
        except AssertionError as e:
            pytest.fail(f"❌ CRITICAL: Failed to revert user data. Manual cleanup may be required! Error: {e}")