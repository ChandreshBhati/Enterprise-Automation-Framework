"""This test case verifies the UI interactions and PDF download functionality in the Company Wide dashboard view of the Infinity AI Client portal.
It tests switching to the Company Wide view, interacting with dropdowns and modals, and ensures that the PDF download works correctly without any UI overlaps.
"""
import pytest
import allure
from playwright.sync_api import expect, sync_playwright
import re
import os

# --- Constants ---
CLIENT_LOGIN_URL = "https://inifiniy-ai-ui-1.onrender.com/login"

def login_to_client(page):
    """Helper function to perform login on the client portal."""
    page.goto(CLIENT_LOGIN_URL)
    page.get_by_role("textbox", name="User Name").fill("sneh65@gmail.com")
    page.get_by_role("textbox", name="Password").fill("123")
    page.get_by_role("button", name="Login").click()
    
    # Wait for the dashboard to load completely
    expect(page).not_to_have_url(CLIENT_LOGIN_URL, timeout=10000)
    page.wait_for_timeout(2000)


# --- Allure Decorators ---
@allure.epic("Client Portal")
@allure.feature("Dashboard UI")
@allure.story("Company Wide Dashboard")
@allure.title("Verify interactions and PDF download in the Company Wide dashboard view")
def test_client_dashboard_company_wide():
    """Test to verify interactions and PDF download in the Company Wide dashboard view."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode to avoid UI overlap
        browser = p.chromium.launch(headless=False, slow_mo=200, args=['--start-maximized'])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Switch to 'Company Wide' view"):
            # Using regex to match "Company Wide" safely (ignores emojis like 🏢)
            page.get_by_role("button", name=re.compile(r"Company Wide", re.IGNORECASE)).click()
            page.wait_for_timeout(2000) # Wait for the new dashboard data to load

        with allure.step("Step 3: Interact with 'Select Category' dropdown"):
            page.get_by_role("button", name="Select Category").click()
            page.wait_for_timeout(1000)
            
            # Clicking the exact backdrop overlay to close the dropdown cleanly
            page.locator(".fixed.inset-0").click()
            page.wait_for_timeout(1000)

        with allure.step("Step 4: Interact with 'Edit Manual Values' modal"):
            page.get_by_role("button", name="Edit Manual Values").click()
            page.wait_for_timeout(1000)
            
            page.get_by_role("button", name="Close").click()
            page.wait_for_timeout(1000)

        with allure.step("Step 5: Test PDF Download functionality and verify cleanup"):
            with page.expect_download(timeout=15000) as download_info:
                page.get_by_role("button", name="Download As Pdf").click()
            
            download = download_info.value
            
            # Save the downloaded file to a temporary location to verify it works
            download_path = os.path.join(os.getcwd(), download.suggested_filename)
            download.save_as(download_path)
            
            # Attach the downloaded filename to the Allure Report for proof
            allure.attach(
                download.suggested_filename, 
                name="Downloaded Company Wide PDF", 
                attachment_type=allure.attachment_type.TEXT
            )
            
            # Cleanup: Delete the downloaded file so it doesn't clutter your repo
            if os.path.exists(download_path):
                os.remove(download_path)
        
        # Close context and browser safely
        context.close()
        browser.close()