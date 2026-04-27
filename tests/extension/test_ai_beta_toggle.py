'''This test suite contains test cases related to the Beta AI toggle functionality in the Infinity AI Chrome Extension.'''
from playwright.sync_api import expect

def test_beta_ai_toggle_workflow(browser_context):
    """
    Validates the 'Beta AI' toggle within the extension settings.
    Ensures that disabling Beta AI removes 'Lots' and 'Collectibles' from the 
    Upright floating panel, and enabling it restores them.
    """
    context, extension_id, page_upright = browser_context

    # =========================
    # SETUP OUR TWO TABS
    # =========================
    print("\nSetting up Extension and Upright tabs...")
    
    # Tab 1: Upright Dashboard (Already logged in via conftest.py)
    page_upright.goto("https://app.uprightlabs.com/")
    page_upright.wait_for_load_state("load")

    # Tab 2: Open Extension UI in a NEW tab and keep it open
    page_ext = context.new_page()
    page_ext.goto(f"chrome-extension://{extension_id}/index.html")
    page_ext.wait_for_load_state("load")

    # =========================
    # 2. VERIFY DEFAULT STATE (BETA AI = ON)
    # =========================
    print("Verifying default state: Beta AI should be ON...")
    page_ext.bring_to_front()
    
    # Validate the text says it is enabled
    expect(page_ext.get_by_text("Beta AI is enabled.")).to_be_visible(timeout=3000)

    print("Switching to Upright to verify all 4 buttons exist...")
    page_upright.bring_to_front()
    
    # Assert all 4 buttons are present on the floating panel
    expect(page_upright.get_by_role("button", name="Run")).to_be_visible()
    expect(page_upright.get_by_role("button", name="Lots")).to_be_visible()
    expect(page_upright.get_by_role("button", name="Collectibles")).to_be_visible()
    expect(page_upright.get_by_role("button", name="QA")).to_be_visible()

    # =========================
    # TOGGLE BETA AI OFF
    # =========================
    print("Switching back to Extension and toggling Beta AI OFF...")
    page_ext.bring_to_front()
    
    # Click the toggle button (Using the locator from your Inspector)
    page_ext.locator("span").first.click() 
    
    # Validate the text changes instantly
    expect(page_ext.get_by_text("Enable Beta AI to test the")).to_be_visible(timeout=3000)

    # =========================
    # VERIFY UPRIGHT PANEL (BETA AI = OFF)
    # =========================
    print("Switching to Upright, REFRESHING, and verifying buttons...")
    page_upright.bring_to_front()
    
    # The extension specifically says "Refresh Page to sync", so we must reload!
    page_upright.reload()
    page_upright.wait_for_load_state("load")

    # Positive Assertions: Run and QA must still be there
    expect(page_upright.get_by_role("button", name="Run")).to_be_visible(timeout=10000)
    expect(page_upright.get_by_role("button", name="QA")).to_be_visible()
    
    # NEGATIVE ASSERTIONS: Lots and Collectibles MUST BE GONE
    # expect().to_be_hidden() is the best way to prove something was removed from the UI
    expect(page_upright.get_by_role("button", name="Lots")).to_be_hidden()
    expect(page_upright.get_by_role("button", name="Collectibles")).to_be_hidden()
    print("✅ Success: Lots and Collectibles successfully hidden when Beta AI is OFF.")

    # =========================
    # TOGGLE BETA AI BACK ON
    # =========================
    print("Switching back to Extension and toggling Beta AI ON...")
    page_ext.bring_to_front()
    page_ext.locator("span").first.click()
    expect(page_ext.get_by_text("Beta AI is enabled.")).to_be_visible(timeout=3000)

    # =========================
    # VERIFY UPRIGHT PANEL RESTORED
    # =========================
    print("Switching to Upright, REFRESHING, and verifying buttons restored...")
    page_upright.bring_to_front()
    page_upright.reload()
    page_upright.wait_for_load_state("load")

    # Assert all 4 buttons are back
    expect(page_upright.get_by_role("button", name="Run")).to_be_visible(timeout=10000)
    expect(page_upright.get_by_role("button", name="Lots")).to_be_visible()
    expect(page_upright.get_by_role("button", name="Collectibles")).to_be_visible()
    expect(page_upright.get_by_role("button", name="QA")).to_be_visible()
    
    print("✅ Success: All 4 buttons restored when Beta AI is ON. Test Passed!")

    # Close the extension tab before finishing the test to keep things clean
    page_ext.close()