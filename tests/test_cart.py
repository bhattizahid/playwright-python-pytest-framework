import allure
import pytest
from playwright.sync_api import expect

from test_data.users import PRODUCTS


@allure.feature("Cart")
class TestCart:
    @pytest.mark.smoke
    @allure.title("Adding a product updates the cart badge")
    def test_add_one_product(self, inventory_page):
        inventory_page.add_to_cart(PRODUCTS["backpack"])

        expect(inventory_page.cart_badge).to_have_text("1")

    @pytest.mark.regression
    @allure.title("Cart shows every product that was added")
    def test_add_multiple_products(self, inventory_page, cart_page):
        inventory_page.add_to_cart(PRODUCTS["backpack"])
        inventory_page.add_to_cart(PRODUCTS["bike_light"])
        inventory_page.open_cart()

        expect(cart_page.cart_items).to_have_count(2)
        assert set(cart_page.names()) == {PRODUCTS["backpack"], PRODUCTS["bike_light"]}

    @pytest.mark.regression
    @allure.title("Removing a product clears the cart badge")
    def test_remove_product(self, inventory_page):
        inventory_page.add_to_cart(PRODUCTS["backpack"])
        inventory_page.remove_from_cart(PRODUCTS["backpack"])

        expect(inventory_page.cart_badge).to_be_hidden()
