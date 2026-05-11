from playwright.async_api import Page

class CartPage(Page):
    def __init__(self, page: Page):
        self.page = page
        self.checkout_button = page.get_by_role("button", name="Checkout")

    def proceed_checkout_button(self):
        self.checkout_button.click()