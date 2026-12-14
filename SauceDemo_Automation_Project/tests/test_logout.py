"""Module 6 - Logout and access control (TC-ORD-004, TC-ORD-005 + extras)."""
import pytest

from config import config
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_tc_ord_004_logout_returns_to_login(inventory_page):
    """TC-ORD-004: logout from the application returns to the login page."""
    inventory_page.logout()
    login = LoginPage(inventory_page.driver)
    assert login.is_login_form_displayed()
    assert login.get_current_url().rstrip("/") == config.BASE_URL.rstrip("/")


@pytest.mark.negative
@pytest.mark.regression
def test_tc_ord_005_inventory_denied_after_logout(inventory_page):
    """TC-ORD-005: opening /inventory.html after logout is redirected/denied."""
    inventory_page.logout()
    inventory_page.open(config.INVENTORY_URL)
    login = LoginPage(inventory_page.driver)
    assert "You can only access '/inventory.html' when you are logged in" in login.get_error_message()
    assert not InventoryPage(inventory_page.driver, timeout=2).is_loaded()


PROTECTED_PAGES = [
    pytest.param("cart.html", id="TC-LOGOUT-001-cart"),
    pytest.param("checkout-step-one.html", id="TC-LOGOUT-002-checkout-step-one"),
    pytest.param("checkout-step-two.html", id="TC-LOGOUT-003-checkout-step-two"),
    pytest.param("checkout-complete.html", id="TC-LOGOUT-004-checkout-complete"),
]


@pytest.mark.negative
@pytest.mark.parametrize("page", PROTECTED_PAGES)
def test_protected_pages_require_login(login_page, page):
    """TC-LOGOUT-001..004 (extra): direct URL access without a session is refused."""
    login_page.open(config.BASE_URL + page)
    assert f"You can only access '/{page}' when you are logged in" in login_page.get_error_message()


@pytest.mark.regression
def test_tc_logout_005_can_login_again_after_logout(inventory_page):
    """TC-LOGOUT-005 (extra): a fresh login works after logging out."""
    inventory_page.logout()
    login = LoginPage(inventory_page.driver)
    login.login(config.USERNAME, config.PASSWORD)
    assert InventoryPage(inventory_page.driver).is_loaded()
