from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from utilities.helpers import parse_price, product_slug


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    DESCRIPTIONS = (By.CSS_SELECTOR, ".inventory_item_desc")
    IMAGES = (By.CSS_SELECTOR, ".inventory_item_img img")
    SORT_DROPDOWN = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    ACTIVE_SORT = (By.CSS_SELECTOR, ".active_option")
    ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")

    def is_loaded(self):
        if not self.wait_for_url_contains("inventory.html"):
            return False
        return self.is_visible(self.TITLE) and self.get_text(self.TITLE) == "Products"

    # ---- reading the product list ----------------------------------------
    def get_product_count(self):
        return len(self.find_all(self.ITEMS))

    def get_product_names(self):
        return [el.text for el in self.find_all(self.NAMES)]

    def get_product_prices(self):
        return [parse_price(el.text) for el in self.find_all(self.PRICES)]

    def get_product_descriptions(self):
        return [el.text for el in self.find_all(self.DESCRIPTIONS)]

    def get_image_sources(self):
        return [el.get_attribute("src") for el in self.find_all(self.IMAGES)]

    def are_images_rendered(self):
        script = "return arguments[0].complete && arguments[0].naturalWidth > 0;"
        return all(self.driver.execute_script(script, img) for img in self.find_all(self.IMAGES))

    def get_add_button_count(self):
        return len(self.find_all(self.ADD_BUTTONS))

    # ---- add / remove -----------------------------------------------------
    def add_product(self, product_name):
        slug = product_slug(product_name)
        self.click((By.ID, f"add-to-cart-{slug}"))
        self.find((By.ID, f"remove-{slug}"))          # wait for the toggle

    def remove_product(self, product_name):
        slug = product_slug(product_name)
        self.click((By.ID, f"remove-{slug}"))
        self.find((By.ID, f"add-to-cart-{slug}"))

    def add_products(self, product_names):
        for name in product_names:
            self.add_product(name)

    def get_action_button_text(self, product_name):
        """XPath locator: the Add/Remove button inside a specific product card."""
        xpath = (
            "//div[contains(@class,'inventory_item')]"
            f"[.//div[contains(@class,'inventory_item_name')][normalize-space()=\"{product_name}\"]]"
            "//button"
        )
        return self.find((By.XPATH, xpath)).text

    # ---- sorting ----------------------------------------------------------
    def sort_by(self, option_value):
        """option_value: 'az', 'za', 'lohi' or 'hilo'"""
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option_value)

    def get_active_sort_label(self):
        return self.get_text(self.ACTIVE_SORT)
