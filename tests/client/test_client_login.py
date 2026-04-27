"""To check the client login functionality, we have two test cases:
1. test_client_login_success: This test verifies that a user can successfully log in with valid
   credentials. It checks that after clicking the login button, the user is redirected away from the login page.
2. test_client_login_invalid: This test verifies that login fails gracefully with invalid credentials.
   It checks that the user remains on the login page and optionally verifies that an error message is displayed.
"""
import pytest
import allure
from playwright.sync_api import expect
import re

# --- Constants ---
CLIENT_LOGIN_URL = "https://inifiniy-ai-ui-1.onrender.com/login"

# ==========================================
# TEST 1: POSITIVE LOGIN (VALID CREDENTIALS)
# ==========================================
@allure.epic("Client Portal")
@allure.feature("Authentication")
@allure.story("Login Validation")
@allure.title("Verify successful client login with valid credentials")
def test_client_login_success(clean_browser):
    """Test to verify successful client login with valid credentials."""
    page = clean_browser
    
    with allure.step("Step 1: Navigate to the client login page"):
        page.goto(CLIENT_LOGIN_URL)
    
    with allure.step("Step 2: Enter valid credentials"):
        page.get_by_role("textbox", name="User Name").fill("sneh65@gmail.com")
        page.get_by_role("textbox", name="Password").fill("123")
    
    with allure.step("Step 3: Click the Login button"):
        page.get_by_role("button", name="Login").click()
    
    with allure.step("Step 4: Verify successful redirection to the dashboard"):
        # We verify that after clicking login, the URL changes away from the login page
        expect(page).not_to_have_url(CLIENT_LOGIN_URL, timeout=10000)


# ==========================================
# TEST 2: NEGATIVE LOGIN (INVALID CREDENTIALS)
# ==========================================
@allure.epic("Client Portal")
@allure.feature("Authentication")
@allure.story("Login Validation")
@allure.title("Verify client login fails gracefully with invalid credentials")
def test_client_login_invalid(clean_browser):
    """Test to verify client login fails gracefully with invalid credentials."""
    page = clean_browser
    
    with allure.step("Step 1: Navigate to the client login page"):
        page.goto(CLIENT_LOGIN_URL)
    
    with allure.step("Step 2: Enter INVALID credentials"):
        page.get_by_role("textbox", name="User Name").fill("invalid_user@gmail.com")
        page.get_by_role("textbox", name="Password").fill("wrongpassword123")
    
    with allure.step("Step 3: Click the Login button"):
        page.get_by_role("button", name="Login").click()
    
    with allure.step("Step 4: Verify that the user remains on the login page"):
        expect(page).to_have_url(re.compile(r".*/login"), timeout=5000)
    
    with allure.step("Step 5: Verify correct error message appears"):
        expect(page.get_by_text("Username or password is incorrect")).to_be_visible(timeout=5000)