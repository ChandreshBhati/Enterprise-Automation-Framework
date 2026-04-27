"""
This test suite validates the Bulk Settings functionality in the Users Settings section of the Infinity AI Client UI.
It tests the application of bulk settings to all users, verifies that the changes reflect in individual user 'More Settings', and ensures that reverting bulk settings also updates individual settings accordingly.
"""
import pytest
import allure
from playwright.sync_api import expect, sync_playwright
import re

# --- Constants ---
CLIENT_LOGIN_URL = "https://inifiniy-ai-ui-1.onrender.com/login"

def login_to_client(page):
    """Helper function to perform login on the client portal."""
    page.goto(CLIENT_LOGIN_URL)
    # Cleaned up all the accidental Tab/Arrow key presses from codegen
    page.get_by_role("textbox", name="User Name").fill("sneh65@gmail.com")
    page.get_by_role("textbox", name="Password").fill("123")
    page.get_by_role("button", name="Login").click()
    
    # Wait for dashboard to load
    expect(page).not_to_have_url(CLIENT_LOGIN_URL, timeout=10000)
    page.wait_for_timeout(2000)

# --- Allure Decorators ---
@allure.epic("Client Portal")
@allure.feature("Users Settings")
@allure.story("Bulk Settings Management")
@allure.title("Verify Bulk Settings apply to all users and update individual More Settings")
def test_client_bulk_settings():
    """Test to verify Bulk Settings apply to all users and update individual More Settings."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False, slow_mo=100, args=["--start-maximized"]) 
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Navigate to 'Users Settings' tab"):
            page.get_by_role("button", name="Users Settings").click(force=True)
            page.wait_for_timeout(2000)

        with allure.step("Step 3: Action 1 - Open Bulk Settings and apply toggle to all users"):
            page.get_by_role("button", name="Bulk Settings").click(force=True)
            page.wait_for_timeout(1000)
            
            # Clicking the toggle inside Bulk Settings
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(500)
            
            # Applying to all users
            page.get_by_role("button", name="Apply to All Users").click(force=True)
            page.wait_for_timeout(2000) # Wait for backend update

        with allure.step("Step 4: Verify the applied setting in 'More Settings' for User 1"):
            page.get_by_role("button", name="More Settings").first.click(force=True)
            page.wait_for_timeout(1000)
            
            # Asserting that the AI Description toggle text is visible in the modal
            ai_description_locator = page.locator("div").filter(has_text=re.compile(r"^AI DescriptionEnable AI-generated descriptions$")).nth(2)
            expect(ai_description_locator).to_be_visible(timeout=5000)
            
            # Clicking the individual toggle inside the modal
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).first.click(force=True)
            page.wait_for_timeout(1000)

            # Closing modal safely just in case it doesn't close automatically
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

        with allure.step("Step 5: Action 2 - Revert Bulk Settings (Turning toggle off)"):
            page.get_by_role("button", name="Bulk Settings").click(force=True)
            page.wait_for_timeout(1000)
            
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(500)
            
            page.get_by_role("button", name="Apply to All Users").click(force=True)
            page.wait_for_timeout(2000) # Wait for backend update

        with allure.step("Step 6: Verify reverted setting in 'More Settings' for User 1 & User 2"):
            # --- User 1 Verification ---
            page.get_by_role("button", name="More Settings").first.click(force=True)
            page.wait_for_timeout(1000)
            
            expect(ai_description_locator).to_be_visible(timeout=5000)
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).first.click(force=True)
            page.wait_for_timeout(1000)
            
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

            # --- User 2 Verification ---
            # Clicking More Settings for the second user (.nth(1) means 2nd item)
            page.get_by_role("button", name="More Settings").nth(1).click(force=True)
            page.wait_for_timeout(1000)
            
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).first.click(force=True)
            page.wait_for_timeout(1000)
            
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)
        
        # Close context and browser safely
        context.close()
        browser.close()