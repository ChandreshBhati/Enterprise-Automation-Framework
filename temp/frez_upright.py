# dont run this file its only to frezz the upight and record the steps in playwright inspector tool
import tempfile
from playwright.sync_api import sync_playwright

EXTENSION_PATH = "C:/Users/Hammoq-Chandresh/Music/build 1.9.9/build 1.9.9"  # Your actual extension path
EMAIL = "sneh65@gmail.com"
PASSWORD = "123"

def test_record_upright_steps():
    with sync_playwright() as p:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp_dir:

            # =========================
            # BROWSER & EXTENSION SETUP
            # =========================
            context = p.chromium.launch_persistent_context(
                temp_dir,
                headless=False, # Must be False to see the browser
                channel="chromium",
                args=[
                    f"--disable-extensions-except={EXTENSION_PATH}",
                    f"--load-extension={EXTENSION_PATH}",
                ],
            )

            # Get extension ID reliably
            if len(context.service_workers) == 0:
                service_worker = context.wait_for_event("serviceworker")
            else:
                service_worker = context.service_workers[0]

            extension_id = service_worker.url.split("/")[2]
            print(f"Extension ID: {extension_id}")

            # Open extension UI
            page = context.new_page()
            page.goto(f"chrome-extension://{extension_id}/index.html")
            page.wait_for_load_state("load")
            page.pause()
            # =========================
            # EXTENSION LOGIN FLOW
            # =========================
            page.wait_for_selector('input[type="email"]')
            page.fill('input[type="email"]', EMAIL)
            page.fill('input[type="password"]', PASSWORD)
            page.click('button[type="submit"]')

            # Wait after login to ensure token is stored
            page.wait_for_timeout(3000) 

            # =========================
            # GO TO UPRIGHT & FREEZE
            # =========================
            # Navigate to the Upright platform
            page.goto("https://app.uprightlabs.com/login") 
            
            print("Browser is now frozen! Use the Playwright Inspector to record your steps.")
            
            # This will pause the script and open the Playwright Inspector tool
            page.pause()

            # The browser will stay open until you click "Resume" in the Playwright Inspector
            context.close()

# If you are running this directly as a standard Python script (not using pytest), 
# you need to call the function:
if __name__ == "__main__":
    test_record_upright_steps()