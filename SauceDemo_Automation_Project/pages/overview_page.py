from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.helpers import parse_price


class OverviewPage(BasePage):
    """Checkout: Overview (step two)."""
    TITLE = (By.CSS_SELECTOR, ".title")
    NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    SUBTOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    SUMMARY_INFO = (By.CSS_SELECTOR, ".summary_info")
    FINISH = (By.ID, "finish")
    CANCEL = (By.ID, "cancel")

    def is_loaded(self):
        return (
            self.wait_for_url_contains("checkout-step-two.html")
            and self.get_text(self.TITLE) == "Checkout: Overview"
        )

    def get_item_names(self):
        return [el.text for el in self.find_all(self.NAMES)]

    def get_item_prices(self):
        return [parse_price(el.text) for el in self.find_all(self.PRICES)]

    def get_item_total(self):
        return parse_price(self.get_text(self.SUBTOTAL))

    def get_tax(self):
        return parse_price(self.get_text(self.TAX))

    def get_total(self):
        return parse_price(self.get_text(self.TOTAL))

    def is_summary_info_displayed(self):
        return self.is_visible(self.SUMMARY_INFO)

    def finish(self):
        self.click(self.FINISH)

    def cancel(self):
        self.click(self.CANCEL)
