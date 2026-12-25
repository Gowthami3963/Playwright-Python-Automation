class CheckoutPage:

    def __init__(self, page):
        self.page = page

        # Checkout page elements
        self.checkout_button = page.locator("#checkout")
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.finish_button = page.locator("#finish")
        self.complete_message = page.locator(".complete-header")

    # Start checkout
    def start_checkout(self):
        self.checkout_button.click()

    # Enter customer information
    def enter_information(self, first, last, postal):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)

    # Continue to order overview
    def continue_checkout(self):
        self.continue_button.click()

    # Finish the order
    def finish_order(self):
        self.finish_button.click()
