
from playwright.sync_api import Page, expect


class CheckoutPage:

    def __init__(self, page: Page, app_url):
        self.page = page
        self.app_url = app_url

        self.terms_checkbox = page.locator("#termsofservice")
        self.checkout_button = page.locator("#checkout")
        self.checkoutag_button = page.locator(
            "input.button-1.checkout-as-guest-button"
        )

        # Billing Address

        self.first_name = page.locator("#BillingNewAddress_FirstName")
        self.last_name = page.locator("#BillingNewAddress_LastName")
        self.email = page.locator("#BillingNewAddress_Email")
        self.company = page.locator("#BillingNewAddress_Company")
        self.country = page.locator("#BillingNewAddress_CountryId")
        self.state = page.locator("#BillingNewAddress_StateProvinceId")

        self.city = page.locator("#BillingNewAddress_City")
        self.address1 = page.locator("#BillingNewAddress_Address1")
        self.address2 = page.locator("#BillingNewAddress_Address2")

        self.zip_code = page.locator("#BillingNewAddress_ZipPostalCode")
        self.phone = page.locator("#BillingNewAddress_PhoneNumber")
        self.fax = page.locator("#BillingNewAddress_FaxNumber")

        self.billing_continue_button = page.locator(
            "#billing-buttons-container input.new-address-next-step-button"
        )

        self.shipping_continue_button=page.locator("#shipping-buttons-container input.new-address-next-step-button")

        self.shipping_method_continue_button = page.locator(
            "input.shipping-method-next-step-button"
        )  
        self.payment_method_continue_button = page.locator(
            "input.payment-method-next-step-button"
        )  
        self.payment_info_continue_button = page.locator(
            "input.payment-info-next-step-button"
        )     
        self.confirm_order_button = page.locator(
            "input.confirm-order-next-step-button"
        ) 
        self.order_success_message = page.locator("div.section.order-completed strong")

    def add_product_to_cart(self):
        self.page.goto(self.app_url + "computing-and-internet")

        self.page.locator("#add-to-cart-button-13").click()

        expect(self.page.locator(".cart-qty")).to_contain_text("1")

    def open_cart_page(self):
        self.page.goto(self.app_url + "cart")

    def open_checkout_page(self):
        self.add_product_to_cart()
        self.open_cart_page()

    def click_checkout(self):
        self.checkout_button.click()

    def check_termandcond(self):
        self.terms_checkbox.click()

    def checkoutasguest(self):
        self.checkoutag_button.click()

    def enter_first_name(self, first_name):
        self.first_name.fill(first_name)

    def enter_last_name(self, last_name):
        self.last_name.fill(last_name)

    def enter_email(self, email):
        self.email.fill(email)

    def enter_company(self, company):
        self.company.fill(company)

    def select_country(self, country):
        self.country.select_option(label=country)

    def enter_city(self, city):
        self.city.fill(city)

    def enter_address1(self, address):
        self.address1.fill(address)

    def enter_address2(self, address):
        self.address2.fill(address)

    def enter_zip_code(self, zip_code):
        self.zip_code.fill(zip_code)

    def enter_phone(self, phone):
        self.phone.fill(phone)

    def enter_fax(self, fax):
        self.fax.fill(fax)

    def fill_billing_address(self):
        self.enter_first_name("Harshith")
        self.enter_last_name("Avala")
        self.enter_email("harshith.checkout@gmail.com")
        self.enter_company("Test Company")

        self.select_country("India")

        self.enter_city("Vijayawada")
        self.enter_address1("MG Road")
        self.enter_address2("Near Bus Stand")
        self.enter_zip_code("520010")
        self.enter_phone("9876543210")

    def click_billing_continue(self):
        self.billing_continue_button.click()

    def click_shipping_continue(self):
        self.shipping_continue_button.click()

    def click_shipping_method_continue(self):
        self.shipping_method_continue_button.click()
    def click_payment_method_continue(self):
        self.payment_method_continue_button.click()
    def click_payment_info_continue(self):
        self.payment_info_continue_button.click()
    def click_confirm_order(self):
        self.confirm_order_button.click()
    def verify_order_success(self):
        expect(self.order_success_message).to_have_text(
            "Your order has been successfully processed!"
        )
   