import pytest
from playwright.sync_api import Page, expect


class Shippingpage:
    def __init__(self, page: Page):
        self.page = page

    def proceed_to_checkout(self) -> None:
        self.page.goto("https://automationexercise.com/view_cart")
        self.page.get_by_text("Proceed To Checkout").click()
        place_order = self.page.get_by_role("link", name="Place Order")
        expect(place_order).to_be_visible()
        place_order.click()
        place_order = self.page.get_by_role("link", name="Place Order")
        expect(place_order).to_be_visible()
        place_order.click()
        name_on_card = self.page.get_by_role("textbox", name="Name on Card")
        expect(name_on_card).to_be_visible()

    def enter_payment_details(self) -> None:
        self.page.get_by_role("textbox", name="Name on Card").fill("December Month")
        self.page.get_by_role("textbox", name="Card Number").fill("1234 5678 9012 3456")
        self.page.get_by_role("textbox", name="CVC").fill("123")
        self.page.get_by_role("textbox", name="Expiration Month").fill("12")
        self.page.get_by_role("textbox", name="Expiration Year").fill("2025")
