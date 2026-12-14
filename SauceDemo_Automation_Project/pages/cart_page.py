from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.helpers import parse_price, product_slug


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".cart_item")
    NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".cart_item .inventory_item_price")
    QUANTITIES = (By.CSS_SELECTOR, ".cart_item .cart_quantity")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def is_loaded(self):
        return (
            self.wait_for_url_contains("cart.html")
            and self.is_visible(self.TITLE)
            and self.get_text(self.TITLE) == "Your Cart"
        )

    # empty carts are valid, so these do not wait for >= 1 element
    def get_item_names(self):
        return [el.text for el in self.find_all_or_empty(self.NAMES)]

    def get_item_prices(self):
        return [parse_price(el.text) for el in self.find_all_or_empty(self.PRICES)]

    def get_item_quantities(self):
        return [int(el.text) for el in self.find_all_or_empty(self.QUANTITIES)]

    def is_item_displayed(self, product_name):
        xpath = f"//div[contains(@class,'inventory_item_name')][normalize-space()=\"{product_name}\"]"
        return self.is_visible((By.XPATH, xpath), timeout=2)

    def remove_item(self, product_name):
        locator = (By.ID, f"remove-{product_slug(product_name)}")
        self.click(locator)
        self.wait_until_gone(locator)

    def remove_all_items(self):
        for name in self.get_item_names():
            self.remove_item(name)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT)
