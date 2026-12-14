from selenium.webdriver.common.by import By

from config import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGO = (By.CSS_SELECTOR, ".login_logo")
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")                       # NAME locator
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE = (By.CSS_SELECTOR, "[data-test='error-button']")

    def open(self, url=config.BASE_URL):
        super().open(url)
        return self

    def login(self, username, password):
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self):
        return self.is_visible(self.ERROR_MESSAGE)

    def dismiss_error(self):
        self.click(self.ERROR_CLOSE)

    def get_password_field_type(self):
        return self.find(self.PASSWORD).get_attribute("type")

    def is_login_form_displayed(self):
        return all(
            self.is_visible(loc)
            for loc in (self.LOGO, self.USERNAME, self.PASSWORD, self.LOGIN_BUTTON)
        )
