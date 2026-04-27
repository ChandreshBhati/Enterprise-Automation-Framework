"""This contain all button on the client dashboard and also the download pdf functionality of the client dashboard. 
It will check the visibility of all the buttons on the client dashboard and also check the download pdf functionality of the client dashboard.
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
@allure.story("Dashboard Components & PDF Download")
@allure.title("Verify visibility, interaction of dashboard buttons, and PDF download")
def test_client_dashboard_buttons_and_download():
    """Test to verify visibility, interaction of dashboard buttons, and PDF download."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False, slow_mo=200, args=['--start-maximized'])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Verify header visibility"):
            expect(page.get_by_text(re.compile(r"Infinity AI", re.IGNORECASE)).first).to_be_visible()

        with allure.step("Step 3: Interact with 'Select Category' dropdown"):
            page.get_by_role("button", name="Select Category").click()
            page.wait_for_timeout(1000)
            
            # FIX: Clicking the exact backdrop overlay to close the dropdown cleanly
            page.locator(".fixed.inset-0").click()
            page.wait_for_timeout(1000)

        with allure.step("Step 4: Interact with 'Edit Manual Values for Org' modal"):
            # Normal click use kiya hai bina force=True ke
            page.get_by_role("button", name="Edit Manual Values for Org").click()
            page.wait_for_timeout(1000)
            
            page.get_by_role("button", name="Close").click()
            page.wait_for_timeout(1000)

        with allure.step("Step 5: Interact with Profile dropdown"):
            page.get_by_role("button", name=re.compile(r"sneh66", re.IGNORECASE)).click()
            page.wait_for_timeout(1000)
            
            # FIX: Clicking the exact backdrop overlay again to close the profile dropdown
            page.locator(".fixed.inset-0").click()
            page.wait_for_timeout(1000)

        with allure.step("Step 6: Verify Alias Text & Modal visibility"):
            expect(page.locator("div").filter(has_text=re.compile(r"^No Upright alias linked for this user$")).first).to_be_visible()

            page.get_by_role("button", name="Edit Upright Alias").click()
            page.wait_for_timeout(1000)
            page.get_by_role("button", name="Close").click()
            page.wait_for_timeout(1000)

        with allure.step("Step 7: Test 'Download As Pdf' functionality and verify cleanup"):
            with page.expect_download(timeout=15000) as download_info:
                page.get_by_role("button", name="Download As Pdf").click()
            
            download = download_info.value
            
            # Save the downloaded file to a temporary location to verify it works
            download_path = os.path.join(os.getcwd(), download.suggested_filename)
            download.save_as(download_path)
            
            # Attach the downloaded filename to the Allure Report for proof
            allure.attach(
                download.suggested_filename, 
                name="Downloaded Dashboard PDF", 
                attachment_type=allure.attachment_type.TEXT
            )
            
            # Cleanup: Delete the downloaded file so it doesn't clutter your repo
            if os.path.exists(download_path):
                os.remove(download_path)
        
        # Close context and browser safely
        context.close()
        browser.close()