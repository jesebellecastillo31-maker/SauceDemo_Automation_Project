from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CompletePage(BasePage):
    """Checkout: Complete! (order confirmation)."""
    TITLE = (By.CSS_SELECTOR, ".title")
    HEADER = (By.CSS_SELECTOR, ".complete-header")
    TEXT = (By.CSS_SELECTOR, ".complete-text")
    BACK_HOME = (By.ID, "back-to-products")

    def is_loaded(self):
        return (
            self.wait_for_url_contains("checkout-complete.html")
            and self.get_text(self.TITLE) == "Checkout: Complete!"
        )

    def get_confirmation_header(self):
        return self.get_text(self.HEADER)

    def get_confirmation_text(self):
        return self.get_text(self.TEXT)

    def back_to_products(self):
        self.click(self.BACK_HOME)
