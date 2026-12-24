
from playwright.sync_api import Page, expect
from pages.cart_page import CartPage


def test_verify_cart_page(page: Page, app_url):
    cart_page = CartPage(page, app_url)

    cart_page.add_product_to_cart()
    cart_page.open_cart_page()

    expect(page).to_have_url(app_url + "cart")
    expect(cart_page.product_name).to_have_text("Computing and Internet")


def test_verify_cart_product_details(page: Page, app_url):
    cart_page = CartPage(page, app_url)

    cart_page.add_product_to_cart()
    cart_page.open_cart_page()

    expect(cart_page.product_price).to_have_text("10.00")
    expect(cart_page.quantity_field).to_have_value("1")


def test_verify_cart_total(page: Page, app_url):
    cart_page = CartPage(page, app_url)

    cart_page.add_product_to_cart()
    cart_page.open_cart_page()

    expect(cart_page.subtotal).to_contain_text("10.00")
    expect(cart_page.total).to_contain_text("10.00")
