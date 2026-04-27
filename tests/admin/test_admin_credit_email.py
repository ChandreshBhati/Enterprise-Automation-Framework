"""This test suite contains test cases related to credit email functionality in the Infinity AI Admin UI."""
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
GMAIL_APP_PASSWORD = "kafrrktiwcxhsqty" # Use an app-specific password for security

def login_to_admin(page):
    """Helper function to perform login."""
    page.goto(PORTAL_URL)
    page.get_by_role("textbox", name="User Name").fill("admin")
    page.get_by_role("textbox", name="Password").fill("29f3%(vWaJHXJqT],sUFddt5")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(DASHBOARD_URL, timeout=10000)

def verify_email_received(expected_text_list, max_retries=6, wait_seconds=10):
    """Connects to Gmail via IMAP and checks the latest emails for specific text."""
    print("\n⏳ Connecting to Gmail IMAP to verify email delivery...")
    
    # Convert all expected texts to lowercase for case-insensitive matching
    expected_texts_lower = [text.lower() for text in expected_text_list]
    
    for attempt in range(max_retries):
        try:
            # Connect to Gmail
            mail = imaplib.IMAP4_SSL("imap.gmail.com")
            mail.login(GMAIL_USER, GMAIL_APP_PASSWORD)
            mail.select("inbox") 

            # Fetch the latest 5 emails
            status, messages = mail.search(None, "ALL")
            email_ids = messages[0].split()[-5:] 
            
            print(f" -> Scanning the {len(email_ids)} most recent emails...")
            
            for e_id in reversed(email_ids):
                status, msg_data = mail.fetch(e_id, "(RFC822)")
                for response_part in msg_data:
                    if isinstance(response_part, tuple):
                        msg = email.message_from_bytes(response_part[1])
                        
                        # Decode Email Subject for logging
                        subject, encoding = decode_header(msg.get("Subject", "No Subject"))[0]
                        if isinstance(subject, bytes):
                            subject = subject.decode(encoding if encoding else "utf-8", errors="ignore")
                        
                        print(f"    🔍 Checking Email: '{subject}'")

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

                        # FIX: Remove ALL HTML tags (e.g., <div>, <span>, <br>) and extra spaces
                        clean_body = re.sub(r'<[^>]+>', ' ', body)
                        clean_body = re.sub(r'\s+', ' ', clean_body).strip().lower()
                        
                        # Check if all expected texts are found in the cleaned body
                        missing_texts = [text for text in expected_texts_lower if text not in clean_body]
                        
                        if not missing_texts:
                            print(f"✅ SUCCESS! Target email found on attempt {attempt + 1}!")
                            mail.logout()
                            return True
                        
            mail.logout()
        except Exception as e:
            print(f"IMAP Error: {e}")
            
        print(f"🕒 Target email not found yet. Retrying in {wait_seconds} seconds... (Attempt {attempt + 1}/{max_retries})")
        time.sleep(wait_seconds)
        
    return False

# --- Allure Decorators ---
@allure.epic("Admin Portal")
@allure.feature("Credit Management")
@allure.story("Credit Email Notification")
@allure.title("Verify that adding credits successfully sends an email to the configured CC address")
def test_add_credits_and_verify_email(clean_browser):
    """Test to verify that adding credits triggers an email notification."""
    page = clean_browser
    
    with allure.step("Step 1: Log in to admin dashboard"):
        login_to_admin(page)

    with allure.step("Step 2: Navigate to target organisation 'HammoqTech65'"):
        page.get_by_text("Organisations").first.click()
        page.wait_for_timeout(2000)
        page.get_by_text("HammoqTech65").first.click()
        expect(page.get_by_role("heading", name="HammoqTech65")).to_be_visible(timeout=5000)

    with allure.step("Step 3: Add CC email for notifications"):
        page.get_by_role("button", name="User Emails").click()
        page.get_by_role("textbox", name="email@example.com").fill(GMAIL_USER)
        
        page.get_by_role("combobox").first.select_option("cc")
        page.get_by_role("button", name="Stage").click()
        page.get_by_role("button", name="Save Changes").click()
        page.wait_for_timeout(2000)

    with allure.step("Step 4: Add 2 credits to the account"):
        page.locator(".w-8").first.click() 
        page.wait_for_timeout(1000)
        
        page.get_by_placeholder("Enter credits to add").fill("02")
        page.get_by_role("button", name="Add Credits").click()
        
        # Verifying success toast message in UI
        expect(page.get_by_text("Successfully added 2 credits")).to_be_visible(timeout=5000)

    with allure.step("Step 5: Verify backend email delivery via IMAP"):
        expected_texts_in_email = [
            "HammoqTech65",
            "ACTION REQUIRED",
            "CREDITS ADDED",
            "2",
            "Complete Payment"
        ]
        
        email_received = verify_email_received(expected_texts_in_email)
        
        assert email_received is True, "❌ FAILURE: The credit email was not found in the Gmail inbox!"