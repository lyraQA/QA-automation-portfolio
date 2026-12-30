
# QA Automation Portfolio
## Project Overview
A QA automation portfolio demonstrating UI and REST API testing using Python, Playwright, Requests, and Pytest.
The project focuses on functional testing, positive and negative test scenarios, reusable test components, independent test execution, and maintainable automation code.

## Tech Stack
| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Playwright | UI automation testing |
| Pytest | Test execution and assertions |
| Requests | REST API testing |
| pytest-html | Test reporting |
| Git & GitHub | Version control |

## Applications Under Test
- **SauceDemo:** https://www.saucedemo.com/
- **Restful-Booker:** https://restful-booker.herokuapp.com/

## Test Coverage
### UI Automation – SauceDemo
| Test ID | Test Scenario | Test Type |
|---|---|---|
| UI-001 | Login with valid credentials | Positive |
| UI-002 | Login with an incorrect password | Negative |
| UI-003 | Login without a username | Negative |
| UI-004 | Complete the checkout process | End-to-end |
| UI-005 | Checkout without a postal code | Negative |

### API Automation – Restful-Booker
| Test ID | Test Scenario | Method |
|---|---|---|
| API-001 | Create a booking with valid data | POST |
| API-002 | Retrieve a booking by a dynamically generated ID | GET |

### Environment Validation
- Browser launch and website accessibility smoke test.

## Key Features
- Positive and negative UI test scenarios.
- End-to-end checkout workflow validation.
- HTTP status code validation.
- JSON response structure and data type validation.
- Business data consistency verification.
- Dynamic booking ID extraction.
- Independent test execution.
- Reusable API request and test data helper functions.
- Centralized request configuration and timeout management.
- Arrange-Act-Assert (AAA) test structure.

## Project Structure
```text
qa-automation-portfolio/
├── docs/
│   └── PROJECT_PLAN.md
├── tests/
│   ├── api/
│   │   └── test_booking.py
│   ├── conftest.py
│   ├── test_browser.py
│   ├── test_saucedemo_login.py
│   └── test_saucedemo_checkout.py
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation and Setup
### 1. Clone the repository
```bash
git clone https://github.com/lyraQA/QA-automation-portfolio.git
cd QA-automation-portfolio
```
### 2. Create a virtual environment
```bash
python -m venv .venv
```
Activate the virtual environment on Windows (PowerShell):
```powershell
.\.venv\Scripts\Activate.ps1
```
On macOS or Linux:
```bash
source .venv/bin/activate
```
### 3. Install dependencies
```bash
python -m pip install -r requirements.txt
```
### 4. Install Playwright browsers
```bash
python -m playwright install
```
## How to Run Tests
Run all tests:
```bash
python -m pytest -v
```
Run SauceDemo UI tests:
```bash
python -m pytest tests/test_saucedemo_login.py tests/test_saucedemo_checkout.py -v
```
Run REST API tests:
```bash
python -m pytest tests/api -v
```
Run an individual API test:
```bash
python -m pytest tests/api/test_booking.py::test_get_booking -v
```
## Latest Verified Test Results
| Test Suite | Passed | Failed |
|---|---:|---:|
| SauceDemo UI | 5 | 0 |
| Restful-Booker API | 2 | 0 |
| Browser Smoke Test | 1 | 0 |
| Total | 8 | 0 |
- Pass rate: 100%
- Execution time: 20.20 seconds
- Environment: Windows, Python 3.12
- Test date: December 30, 2026

## Known Limitations
- Tests rely on publicly available demo applications.
- API tests currently cover booking creation and retrieval.
- Automated API test data cleanup is not yet implemented.

## Project Roadmap
- [x] Project initialization and environment setup
- [x] SauceDemo UI automation
- [x] Restful-Booker API automation (POST and GET)
- [x] Reusable API helper functions
- [x] Full regression test execution
- [ ] HTML test report integration
- [ ] GitHub Actions CI integration
- [ ] V1.0 release
- [ ] Test plan and bug reports
- [ ] Internationalization testing (English, Spanish, Chinese)
- [ ] V2.0 release
