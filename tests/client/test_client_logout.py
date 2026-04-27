"""This test case verifies the successful logout from the Client Dashboard."""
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
@allure.feature("Authentication")
@allure.story("Logout Flow")
@allure.title("Verify successful logout from the Client Dashboard")
def test_client_logout():
    """Test to verify successful logout from the Client Dashboard."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to the client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Initiate and confirm logout process"):
            logout_button = page.get_by_role("button", name=re.compile(r"Log out", re.IGNORECASE))
            
            # Click 1: Open menu
            logout_button.first.click(force=True)
            page.wait_for_timeout(1000)
            
            # Click 2: Confirm Logout
            logout_button.last.click(force=True)
            page.wait_for_timeout(2000) # Wait for backend to clear session and redirect

        with allure.step("Step 3: Verify successful redirection and visibility of Login page elements"):
            # FIX: The application redirects to root "/" instead of "/login". 
            # So we verify the URL is either ending with "/login" or just "/"
            expect(page).to_have_url(re.compile(r"(/login|/)$"), timeout=5000)

            # Verifying text exactly as your codegen recorded to ensure the session is gone
            expect(page.get_by_role("heading", name=re.compile(r"InfinityAI", re.IGNORECASE)).first).to_be_visible(timeout=5000)
            expect(page.get_by_text("by Hammoq").first).to_be_visible()
            expect(page.get_by_text("User Name").first).to_be_visible()
        
        # Close context and browser safely
        context.close()
        browser.close()