import pytest
import allure
from playwright.sync_api import expect, sync_playwright
import re
import os

# --- Configurations ---
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"

def login_to_admin(page):
    """Helper function to perform login on the admin portal."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    
    # Wait for dashboard to load (assuming it redirects to /users or similar base page)
    expect(page).not_to_have_url(PORTAL_URL, timeout=15000)
    page.wait_for_timeout(2000)

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Credit Management")
@allure.story("Credit Usage Info Download")
@allure.title("Verify downloading of Credit Usage Info from the Admin Organisations tab")
def test_admin_credit_usage_download():
    """Test to verify downloading of Credit Usage Info from the Admin Organisations tab."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False, slow_mo=200, args=['--start-maximized'])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to admin dashboard"):
            login_to_admin(page)

        with allure.step("Step 2: Navigate to Organisations tab"):
            page.get_by_text("Organisations").first.click()
            page.wait_for_timeout(2000)
        
        with allure.step("Step 3: Open 'Credits Usage info' modal"):
            page.get_by_role("button", name="Credits Usage info").click()
            page.wait_for_timeout(1500)

        with allure.step("Step 4: Download Credit Usage Info file and verify cleanup"):
            with page.expect_download(timeout=15000) as download_info:
                page.get_by_role("button", name="Download Credit Usage Info").click()
            
            download = download_info.value
            
            # Save the downloaded file to a temporary location to verify it works
            download_path = os.path.join(os.getcwd(), download.suggested_filename)
            download.save_as(download_path)
            
            # Attach the downloaded filename to the Allure Report for proof
            allure.attach(
                download.suggested_filename, 
                name="Downloaded Credit Usage File", 
                attachment_type=allure.attachment_type.TEXT
            )
            
            # Cleanup: Delete the downloaded file so it doesn't clutter your repo
            if os.path.exists(download_path):
                os.remove(download_path)
        
        # Close context and browser safely
        context.close()
        browser.close()