
from playwright.sync_api import Page, expect
from pages.home_page import HomePage


def test_verify_homepage_url(page: Page, app_url):
    home_page = HomePage(page, app_url)

    home_page.open_homepage()

    expect(page).to_have_url(app_url)


def test_search_product(page: Page, app_url):
    home_page = HomePage(page, app_url)

    home_page.open_homepage()
    home_page.search_product("computer")

    expect(page).to_have_url("https://demowebshop.tricentis.com/search?q=computer")
    expect(page.get_by_text("Build your own computer")).to_be_visible()


def test_verify_books_navigation(page: Page, app_url):
    home_page = HomePage(page, app_url)

    home_page.open_homepage()
    home_page.books_link.click()

    expect(page).to_have_url("https://demowebshop.tricentis.com/books")

def test_verify_homepage_logo(page: Page, app_url):
    home_page = HomePage(page, app_url)

    home_page.open_homepage()

    expect(home_page.logo).to_be_visible()

def test_verify_books_page_heading(page: Page, app_url):
    home_page = HomePage(page, app_url)

    home_page.open_homepage()
    home_page.books_link.click()

    expect(page.locator("h1")).to_have_text("Books")