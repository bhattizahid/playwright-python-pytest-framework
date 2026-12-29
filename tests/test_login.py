import re

import allure
import pytest
from playwright.sync_api import expect

from test_data.users import LOCKED_OUT_USER, PASSWORD, STANDARD_USER

INVENTORY_URL = re.compile(r".*/inventory\.html")


@allure.feature("Login")
class TestLogin:
    @pytest.mark.smoke
    @allure.title("Valid user can log in and sees the product list")
    def test_valid_login(self, login_page):
        login_page.login(STANDARD_USER, PASSWORD)

        expect(login_page.page).to_have_url(INVENTORY_URL)
        expect(login_page.title).to_have_text("Products")

    @pytest.mark.negative
    @allure.title("Locked out user sees a clear error")
    def test_locked_out_user(self, login_page):
        login_page.login(LOCKED_OUT_USER, PASSWORD)

        expect(login_page.error_message).to_contain_text("this user has been locked out")

    @pytest.mark.negative
    @pytest.mark.parametrize(
        ("username", "password", "expected_error"),
        [
            ("", PASSWORD, "Username is required"),
            (STANDARD_USER, "", "Password is required"),
            ("wrong_user", "wrong_password", "Username and password do not match"),
        ],
        ids=["empty-username", "empty-password", "wrong-credentials"],
    )
    @allure.title("Invalid login shows the right error message")
    def test_invalid_login(self, login_page, username, password, expected_error):
        login_page.login(username, password)

        expect(login_page.error_message).to_contain_text(expected_error)
        expect(login_page.page).not_to_have_url(INVENTORY_URL)
