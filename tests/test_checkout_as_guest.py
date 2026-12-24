
from playwright.sync_api import Page, expect
from pages.checkout_page import CheckoutPage


def test_verify_checkout_terms_validation(page: Page, app_url):
    checkout_page = CheckoutPage(page, app_url)

    checkout_page.open_checkout_page()
    checkout_page.check_termandcond()
    checkout_page.click_checkout()

    expect(checkout_page.checkoutag_button).to_be_visible()

    checkout_page.checkoutasguest()

    expect(page.get_by_text("Billing Address")).to_be_visible()

    checkout_page.fill_billing_address()
    page.wait_for_timeout(5000)
    checkout_page.click_billing_continue()
    page.wait_for_timeout(5000)
    checkout_page.click_shipping_continue()
    page.wait_for_timeout(5000)
    checkout_page.click_shipping_method_continue()
    page.wait_for_timeout(5000)
    checkout_page.click_payment_method_continue()
    page.wait_for_timeout(5000)
    checkout_page.click_payment_info_continue()
    page.wait_for_timeout(5000)
    checkout_page.click_confirm_order()
    page.wait_for_timeout(5000)
    checkout_page.verify_order_success()
  