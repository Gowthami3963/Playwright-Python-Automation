import pytest
import allure
from pathlib import Path
from playwright.sync_api import sync_playwright
from config.config import BASE_URL


# Capture the result of each test
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


# Start browser before each test
@pytest.fixture
def page(request):

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        yield page

        # Capture screenshot when test fails
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:

            Path("screenshots").mkdir(exist_ok=True)

            screenshot_path = f"screenshots/{request.node.name}.png"

            # Save screenshot in project folder
            page.screenshot(path=screenshot_path, full_page=True)

            # Attach screenshot to Allure report
            allure.attach.file(
                screenshot_path,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )

        browser.close()


# Application URL fixture
@pytest.fixture
def app_url():
    return BASE_URL