"""Module 3 - Shopping Cart. (fixture `cart_page` holds CART_ITEMS)"""
import pytest

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage

FIRST, SECOND = config.CART_ITEMS


@pytest.mark.smoke
def test_tc_cart_001_open_cart(cart_page):
    """TC-CART-001: cart page is displayed."""
    assert cart_page.is_loaded()


@pytest.mark.data_validation
def test_tc_cart_002_selected_products_displayed(cart_page):
    """TC-CART-002: the products added are the products in the cart."""
    assert sorted(cart_page.get_item_names()) == sorted(config.CART_ITEMS)


@pytest.mark.data_validation
def test_tc_cart_003_product_prices(cart_page):
    """TC-CART-003: each cart line shows the correct price."""
    actual = dict(zip(cart_page.get_item_names(), cart_page.get_item_prices()))
    assert actual == {name: config.PRICE_BY_NAME[name] for name in config.CART_ITEMS}


@pytest.mark.positive
def test_tc_cart_004_remove_one_product(cart_page):
    """TC-CART-004: removing one product leaves only the other."""
    cart_page.remove_item(FIRST)
    assert cart_page.get_item_names() == [SECOND]
    assert not cart_page.is_item_displayed(FIRST)
    assert cart_page.wait_for_cart_count(1)


@pytest.mark.positive
def test_tc_cart_005_remove_all_products(cart_page):
    """TC-CART-005: removing everything empties the cart and clears the badge."""
    cart_page.remove_all_items()
    assert cart_page.get_item_names() == []
    assert cart_page.wait_for_cart_count(0)


@pytest.mark.smoke
def test_tc_cart_006_continue_shopping(cart_page):
    """TC-CART-006: Continue Shopping returns to the inventory."""
    cart_page.continue_shopping()
    assert InventoryPage(cart_page.driver).is_loaded()


@pytest.mark.smoke
def test_tc_cart_007_proceed_to_checkout(cart_page):
    """TC-CART-007: Checkout opens the information form."""
    cart_page.proceed_to_checkout()
    assert CheckoutPage(cart_page.driver).is_loaded()


@pytest.mark.data_validation
def test_tc_cart_008_quantities_are_one(cart_page):
    """TC-CART-008: each product added once has quantity 1."""
    assert cart_page.get_item_quantities() == [1] * len(config.CART_ITEMS)


@pytest.mark.data_validation
def test_tc_cart_009_badge_matches_cart_lines(cart_page):
    """TC-CART-009: header badge equals the number of cart lines."""
    assert cart_page.get_cart_badge_count() == len(cart_page.get_item_names())


@pytest.mark.negative
def test_tc_cart_010_empty_cart_has_no_items(inventory_page):
    """TC-CART-010: opening the cart with nothing added shows no items."""
    inventory_page.open_cart()
    page = CartPage(inventory_page.driver)
    assert page.is_loaded()
    assert page.get_item_names() == []
    assert page.get_cart_badge_count() == 0
