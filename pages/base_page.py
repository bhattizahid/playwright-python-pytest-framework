from playwright.sync_api import Locator, Page


class BasePage:
    """Shared helpers for every page object."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def test_id(self, value: str) -> Locator:
        """Find an element by its data-test attribute."""
        return self.page.locator(f'[data-test="{value}"]')

    @property
    def title(self) -> Locator:
        return self.page.locator(".title")
