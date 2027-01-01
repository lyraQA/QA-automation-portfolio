
# QA Automation Portfolio

[![QA Automation Tests](https://github.com/lyraQA/QA-automation-portfolio/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/lyraQA/QA-automation-portfolio/actions/workflows/tests.yml)

## Project Overview

A QA automation portfolio demonstrating UI and REST API testing using Python, Playwright, Requests, and Pytest, with continuous integration through GitHub Actions and automated HTML test reporting.

The project focuses on functional testing, positive and negative test scenarios, reusable test components, independent test execution, and maintainable automation code.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Playwright | UI automation testing |
| Pytest | Test execution and assertions |
| Requests | REST API testing |
| pytest-html | HTML test reporting |
| Git & GitHub | Version control |
| GitHub Actions | Continuous integration |

## Applications Under Test

- **SauceDemo:** https://www.saucedemo.com/
- **Restful-Booker:** https://restful-booker.herokuapp.com/

## Test Coverage

### UI Automation - SauceDemo

| Test ID | Test Scenario | Test Type |
|---|---|---|
| UI-001 | Login with valid credentials | Positive |
| UI-002 | Login with an incorrect password | Negative |
| UI-003 | Login without a username | Negative |
| UI-004 | Complete the checkout process | End-to-end |
| UI-005 | Checkout without a postal code | Negative |

### API Automation - Restful-Booker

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
- Headless Chromium execution.
- Automated UI and API test execution through GitHub Actions.
- Self-contained HTML test reports.
- Test report storage as GitHub Actions artifacts.

## Project Structure

```text
qa-automation-portfolio/
|-- .github/
|   `-- workflows/
|       `-- tests.yml
|-- docs/
|   `-- PROJECT_PLAN.md
|-- tests/
|   |-- api/
|   |   `-- test_booking.py
|   |-- conftest.py
|   |-- test_browser.py
|   |-- test_saucedemo_login.py
|   `-- test_saucedemo_checkout.py
|-- .gitignore
|-- pytest.ini
|-- requirements.txt
`-- README.md
```

The `reports/` directory is generated during test execution and excluded from version control.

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

### 4. Install Playwright Chromium

```bash
python -m playwright install chromium
```

On Linux, install the required system dependencies as well:

```bash
python -m playwright install --with-deps chromium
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

Run the browser smoke test:

```bash
python -m pytest tests/test_browser.py -v
```

Run an individual API test:

```bash
python -m pytest tests/api/test_booking.py::test_get_booking -v
```

## Test Reporting

HTML test reports are generated using pytest-html.

Run all tests and generate a self-contained HTML report:

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

The report is generated at:

```text
reports/report.html
```

Open the HTML file in a web browser to review:

- Test execution summary.
- Passed, failed, and skipped tests.
- Individual test results and execution times.
- Python and platform information.
- Failure details when available.

Generated reports are excluded from Git version control.

## Continuous Integration

The project uses GitHub Actions to automatically execute UI and REST API tests in a Linux environment.

### Workflow Triggers

The workflow runs:

- On pushes to the `main` branch.
- On pull requests targeting the `main` branch.
- When manually triggered through GitHub Actions.

### CI Workflow

1. Check out the repository.
2. Set up Python 3.12.
3. Install Python dependencies.
4. Install Chromium and its system dependencies.
5. Execute all automated tests.
6. Generate a self-contained HTML test report.
7. Upload the generated report as a GitHub Actions artifact.

The workflow is configured to attempt report uploads even when tests fail, provided that a report has been generated.

Workflow configuration:

```text
.github/workflows/tests.yml
```

### Download CI Test Reports

1. Sign in to GitHub.
2. Open the repository's [Actions page](https://github.com/lyraQA/QA-automation-portfolio/actions).
3. Select a workflow run.
4. Locate the Artifacts section.
5. Download `pytest-report`.
6. Extract the ZIP file and open `report.html` in a browser.

Reports are retained for 14 days.

## Latest Verified Test Results

| Test Suite | Passed | Failed |
|---|---:|---:|
| SauceDemo UI | 5 | 0 |
| Restful-Booker API | 2 | 0 |
| Browser Smoke Test | 1 | 0 |
| Total | 8 | 0 |

- Pass rate: 100%
- Test date: January 1, 2027

### Execution Environment Comparison

| Metric | Local Execution | GitHub Actions CI |
|---|---|---|
| Operating system | Windows 10 | Linux |
| Python version | 3.12.10 | 3.12.16 |
| Tests passed | 8/8 | 8/8 |
| Test execution time | 13.35 seconds | Approximately 11 seconds |
| HTML report | Generated locally | Uploaded as an artifact |

The CI workflow completed successfully in 52 seconds, including environment setup, dependency installation, test execution, and report upload.

[Verified CI Run](https://github.com/lyraQA/QA-automation-portfolio/actions/runs/53153184375)

## Known Limitations

- Tests rely on publicly available demo applications.
- External service availability and network conditions may affect test execution.
- API tests currently cover booking creation and retrieval.
- Automated API test data cleanup is not yet implemented.
- Automatic screenshots on UI test failures are not yet implemented.
- Report uploads following intentional test failures have not yet been verified.


## Project Roadmap

- [x] Project initialization and environment setup
- [x] SauceDemo UI automation
- [x] Restful-Booker API automation (POST and GET)
- [x] Reusable API helper functions
- [x] Full regression test execution
- [x] HTML test report integration
- [x] GitHub Actions CI integration
- [ ] V1.0 release
- [ ] Test plan and bug reports
- [ ] Internationalization testing (English, Spanish, Chinese)
- [ ] V2.0 release
