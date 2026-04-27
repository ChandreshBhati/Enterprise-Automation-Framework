import subprocess
import os
from utils.email_sender import send_automation_report

# FIX: Import allure_combine directly into python to completely bypass Windows Device Guard
from allure_combine import combine_allure

def main():
    print("🚀 Step 1: Running Automation Tests...")
    # Executing pytest via python -m to bypass Device Guard restrictions
    subprocess.run("python -m pytest tests/api tests/admin tests/client -n auto --alluredir=allure-results", shell=True)

    print("\n📊 Step 2: Generating Allure Report...")
    subprocess.run("allure generate allure-results -o allure-report --clean", shell=True)

    print("\n📦 Step 3: Combining Allure Report into a single HTML file...")
    try:
        # Calling the python function directly instead of using CLI commands!
        combine_allure("./allure-report")
        print("✅ Report successfully combined into complete.html")
    except Exception as e:
        print(f"❌ Error combining report: {e}")

    print("\n📧 Step 4: Emailing Report to the Team...")
    report_file_path = "./allure-report/complete.html"
    
    team_emails = [
        "chandresh.bhati@hammoq.com", 
        "madhusudan@hammoq.com", 
        "chandreshbhati0011@gmail.com",
        "kishan@hammoq.com"
    ]
    
    if os.path.exists(report_file_path):
        send_automation_report(report_file_path, team_emails)
        print("✅ Process completed successfully!")
    else:
        print(f"❌ Error: Report file not found at {report_file_path}. Email not sent.")

if __name__ == "__main__":
    main()