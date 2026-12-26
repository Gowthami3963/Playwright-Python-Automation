
# from playwright.sync_api import expect
# from config.config import BASE_URL, APP_USERNAME


# def test_invalid_password(page):
#     page.goto(BASE_URL)

#     page.locator("#user-name").fill(APP_USERNAME)
#     page.locator("#password").fill("wrong_password")
#     page.locator("#login-button").click()

#     expect(page.locator("[data-test='error']")).to_be_visible()
#     expect(page.locator("[data-test='error']")).to_contain_text(
#         "Username and password do not match"
#     )


# def test_empty_login(page):
#     page.goto(BASE_URL)

#     page.locator("#login-button").click()

#     expect(page.locator("[data-test='error']")).to_be_visible()
#     expect(page.locator("[data-test='error']")).to_contain_text(
#         "Username is required"
#     )


# def test_intentional_failure(page):
#     page.goto(BASE_URL)

#     page.locator("#user-name").fill(APP_USERNAME)
#     page.locator("#password").fill("wrong_password")
#     page.locator("#login-button").click()

#     # Intentional wrong expected message to test failure handling
#     expect(page.locator("[data-test='error']")).to_have_text(
#         "Invalid login successful"
#     )
