"""
This file contains test cases to verify the navigation links in the left panel of Infinity AI Admin UI.
"""
import pytest
import allure
from playwright.sync_api import expect
import re

# Login URL
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Navigation")
@allure.story("Sidebar Navigation Links")
@allure.title("Verify that all links in the left panel navigate to correct pages")
def test_admin_sidebar_navigation(clean_browser):
    """Test to verify that all links in the left panel navigate to correct pages."""
    page = clean_browser
    
    with allure.step("Step 1: Log in to access the dashboard"):
        page.goto(PORTAL_URL)
        page.get_by_role("textbox", name="User Name").fill("admin")
        page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
        page.get_by_role("button", name="Login").click()
        # Wait for the main dashboard to load
        expect(page).to_have_url(re.compile(r".*/admin/infinity-ai/users"), timeout=10000)

    with allure.step("Step 2: Check 'Organisations' link"):
        page.get_by_text("Organisations").first.click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/infinity-ai/organisations")
        
    with allure.step("Step 3: Check 'IA Users Settings' link"):
        page.get_by_text("IA Users Settings").click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/infinity-ai/user-settings")
        
    with allure.step("Step 4: Check 'Settings' link"):
        page.get_by_text("Settings", exact=True).click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/infinity-ai/settings")
        
    with allure.step("Step 5: Check 'Product Specs' link"):
        page.get_by_text("Product Specs").click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/infinity-ai/product-specs")
        
    with allure.step("Step 6: Check 'Top Products' link"):
        page.get_by_text("Top Products").click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/infinity-ai/top-products")
        
    with allure.step("Step 7: Check 'Users List' link"):
        page.get_by_text("Users List").click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/ai-lite/all-users")
        
    with allure.step("Step 8: Check AI-Lite 'Organisations' link"):
        page.get_by_text("Organisations").nth(1).click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/ai-lite/organisation")
        
    with allure.step("Step 9: Check '👥 Users' link"):
        page.get_by_text("👥Users").click()
        expect(page).to_have_url("https://infinity-ai-admin-ui-22967753267.us-central1.run.app/admin/infinity-ai/users")