"""Module 5 - Checkout Overview, and Module 6 - Order Completion (TC-ORD-001..003)."""
import pytest

from config import config
from pages.complete_page import CompletePage
from pages.inventory_page import InventoryPage


def _expected_subtotal():
    return round(sum(config.PRICE_BY_NAME[n] for n in config.CART_ITEMS), 2)


# ---------------------------------------------------------------- overview
@pytest.mark.data_validation
def test_tc_ovr_001_item_list(overview_page):
    """TC-OVR-001: the overview lists the selected items."""
    assert sorted(overview_page.get_item_names()) == sorted(config.CART_ITEMS)


@pytest.mark.data_validation
def test_tc_ovr_002_item_total(overview_page):
    """TC-OVR-002: item total equals the sum of the item prices."""
    assert overview_page.get_item_total() == pytest.approx(_expected_subtotal(), abs=0.001)


@pytest.mark.data_validation
def test_tc_ovr_003_tax_calculation(overview_page):
    """TC-OVR-003: tax is 8% of the item total (rounded to cents)."""
    expected_tax = round(overview_page.get_item_total() * config.TAX_RATE, 2)
    assert overview_page.get_tax() == pytest.approx(expected_tax, abs=0.01)


@pytest.mark.data_validation
def test_tc_ovr_004_final_total(overview_page):
    """TC-OVR-004: total = item total + tax."""
    expected = round(overview_page.get_item_total() + overview_page.get_tax(), 2)
    assert overview_page.get_total() == pytest.approx(expected, abs=0.001)


@pytest.mark.regression
def test_tc_ovr_005_cancel_returns_to_inventory(overview_page):
    """TC-OVR-005: Cancel returns to the inventory page."""
    overview_page.cancel()
    assert InventoryPage(overview_page.driver).is_loaded()


@pytest.mark.smoke
def test_tc_ovr_006_finish_completes_order(overview_page):
    """TC-OVR-006: Finish moves to the completion page."""
    overview_page.finish()
    assert CompletePage(overview_page.driver).is_loaded()


@pytest.mark.ui
def test_tc_ovr_007_payment_and_shipping_info_visible(overview_page):
    """TC-OVR-007: payment / shipping summary block is displayed."""
    assert overview_page.is_summary_info_displayed()


@pytest.mark.data_validation
def test_tc_ovr_008_item_prices_match_catalogue(overview_page):
    """TC-OVR-008: line prices on the overview match the catalogue."""
    actual = dict(zip(overview_page.get_item_names(), overview_page.get_item_prices()))
    assert actual == {n: config.PRICE_BY_NAME[n] for n in config.CART_ITEMS}


# ------------------------------------------------------------- completion
@pytest.mark.smoke
@pytest.mark.positive
def test_tc_ord_001_complete_transaction(complete_page):
    """TC-ORD-001: complete a successful transaction - confirmation page is displayed."""
    assert complete_page.is_loaded()
    assert "checkout-complete.html" in complete_page.get_current_url()


@pytest.mark.positive
def test_tc_ord_002_success_message(complete_page):
    """TC-ORD-002: the order confirmation message is visible."""
    assert complete_page.get_confirmation_header() == config.ORDER_SUCCESS_MESSAGE


@pytest.mark.regression
def test_tc_ord_003_back_home_returns_to_inventory(complete_page):
    """TC-ORD-003: Back Home returns to the inventory."""
    complete_page.back_to_products()
    assert InventoryPage(complete_page.driver).is_loaded()


@pytest.mark.ui
def test_tc_ord_006_confirmation_text_present(complete_page):
    """TC-ORD-006 (extra): the explanatory confirmation text is shown."""
    assert "dispatched" in complete_page.get_confirmation_text().lower()


@pytest.mark.regression
def test_tc_ord_007_cart_is_empty_after_order(complete_page):
    """TC-ORD-007 (extra): the cart badge is cleared once the order is placed."""
    assert complete_page.wait_for_cart_count(0)
