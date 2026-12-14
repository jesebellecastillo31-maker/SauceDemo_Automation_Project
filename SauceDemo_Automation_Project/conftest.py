"""Shared fixtures, command-line options and failure-screenshot hook."""
import base64
import os
import re

import pytest
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.complete_page import CompletePage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from utilities.helpers import build_screenshot_path, slow_down


# --------------------------------------------------------------------------
# command line options
# --------------------------------------------------------------------------
def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=config.BROWSER,
                     help="chrome (default) or firefox")
    parser.addoption("--headless", action="store_true", default=config.HEADLESS,
                     help="run the browser without a visible window")
    parser.addoption("--slow", action="store", type=float, default=config.SLOW_MOTION_DELAY,
                     help="DEMO ONLY: seconds to pause after each click/typing (default 0 = full speed)")
    parser.addoption("--hold", action="store", type=float, default=0,
                     help="DEMO ONLY: seconds to keep the browser open after each test")
    parser.addoption("--evidence", action="store_true", default=False,
                     help="also save a screenshot for PASSED tests (default: failures only)")


@pytest.fixture(autouse=True)
def _apply_demo_options(request):
    config.SLOW_MOTION_DELAY = request.config.getoption("--slow")
    yield


# --------------------------------------------------------------------------
# WebDriver fixture (setup + teardown)
# No implicit wait on purpose: all synchronisation uses WebDriverWait.
# --------------------------------------------------------------------------
def _build_chrome(headless):
    options = ChromeOptions()
    options.add_argument("--incognito")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,   # blocks "change your password" popup
    })
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")
    return webdriver.Chrome(options=options)


def _build_firefox(headless):
    options = FirefoxOptions()
    if headless:
        options.add_argument("-headless")
    browser = webdriver.Firefox(options=options)
    browser.maximize_window()
    return browser


@pytest.fixture
def driver(request):
    name = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")
    try:
        browser = _build_firefox(headless) if name == "firefox" else _build_chrome(headless)
    except WebDriverException as exc:
        if name == "firefox":
            pytest.skip(f"Firefox not available: {exc.msg}")
        pytest.fail(f"Could not start {name}: {exc.msg}")
    yield browser
    slow_down(request.config.getoption("--hold"))   # demo only; 0 by default
    browser.quit()


# --------------------------------------------------------------------------
# State fixtures (each builds on the previous one = "correct application state")
# A failed *precondition* assertion raises an ERROR in setup, which tells you
# the automation/precondition broke - not that the feature under test is buggy.
# --------------------------------------------------------------------------
@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture
def inventory_page(login_page):
    login_page.login(config.USERNAME, config.PASSWORD)
    page = InventoryPage(login_page.driver)
    assert page.is_loaded(), "PRECONDITION FAILED: could not log in to reach the inventory page"
    return page


@pytest.fixture
def cart_page(inventory_page):
    inventory_page.add_products(config.CART_ITEMS)
    inventory_page.open_cart()
    page = CartPage(inventory_page.driver)
    assert page.is_loaded(), "PRECONDITION FAILED: cart page did not open"
    return page


@pytest.fixture
def checkout_page(cart_page):
    cart_page.proceed_to_checkout()
    page = CheckoutPage(cart_page.driver)
    assert page.is_loaded(), "PRECONDITION FAILED: checkout information page did not open"
    return page


@pytest.fixture
def overview_page(checkout_page):
    data = config.VALID_CHECKOUT
    checkout_page.submit(data["first"], data["last"], data["postal"])
    page = OverviewPage(checkout_page.driver)
    assert page.is_loaded(), "PRECONDITION FAILED: checkout overview page did not open"
    return page


@pytest.fixture
def complete_page(overview_page):
    overview_page.finish()
    page = CompletePage(overview_page.driver)
    assert page.is_loaded(), "PRECONDITION FAILED: order completion page did not open"
    return page


# --------------------------------------------------------------------------
# Let `pytest -k "TC-LOGIN-008"` find EVERY test case by its documented ID
# --------------------------------------------------------------------------
def pytest_collection_modifyitems(items):
    pattern = re.compile(r"TC-[A-Z]+-\d{3}")
    for item in items:
        found = pattern.findall(item.nodeid)
        if not found:
            doc = getattr(getattr(item, "function", None), "__doc__", "") or ""
            found = pattern.findall(doc)[:1]
        for test_id in found:
            item.extra_keyword_matches.add(test_id)


# --------------------------------------------------------------------------
# Screenshot evidence (unique file names -> safe with pytest-xdist)
#   * always on failure (project requirement)
#   * for passed tests too when you run:  pytest --evidence
# The image is also embedded in the HTML report.
# --------------------------------------------------------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when not in ("setup", "call"):
        return
    failed = call.excinfo is not None and not call.excinfo.errisinstance(pytest.skip.Exception)
    evidence = item.config.getoption("--evidence") and report.when == "call" and call.excinfo is None
    if not (failed or evidence):
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return
    try:
        path = build_screenshot_path(f"{item.name}_{report.when}")
        browser.save_screenshot(path)
        report.screenshot_path = path
        try:
            from pytest_html import extras
            with open(path, "rb") as image:
                encoded = base64.b64encode(image.read()).decode()
            report.extras = getattr(report, "extras", []) + [extras.png(encoded)]
        except ImportError:
            pass
    except WebDriverException:
        pass   # browser already gone; nothing to capture
