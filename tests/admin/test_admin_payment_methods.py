"""This test suite contains test cases related to payment methods functionality in the Infinity AI Admin UI."""
import pytest
import allure
from playwright.sync_api import expect
import re

PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = re.compile(r".*/admin/infinity-ai/users")

def login_to_admin(page):
    """Helper function to perform login."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Payment Methods")
@allure.story("Empty State Verification")
@allure.title("Verify the Payment Methods modal shows empty state when no cards are added")
def test_admin_payment_methods_empty_state(clean_browser):
    """Test to verify the Payment Methods modal shows empty state when no cards are added."""
    page = clean_browser
    
    with allure.step("Step 1: Log in to the admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Navigate to 'Organisations' tab"):
        page.get_by_text("Organisations").first.click()
        page.wait_for_timeout(2000) # Wait for organisations list to load

    with allure.step("Step 3: Select target test organisation 'HammoqTech65'"):
        page.get_by_text("HammoqTech65Admin:").click()
        # Assert we successfully opened the details for HammoqTech65
        expect(page.get_by_role("heading", name="HammoqTech65")).to_be_visible(timeout=5000)

    with allure.step("Step 4: Open 'Payment Methods' modal"):
        page.get_by_role("button", name="Payment Methods").click()
        page.wait_for_timeout(1000) # Give modal a second to render

    with allure.step("Step 5: Verify empty state message"):
        # Using Regex to find just the relevant part of the text, ignoring extra characters
        empty_message = page.get_by_text(re.compile(r"No payment methods found", re.IGNORECASE))
        
        # Assertion 1: Verify the text is visible
        expect(empty_message.first).to_be_visible(timeout=5000)

    with allure.step("Step 6: Close the modal"):
        page.get_by_role("button", name="Close").click()
        page.wait_for_timeout(1000) # Wait for closing animation
        
        # Assertion 2: Verify the modal actually closed by checking the message is hidden
        expect(empty_message.first).to_be_hidden(timeout=5000)