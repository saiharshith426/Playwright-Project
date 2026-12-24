from playwright.sync_api import Page


class LoginPage:

    def __init__(self, page: Page, app_url):
        self.page = page
        self.app_url = app_url

        self.login_link = page.locator("a.ico-login")
        self.email_field = page.locator("#Email")
        self.password_field = page.locator("#Password")
        self.login_button = page.locator("input.login-button")
        self.recovery_email_field = page.locator("#Email")
        self.recover_button = page.locator("input.password-recovery-button")

    def open_login_page(self):
        self.page.goto(self.app_url)
        self.login_link.click()

    def enter_email(self, email):
        self.email_field.fill(email)

    def enter_password(self, password):
        self.password_field.fill(password)

    def click_login(self):
        self.login_button.click()

    def click_forgot_password(self):
        self.page.get_by_text("Forgot password?").click()

    def enter_recovery_email(self, email):
        self.recovery_email_field.fill(email)

    def click_recover(self):
        self.recover_button.click()
   