'''This test suite contains test cases related to the Collectibles functionality in the Infinity AI Chrome Extension.'''
from playwright.sync_api import expect
from utils.upright_utils import (
    navigate_and_filter_drafts,
    select_product_and_category,
    handle_intermittent_upright_error
)

def test_ext_then_upright_flow(browser_context):
    """
    Validates the 'Lots' workflow of the Infinity AI extension.
    Ensures that clicking the 'Lots' button successfully auto-fills product attributes.
    """
    context, extension_id, page_upright = browser_context

    # =========================
    # PRE-CONDITION SETUP
    # =========================
    # Reusing our robust helper functions to get to the right page state
    navigate_and_filter_drafts(page_upright)
    select_product_and_category(page_upright)
    
    # =========================
    # TEST EXECUTION & VALIDATION
    # =========================
    print("Clicking 'Collectibles' and waiting for AI processing...")
    page_upright.get_by_role("button", name="Collectibles").click()
    
    handle_intermittent_upright_error(page_upright)

    # Isolate the main product description field
    desc_field = page_upright.locator(".bp3-form-content > .bp3-input-group > .bp3-input").first
    
    # Validate that AI successfully populates the description field within 60 seconds
    expect(desc_field).not_to_be_empty(timeout=60000) 

    print("✅ Success! AI finished processing Collectibles.")
    
    # Brief stabilization pause to observe populated data before the browser closes
    page_upright.wait_for_timeout(40000)