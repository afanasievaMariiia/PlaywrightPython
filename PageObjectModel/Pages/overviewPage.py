import self
from playwright.async_api import Page

class OverviewPage(Page):
    def __init__(self, page: Page):
        self.page = page
        self.finish_button = page.get_by_role("button", name="finish")
        self.back_to_products = page.locator("#back-to-products")

    def placeOrder(self):
        self.finish_button.click()
        self.back_to_products.click()
