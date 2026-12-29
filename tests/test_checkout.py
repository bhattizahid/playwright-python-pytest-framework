import allure
import pytest
from playwright.sync_api import expect

from test_data.users import CHECKOUT_INFO, PRODUCTS


@allure.feature("Checkout")
class TestCheckout:
    @pytest.mark.smoke
    @allure.title("User can buy two products from start to finish")
    def test_end_to_end_checkout(self, inventory_page, cart_page, checkout_page):
        with allure.step("Add two products to the cart"):
            inventory_page.add_to_cart(PRODUCTS["backpack"])
            inventory_page.add_to_cart(PRODUCTS["bolt_tshirt"])
            inventory_page.open_cart()

        with allure.step("Enter checkout information"):
            cart_page.checkout()
            checkout_page.fill_information(**CHECKOUT_INFO)

        with allure.step("Check that the item total matches the product prices"):
            assert checkout_page.subtotal() == pytest.approx(checkout_page.item_total())

        with allure.step("Finish the order"):
            checkout_page.finish()
            expect(checkout_page.complete_header).to_have_text("Thank you for your order!")

    @pytest.mark.negative
    @pytest.mark.parametrize(
        ("field", "expected_error"),
        [
            ("first_name", "First Name is required"),
            ("last_name", "Last Name is required"),
            ("postal_code", "Postal Code is required"),
        ],
    )
    @allure.title("Checkout form shows an error for each empty required field")
    def test_required_fields(self, inventory_page, cart_page, checkout_page, field, expected_error):
        inventory_page.add_to_cart(PRODUCTS["backpack"])
        inventory_page.open_cart()
        cart_page.checkout()

        info = {**CHECKOUT_INFO, field: ""}
        checkout_page.fill_information(**info)

        expect(checkout_page.error_message).to_contain_text(expected_error)
