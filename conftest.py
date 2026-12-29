import allure
import pytest
from playwright.sync_api import Page

from pages import CartPage, CheckoutPage, InventoryPage, LoginPage
from test_data.users import PASSWORD, STANDARD_USER


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page).open()


@pytest.fixture
def inventory_page(login_page: LoginPage) -> InventoryPage:
    """Start each test already logged in as the standard user."""
    login_page.login(STANDARD_USER, PASSWORD)
    return InventoryPage(login_page.page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the Allure report when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            allure.attach(
                page.screenshot(full_page=True),
                name="screenshot-on-failure",
                attachment_type=allure.attachment_type.PNG,
            )
