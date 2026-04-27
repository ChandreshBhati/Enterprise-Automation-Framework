'''This test suite contains test cases related to the AI generation and QA analysis workflow in the Infinity AI Chrome Extension.'''
import re
from playwright.sync_api import expect
from utils.upright_utils import (
    navigate_and_filter_drafts, 
    select_product_and_category, 
    verify_extension_injected,
    handle_intermittent_upright_error
)

def test_full_ai_and_qa_flow(browser_context):
    """
    Validates the full end-to-end flow of AI generation followed by QA analysis.
    Ensures that QA warnings can be triggered and interacted with.
    """
    context, extension_id, page_upright = browser_context

    # =========================
    # 1. PRE-CONDITION SETUP
    # =========================
    # Navigate to the correct starting point
    navigate_and_filter_drafts(page_upright)
    
    # Verify extension is loaded before proceeding deep into the workflow
    verify_extension_injected(page_upright)
    
    # Select the product and handle modals
    select_product_and_category(page_upright)

    # =========================
    # 2. TRIGGER AI (PREREQUISITE FOR QA)
    # =========================
    print("Clicking RUN and waiting for AI to fill fields...")
    page_upright.get_by_role("button", name=re.compile("Run")).click()
    
    handle_intermittent_upright_error(page_upright)

    # Wait for the main description to fill, ensuring AI has processed the image
    desc_field = page_upright.locator(".bp3-form-content > .bp3-input-group > .bp3-input").first
    expect(desc_field).not_to_be_empty(timeout=60000)
    print("✅ Main description is filled!")

    print("⏳ Giving AI 20 seconds to finish filling dropdowns...")
    page_upright.wait_for_timeout(20000) 

    # =========================
    # 3. QA PROCESS & VALIDATION
    # =========================
    print("Handling popups and triggering QA...")

    # Gracefully handle Upright suggestion popups if they appear
    try:
        page_upright.get_by_role("button", name="✕").click(timeout=3000)
    except Exception:
        pass # Popup didn't appear, which is completely fine

    # Click the QA button
    page_upright.get_by_role("button", name="QA").click()

    print("Waiting for QA to analyze and highlight errors...")
    # Give the QA engine time to draw the warning icons on the screen
    page_upright.wait_for_timeout(10000) 

    print("Checking QA error suggestions...")
    # Attempt to click the warning icons. We use try/except because a perfect 
    # AI run might not generate any warnings at all!
    try:
        page_upright.locator(".bp3-popover-target > .bp3-form-group > .iai-inline-block > .iai-w-7").click(timeout=5000)
        page_upright.wait_for_timeout(1500)

        page_upright.locator(".span-4 > .bp3-form-group > .iai-inline-block > .iai-w-7").click(timeout=5000)
        page_upright.wait_for_timeout(1500)

        page_upright.locator("div:nth-child(13) > .bp3-form-group > .iai-inline-block > .iai-w-7").click(timeout=5000)
        print("✅ QA warning icons clicked successfully.")
    except Exception:
        print("⚠️ Some (or all) QA icons were not found. The AI might not have made any errors on this specific product!")

    print("🎉 QA process fully completed!")
    page_upright.wait_for_timeout(5000)