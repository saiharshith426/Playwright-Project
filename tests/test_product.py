from playwright.sync_api import Page, expect
from pages.product_page import ProductPage


def test_verify_product_details(page: Page, app_url):
    product_page = ProductPage(page, app_url)

    product_page.open_product_page()

    expect(product_page.product_name).to_contain_text("Computing and Internet")
    expect(product_page.product_price).to_have_text("10.00")
    expect(product_page.quantity_field).to_have_value("1")


def test_add_product_to_cart(page: Page, app_url):
    product_page = ProductPage(page, app_url)

    product_page.open_product_page()
    page.wait_for_timeout(5000)
    product_page.add_to_cart()
    page.wait_for_timeout(5000)
    expect(page.locator(".cart-qty")).to_contain_text("1")