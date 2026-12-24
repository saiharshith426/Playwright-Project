
from playwright.sync_api import Page, expect
from pages.register_page import RegisterPage
import uuid

def test_verify_registration_page(page: Page, app_url):
    register_page = RegisterPage(page, app_url)

    register_page.open_register_page()

    expect(register_page.first_name_field).to_be_visible()
    expect(register_page.last_name_field).to_be_visible()
    expect(register_page.email_field).to_be_visible()
    expect(register_page.password_field).to_be_visible()
    expect(register_page.confirm_password_field).to_be_visible()
    expect(register_page.register_button).to_be_visible()


def test_register_with_empty_fields(page: Page, app_url):
    register_page = RegisterPage(page, app_url)

    register_page.open_register_page()
    register_page.submit_empty_form()

    expect(page.get_by_text("First name is required.")).to_be_visible()
    expect(page.get_by_text("Last name is required.")).to_be_visible()
    expect(page.get_by_text("Email is required.")).to_be_visible()
    expect(page.locator('span[for="Password"]')).to_be_visible()
    expect(page.locator('span[for="ConfirmPassword"]')).to_be_visible()


def test_register_with_invalid_email(page: Page, app_url):
    register_page = RegisterPage(page, app_url)

    register_page.open_register_page()
    register_page.select_male()

    register_page.enter_first_name("Test")
    register_page.enter_last_name("User")
    register_page.enter_email("invalidemail")
    register_page.enter_password("Test@123")
    register_page.enter_confirm_password("Test@123")

    register_page.click_register()

    expect(page.get_by_text("Wrong email")).to_be_visible()


def test_register_with_password_mismatch(page: Page, app_url):
    register_page = RegisterPage(page, app_url)

    register_page.open_register_page()
    register_page.select_male()

    register_page.enter_first_name("Test")
    register_page.enter_last_name("User")
    register_page.enter_email("testuser@gmail.com")
    register_page.enter_password("Test@123")
    register_page.enter_confirm_password("Test@456")

    register_page.click_register()

    expect(page.get_by_text(
        "The password and confirmation password do not match."
    )).to_be_visible()


def test_register_with_valid_details(page: Page, app_url):
    register_page = RegisterPage(page, app_url)

    register_page.open_register_page()
    register_page.select_male()

    register_page.enter_first_name("Test")
    register_page.enter_last_name("User")
    email = f"test_{uuid.uuid4().hex[:8]}@gmail.com"
    register_page.enter_email(email)
    register_page.enter_password("Test@123")
    register_page.enter_confirm_password("Test@123")

    register_page.click_register()

    expect(page.get_by_text("Your registration completed")).to_be_visible()
