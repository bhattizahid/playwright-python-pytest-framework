from playwright.sync_api import Page

from pages.base_page import BasePage


class InventoryPage(BasePage):
    SORT_OPTIONS = {
        "name_asc": "az",
        "name_desc": "za",
        "price_asc": "lohi",
        "price_desc": "hilo",
    }

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.items = page.locator(".inventory_item")
        self.item_names = page.locator(".inventory_item_name")
        self.item_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = self.test_id("product-sort-container")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_to_cart(self, product_name: str) -> None:
        item = self.items.filter(has_text=product_name)
        item.get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, product_name: str) -> None:
        item = self.items.filter(has_text=product_name)
        item.get_by_role("button", name="Remove").click()

    def sort_by(self, option: str) -> None:
        self.sort_dropdown.select_option(self.SORT_OPTIONS[option])

    def names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def prices(self) -> list[float]:
        return [float(text.replace("$", "")) for text in self.item_prices.all_inner_texts()]

    def open_cart(self) -> None:
        self.cart_link.click()
