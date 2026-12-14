"""Module 1 - Login and Authentication."""
import pytest

from config import config
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
@pytest.mark.positive
def test_tc_login_001_valid_credentials(login_page):
    """TC-LOGIN-001: valid login redirects to the inventory page."""
    login_page.login(config.USERNAME, config.PASSWORD)
    assert InventoryPage(login_page.driver).is_loaded()
    assert "inventory.html" in login_page.get_current_url()


NEGATIVE_LOGINS = [
    pytest.param("invalid_user", config.PASSWORD, config.ERR_INVALID_CREDENTIALS,
                 id="TC-LOGIN-002-invalid-username"),
    pytest.param(config.USERNAME, "wrong_password", config.ERR_INVALID_CREDENTIALS,
                 id="TC-LOGIN-003-invalid-password"),
    pytest.param("", config.PASSWORD, config.ERR_USERNAME_REQUIRED,
                 id="TC-LOGIN-004-empty-username"),
    pytest.param(config.USERNAME, "", config.ERR_PASSWORD_REQUIRED,
                 id="TC-LOGIN-005-empty-password"),
    pytest.param(config.LOCKED_USER, config.PASSWORD, config.ERR_LOCKED_OUT,
                 id="TC-LOGIN-006-locked-out-user"),
    pytest.param("", "", config.ERR_USERNAME_REQUIRED,
                 id="TC-LOGIN-007-both-fields-empty"),
]


@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize("username,password,expected_error", NEGATIVE_LOGINS)
def test_login_negative(login_page, username, password, expected_error):
    """TC-LOGIN-002..007: every invalid login shows its own specific error."""
    login_page.login(username, password)
    assert login_page.is_error_displayed(), "no error message was displayed"
    assert login_page.get_error_message() == expected_error
    assert "inventory.html" not in login_page.get_current_url()


@pytest.mark.ui
def test_tc_login_008_form_elements_displayed(login_page):
    """TC-LOGIN-008: logo, both inputs and the Login button are visible."""
    assert login_page.is_login_form_displayed()


@pytest.mark.ui
def test_tc_login_009_password_is_masked(login_page):
    """TC-LOGIN-009: the password field hides what is typed."""
    assert login_page.get_password_field_type() == "password"


@pytest.mark.ui
@pytest.mark.negative
def test_tc_login_010_error_message_can_be_dismissed(login_page):
    """TC-LOGIN-010: the (x) button closes the error message."""
    login_page.login("", "")
    assert login_page.is_error_displayed()
    login_page.dismiss_error()
    assert not login_page.is_visible(login_page.ERROR_MESSAGE, timeout=2)
