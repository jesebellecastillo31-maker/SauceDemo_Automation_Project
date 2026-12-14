"""Central configuration and expected (oracle) test data for SauceDemo."""

BASE_URL = "https://www.saucedemo.com/"
INVENTORY_URL = BASE_URL + "inventory.html"
CART_URL = BASE_URL + "cart.html"
CHECKOUT_ONE_URL = BASE_URL + "checkout-step-one.html"
CHECKOUT_TWO_URL = BASE_URL + "checkout-step-two.html"
CHECKOUT_COMPLETE_URL = BASE_URL + "checkout-complete.html"

BROWSER = "chrome"        # default; override with:  pytest --browser firefox
HEADLESS = False          # override with:           pytest --headless
EXPLICIT_WAIT = 10        # seconds used by WebDriverWait
SLOW_MOTION_DELAY = 0.5     # DEMO ONLY (seconds). Keep 0 for graded runs; use `pytest --slow 1` for a live demo

# ---- accounts -------------------------------------------------------------
PASSWORD = "secret_sauce"
USERNAME = "standard_user"
LOCKED_USER = "locked_out_user"
PROBLEM_USER = "problem_user"
PERFORMANCE_USER = "performance_glitch_user"
ERROR_USER = "error_user"
VISUAL_USER = "visual_user"

# ---- expected messages ----------------------------------------------------
ERR_INVALID_CREDENTIALS = "Epic sadface: Username and password do not match any user in this service"
ERR_USERNAME_REQUIRED = "Epic sadface: Username is required"
ERR_PASSWORD_REQUIRED = "Epic sadface: Password is required"
ERR_LOCKED_OUT = "Epic sadface: Sorry, this user has been locked out."
ERR_FIRST_NAME_REQUIRED = "Error: First Name is required"
ERR_LAST_NAME_REQUIRED = "Error: Last Name is required"
ERR_POSTAL_REQUIRED = "Error: Postal Code is required"
ORDER_SUCCESS_MESSAGE = "Thank you for your order!"

# ---- expected product catalogue (name, price) -----------------------------
PRODUCTS = [
    ("Sauce Labs Backpack", 29.99),
    ("Sauce Labs Bike Light", 9.99),
    ("Sauce Labs Bolt T-Shirt", 15.99),
    ("Sauce Labs Fleece Jacket", 49.99),
    ("Sauce Labs Onesie", 7.99),
    ("Test.allTheThings() T-Shirt (Red)", 15.99),
]
PRICE_BY_NAME = dict(PRODUCTS)

# items put in the cart by the shared fixtures
CART_ITEMS = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]

TAX_RATE = 0.08

# ---- checkout data --------------------------------------------------------
VALID_CHECKOUT = {"first": "Juan", "last": "Dela Cruz", "postal": "6000"}      # TC-CHK-001, 010, overview fixtures
DOC_CHECKOUT = {"first": "Jesebelle", "last": "Castillo", "postal": "6045"}   # data used in TC-CHK-002..006
