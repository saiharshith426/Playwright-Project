from playwright.sync_api import Page


class ProductPage:

    def __init__(self, page: Page, app_url):
        self.page = page
        self.app_url = app_url

        self.product_name = page.locator(".product-name")
        self.product_price = page.locator(".price-value-13")
        self.quantity_field = page.get_by_role("textbox", name="Qty:")
        self.add_to_cart_button = page.locator("#add-to-cart-button-13")

    def open_product_page(self):
        self.page.goto(self.app_url + "computing-and-internet")

    def add_to_cart(self):
        self.add_to_cart_button.click()