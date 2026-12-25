class CartPage:

    def __init__(self, page):
        self.page = page
        self.cart_items = page.locator(".cart_item")
        self.continue_shopping_button = page.locator("#continue-shopping")

    # Return the number of products in the cart
    def get_cart_item_count(self):
        return self.cart_items.count()

    # Remove the first product from the cart
    def remove_first_product(self):
        self.cart_items.first.locator("button").click()

    # Continue shopping
    def continue_shopping(self):
        self.continue_shopping_button.click()
