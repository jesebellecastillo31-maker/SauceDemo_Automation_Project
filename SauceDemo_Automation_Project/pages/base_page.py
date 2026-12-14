"""BasePage: shared Selenium wrappers (explicit waits + exception handling)."""
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config
from utilities.helpers import slow_down


class BasePage:
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def __init__(self, driver, timeout=config.EXPLICIT_WAIT):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(
            driver, timeout, ignored_exceptions=(StaleElementReferenceException,)
        )

    # ---- navigation -------------------------------------------------------
    def open(self, url=config.BASE_URL):
        self.driver.get(url)

    def go_back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, fragment, timeout=None):
        """True if the URL contains `fragment` within the timeout, else False."""
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(EC.url_contains(fragment))
            return True
        except TimeoutException:
            return False

    # ---- element access ---------------------------------------------------
    def find(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException as exc:
            raise TimeoutException(
                f"Element {locator} not visible within {self.timeout}s"
            ) from exc

    def find_all(self, locator):
        """Waits for at least one match (use find_all_or_empty if zero is valid)."""
        try:
            return self.wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException as exc:
            raise TimeoutException(
                f"No elements {locator} found within {self.timeout}s"
            ) from exc

    def find_all_or_empty(self, locator):
        return self.driver.find_elements(*locator)

    def is_visible(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_until_gone(self, locator, timeout=None):
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    # ---- interactions -----------------------------------------------------
    def click(self, locator):
        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
            slow_down(config.SLOW_MOTION_DELAY)   # demo-only pause (0 by default)
        except TimeoutException as exc:
            raise TimeoutException(
                f"Element {locator} not clickable within {self.timeout}s"
            ) from exc

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
        slow_down(config.SLOW_MOTION_DELAY)       # demo-only pause (0 by default)

    def get_text(self, locator):
        return self.find(locator).text

    # ---- header / menu (present on every logged-in page) ------------------
    def get_cart_badge_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def wait_for_cart_count(self, expected, timeout=None):
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                lambda d: self.get_cart_badge_count() == expected
            )
            return True
        except TimeoutException:
            return False

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
