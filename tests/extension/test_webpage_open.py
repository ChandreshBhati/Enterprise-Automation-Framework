'''This test suite contains test cases related to opening and validating the Hammoq corporate website.'''
from playwright.sync_api import Page

def test_hammoq_homepage_health(page: Page):
    """
    Simple smoke test to open the Hammoq corporate website 
    and ensure the server is responding.
    """
    print("\n1. Navigating to Hammoq Homepage...")
    
    # Open page and capture the network response
    response = page.goto("https://www.hammoq.com/")
    
    # =========================
    # NETWORK VALIDATION ONLY
    # =========================
    assert response is not None, "❌ No response received from the server."
    
    status = response.status
    print(f"Server Response Status Code: {status}")
    
    # Fail the test immediately if we get an error page (like a 404 or 500)
    assert status < 400, f"❌ Page failed to load properly. HTTP Status code: {status}"

    print("✅ Verified: Hammoq homepage opened successfully.")