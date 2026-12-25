class ProductsPage:

    def __init__(self, page):
        self.page = page

        # Page elements
        self.products_title = page.locator(".title")
        self.product_items = page.locator(".inventory_item")
        self.cart_badge = page.locator(".shopping_cart_badge")

    # Count the products displayed on the page
    def get_product_count(self):
        return self.product_items.count()

    # Add the first product to the cart
    def add_first_product(self):
        self.product_items.first.locator("button").click()

    # Remove the first product from the products page
    def remove_first_product(self):
        self.product_items.first.locator("button").click()

    # Open the shopping cart
    def open_cart(self):
        self.page.locator(".shopping_cart_link").click()