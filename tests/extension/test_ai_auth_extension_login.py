'''This test suite contains test cases related to the login functionality of the Infinity AI Chrome Extension.'''
import tempfile
from playwright.sync_api import expect

# Extension configuration and credentials
# (In the future, we will move these to a separate config.py file so they aren't hardcoded in every script)
EXTENSION_PATH = "C:/Users/Hammoq-Chandresh/Music/build 1.9.9/build 1.9.9" 
EMAIL = "sneh65@gmail.com"
PASSWORD = "123"

def test_extension_login(playwright):
    """
    Validates the standalone authentication flow of the Infinity AI extension.
    
    NOTE: This test explicitly uses the raw 'playwright' fixture instead of our custom 
    'browser_context' fixture. This ensures we start with a completely fresh, 
    unauthenticated browser session to properly test the login UI.
    """
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp_dir:
        print("1. Launching a fresh, unauthenticated browser with the extension...")
        
        # Launching a temporary persistent context
        context = playwright.chromium.launch_persistent_context(
            temp_dir,
            headless=False,  # Set to False if you want to see the browser during tests
            channel="chromium",
            #slow_mo=200,
            args=[
                f"--disable-extensions-except={EXTENSION_PATH}",
                f"--load-extension={EXTENSION_PATH}",
            ],
        )

        # Wait for the extension's background service worker to initialize
        if len(context.service_workers) == 0:
            context.wait_for_event("serviceworker")
        extension_id = context.service_workers[0].url.split("/")[2]

        print("2. Opening Extension Login page...")
        page = context.new_page()
        page.goto(f"chrome-extension://{extension_id}/index.html")
        page.wait_for_load_state("load")

        print("3. Filling in login credentials...")
        email_input = page.locator('input[type="email"]')
        
        # Ensure the UI has rendered before we try to type
        email_input.wait_for(state="visible", timeout=5000)
        email_input.fill(EMAIL)
        page.locator('input[type="password"]').fill(PASSWORD)
        
        # Trigger the login action
        page.locator('button[type="submit"]').click()

        print("4. Verifying login success...")
        # VALIDATION: The most reliable way to know login worked is that the login form disappears.
        # Playwright will poll the DOM for up to 5 seconds waiting for the email box to vanish.
        expect(email_input).to_be_hidden(timeout=5000)

        print("✅ Verified: Extension login was successful.")
        
        # Clean up the standalone browser context
        context.close()