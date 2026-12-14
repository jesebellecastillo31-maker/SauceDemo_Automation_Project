"""Module 2 - Product Inventory."""
import pytest

from config import config
from utilities.helpers import is_sorted, is_sorted_by_name

ALL_NAMES = [name for name, _ in config.PRODUCTS]
ALL_PRICES = [price for _, price in config.PRODUCTS]


@pytest.mark.smoke
def test_tc_prod_001_inventory_page_loads(inventory_page):
    """TC-PROD-001: inventory page is displayed after login."""
    assert inventory_page.is_loaded()


@pytest.mark.data_validation
def test_tc_prod_002_product_count(inventory_page):
    """TC-PROD-002: all 6 products are listed."""
    assert inventory_page.get_product_count() == len(config.PRODUCTS)


@pytest.mark.data_validation
def test_tc_prod_003_product_names(inventory_page):
    """TC-PROD-003: the catalogue names match the expected list."""
    assert sorted(inventory_page.get_product_names()) == sorted(ALL_NAMES)


@pytest.mark.data_validation
def test_tc_prod_004_product_prices(inventory_page):
    """TC-PROD-004: every product shows its expected price."""
    actual = dict(zip(inventory_page.get_product_names(), inventory_page.get_product_prices()))
    assert actual == config.PRICE_BY_NAME


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_prod_005_add_one_product(inventory_page):
    """TC-PROD-005: adding one product makes the cart badge show 1."""
    inventory_page.add_product(config.PRODUCTS[0][0])
    assert inventory_page.wait_for_cart_count(1)


@pytest.mark.positive
@pytest.mark.parametrize("quantity", [2, 3, 6], ids=lambda q: f"TC-PROD-006-add-{q}-products")
def test_tc_prod_006_add_multiple_products(inventory_page, quantity):
    """TC-PROD-006: the badge reflects how many products were added."""
    inventory_page.add_products(ALL_NAMES[:quantity])
    assert inventory_page.wait_for_cart_count(quantity)


@pytest.mark.positive
def test_tc_prod_007_remove_product_from_inventory(inventory_page):
    """TC-PROD-007: removing a product updates (clears) the cart badge."""
    name = config.PRODUCTS[0][0]
    inventory_page.add_product(name)
    inventory_page.remove_product(name)
    assert inventory_page.wait_for_cart_count(0)


SORT_CASES = [
    pytest.param("az", "Name (A to Z)", id="TC-PROD-008-name-a-to-z"),
    pytest.param("za", "Name (Z to A)", id="TC-PROD-009-name-z-to-a"),
    pytest.param("lohi", "Price (low to high)", id="TC-PROD-010-price-low-to-high"),
]


@pytest.mark.regression
@pytest.mark.parametrize("option,label", SORT_CASES)
def test_product_sorting(inventory_page, option, label):
    """TC-PROD-008..010: sorting by name and price."""
    inventory_page.sort_by(option)
    assert inventory_page.get_active_sort_label() == label
    if option in ("az", "za"):
        assert is_sorted_by_name(inventory_page.get_product_names(), descending=(option == "za"))
    else:
        assert is_sorted(inventory_page.get_product_prices(), descending=(option == "hilo"))
