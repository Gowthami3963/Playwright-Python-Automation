from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from config.config import APP_USERNAME, APP_PASSWORD


# Common login and add-to-cart steps
def open_cart_with_product(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    products = ProductsPage(page)
    products.add_first_product()
    products.open_cart()

    return products


# Test adding a product to cart
def test_add_to_cart(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    products = ProductsPage(page)
    products.add_first_product()

    # Verify cart badge
    expect(products.cart_badge).to_have_text("1")


# Test removing a product from cart
def test_remove_from_cart(page, app_url):

    products = open_cart_with_product(page, app_url)
    cart = CartPage(page)

    cart.remove_first_product()

    # Verify cart is empty
    assert cart.get_cart_item_count() == 0


# Test cart badge count
def test_cart_badge_count(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    products = ProductsPage(page)
    products.add_first_product()

    # Verify one item is added
    expect(products.cart_badge).to_have_text("1")


# Test product details in cart
def test_cart_product_details(page, app_url):

    open_cart_with_product(page, app_url)

    # Verify product name and price are visible
    expect(page.locator(".cart_item .inventory_item_name")).to_be_visible()
    expect(page.locator(".inventory_item_price")).to_be_visible()


# Test continue shopping button
def test_continue_shopping(page, app_url):

    open_cart_with_product(page, app_url)

    cart = CartPage(page)
    cart.continue_shopping()

    # Verify navigation back to products page
    expect(page.locator(".title")).to_have_text("Products")