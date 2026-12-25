from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.checkout_page import CheckoutPage
from config.config import APP_USERNAME, APP_PASSWORD


# Common steps to open checkout information page
def open_checkout(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    products = ProductsPage(page)
    products.add_first_product()
    products.open_cart()

    checkout = CheckoutPage(page)
    checkout.start_checkout()

    return checkout


# Test complete checkout process
def test_complete_checkout(page, app_url):

    checkout = open_checkout(page, app_url)

    # Enter customer details
    checkout.enter_information("Gowthami", "Vennapusa", "516001")
    checkout.continue_checkout()
    checkout.finish_order()

    # Verify order confirmation
    expect(checkout.complete_message).to_have_text("Thank you for your order!")


# Test checkout information page
def test_checkout_information_page(page, app_url):

    checkout = open_checkout(page, app_url)

    # Verify customer information fields
    expect(checkout.first_name).to_be_visible()
    expect(checkout.last_name).to_be_visible()
    expect(checkout.postal_code).to_be_visible()


# Test empty checkout form validation
def test_empty_checkout_form(page, app_url):

    checkout = open_checkout(page, app_url)

    # Continue without entering customer details
    checkout.continue_checkout()

    # Verify validation error
    expect(page.locator("[data-test='error']")).to_be_visible()


# Test order overview page
def test_order_overview(page, app_url):

    checkout = open_checkout(page, app_url)

    # Enter customer details and continue
    checkout.enter_information("Gowthami", "Vennapusa", "516001")
    checkout.continue_checkout()

    # Verify order overview
    expect(page.locator(".summary_info")).to_be_visible()
    expect(page.locator(".cart_item")).to_be_visible()


# Test checkout without last name
def test_checkout_without_last_name(page, app_url):

    checkout = open_checkout(page, app_url)

    # Enter first name and postal code only
    checkout.first_name.fill("Gowthami")
    checkout.postal_code.fill("516001")
    checkout.continue_checkout()

    # Verify last name validation message
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Last Name is required"
    )


# Test checkout without postal code
def test_checkout_without_postal_code(page, app_url):

    checkout = open_checkout(page, app_url)

    # Enter first name and last name only
    checkout.first_name.fill("Gowthami")
    checkout.last_name.fill("Vennapusa")
    checkout.continue_checkout()

    # Verify postal code validation message
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Postal Code is required"
    )    