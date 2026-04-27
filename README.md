# Enterprise Automation Testing Framework 🚀

This repository contains the end-to-end (E2E) UI and functional automation testing framework. The framework is designed to validate the **Admin Portal**, **Client Portal**, and the **Chrome Extension** to ensure high quality, stability, and reliable deployments.

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Automation Tool:** Playwright (Sync API)
- **Testing Framework:** Pytest
- **Reporting:** Allure Framework
- **Parallel Execution:** pytest-xdist
- **Email Verification:** Python `imaplib` & `email`

---

## 📂 Project Structure

```text
Enterprise-Automation-Framework/
│
├── tests/
│   ├── admin/                      # Admin portal automation tests
│   ├── client/                     # Client portal automation tests
│   ├── extension/                  # Chrome extension automation tests
│   └── api/                        # API automation tests
│
├── utils/
│   ├── email_sender.py             # Email report distribution utility
│   ├── upright_utils.py            # Common utility functions
│   └── __init__.py
│
├── allure-results/                 # Allure test results (JSON)
├── allure-report/                  # Generated Allure HTML report
├── reports/                        # Additional reports
├── temp/                           # Temporary files
│
├── pytest.ini                      # Pytest configuration
├── requirements.txt                # Python dependencies
├── run_tests_and_email.py         # Script to run tests and email reports
├── .gitignore                      # Git ignore file
└── README.md                       # This file
```

---

## 🧪 Test Coverage

### Admin Portal (`tests/admin/`)
- **Authentication:** Login, Logout
- **Navigation:** Admin menu navigation
- **User Management:** User status, user edit, user filters
- **Credit Management:** Add credits, auto credit, credit email validation, credit history, credit usage info, monthly credit, price per credit
- **Billing & Invoicing:** Download invoices, date range download, payment methods
- **Configuration:** Autodrafter fields, photographer toggle, skip auto payment
- **Reports:** Usage info download

### Client Portal (`tests/client/`)
- **Authentication:** Login, Logout
- **Navigation:** Client portal navigation
- **Dashboard:** Autodrafter dashboard, dashboard button functionality, dashboard organization-wide settings
- **Products:** Autodrafter products, product filters
- **Account Settings:** Save card, change password
- **User Settings:** User settings, bulk apply settings, more settings

### Chrome Extension (`tests/extension/`)
- **Authentication:** Extension login
- **Navigation:** Settings menu navigation
- **AI Actions:** Run action, QA action, Lots action, Collectibles action
- **Configuration:** General settings, Upright settings, Beta toggles

### API Tests (`tests/api/`)
- **Admin API:** Core admin API endpoint testing

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Allure CLI

### Steps

```bash
# Clone repo
git clone <repository_url>
cd Enterprise-Automation-Framework

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install browsers
playwright install
```

---

## 🚀 Execution Commands

### Basic Test Execution

```bash
# Run all tests (Admin, Client, API)
pytest tests/api tests/admin tests/client -n auto --alluredir=allure-results

# Run admin tests only
pytest tests/admin/ --alluredir=allure-results

# Run client tests only
pytest tests/client/ --alluredir=allure-results

# Run extension tests only
pytest tests/extension/ --alluredir=allure-results

# Run API tests only
pytest tests/api/ --alluredir=allure-results

# Run tests in parallel (specify number of workers)
pytest tests/ -n 3 --alluredir=allure-results

# Run tests and view Allure report
allure serve allure-results
```

### Automated Test Execution & Report Distribution

```bash
# Run all tests, generate reports, combine them, and email to team
python run_tests_and_email.py
```

This script performs the following steps:
1. ✅ Runs all automation tests (Admin, Client, API)
2. 📊 Generates Allure HTML report
3. 📦 Combines Allure report into a single HTML file (`complete.html`)
4. 📧 Sends the report via email to the configured team members

---

## ⚙️ Configuration

### Pytest Configuration (`pytest.ini`)
```ini
[pytest]
addopts = --browser chromium --self-contained-html --screenshot=on
testpaths = tests
pythonpath = .
```

- **Browser:** Chromium (via Playwright)
- **Screenshots:** Automatically captured on test execution
- **Test Path:** All tests located in `tests/` directory

### Test Utilities (`utils/`)
- **email_sender.py:** Sends automated test reports via email
- **upright_utils.py:** Common utility functions used across test suites

---

## 📋 Dependencies

Key packages in requirements.txt:
- **pytest** - Test framework
- **pytest-xdist** - Parallel test execution
- **playwright** - Browser automation
- **allure-pytest** - Allure reporting integration
- **allure-combine** - Combines multiple Allure reports into single HTML
- **python-dotenv** - Environment variable management

---

## 🔧 Automation Features

- ✅ **Cross-portal Testing:** Admin, Client, and Extension portals
- ✅ **Email Integration:** Automated email validation and report distribution
- ✅ **Parallel Execution:** Run tests concurrently using pytest-xdist
- ✅ **Comprehensive Reporting:** Allure reports with screenshots and detailed logs
- ✅ **API Testing:** Backend API endpoint validation
- ✅ **Scalable Framework:** Modular structure for easy expansion

---

## ✅ Best Practices

- 📝 Use Allure decorators (`@allure.epic`, `@allure.feature`, `@allure.story`, `@allure.title`)
- 📊 Replace `print()` statements with `allure.step()` for better logging
- 🎯 Use stable and reliable locators (avoid dynamic selectors when possible)
- ⚡ Leverage `.evaluate()` for React elements
- 📥 Properly validate file downloads in tests
- 🔄 Always add teardown/cleanup to reset application state

---

## 📧 Email Report Configuration

To enable automated email reports:

1. Configure email credentials in the environment or directly in `utils/email_sender.py`
2. Add recipient email addresses to the `team_emails` list in `run_tests_and_email.py`
3. For Gmail: Use [App Passwords](https://support.google.com/accounts/answer/185833) instead of regular password
4. Run `python run_tests_and_email.py` to execute tests and send reports

---

## ✅ Key Features

- ✨ Fully modular test structure (Admin / Client / Extension / API separated)
- 📊 Comprehensive Allure reporting with screenshots and detailed logs
- ⚡ Parallel execution support for faster test runs
- 📧 Automated report generation and email distribution
- 🔄 Reusable utility functions across test suites
- 🛡️ Enterprise-level testing framework with scalability

---

## 📝 Notes

- Tests are organized by module for better maintainability
- Each test module has its own `conftest.py` for setup/teardown
- Reports can be viewed at `allure-report/complete.html`
- Framework supports both UI and API automation
- Designed for continuous integration and enterprise deployments
