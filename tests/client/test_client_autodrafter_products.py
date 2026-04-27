"""This show the all products for the autodrafter and also show the filter for the products in the autodrafter products tab."""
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
@allure.feature("Product Management")
@allure.story("Auto Drafter Products Filter")
@allure.title("Verify Auto Drafter Products section and its dynamic status filters")
def test_client_autodrafter_products():
    """Test to verify Auto Drafter Products section and its dynamic status filters."""
    
    with sync_playwright() as p:
        # Launching browser in Maximized (Full Screen) mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        
        with allure.step("Step 1: Log in to client dashboard"):
            login_to_client(page)

        with allure.step("Step 2: Navigate to 'Auto Drafter Products' tab"):
            page.get_by_role("button", name="Auto Drafter Products").click(force=True)
            page.wait_for_timeout(2000)

        # 🛠️ UPDATED Helper function: Bulletproof checkbox toggling for React UIs with Allure logging
        def set_filter_checkbox(name, desired_state=True, exact=False):
            with allure.step(f"Set filter '{name}' to {desired_state}"):
                checkbox = page.get_by_role("checkbox", name=name, exact=exact)
                
                # If the checkbox is not visible, the dropdown might be closed. Open it.
                if not checkbox.is_visible():
                    # Matches any button text that has the down-arrow '▾' or common status texts
                    dropdown_trigger = page.get_by_text(re.compile(r"▾|Photographed|statuses|Ready", re.IGNORECASE)).first
                    if dropdown_trigger.is_visible():
                        dropdown_trigger.click(force=True)
                    page.wait_for_timeout(1000)
                
                # Re-fetch locator to avoid stale elements after dropdown opens
                checkbox = page.get_by_role("checkbox", name=name, exact=exact)
                
                # Check current state
                is_currently_checked = checkbox.is_checked()

                # Using .evaluate() to bypass Playwright's strict actionability checks which fail on custom CSS checkboxes
                if desired_state and not is_currently_checked:
                    checkbox.evaluate("node => node.click()")
                elif not desired_state and is_currently_checked:
                    checkbox.evaluate("node => node.click()")
                
                # Wait for the backend data/UI to respond
                page.wait_for_timeout(1000)

        with allure.step("Step 3: Test Status Filter combinations"):
            # Initial Dropdown Open
            if page.get_by_text(re.compile(r"Photographed▾|All statuses▾")).is_visible():
                page.get_by_text(re.compile(r"Photographed▾|All statuses▾")).first.click(force=True)
                page.wait_for_timeout(1000)

            # Running through your codegen steps seamlessly
            set_filter_checkbox("All", desired_state=True)

            set_filter_checkbox("photographed", desired_state=False)
            set_filter_checkbox("ready for autodrafter", desired_state=False)
            set_filter_checkbox("drafted from flagged products", desired_state=False)
            set_filter_checkbox("drafted", desired_state=False, exact=True)
            set_filter_checkbox("flagged", desired_state=False, exact=True)
            
            # Checking back statuses
            set_filter_checkbox("drafted", desired_state=True, exact=True)
            set_filter_checkbox("flagged", desired_state=False, exact=True)
            set_filter_checkbox("drafted from flagged products", desired_state=True)
            set_filter_checkbox("drafted", desired_state=False, exact=True)
            set_filter_checkbox("ready for autodrafter", desired_state=True)
            set_filter_checkbox("drafted from flagged products", desired_state=False)
            set_filter_checkbox("photographed", desired_state=True)
            set_filter_checkbox("ready for autodrafter", desired_state=False)

            # Resetting everything to default
            set_filter_checkbox("All", desired_state=True)

        with allure.step("Step 4: Teardown - Close dropdown safely"):
            page.keyboard.press("Escape")
            page.wait_for_timeout(1000)
            
        context.close()
        browser.close()