"""
This test suite focuses on validating the 'More Settings' functionality for individual users in the Infinity AI Client UI. 
It tests the ability to modify specific settings for each user, such as toggling AI-generated descriptions, and ensures that changes are saved correctly. 
The suite also includes a teardown step to revert any changes made during the test to maintain a consistent testing environment.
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
    page.get_by_role("textbox", name="User Name").fill("sneh65@gmail.com")
    page.get_by_role("textbox", name="Password").fill("123")
    page.get_by_role("button", name="Login").click()
    
    # Wait for dashboard to load
    expect(page).not_to_have_url(CLIENT_LOGIN_URL, timeout=10000)
    page.wait_for_timeout(2000)

# --- Allure Decorators ---
@allure.epic("Client Portal")
@allure.feature("Users Settings")
@allure.story("Individual User Settings")
@allure.title("Verify individual 'More Settings' modifications for users")
def test_client_user_more_settings():
    """Test to verify individual 'More Settings' modifications for users."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in and navigate to 'Users Settings' tab"):
            login_to_client(page)
            
            # Since the codegen started at base URL, we ensure we are on the right tab
            if page.get_by_role("button", name="Users Settings").is_visible():
                page.get_by_role("button", name="Users Settings").click(force=True)
                page.wait_for_timeout(2000)

        with allure.step("Step 2: Modify and verify 'More Settings' for the FIRST user"):
            page.get_by_role("button", name="More Settings").first.click(force=True)
            page.wait_for_timeout(1000)
            
            # Click the toggle inside the modal
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(500)
            
            # Save the changes
            page.get_by_role("button", name="Save", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            
            # Close the modal (Using Escape as a clean universal fallback)
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

            # Verify the change was saved for User 1
            page.get_by_role("button", name="More Settings").first.click(force=True)
            page.wait_for_timeout(1000)
            
            ai_description_locator = page.locator("div").filter(has_text=re.compile(r"^AI DescriptionEnable AI-generated descriptions$")).nth(2)
            expect(ai_description_locator).to_be_visible(timeout=5000)
            
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

        with allure.step("Step 3: Modify and verify 'More Settings' for the SECOND user"):
            # .nth(1) means the 2nd 'More Settings' button on the page
            page.get_by_role("button", name="More Settings").nth(1).click(force=True)
            page.wait_for_timeout(1000)
            
            # Click the toggle
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(500)
            
            # Save the changes
            page.get_by_role("button", name="Save", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            
            # If 'Cancel' button is still visible, use it to close the modal (as per your codegen)
            if page.get_by_role("button", name="Cancel").is_visible():
                page.get_by_role("button", name="Cancel").click(force=True)
            page.keyboard.press("Escape") # Safety fallback
            page.wait_for_timeout(1000)

            # Verify the change was saved for User 2
            page.get_by_role("button", name="More Settings").nth(1).click(force=True)
            page.wait_for_timeout(1000)
            
            expect(ai_description_locator).to_be_visible(timeout=5000)
            
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

        with allure.step("Step 4: Teardown - Revert settings back to original state for BOTH users"):
            # Revert User 1
            page.get_by_role("button", name="More Settings").first.click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(500)
            page.get_by_role("button", name="Save", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

            # Revert User 2
            page.get_by_role("button", name="More Settings").nth(1).click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(500)
            page.get_by_role("button", name="Save", exact=True).click(force=True)
            page.wait_for_timeout(1000)
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)
        
        # Close context and browser safely
        context.close()
        browser.close()