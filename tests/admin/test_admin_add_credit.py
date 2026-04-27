"""
This test verifies that adding credits via the UI triggers the correct backend email notification.
It uses IMAP to log in to Gmail and verify the email content.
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
GMAIL_APP_PASSWORD = "kafrrktiwcxhsqty" # Replace with your actual App Password

def login_to_admin(page):
    """Helper function to perform login on the admin portal."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").click()
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)

def verify_email_received(expected_text_list, max_retries=6, wait_seconds=10):
    """
    Connects to Gmail via IMAP and checks the latest emails for specific text.
    """
    print("\n⏳ Connecting to Gmail IMAP to verify email delivery...")
    expected_texts_lower = [text.lower() for text in expected_text_list]
    
    for attempt in range(max_retries):
        try:
            mail = imaplib.IMAP4_SSL("imap.gmail.com")
            mail.login(GMAIL_USER, GMAIL_APP_PASSWORD)
            mail.select('"[Gmail]/All Mail"')

            status, messages = mail.search(None, "ALL")
            email_ids = messages[0].split()[-5:] 
            
            for e_id in reversed(email_ids):
                status, msg_data = mail.fetch(e_id, "(RFC822)")
                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])
                        
                        # Body Extraction logic
                        body = ""
                        if msg.is_multipart():
                            for part in msg.walk():
                                if part.get_content_type() in ["text/plain", "text/html"]:
                                    payload = part.get_payload(decode=True)
                                    if payload: body += payload.decode(errors="ignore")
                        else:
                            payload = msg.get_payload(decode=True)
                            if payload: body += payload.decode(errors="ignore")

                        clean_body = re.sub(r'<[^>]+>', ' ', body)
                        clean_body = re.sub(r'\s+', ' ', clean_body).strip().lower()
                        
                        missing_texts = [text for text in expected_texts_lower if text not in clean_body]
                        
                        if not missing_texts:
                            mail.logout()
                            return True
            mail.logout()
        except Exception as e:
            print(f"IMAP Error: {e}")
            
        time.sleep(wait_seconds)
    return False

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Credit Management")
@allure.story("Email Notification System")
@allure.title("Verify adding credits triggers backend email delivery")
def test_admin_add_credits_and_verify_email(clean_browser):
    """Test to verify adding credits via UI triggers the correct backend email."""
    page = clean_browser
    
    with allure.step("Step 1: Log in and navigate to Organisations -> HammoqTech65"):
        login_to_admin(page)
        page.locator("div").filter(has_text=re.compile(r"^🏢Organisations$")).first.click()
        page.wait_for_timeout(2000)
        page.get_by_text("HammoqTech65Admin:").click()
        page.wait_for_timeout(2000)

    with allure.step("Step 2: Add 1 credit to the account"):
        page.get_by_placeholder("Enter credits to add").click(force=True)
        page.get_by_placeholder("Enter credits to add").fill("1")
        page.get_by_role("button", name="Add Credits").click()
        
        # Verify success toast message in UI
        expect(page.get_by_text("Successfully added 1 credits")).to_be_visible(timeout=5000)
        page.wait_for_timeout(2000)

    with allure.step("Step 3: Verify Backend Email Delivery via IMAP"):
        expected_texts_in_email = [
            "HammoqTech65",
            "ACTION REQUIRED",
            "CREDITS ADDED",
            "1",
            "Complete Payment"
        ]
        
        # Run the email checker
        email_received = verify_email_received(expected_texts_in_email)
        
        # Final Strict Assertion
        assert email_received is True, "❌ FAILURE: The credit email was not found in the Gmail inbox!"