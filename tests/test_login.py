
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_verify_login_page(page: Page, app_url):
    login_page = LoginPage(page, app_url)

    login_page.open_login_page()

    expect(login_page.email_field).to_be_visible()
    expect(login_page.password_field).to_be_visible()
    expect(login_page.login_button).to_be_visible()


def test_login_with_empty_credentials(page: Page, app_url):
    login_page = LoginPage(page, app_url)

    login_page.open_login_page()
    login_page.click_login()

    expect(page.get_by_text("No customer account found")).to_be_visible()


def test_login_with_invalid_credentials(page: Page, app_url):
    login_page = LoginPage(page, app_url)

    login_page.open_login_page()
    login_page.enter_email("wronguser123@gmail.com")
    login_page.enter_password("WrongPassword123")
    login_page.click_login()

    expect(page.get_by_text("No customer account found")).to_be_visible()


def test_verify_password_recovery_page(page: Page, app_url):
    login_page = LoginPage(page, app_url)

    login_page.open_login_page()
    login_page.click_forgot_password()

    expect(page.get_by_text("Password recovery")).to_be_visible()
