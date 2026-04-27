"""
This test case verifies the user details and change/revert password functionality in the Setting tab of the Infinity AI Client UI.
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
@allure.feature("Account Settings")
@allure.story("Change Password")
@allure.title("Verify user details and change/revert password in the Setting tab")
def test_client_settings_change_password():
    """Test to verify user details and change/revert password in the Setting tab."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Navigate to 'Setting' tab"):
            page.get_by_role("button", name="Setting", exact=True).click(force=True)
            page.wait_for_timeout(2000)

        with allure.step("Step 3: Verify initial Organisation details"):
            expect(page.get_by_text(re.compile(r"Oraganisation|Organisation", re.IGNORECASE)).first).to_be_visible(timeout=5000)
            expect(page.get_by_role("cell", name=re.compile(r"sneh65")).first).to_be_visible()
            expect(page.get_by_text("sneh65@gmail.com").first).to_be_visible()

        with allure.step("Step 4: Action 1 - Change Password to '6666'"):
            menu_toggle_btn = page.get_by_role("button").filter(has_text=re.compile(r"^$"))
            
            if menu_toggle_btn.nth(1).is_visible():
                menu_toggle_btn.nth(1).click(force=True)
                page.wait_for_timeout(1000)

            page.get_by_role("button", name="Change Password").nth(1).click(force=True)
            page.wait_for_timeout(1000)

            page.get_by_role("textbox", name="Enter new password").fill("6666")
            page.wait_for_timeout(500)
            page.get_by_role("textbox", name="Confirm new password").fill("6666")
            page.wait_for_timeout(500)
            
            # Submitting the form
            page.get_by_role("button", name="Submit").click(force=True)
            page.wait_for_timeout(3000) # Increased wait for backend API
            
            # Pressing Escape safely closes any success toast or modal that might overlap the text
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

        with allure.step("Step 5: Verify the updated information on screen"):
            expect(page.get_by_text("6666").first).to_be_visible(timeout=10000)
            expect(page.get_by_text("sneh66@gmail.com").first).to_be_visible()
            expect(page.get_by_role("cell", name="sneh66", exact=True).first).to_be_visible()

        with allure.step("Step 6: Action 2 - Revert password back to '1234'"):
            if menu_toggle_btn.nth(1).is_visible():
                menu_toggle_btn.nth(1).click(force=True)
                page.wait_for_timeout(1000)

            page.get_by_role("button", name="Change Password").nth(1).click(force=True)
            page.wait_for_timeout(1000)

            page.get_by_role("textbox", name="Enter new password").fill("1234")
            page.wait_for_timeout(500)
            page.get_by_role("textbox", name="Confirm new password").fill("1234")
            page.wait_for_timeout(500)
            
            # Submitting the revert
            page.get_by_role("button", name="Submit").click(force=True)
            page.wait_for_timeout(3000) # Wait for backend API to update
            
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

        with allure.step("Step 7: Verify reverted state (Teardown validation)"):
            # RE-ADDED FROM YOUR CODEGEN: Clicking the empty button to unmask/refresh the password table cell
            if menu_toggle_btn.nth(1).is_visible():
                menu_toggle_btn.nth(1).click(force=True)
                page.wait_for_timeout(1000)

            # Increased timeout to 10 seconds to allow the DOM to fully render the text
            expect(page.get_by_text("1234").first).to_be_visible(timeout=10000)
        
        context.close()
        browser.close()