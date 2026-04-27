'''This test suite contains test cases related to the core AI generation workflow in the Infinity AI Chrome Extension, specifically validating the 'Run' action and its integration with the Upright platform.'''
from playwright.sync_api import expect
from utils.upright_utils import (
    navigate_and_filter_drafts, 
    select_product_and_category,
    handle_intermittent_upright_error
)

def test_ext_then_upright_flow(browser_context):
    """
    Validates the core workflow of the Infinity AI extension on the Upright platform.
    Ensures that clicking the 'Run' action successfully auto-fills product attributes.
    """
    context, extension_id, page_upright = browser_context

    # =========================
    # PRE-CONDITION SETUP
    # =========================
    # Execute shared navigation and selection logic via utility functions
    navigate_and_filter_drafts(page_upright)
    select_product_and_category(page_upright)

    # =========================
    # TEST EXECUTION & VALIDATION
    # =========================
    print("Triggering AI 'Run' action and waiting for results...")
    page_upright.get_by_role("button", name="Run").click()
    
    handle_intermittent_upright_error(page_upright)

    # Isolate the main product description field
    desc_field = page_upright.locator(".bp3-form-content > .bp3-input-group > .bp3-input").first
    
    # Validate that AI successfully populates the description field within the maximum allowable time
    expect(desc_field).not_to_be_empty(timeout=60000)  
    
    print("✅ Success! AI finished processing and fields are populated.")
    
    # Brief stabilization pause to observe populated data before teardown
    page_upright.wait_for_timeout(45000)