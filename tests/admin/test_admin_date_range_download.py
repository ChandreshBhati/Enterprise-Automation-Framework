import pytest
import allure
from playwright.sync_api import expect, sync_playwright
import os

# --- Constants ---
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"

def login_to_admin(page):
    """Helper function to perform login on the admin portal."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    
    # Wait for dashboard to load safely
    expect(page).not_to_have_url(PORTAL_URL, timeout=15000)
    page.wait_for_timeout(2000)

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Reports & Analytics")
@allure.story("Date Range Report Download")
@allure.title("Verify downloading reports using the 'Select Date Range & Download' feature")
def test_admin_date_range_download():
    """Test to verify downloading reports using the 'Select Date Range & Download' feature."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to admin dashboard"):
            login_to_admin(page)

        with allure.step("Step 2: Navigate to Organisations tab"):
            page.get_by_text("Organisations").first.click()
            page.wait_for_timeout(2000)
        
        with allure.step("Step 3: Open 'Select Date Range & Download' modal"):
            page.get_by_role("button", name="Select Date Range & Download").click()
            # Wait for the modal or date picker popup to open
            page.wait_for_timeout(1000)

        with allure.step("Step 4: Download report and verify file cleanup"):
            with page.expect_download(timeout=30000) as download_info:
                page.get_by_role("button", name="Download", exact=True).click()
            
            download = download_info.value
            
            # Save the downloaded file to a temporary location to verify it works
            download_path = os.path.join(os.getcwd(), download.suggested_filename)
            download.save_as(download_path)
            
            # Attach the downloaded filename to the Allure Report for proof
            allure.attach(
                download.suggested_filename, 
                name="Downloaded Date Range Report File", 
                attachment_type=allure.attachment_type.TEXT
            )
            
            # Cleanup: Delete the downloaded file so it doesn't clutter your repo
            if os.path.exists(download_path):
                os.remove(download_path)
        
        # Close context and browser safely
        context.close()
        browser.close()