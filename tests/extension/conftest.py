'''
This conftest.py file sets up a Playwright browser context for testing a Chrome extension. It does the following:
1. Launches a Chromium browser with the specified extension loaded.
2. Logs into the extension using provided credentials.
3. Navigates to the Upright login page and logs in.
'''
from playwright.sync_api import expect
import tempfile
import pytest

EXTENSION_PATH = "C:/Users/Hammoq-Chandresh/Music/build 1.9.9/build 1.9.9" # Extension path, update as needed
# Extension credentials
EXT_EMAIL = "sneh65@gmail.com"
EXT_PASSWORD = "123"
# upright credentials (if needed for tests that require login)
UPRIGHT_EMAIL = "Remotelister1"
UPRIGHT_PASSWORD = "Goodwillsf@1"

@pytest.fixture(scope="session")

def browser_context(playwright):
    """
    Fixture to set up browser with extension loaded, 
    logged into extension, AND logged into Upright (if needed).
    """
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as temp_dir:
        context = playwright.chromium.launch_persistent_context(
            temp_dir,
            headless=False,  # Set to False if you want to see the browser during tests
            channel="chromium",
            slow_mo=200, # Slow down actions for better visibility during testing
            args=[
                f"--disable-extensions-except={EXTENSION_PATH}",
                f"--load-extension={EXTENSION_PATH}",
            ],
        )
# Wait for the extension's service worker to be ready and get the extension ID

        if len(context.service_workers) == 0:
            context.wait_for_event("serviceworker")
        extension_id = context.service_workers[0].url.split("/")[2]

        page_upright = context.pages[0]

        print("\nLogging into Extension...")
        page_ext = context.new_page()
        page_ext.goto(f"chrome-extension://{extension_id}/index.html")
        page_ext.wait_for_load_state("load")
        
        email_ext_box = page_ext.locator('input[type="email"]')
        if email_ext_box.is_visible(timeout=3000):
            email_ext_box.fill(EXT_EMAIL)
            page_ext.fill('input[type="password"]', EXT_PASSWORD)
            page_ext.click('button[type="submit"]')
            
            # 1. Wait for the login box to disappear
            expect(email_ext_box).to_be_hidden(timeout=5000)
            
            # 2. SMART WAIT: Ensure the dashboard actually loads (token is saved)
            expect(page_ext.get_by_text("Available Credits:")).to_be_visible(timeout=15000)
            
            # 3. Buffer time: Give extension 2 seconds to sync state with the background worker
            page_ext.wait_for_timeout(2000) 
            
            print("✅ Extension login complete.")
        else:
            print("✅ Extension already logged in (Persistent Session).")
        
        #page_ext.close()
        # =========================
        # CHECK UPRIGHT LOGIN STATUS
        # =========================
        print("Checking Upright login status...")
        page_upright.bring_to_front()
        page_upright.goto("https://app.uprightlabs.com/login")
        
        page_upright.wait_for_timeout(300)

        username_box = page_upright.get_by_role("textbox", name="Username or email")
        
        if username_box.is_visible(timeout=2000):
            print("Upright login required. Filling credentials...")
            username_box.fill(UPRIGHT_EMAIL)
            page_upright.get_by_role("textbox", name="Password").fill(UPRIGHT_PASSWORD)
            page_upright.get_by_role("button", name="Sign in").click()
            page_upright.wait_for_timeout(10000)
            print("✅ Upright login complete. Browser ready for tests.")
        else:
            print("✅ Upright already logged in (Persistent Session). Browser ready.")

        yield context, extension_id, page_upright

        print("\nClosing browser...")
        context.close()
        print("✅ Browser closed.")
        
import base64
import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Custom hook to automatically capture a screenshot after every test 
    and embed it directly into the pytest-html report.
    """
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    
    # FIX: Changed 'extra' to 'extras' here
    extras = getattr(report, "extras", [])

    if report.when == "call":
        if "browser_context" in item.funcargs:
            context, extension_id, page_upright = item.funcargs["browser_context"]
            
            try:
                page_upright.bring_to_front()
                screenshot_bytes = page_upright.screenshot()
                encoded = base64.b64encode(screenshot_bytes).decode()
                
                html = f'<div><img src="data:image/png;base64,{encoded}" alt="screenshot" style="width:400px;height:auto;border:1px solid #ccc;cursor:pointer;" onclick="window.open(this.src)"></div>'
                
                extras.append(pytest_html.extras.html(html))
            except Exception as e:
                print(f"Failed to take screenshot: {e}")
                
        # FIX: Changed 'extra' to 'extras' here
        report.extras = extras