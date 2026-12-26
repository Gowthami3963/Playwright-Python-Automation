## Project Execution

### Prerequisites
- Python 3.12+
- Playwright
- Pytest
- Git
- Jenkins

### Setup

```bash
git clone https://github.com/Gowthami3963/Playwright-Python-Automation.git
cd Playwright-Python-Automation

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
playwright install chromium
```

Create a `.env` file:

```text
BASE_URL=https://www.saucedemo.com/
APP_USERNAME=standard_user
APP_PASSWORD=secret_sauce
```

### Run Tests

```bash
pytest
```

### Generate HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

### Generate Allure Report

```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```

### Project Highlights
- 20 automated test cases.
- Pytest fixtures and Page Object Model.
- Login, products, cart and checkout coverage.
- Failure screenshots.
- Allure and HTML reporting.
- AI-assisted test design and debugging.
- GitHub version control and Jenkins CI/CD.

### CI/CD
Jenkins automatically checks out the GitHub project, installs dependencies, executes tests and archives generated reports and screenshots.

### Application Under Test
https://www.saucedemo.com/