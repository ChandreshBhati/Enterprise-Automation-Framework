"""This test suite contains test cases related to downloading invoice functionality in the Infinity AI Admin UI."""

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
@allure.feature("Billing & Invoices")
@allure.story("Download Invoice")
@allure.title("Verify that an admin can successfully download an invoice for an organisation")
def test_admin_download_invoice(clean_browser):
    """Test to verify that an admin can successfully download an invoice for HammoqTech65."""
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Navigate to 'Organisations' tab"):
        page.get_by_text("Organisations").first.click()
        page.wait_for_timeout(3000) # Wait for organisations list to load

    with allure.step("Step 3: Select target organisation 'HammoqTech65'"):
        # Finding the specific card/row for HammoqTech65
        page.get_by_text("HammoqTech65Admin:").click()
        
        # Assert we successfully opened the details for HammoqTech65
        expect(page.get_by_role("heading", name="HammoqTech65")).to_be_visible(timeout=5000)
        expect(page.get_by_text("Admin: sneh65 (sneh65@gmail.")).to_be_visible()

    with allure.step("Step 4: Default invoice download test"):
        page.get_by_role("button", name="Download Invoice").click()

        # expect_download() intercepts the browser download event to ensure it actually happens
        with page.expect_download() as download_info:
            page.get_by_label("Download Invoice").get_by_role("button", name="Download Invoice").click()
        
        # Extract the download object
        download = download_info.value
        
        # Assertion 1: Check if a file was actually downloaded by verifying it has a file name
        assert download.suggested_filename is not None, "❌ Download failed: No file detected."
        
        # Attach the filename to Allure report for proof
        allure.attach(
            download.suggested_filename, 
            name="Default Invoice Filename", 
            attachment_type=allure.attachment_type.TEXT
        )
        
        # Assertion 2: Verify the success toast message appeared in the UI
        expect(page.get_by_text("Invoice downloaded")).to_be_visible(timeout=5000)
        page.wait_for_timeout(1000) # Wait for toast message to disappear before next action

    with allure.step("Step 5: Specific period invoice download test"):
        page.get_by_role("button", name="Download Invoice").click()

        page.get_by_text("Select Period").click()
        page.get_by_role("combobox").first.select_option("2")
        
        # Dismissing the calendar/dropdown if necessary
        page.locator(".lucide.lucide-calendar").click()

        with page.expect_download() as specific_download_info:
            page.get_by_label("Download Invoice").get_by_role("button", name="Download Invoice").click()
        
        specific_download = specific_download_info.value
        
        # Assertion 1: Check if the file was downloaded
        assert specific_download.suggested_filename is not None, "❌ Download failed: No file detected for specific period."
        
        # Attach the specific period filename to Allure report
        allure.attach(
            specific_download.suggested_filename, 
            name="Specific Period Invoice Filename", 
            attachment_type=allure.attachment_type.TEXT
        )
        
        # Assertion 2: Verify success toast message again
        expect(page.get_by_text("Invoice downloaded")).to_be_visible(timeout=5000)