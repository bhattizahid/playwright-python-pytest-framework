from playwright.sync_api import Page

from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.cart_items = page.locator(".cart_item")
        self.item_names = page.locator(".inventory_item_name")
        self.checkout_button = self.test_id("checkout")
        self.continue_shopping_button = self.test_id("continue-shopping")

    def names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def checkout(self) -> None:
        self.checkout_button.click()
