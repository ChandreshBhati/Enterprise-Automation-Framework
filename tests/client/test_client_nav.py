"""This test have navigation functionality of the client portal. It will check the navigation of all the tabs in the client portal."""
import pytest
import allure
from playwright.sync_api import expect
import re

# --- Constants ---
CLIENT_LOGIN_URL = "https://inifiniy-ai-ui-1.onrender.com/login"

def login_to_client(page):
    """Helper function to perform login on the client portal."""
    page.goto(CLIENT_LOGIN_URL)
    page.get_by_role("textbox", name="User Name").fill("sneh65@gmail.com")
    page.get_by_role("textbox", name="Password").fill("123")
    page.get_by_role("button", name="Login").click()
    
    # Wait for the dashboard to load by confirming we are no longer on the login page
    expect(page).not_to_have_url(CLIENT_LOGIN_URL, timeout=10000)


# --- Allure Decorators ---
@allure.epic("Client Portal")
@allure.feature("Navigation")
@allure.story("Sidebar Navigation")
@allure.title("Verify navigation across all tabs in the Client Dashboard")
def test_client_navigation(clean_browser):
    """Test to verify sidebar navigation across different tabs in the Client Dashboard."""
    
    page = clean_browser
    
    with allure.step("Step 1: Log in to the client dashboard"):
        login_to_client(page)
        # Wait a moment for the dashboard sidebar to fully render
        page.wait_for_timeout(2000)

    with allure.step("Step 2: Navigate to 'Users Settings' tab"):
        page.get_by_role("button", name="Users Settings").click(force=True)
        page.wait_for_timeout(1000) # Give UI time to render

    with allure.step("Step 3: Navigate to 'Auto Drafter Dashboard' tab"):
        page.get_by_role("button", name="Auto Drafter Dashboard").click(force=True)
        page.wait_for_timeout(1000)

    with allure.step("Step 4: Navigate to 'Auto Drafter Products' tab"):
        page.get_by_role("button", name="Auto Drafter Products").click(force=True)
        page.wait_for_timeout(1000)

    with allure.step("Step 5: Navigate to 'Org Settings' tab"):
        page.get_by_role("button", name="Org Settings").click(force=True)
        page.wait_for_timeout(1000)

    with allure.step("Step 6: Navigate to 'Save Payment Card' tab"):
        page.get_by_role("button", name="Save Payment Card").click(force=True)
        page.wait_for_timeout(1000)

    with allure.step("Step 7: Navigate to 'Setting' (General) tab"):
        # exact=True ensures it clicks 'Setting' and not 'Org Settings' or 'Users Settings' by mistake
        page.get_by_role("button", name="Setting", exact=True).click(force=True)
        page.wait_for_timeout(1000)