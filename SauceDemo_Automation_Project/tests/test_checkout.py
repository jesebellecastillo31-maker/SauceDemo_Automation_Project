"""Module 4 - Checkout Information."""
import pytest

from config import config
from pages.overview_page import OverviewPage

VALID = config.VALID_CHECKOUT
DOC = config.DOC_CHECKOUT      # Jesebelle / Castillo / 6045 (as written in the test case documentation)


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_chk_001_valid_information(checkout_page):
    """TC-CHK-001: valid data proceeds to the overview."""
    checkout_page.submit(VALID["first"], VALID["last"], VALID["postal"])
    assert OverviewPage(checkout_page.driver).is_loaded()


REQUIRED_FIELD_CASES = [
    pytest.param("", DOC["last"], DOC["postal"], config.ERR_FIRST_NAME_REQUIRED,
                 id="TC-CHK-002-empty-first-name"),
    pytest.param(DOC["first"], "", DOC["postal"], config.ERR_LAST_NAME_REQUIRED,
                 id="TC-CHK-003-empty-last-name"),
    pytest.param(DOC["first"], DOC["last"], "", config.ERR_POSTAL_REQUIRED,
                 id="TC-CHK-004-empty-postal-code"),
    pytest.param("", "", "", config.ERR_FIRST_NAME_REQUIRED,
                 id="TC-CHK-005-all-fields-empty"),
]


@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize("first,last,postal,expected_error", REQUIRED_FIELD_CASES)
def test_checkout_required_fields(checkout_page, first, last, postal, expected_error):
    """TC-CHK-002..005: each missing field is reported and checkout is blocked."""
    checkout_page.submit(first, last, postal)
    assert checkout_page.get_error_message() == expected_error
    assert "checkout-step-one.html" in checkout_page.get_current_url()


@pytest.mark.positive
def test_tc_chk_006_numeric_postal_code(checkout_page):
    """TC-CHK-006: a numeric postal code (6045) is accepted."""
    checkout_page.submit(DOC["first"], DOC["last"], DOC["postal"])
    assert OverviewPage(checkout_page.driver).is_loaded()


BOUNDARY_INPUTS = [
    pytest.param("A", "B", "1", id="TC-CHK-007-single-character-fields"),
    pytest.param("a" * 100, "b" * 100, "9" * 100, id="TC-CHK-008-100-char-fields"),
    pytest.param("O'Brien", "Müller-Smith", "#12-A", id="TC-CHK-009-special-characters"),
    pytest.param(VALID["first"], VALID["last"], "A1B 2C3", id="TC-CHK-010-alphanumeric-postal"),
]


@pytest.mark.boundary
@pytest.mark.positive
@pytest.mark.parametrize("first,last,postal", BOUNDARY_INPUTS)
def test_checkout_boundary_inputs(checkout_page, first, last, postal):
    """TC-CHK-007..010: unusual but non-empty values are accepted."""
    checkout_page.submit(first, last, postal)
    assert OverviewPage(checkout_page.driver).is_loaded()
