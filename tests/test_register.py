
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

    expect(page.locator(".registration-result-page .result")).to_have_text("Your registration completed")

    expect(page).to_have_url("https://demowebshop.tricentis.com/registerresult/1")

def test_register_without_gender(page: Page, app_url):
    register_page = RegisterPage(page, app_url)

    register_page.open_register_page()

    register_page.enter_first_name("Asha")
    register_page.enter_last_name("Rao")

    email = f"asha_{uuid.uuid4().hex[:8]}@gmail.com"
    register_page.enter_email(email)

    register_page.enter_password("123456")
    register_page.enter_confirm_password("123456")

    expect(register_page.male_radio).not_to_be_checked()
    expect(register_page.female_radio).not_to_be_checked()

    register_page.click_register()

    expect(page.locator(".registration-result-page .result")).to_have_text(
        "Your registration completed"
    )

def test_register_with_spaces_only(page: Page, app_url):
    register_page = RegisterPage(page, app_url)
    register_page.open_register_page()

    register_page.enter_first_name("   ")
    register_page.enter_password("      ")

    register_page.click_register()

    expect(
        page.locator('[data-valmsg-for="FirstName"]')
    ).to_have_text("First name is required.")

    expect(
        page.locator('[data-valmsg-for="Password"]')
    ).to_have_text("Password is required.")

    expect(page).to_have_url("https://demowebshop.tricentis.com/register")

def test_register_with_email_boundary(page: Page, app_url):
    register_page = RegisterPage(page, app_url)
    register_page.open_register_page()

    register_page.enter_email("a@b")
    register_page.click_register()

    expect(
        page.locator('[data-valmsg-for="Email"]')
    ).to_have_text("Wrong email")

    register_page.enter_email("a@b.c")
    register_page.click_register()

    expect(
        page.locator('[data-valmsg-for="Email"]')
    ).to_be_empty()

    expect(page).to_have_url("https://demowebshop.tricentis.com/register")


def test_register_with_short_password(page: Page, app_url):
    register_page = RegisterPage(page, app_url)
    register_page.open_register_page()

    register_page.enter_first_name("Asha")
    register_page.enter_last_name("Rao")
    register_page.enter_email(f"asha_{uuid.uuid4().hex[:8]}@gmail.com")
    register_page.enter_password("12345")
    register_page.enter_confirm_password("12345")

    register_page.click_register()

    expect(
        page.locator('[data-valmsg-for="Password"]')
    ).to_have_text("The password should have at least 6 characters.")

    expect(page).to_have_url("https://demowebshop.tricentis.com/register")

def test_register_with_empty_confirm_password(page: Page, app_url):
    register_page = RegisterPage(page, app_url)
    register_page.open_register_page()

    register_page.select_male()
    register_page.enter_first_name("Asha")
    register_page.enter_last_name("Rao")
    register_page.enter_email(f"asha_{uuid.uuid4().hex[:8]}@gmail.com")
    register_page.enter_password("123456")

    register_page.click_register()

    expect(
        page.locator('[data-valmsg-for="ConfirmPassword"]')
    ).to_have_text("Password is required.")

    expect(page).to_have_url("https://demowebshop.tricentis.com/register")

def test_register_with_duplicate_email(page: Page, app_url):
    register_page = RegisterPage(page, app_url)
    register_page.open_register_page()

    email = f"duplicate_{uuid.uuid4().hex[:8]}@gmail.com"

    # Register the email for the first time
    register_page.select_male()
    register_page.enter_first_name("Asha")
    register_page.enter_last_name("Rao")
    register_page.enter_email(email)
    register_page.enter_password("Test@123")
    register_page.enter_confirm_password("Test@123")
    register_page.click_register()

    expect(
        page.locator(".registration-result-page .result")
    ).to_have_text("Your registration completed")

    # Try registering again with the same email
    # Log out after first registration
    register_page.logout()

    # Try registering again with the same email
    register_page.open_register_page()
    register_page.select_male()
    register_page.enter_first_name("Asha")
    register_page.enter_last_name("Rao")
    register_page.enter_email(email)
    register_page.enter_password("Test@123")
    register_page.enter_confirm_password("Test@123")
    register_page.click_register()

    expect(
        page.locator(".validation-summary-errors")
    ).to_contain_text("The specified email already exists")

    expect(page).to_have_url("https://demowebshop.tricentis.com/register")