import re
from playwright.sync_api import Page

def navigate_and_filter_drafts(page: Page):
    """
    Navigates to the Upright Labs dashboard, accesses the Drafts tab, 
    and applies filters to display only products with photos.
    """
    print("Navigating to Dashboard and applying filters...")
    page.bring_to_front()
    page.goto("https://app.uprightlabs.com/")
    page.wait_for_load_state("load")

    # Navigate to the Drafts section
    page.get_by_role("button", name="Products", exact=True).click()
    page.get_by_role("tab", name="Drafts ~").click()

    # Apply 'Has Photos' filter
    page.get_by_role("button", name="More filters").click()
    page.locator("div").filter(has_text=re.compile(r"^Has Photos$")).click()
    page.get_by_text("Only show photographed").click()
    
    # Close the filter dropdown by clicking outside
    page.locator("div").filter(has_text="More filtersIn locationBy").nth(1).click()

    print("Waiting for the filtered product list to load...")
    page.wait_for_timeout(2000)


def select_product_and_category(page: Page, search_category: str = "shoes", final_category: str = "Athletic Shoes"):
    """
    Selects a product from the drafted list, inputs a category search term, 
    navigates the dropdown to select it, and handles subsequent modal dialogs.
    """
    print("Selecting product and category...")

    # Click the second 'List' button in the product table
    list_btn = page.get_by_role("button", name="List").nth(1)
    list_btn.wait_for(state="visible", timeout=10000)
    list_btn.click()

    # Open Category dropdown and input search term
    page.get_by_text("Select...").click()
    cat_box = page.get_by_role("combobox", name=re.compile("Category")).first
    cat_box.fill(search_category)
    
    # Allow time for server to fetch category results
    page.wait_for_timeout(1000)

    # Simulate keyboard navigation to select the category
    for _ in range(5):
        page.keyboard.press("ArrowDown")
        page.wait_for_timeout(200)
    page.keyboard.press("Enter")

    # Handle standard Upright platform modals and confirmations
    page.get_by_text("Watermarks will be added to").click()
    page.get_by_role("button", name="Next").click()
    page.get_by_role("button", name="Preview").click()
    page.get_by_role("button", name="Change").click()
    page.get_by_text(final_category).click()
    
def verify_extension_injected(page: Page, indicator_text: str = "QA"):
    """
    Verifies that the Infinity AI extension has successfully injected into the webpage.
    If it fails to detect the extension, it will reload the page up to 3 times to recover.
    """
    print(f"Checking if Extension panel (indicator: '{indicator_text}') is visible...")
    extension_element = page.get_by_text(indicator_text).first

    extension_is_loaded = False
    for attempt in range(3):
        try:
            # Try to find the element within 5 seconds
            extension_element.wait_for(state="visible", timeout=5000)
            print("✅ Extension popup confirmed visible!")
            extension_is_loaded = True
            break
        except Exception:
            print(f"⚠️ Extension not seen. Refreshing page... (Attempt {attempt + 1}/3)")
            page.reload()
            page.wait_for_timeout(4000) # Give the page time to settle after reload

    if not extension_is_loaded:
        print("❌ Extension popup never appeared! Subsequent steps might fail.")
        
        
import re

def handle_intermittent_upright_error(page):
    """
    Checks if Upright throws a random sync error (red banner).
    If detected, clicks the 'Refresh' button (or closes it) so the test can continue.
    """
    try:
        # We look for either of the error messages with a short 3-second timeout
        error_message = page.get_by_text(re.compile(r"Something is wrong with upright|Specifics error", re.IGNORECASE))
        
        if error_message.is_visible(timeout=3000):
            print("⚠️ Upright Server Error detected! Attempting to clear it...")
            
            # First try clicking the 'Refresh' button from your codegen
            refresh_btn = page.get_by_role("button", name="Refresh")
            if refresh_btn.is_visible(timeout=2000):
                refresh_btn.click()
                print("  -> Clicked 'Refresh' button.")
            else:
                # Fallback: Sometimes it's just a red banner with an 'X' (like in your screenshot)
                page.get_by_text("X", exact=True).first.click()
                print("  -> Clicked 'X' to close the banner.")
                
            # Give the Upright UI 2 seconds to recover after clicking
            page.wait_for_timeout(2000) 
    except Exception:
        # If no error appears (which is what we want most of the time), just quietly pass!
        pass