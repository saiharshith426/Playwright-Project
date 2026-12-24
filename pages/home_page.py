class HomePage:

    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

        # Header elements
        self.logo = page.get_by_alt_text("Tricentis Demo Web Shop")
        self.register_link = page.get_by_text("Register", exact=True)
        self.login_link = page.get_by_text("Log in", exact=True)
        self.shopping_cart_link = page.locator("a.ico-cart").first
        self.wishlist_link = page.locator("a.ico-wishlist").first
        self.search_field = page.locator("#small-searchterms")
        self.search_button = page.get_by_role("button", name="Search")

        # # Navigation menu
        self.books_link = page.get_by_role("link", name="Books").first
        # self.computers_link = page.get_by_text("Computers", exact=True)
        # self.electronics_link = page.get_by_text("Electronics", exact=True)
        # self.apparel_link = page.get_by_text("Apparel & Shoes", exact=True)
        # self.digital_downloads_link = page.get_by_text("Digital downloads", exact=True)
        # self.jewelry_link = page.get_by_text("Jewelry", exact=True)
        # self.gift_cards_link = page.get_by_text("Gift Cards", exact=True)

    def open_homepage(self):
        self.page.goto(self.app_url)

    def search_product(self, product_name):
        self.search_field.fill(product_name)
        self.search_button.click()