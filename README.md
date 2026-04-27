# Infinity AI - Automation Testing Framework 🚀

This repository contains the end-to-end (E2E) UI and functional automation testing framework for **Infinity AI**. The framework is designed to validate the **Admin Portal**, **Client Portal**, and the **Chrome Extension** to ensure high quality, stability, and reliable deployments.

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
infinityai-automation-test-cases/
│
├── tests/
│   ├── admin/                
│   ├── client/               
│   └── extension/            
│
├── allure-results/           
├── reports/                  
├── utils/                    
├── .gitignore                
├── pytest.ini                
├── requirements.txt          
└── README.md                 
```

---

## 🧪 Test Coverage

### Admin Portal (`tests/admin/`)
- Login (Positive & Negative)
- Logout & Navigation
- User Management (Edit, Activate/Deactivate, Search, Filters)
- Credit Management (Add Credits + Email Validation)
- Billing & Invoice Downloads
- Organisation Settings (Toggles & Configurations)

### Client Portal (`tests/client/`)
- Login & Logout
- Dashboard Validation (Tabs, Filters, PDF Download)
- Product Management (Filters, Status Handling)
- Account & Billing (Card Save, Password Change)
- User Settings (Bulk Apply, Role Change)

### Chrome Extension (`tests/extension/`)
- Extension Login
- Settings Navigation
- AI Actions (Run, QA, Lots, Collectibles)
- Beta Feature Toggles

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10+
- Allure CLI

### Steps

```bash
# Clone repo
git clone <repository_url>
cd infinityai-automation-test-cases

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

```bash
# Run all tests
pytest tests/ --alluredir=allure-results

# Run admin tests
pytest tests/admin/ --alluredir=allure-results

# Run client tests
pytest tests/client/ --alluredir=allure-results

# Run in parallel
pytest tests/ -n 3 --alluredir=allure-results

# View report
allure serve allure-results
```

---

## 📧 Email Testing Setup

- Use Google App Password
- Update credentials inside test files
- Required for email validation test cases

---

## 🛡️ Coding Standards

- Use Allure decorators (`epic`, `feature`, `story`, `title`)
- Replace `print()` with `allure.step()`
- Use stable locators (`re.compile`, exact match)
- Handle React elements using `.evaluate()`
- Validate file downloads properly
- Always add teardown to reset state

---

## ✅ Notes

- Tests are fully modular (Admin / Client / Extension separated)
- Reports are generated using Allure
- Framework supports parallel execution
- Designed for scalability and enterprise-level testing
