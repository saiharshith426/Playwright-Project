
from playwright.sync_api import Page, expect


class CartPage:

    def __init__(self, page: Page, app_url):
        self.page = page
        self.app_url = app_url

        self.product_name = page.locator(".product-name")
        self.product_price = page.locator(".product-unit-price")
        self.quantity_field = page.locator("input.qty-input")
        self.subtotal = page.locator(".product-subtotal")
        self.total = page.locator(".order-total")
        self.checkout_button = page.locator("#checkout")

    def add_product_to_cart(self):
        self.page.goto(
            self.app_url + "computing-and-internet",
            wait_until="domcontentloaded"
        )

        self.page.locator("#add-to-cart-button-13").click()

        expect(self.page.locator(".cart-qty")).to_contain_text("1")

    def open_cart_page(self):
        self.page.goto(
            self.app_url + "cart",
            wait_until="domcontentloaded"
        )

    def click_checkout(self):
        self.checkout_button.click()
