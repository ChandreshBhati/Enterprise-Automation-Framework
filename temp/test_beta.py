# import tempfile
# import re
# from playwright.sync_api import expect

# EXTENSION_PATH = "C:/Users/Hammoq-R/Music/build_v1.9.9/build" 
# EMAIL = "sneh65@gmail.com"
# PASSWORD = "123"

# ''' Test the full flow of the extension and its Beta AI feature, starting from a fresh browser context.'''
# def test_extension_full_flow(playwright):
#     with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp_dir:
#         print("Launching browser with extension...")
        
#         # Launch a persistent browser context with the extension loaded
#         context = playwright.chromium.launch_persistent_context(
#             temp_dir,
#             headless=False,
#             channel="chromium",
#             slow_mo=200,
#             args=[
#                 f"--disable-extensions-except={EXTENSION_PATH}",
#                 f"--load-extension={EXTENSION_PATH}",
#             ],
#         )

#         if len(context.service_workers) == 0:
#             context.wait_for_event("serviceworker")
#         extension_id = context.service_workers[0].url.split("/")[2]

#         print("Opening Extension page...")
#         page = context.new_page()
#         page.goto(f"chrome-extension://{extension_id}/index.html")
#         page.wait_for_load_state("load")

#         print("Logging into the extension...")
#         page.wait_for_selector('input[type="email"]')
#         page.fill('input[type="email"]', EMAIL)
#         page.fill('input[type="password"]', PASSWORD)
#         page.click('button[type="submit"]')
#         page.wait_for_timeout(3000)

#         print("Executing Beta AI toggle button Enable/Disable...")
#         page.locator("path").first.click()
#         page.get_by_text("General").click()
#         page.get_by_text("Back").click()
#         page.get_by_text("Back").click()
        
#         page.locator("div").filter(has_text=re.compile(r"^Beta AI$")).click()
#         page.locator("span").first.click()
#         page.locator("span").nth(1).click()
        
#         page.wait_for_timeout(3000)
#         assert page is not None
        
#         print("✅ Test completed successfully!")
#         context.close()