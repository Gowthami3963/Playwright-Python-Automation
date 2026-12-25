from playwright.sync_api import expect
from pages.login_page import LoginPage
from config.config import APP_USERNAME, APP_PASSWORD

def test_valid_login(page, app_url):

    login = LoginPage(page)

    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    expect(page.locator(".title")).to_have_text("Products")


def test_invalid_login(page, app_url):

    login = LoginPage(page)

    login.open(app_url)
    login.login("wrong_user", "wrong_password")

    expect(login.error_message).to_be_visible() 


def test_empty_login(page, app_url):

    login = LoginPage(page)

    login.open(app_url)
    login.login("", "")

    expect(login.error_message).to_be_visible()


# Test user logout
def test_logout(page, app_url):

    # Login to the application
    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    # Open the side menu
    page.locator("#react-burger-menu-btn").click()

    # Click logout
    page.locator("#logout_sidebar_link").click()

    # Verify user returns to login page
    expect(page.locator("#login-button")).to_be_visible()
