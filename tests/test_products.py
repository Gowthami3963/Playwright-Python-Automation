from playwright.sync_api import expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import APP_USERNAME, APP_PASSWORD


# Test products page
def test_products_page(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    products = ProductsPage(page)

    expect(products.products_title).to_have_text("Products")
    assert products.get_product_count() > 0


# Test product list visibility
def test_product_list_visible(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    products = ProductsPage(page)

    expect(products.product_items.first).to_be_visible()


# Test sorting products from A to Z
def test_sort_products_az(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    # Select alphabetical ascending order
    page.locator(".product_sort_container").select_option("az")

    names = page.locator(".inventory_item_name").all_text_contents()

    assert names == sorted(names)


# Test sorting products from Z to A
def test_sort_products_za(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    # Select alphabetical descending order
    page.locator(".product_sort_container").select_option("za")

    names = page.locator(".inventory_item_name").all_text_contents()

    assert names == sorted(names, reverse=True)


# Test sorting products by price low to high
def test_sort_products_low_to_high(page, app_url):

    login = LoginPage(page)
    login.open(app_url)
    login.login(APP_USERNAME, APP_PASSWORD)

    # Select price ascending order
    page.locator(".product_sort_container").select_option("lohi")

    prices = page.locator(".inventory_item_price").all_text_contents()

    # Convert price strings into numbers
    prices = [float(price.replace("$", "")) for price in prices]

    assert prices == sorted(prices)