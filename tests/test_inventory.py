import allure
import pytest
from playwright.sync_api import expect


@allure.feature("Product list")
class TestInventory:
    @pytest.mark.smoke
    @allure.title("Product list shows 6 products")
    def test_product_count(self, inventory_page):
        expect(inventory_page.items).to_have_count(6)

    @pytest.mark.regression
    @allure.title("Products sort by name A to Z")
    def test_sort_name_ascending(self, inventory_page):
        inventory_page.sort_by("name_asc")
        names = inventory_page.names()

        assert names == sorted(names)

    @pytest.mark.regression
    @allure.title("Products sort by name Z to A")
    def test_sort_name_descending(self, inventory_page):
        inventory_page.sort_by("name_desc")
        names = inventory_page.names()

        assert names == sorted(names, reverse=True)

    @pytest.mark.regression
    @allure.title("Products sort by price low to high")
    def test_sort_price_ascending(self, inventory_page):
        inventory_page.sort_by("price_asc")
        prices = inventory_page.prices()

        assert prices == sorted(prices)

    @pytest.mark.regression
    @allure.title("Products sort by price high to low")
    def test_sort_price_descending(self, inventory_page):
        inventory_page.sort_by("price_desc")
        prices = inventory_page.prices()

        assert prices == sorted(prices, reverse=True)
