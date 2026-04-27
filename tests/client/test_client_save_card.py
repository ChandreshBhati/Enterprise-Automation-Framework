"""This test contain the save payment card functionality of the client portal."""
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
@allure.feature("Billing & Payments")
@allure.story("Save Payment Card")
@allure.title("Verify navigation to Save Payment Card and opening the Add New Card modal")
def test_client_save_payment_card():
    """Test to verify navigation to Save Payment Card and opening the Add New Card modal."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Navigate to 'Save Payment Card' tab"):
            page.get_by_role("button", name="Save Payment Card").click(force=True)
            page.wait_for_timeout(2000)

            # Verify we are on the right page
            expect(page.get_by_role("heading", name="Payment methods")).to_be_visible(timeout=5000)

        with allure.step("Step 3: Open 'Add New Card' modal"):
            page.get_by_role("button", name="Add new card").click(force=True)
            page.wait_for_timeout(1000)

            # Verify the 'New card' modal or section is visible
            new_card_locator = page.locator("div").filter(has_text=re.compile(r"^New card$")).first
            expect(new_card_locator).to_be_visible(timeout=5000)
            new_card_locator.click(force=True) # Matching your codegen interaction
            page.wait_for_timeout(1000)

        with allure.step("Step 4: Close the 'Add new card' modal safely"):
            # Clicking the 'X' icon (empty text button) from codegen
            close_button = page.get_by_role("button").filter(has_text=re.compile(r"^$")).first
            if close_button.is_visible():
                close_button.click(force=True)
            
            # Fallback to Escape key to ensure the modal closes cleanly
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)

            # Final verification that we are still on the Payment methods page
            expect(page.get_by_role("heading", name="Payment methods")).to_be_visible()
        
        # Close context and browser safely
        context.close()
        browser.close()