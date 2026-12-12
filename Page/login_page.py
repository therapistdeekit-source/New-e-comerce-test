from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page

    def enter_login_email(self, email: str) -> None:
        login_form = self.page.locator("form").filter(has_text="Login")
        login_form.get_by_placeholder("Email Address").fill(email)

    def enter_password(self, password: str) -> None:
        self.page.get_by_role("textbox", name="Password").fill(password)

    def click_login_button(self) -> None:
        login_form = self.page.locator("form").filter(has_text="Login")
        login_form.get_by_role("button", name="Login").click()
