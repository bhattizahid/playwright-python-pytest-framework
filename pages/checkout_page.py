from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.first_name_input = self.test_id("firstName")
        self.last_name_input = self.test_id("lastName")
        self.postal_code_input = self.test_id("postalCode")
        self.continue_button = self.test_id("continue")
        self.finish_button = self.test_id("finish")
        self.error_message = self.test_id("error")
        self.item_prices = page.locator(".cart_item .inventory_item_price")
        self.subtotal_label = page.locator(".summary_subtotal_label")
        self.complete_header = page.locator(".complete-header")

    def fill_information(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def item_total(self) -> float:
        return sum(float(text.replace("$", "")) for text in self.item_prices.all_inner_texts())

    def subtotal(self) -> float:
        # Label text looks like "Item total: $39.98"
        return float(self.subtotal_label.inner_text().split("$")[-1])

    def finish(self) -> None:
        self.finish_button.click()
