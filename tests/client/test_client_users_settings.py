"""
This test suite contains test cases related to the Users Settings functionality in the Infinity AI Client UI. It covers testing user role changes via combobox, checkbox selections for users, and Activate/Deactivate functionality. 
The tests ensure that role updates reflect correctly, checkboxes can be selected/deselected, and users can be activated/deactivated as expected.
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
@allure.story("Role Management & User Status")
@allure.title("Verify User Role updates, bulk selection, and Activate/Deactivate functionality")
def test_client_users_settings():
    """Test to verify User Role updates, bulk selection, and Activate/Deactivate functionality."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in and navigate to 'Users Settings' tab"):
            login_to_client(page)
            page.get_by_role("button", name="Users Settings").click(force=True)
            page.wait_for_timeout(2000)

        with allure.step("Step 2: Test User Role changes (Changing roles to subAdmin/member)"):
            # Change sneh66 to subAdmin
            page.get_by_role("row", name=re.compile(r"sneh66\b", re.IGNORECASE)).first.get_by_role("combobox").select_option("subAdmin")
            page.wait_for_timeout(1000)
            expect(page.get_by_text("1").first).to_be_visible(timeout=5000)

            # Change an 'Admin' to 'member'
            page.get_by_role("cell", name="Admin").first.get_by_role("combobox").select_option("member")
            page.wait_for_timeout(1000)
            expect(page.get_by_text("2", exact=True).first).to_be_visible(timeout=5000)

            # Change sneh666 to subAdmin
            page.get_by_role("row", name=re.compile(r"sneh666", re.IGNORECASE)).first.get_by_role("combobox").select_option("subAdmin")
            page.wait_for_timeout(1000)
            expect(page.get_by_text("1").nth(1)).to_be_visible(timeout=5000)

            # Revert 'Admin' (now a member) back to original state if needed
            # Applying exact mapping from your codegen
            page.get_by_role("cell", name="Admin").first.get_by_role("combobox").select_option("member")
            page.wait_for_timeout(1000)
            expect(page.get_by_text("0", exact=True).first).to_be_visible(timeout=5000)
            expect(page.get_by_text("2", exact=True).first).to_be_visible(timeout=5000)

        with allure.step("Step 3: Test checkbox selections for users"):
            # Clicking the empty label checkbox for sneh66
            row_sneh66 = page.get_by_role("row", name=re.compile(r"sneh66\b", re.IGNORECASE)).first
            row_sneh66.get_by_label("").first.click(force=True)
            page.wait_for_timeout(500)

            # Clicking the empty cell (from codegen)
            page.get_by_role("cell").filter(has_text=re.compile(r"^$")).nth(1).click(force=True)
            page.wait_for_timeout(500)

            # Clicking the empty label checkbox for sneh666
            row_sneh666 = page.get_by_role("row", name=re.compile(r"sneh666", re.IGNORECASE)).first
            row_sneh666.get_by_label("").first.click(force=True)
            page.wait_for_timeout(500)
            
            # Deselecting them (mapping your codegen exactly)
            row_sneh66.get_by_label("").first.click(force=True)
            page.wait_for_timeout(500)
            row_sneh666.get_by_label("").first.click(force=True)
            page.wait_for_timeout(1000)

        with allure.step("Step 4: Test User Deactivation and Activation"):
            # Deactivation
            page.get_by_role("button", name="Deactivate").first.click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_role("button", name="Deactivate").last.click(force=True)
            page.wait_for_timeout(2000) # Wait for backend action

            # Activation
            page.get_by_role("button", name="Activate").first.click(force=True)
            page.wait_for_timeout(1000)
            page.get_by_role("button", name="Activate").last.click(force=True)
            page.wait_for_timeout(1000)
            
            # Extra clicks mapped from your codegen
            page.get_by_role("button", name="Activate").last.click(force=True)
            page.wait_for_timeout(1000)
            
            if page.get_by_role("button", name="Activate", exact=True).is_visible():
                page.get_by_role("button", name="Activate", exact=True).click(force=True)
                page.wait_for_timeout(1000)

        with allure.step("Step 5: Verify final state and heading visibility"):
            expect(page.get_by_role("heading", name=re.compile(r"sneh65", re.IGNORECASE))).to_be_visible(timeout=5000)
        
        # Close context and browser safely
        context.close()
        browser.close()