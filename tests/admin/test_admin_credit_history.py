"""This test suite contains test cases related to editing user details functionality in the Infinity AI Admin UI."""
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
@allure.feature("Credit Management")
@allure.story("Credit Added History")
@allure.title("Verify Credit Added History, date filters, custom dates, and file download")
def test_admin_credit_added_history(clean_browser):
    """Test to verify Credit Added History, date filters, custom dates, and file download."""
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Navigate to 'Organisations' tab"):
        page.locator("div").filter(has_text=re.compile(r"^🏢Organisations$")).first.click()
        page.wait_for_timeout(2000) 

    with allure.step("Step 3: Select target test organisation 'HammoqTech65'"):
        page.get_by_text("HammoqTech65Admin:").click()
        
        expect(page.get_by_role("heading", name="HammoqTech65")).to_be_visible(timeout=5000)
        expect(page.get_by_text("Admin: sneh65 (sneh65@gmail.")).to_be_visible()

    with allure.step("Step 4: Open 'Credit Added History' modal"):
        page.get_by_role("button", name="Credit Added History").click()
        expect(page.get_by_role("heading", name="Credits Added History")).to_be_visible(timeout=5000)

    with allure.step("Step 5: Test predefined date filters"):
        # Regex to find the dynamic date button
        date_dropdown = page.get_by_role("button", name=re.compile(r"\d{4}.*-"))
        preset_filters = ["Today", "Yesterday", "This Week", "Last Week", "This Month", "Last Month"]

        for preset in preset_filters:
            with allure.step(f"Applying preset filter: {preset}"):
                date_dropdown.click()
                page.get_by_role("button", name=preset).click()
                page.get_by_role("button", name="Apply").click()
                page.wait_for_timeout(1000) 

    with allure.step("Step 6: Test custom manual calendar date selection"):
        date_dropdown.click()
        
        page.locator(".rdrNextPrevButton").first.click() # Go to previous month
        
        # Select the 1st day (using nth(1) to skip previous month's padding)
        page.get_by_role("button", name="1", exact=True).nth(1).click()
        
        # Select the 28th day (using .first to avoid next month's padding)
        page.get_by_role("button", name="28", exact=True).first.click()
        
        page.get_by_role("button", name="Apply").click()
        page.wait_for_timeout(1500) 

    with allure.step("Step 7: Trigger history download and verify"):
        with page.expect_download() as download_info:
            page.get_by_role("button", name="Download", exact=True).click()
        
        download = download_info.value
        
        assert download.suggested_filename is not None, "❌ Download failed: No file detected."
        
        # Attach the filename to Allure report for visual proof
        allure.attach(
            download.suggested_filename, 
            name="Downloaded Credit History File", 
            attachment_type=allure.attachment_type.TEXT
        )
        
        expect(page.get_by_text("Download success")).to_be_visible(timeout=5000)