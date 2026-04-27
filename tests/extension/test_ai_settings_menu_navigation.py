'''This test suite contains test cases related to the navigation of the settings menu in the Infinity AI Chrome Extension.'''
from playwright.sync_api import expect

def test_extension_settings_navigation(browser_context):
    """
    Validates the main settings navigation menu in the Infinity AI extension.
    Ensures that the Hamburger menu opens the settings and the Back button works.
    """
    # 1. Unpack our pre-authenticated browser session
    context, extension_id, page_upright = browser_context

    print("\nOpening the pre-authenticated Extension UI...")
    page_ext = context.new_page()
    page_ext.goto(f"chrome-extension://{extension_id}/index.html")
    page_ext.wait_for_load_state("load")

    # Ensure the main dashboard is fully loaded before trying to click anything
    expect(page_ext.get_by_text("Available Credits:")).to_be_visible(timeout=5000)

    print("Clicking the Settings (Hamburger) menu...")
    # Using the locator from your Codegen to click the Hamburger icon
    page_ext.get_by_role("img").first.click()

    print("Verifying Settings Menu Categories are visible...")
    # Validate that all expected settings categories rendered successfully
    expect(page_ext.get_by_text("Marketplace Settings")).to_be_visible()
    expect(page_ext.get_by_text("Agent Settings", exact=True)).to_be_visible()
    expect(page_ext.get_by_text("Account Settings")).to_be_visible()

    print("Clicking 'Back' to return to the main menu...")
    page_ext.get_by_text("Back").click()

    print("Verifying successful return to the main dashboard...")
    # If the back button worked, we should see the credits again
    expect(page_ext.get_by_text("Available Credits:")).to_be_visible()
    
    print("✅ Settings menu navigation verified successfully.")
    
    # Close the tab to keep our test environment clean
    page_ext.close()