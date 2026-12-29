from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input = self.test_id("username")
        self.password_input = self.test_id("password")
        self.login_button = self.test_id("login-button")
        self.error_message = self.test_id("error")

    def open(self) -> "LoginPage":
        self.page.goto("/")
        return self

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
