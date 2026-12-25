# QA Automation Project - Demo Notes

## 1. Environment Setup

### What did we install?
- Python 3.12: Programming language.
- Playwright: Browser automation tool.
- Pytest: Test execution framework.
- pytest-html: HTML reporting plugin.
- openpyxl: Excel test data handling.
- python-dotenv: Environment configuration.
- allure-pytest: Allure reporting integration.

### Why did we use a virtual environment?
A virtual environment keeps project dependencies separate
from other Python projects.

### Commands used
python3 -m venv .venv
source .venv/bin/activate
pip install playwright pytest pytest-html openpyxl python-dotenv
playwright install chromium

## 2. Project Structure

- tests: Contains automated test cases.
- pages: Contains Page Object Model classes.
- config: Contains project configuration.
- testdata: Contains test data and Excel files.
- reports: Stores execution reports.
- screenshots: Stores failure screenshots.
- docs: Contains project and demo documentation.

## 3. Framework Configuration

### config.py
Stores application configuration and environment variables.

### .env
Stores application URL and test credentials.

### pytest.ini
Configures Pytest test discovery and execution.

### .gitignore
Prevents sensitive and generated files from being uploaded.

## 4. Reporting

Allure will provide interactive test execution reports.
Screenshots will be attached to failed test reports.

## 5. Upcoming Implementation

- Page Object Model
- Pytest fixtures
- 20 automated test cases
- Excel test case documentation
- Failure screenshots
- AI-assisted testing
- Git and GitHub
- Jenkins pipeline
- GitHub Actions CI
