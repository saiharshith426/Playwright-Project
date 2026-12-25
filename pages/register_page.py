from playwright.sync_api import Page


class RegisterPage:

    def __init__(self, page: Page, app_url):
        self.page = page
        self.app_url = app_url

        self.male_radio = page.locator("#gender-male")
        self.female_radio = page.locator("#gender-female")

        self.first_name_field = page.locator("#FirstName")
        self.last_name_field = page.locator("#LastName")
        self.email_field = page.locator("#Email")
        self.password_field = page.locator("#Password")
        self.confirm_password_field = page.locator("#ConfirmPassword")

        self.register_button = page.locator("#register-button")

    def open_register_page(self):
        self.page.goto(self.app_url)
        self.page.locator("a.ico-register").click()

    def enter_first_name(self, first_name):
        self.first_name_field.fill(first_name)

    def enter_last_name(self, last_name):
        self.last_name_field.fill(last_name)

    def enter_email(self, email):
        self.email_field.fill(email)

    def enter_password(self, password):
        self.password_field.fill(password)

    def enter_confirm_password(self, password):
        self.confirm_password_field.fill(password)

    def click_register(self):
        self.register_button.click()

    def submit_empty_form(self):
        self.register_button.click()
        
    def select_male(self):
        self.male_radio.check()
    
    def select_female(self):
        self.female_radio.check()

    def logout(self):
        self.page.get_by_role("link", name="Log out").click()