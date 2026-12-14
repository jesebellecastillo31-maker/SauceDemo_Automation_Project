from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Checkout: Your Information (step one)."""
    TITLE = (By.CSS_SELECTOR, ".title")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    CANCEL = (By.ID, "cancel")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def is_loaded(self):
        return (
            self.wait_for_url_contains("checkout-step-one.html")
            and self.get_text(self.TITLE) == "Checkout: Your Information"
        )

    def fill_information(self, first, last, postal):
        self.type_text(self.FIRST_NAME, first)
        self.type_text(self.LAST_NAME, last)
        self.type_text(self.POSTAL_CODE, postal)

    def click_continue(self):
        self.click(self.CONTINUE)

    def submit(self, first, last, postal):
        self.fill_information(first, last, postal)
        self.click_continue()

    def cancel(self):
        self.click(self.CANCEL)

    def get_error_message(self):
        return self.get_text(self.ERROR)
