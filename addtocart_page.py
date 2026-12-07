from playwright.sync_api import expect
from Signup.signup_page import SignupPage
from Signup.login_page import LoginPage


class Addtopage:
    def __init__(self, page):
        self.page = page

    # def register_user(signup_page: SignupPage, username: str, email: str, password: str, birth_day: str, birth_month: str, birth_year: str, first_name: str, last_name: str, company: str, address: str, address_2: str, country: str, state: str, city: str, zipcode: str, mobile_number: str) -> None:
    #     signup_page.register(
    #         username="Test1234",
    #         email="debbytest1@gmail.com",
    #         password="12345678",
    #         birth_day="01",
    #         birth_month="02",
    #         birth_year="2000",
    #         first_name="Test",
    #         last_name="debby",
    #         company="QA testing",
    #         address="22 south africas",
    #         address_2="444 gauteng",
    #         country="spain",
    #         state="denmark",
    #         city="france",
    #         zipcode="333222",
    #         mobile_number="1234567890",
    #     )

    def login_user(login_page: LoginPage, email: str, password: str) -> None:
        login_page.enter_login_email("december@gmail.com")
        login_page.enter_password("december")
        login_page.click_login_button()


    def add_to_cart(self, product_name: str) -> None:
        self.page.goto("https://automationexercise.com/products")

        product = self.page.locator(".product-image-wrapper").filter(
        has=self.page.locator(".productinfo p").get_by_text(
            product_name, exact=True
        )
    ).first

        expect(product).to_be_visible()
        product.hover()
        product.locator("a.add-to-cart").first.click()

        view_cart = self.page.get_by_role("link", name="View Cart")
        expect(view_cart).to_be_visible()
        view_cart.click()

        cart_row = self.page.locator("tbody tr").filter(has_text=product_name)
        expect(cart_row).to_be_visible()