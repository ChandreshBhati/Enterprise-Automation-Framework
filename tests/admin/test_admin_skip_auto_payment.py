"""
This test case verifies that when 'Skip Auto Payments' is turned ON in the admin dashboard, no credit addition emails are sent to the user.
"""
import pytest
import allure
from playwright.sync_api import expect
import re
import imaplib
import email
from email.header import decode_header
import time

# --- Configurations ---
PORTAL_URL = "https://infinity-ai-admin-ui-22967753267.us-central1.run.app/login"
DASHBOARD_URL = re.compile(r".*/admin/infinity-ai/users")

# Email Configurations
GMAIL_USER = "chandresh.bhati@hammoq.com"
GMAIL_APP_PASSWORD = "kafrrktiwcxhsqty" # Remember to replace this with your actual App Password

def login_to_admin(page):
    """Helper function to perform login on the admin portal."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").click()
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)

def verify_email_received(expected_text_list, max_retries=3, wait_seconds=10):
    """
    Connects to Gmail via IMAP and checks the latest emails for specific text.
    For this negative test, we only check for 30 seconds (3 retries).
    """
    print("\n⏳ Checking Gmail IMAP to ensure NO email is delivered...")
    
    expected_texts_lower = [text.lower() for text in expected_text_list]
    
    for attempt in range(max_retries):
        try:
            # Connect to Gmail
            mail = imaplib.IMAP4_SSL("imap.gmail.com")
            mail.login(GMAIL_USER, GMAIL_APP_PASSWORD)
            
            # Check 'All Mail' folder
            mail.select('"[Gmail]/All Mail"')

            # Fetch the latest 5 emails
            status, messages = mail.search(None, "ALL")
            email_ids = messages[0].split()[-5:] 
            
            print(f" -> Scanning the {len(email_ids)} most recent emails (Attempt {attempt + 1}/{max_retries})...")
            
            for e_id in reversed(email_ids):
                status, msg_data = mail.fetch(e_id, "(RFC822)")
                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])
                        
                        # Extract Body
                        body = ""
                        if msg.is_multipart():
                            for part in msg.walk():
                                if part.get_content_type() in ["text/plain", "text/html"]:
                                    payload = part.get_payload(decode=True)
                                    if payload:
                                        body += payload.decode(errors="ignore")
                        else:
                            payload = msg.get_payload(decode=True)
                            if payload:
                                body += payload.decode(errors="ignore")

                        # Remove ALL HTML tags and extra spaces
                        clean_body = re.sub(r'<[^>]+>', ' ', body)
                        clean_body = re.sub(r'\s+', ' ', clean_body).strip().lower()
                        
                        # Check if all expected texts are found
                        missing_texts = [text for text in expected_texts_lower if text not in clean_body]
                        
                        if not missing_texts:
                            subject, encoding = decode_header(msg.get("Subject", "No Subject"))[0]
                            if isinstance(subject, bytes):
                                subject = subject.decode(encoding if encoding else "utf-8", errors="ignore")
                            print(f"❌ BUG FOUND! An email was sent when it shouldn't have been. Subject: '{subject}'")
                            mail.logout()
                            return True # Email found!
                        
            mail.logout()
        except Exception as e:
            print(f"IMAP Error: {e}")
            
        print(f"No email found yet. Waiting {wait_seconds} seconds...")
        time.sleep(wait_seconds)
        
    return False # No email found after all retries (This is what we want!)


# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Credit Management")
@allure.story("Skip Auto Payments")
@allure.title("Verify that turning ON 'Skip Auto Payments' stops credit addition emails")
def test_admin_skip_auto_payments(clean_browser):
    """Test to verify that turning ON 'Skip Auto Payments' stops credit emails."""
    
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Navigate to Organisations -> HammoqTech65"):
        page.locator("div").filter(has_text=re.compile(r"^🏢Organisations$")).first.click()
        page.wait_for_timeout(2000)
        
        page.get_by_text("HammoqTech65Admin:").click()
        page.wait_for_timeout(2000)

    with allure.step("Step 3: Turn ON the 'Skip Auto Payments' toggle"):
        skip_auto_payment_toggle = page.get_by_role("button").filter(has_text=re.compile(r"^$")).nth(2)
        skip_auto_payment_toggle.click(force=True)
        page.wait_for_timeout(2000) # Wait for backend to save preference

    with allure.step("Step 4: Add 3 credits to verify email suppression"):
        page.get_by_placeholder("Enter credits to add").click(force=True)
        page.get_by_placeholder("Enter credits to add").fill("3")
        page.get_by_role("button", name="Add Credits").click()
        
        # Verifying success toast message
        expect(page.get_by_text("Successfully added 3 credits")).to_be_visible(timeout=5000)
        page.wait_for_timeout(2000)

    with allure.step("Step 5: Verify that NO email is delivered to the user (via IMAP)"):
        expected_texts_in_email = [
            "HammoqTech65",
            "ACTION REQUIRED",
            "CREDITS ADDED",
            "3", 
            "Complete Payment"
        ]
        
        # Run the email checker (waits 30 seconds max)
        email_received = verify_email_received(expected_texts_in_email)
        
        # Asserting that email_received MUST be False
        assert email_received is False, "BUG ALERT: 'Skip Auto Payments' is ON, but the credit addition email was still sent!"

    with allure.step("Step 6: Teardown - Revert 'Skip Auto Payments' toggle back to OFF"):
        skip_auto_payment_toggle.click(force=True)
        page.wait_for_timeout(2000)