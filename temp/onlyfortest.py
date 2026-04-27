#this file only for testing purpose dont run this file
import tempfile
import re
from playwright.sync_api import sync_playwright, expect

EXTENSION_PATH = "C:/Users/Hammoq-R/Music/build_v1.9.9/build"
EXT_EMAIL = "sneh65@gmail.com"
EXT_PASSWORD = "123"

def test_full_ai_and_qa_flow():
    with sync_playwright() as p:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp_dir:

            # =========================
            # 1. BROWSER SETUP
            # ========================= 
            context = p.chromium.launch_persistent_context(
                temp_dir,
                headless=False, 
                channel="chromium",
                args=[
                    f"--disable-extensions-except={EXTENSION_PATH}",
                    f"--load-extension={EXTENSION_PATH}",
                ],
            )

            if len(context.service_workers) == 0:
                context.wait_for_event("serviceworker")
            extension_id = context.service_workers[0].url.split("/")[2]

            page_upright = context.pages[0] 

            # =========================
            # 2. EXTENSION LOGIN (FIRST)
            # =========================
            print("1. Logging into the Extension first...")
            page_ext = context.new_page()
            page_ext.goto(f"chrome-extension://{extension_id}/index.html")
            page_ext.wait_for_load_state("load")
            
            page_ext.wait_for_selector('input[type="email"]')
            page_ext.fill('input[type="email"]', EXT_EMAIL)
            page_ext.fill('input[type="password"]', EXT_PASSWORD)
            page_ext.click('button[type="submit"]')
            
            page_ext.wait_for_timeout(3000) 
            page_ext.close()

            # =========================
            # 3. UPRIGHT LOGIN (SECOND)
            # =========================
            print("2. Logging into Upright...")
            page_upright.bring_to_front()
            page_upright.goto("https://app.uprightlabs.com/login")
            
            page_upright.get_by_role("textbox", name="Username or email").fill("Remotelister1")
            page_upright.get_by_role("textbox", name="Password").fill("Goodwillsf@1")
            page_upright.get_by_role("button", name="Sign in").click()
            
            page_upright.wait_for_timeout(5000)

            # =========================
            # 3.5 SMART EXTENSION VERIFICATION
            # =========================
            print("3. Checking if Extension popup is visible...")
            extension_element = page_upright.get_by_text("QA") 
            
            extension_is_loaded = False
            for attempt in range(3):
                try:
                    extension_element.wait_for(state="visible", timeout=5000)
                    print("✅ Extension popup confirmed visible!")
                    extension_is_loaded = True
                    break 
                except:
                    print(f"⚠️ Popup not seen. Refreshing page... (Attempt {attempt + 1}/3)")
                    page_upright.reload()
                    page_upright.wait_for_timeout(4000) 
            
            if not extension_is_loaded:
                print("❌ Extension popup never appeared! The test might fail.")

            # =========================
            # 4. UPRIGHT WORKFLOW (Drafts & Filters)
            # =========================
            print("4. Navigating to Drafts and applying filters...")
            page_upright.get_by_role("button", name="Products", exact=True).click()
            page_upright.get_by_role("tab", name="Drafts ~").click()
            
            page_upright.get_by_role("button", name="More filters").click()
            page_upright.locator("div").filter(has_text=re.compile(r"^Has Photos$")).click()
            page_upright.get_by_text("Only show photographed").click()
            page_upright.locator("div").filter(has_text="More filtersIn locationBy").nth(1).click()

            print("Waiting for the filtered product list to load...")
            page_upright.wait_for_timeout(4000)

            # =========================
            # 5. PRODUCT SELECTION
            # =========================
            print("5. Selecting product and category...")

            list_btn = page_upright.get_by_role("button", name="List").nth(1)
            list_btn.wait_for(state="visible", timeout=10000)
            list_btn.click()

            page_upright.get_by_text("Select...").click()
            
            cat_box = page_upright.get_by_role("combobox", name=re.compile("Category")).first
            cat_box.fill("shoes")
            
            page_upright.wait_for_timeout(1000) 
            
            for _ in range(5):
                page_upright.keyboard.press("ArrowDown")
                page_upright.wait_for_timeout(200) 
                
            page_upright.keyboard.press("Enter")
            
            page_upright.get_by_text("Watermarks will be added to").click()
            page_upright.get_by_role("button", name="Next").click()
            page_upright.get_by_role("button", name="Preview").click()
            page_upright.get_by_role("button", name="Change").click()
            page_upright.get_by_text("Athletic Shoes").click()

# =========================
            # 6. TRIGGER AI "RUN" & WAIT
            # =========================
            print("6. Clicking RUN and waiting for AI to fill fields...")
            page_upright.get_by_role("button", name=re.compile("Run")).click()

            # Hum bas Main Description ka wait karenge. Yeh confirm karega ki AI ne apna kaam shuru kar diya hai.
            desc_field = page_upright.locator(".bp3-form-content > .bp3-input-group > .bp3-input").first
            expect(desc_field).not_to_be_empty(timeout=45000)
            print("✅ Main description is filled!")

            # Baaki dropdowns (Condition, Category) ko bharne ke liye 10 second ka buffer time de rahe hain
            print("⏳ Giving AI 10 more seconds to finish filling dropdowns...")
            page_upright.wait_for_timeout(10000)

            # =========================
            # 7. QA PROCESS
            # =========================
            print("7. Handling popups and triggering QA...")
            
            # Using try/except to gracefully close banners if they appear
            try:
                page_upright.locator("span").filter(has_text="✕").click(timeout=3000)
            except:
                pass
                
            try:
                page_upright.get_by_role("button", name="✕").click(timeout=3000)
            except:
                pass

            # Click QA
            page_upright.get_by_role("button", name="QA").click()
            
            # Wait for QA to analyze and draw the warning icons
            print("⏳ Waiting for QA to analyze and highlight errors...")
            page_upright.wait_for_timeout(5000) 

            # Click the QA warning icons
            print("8. Checking QA error suggestions...")
            
            try:
                page_upright.locator(".bp3-popover-target > .bp3-form-group > .iai-inline-block > .iai-w-7").click(timeout=5000)
                page_upright.wait_for_timeout(1500) 
                
                page_upright.locator(".span-4 > .bp3-form-group > .iai-inline-block > .iai-w-7").click(timeout=5000)
                page_upright.wait_for_timeout(1500)
                
                page_upright.locator("div:nth-child(13) > .bp3-form-group > .iai-inline-block > .iai-w-7").click(timeout=5000)
            except:
                print("⚠️ Some QA icons were not found. Maybe there were no errors for those specific fields!")

            print("🎉 QA process fully completed!")
            page_upright.wait_for_timeout(5000)

if __name__ == "__main__":
    test_full_ai_and_qa_flow()