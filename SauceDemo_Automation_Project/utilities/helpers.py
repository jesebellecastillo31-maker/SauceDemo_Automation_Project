"""Reusable helper functions shared by pages, tests and conftest."""
import os
import re
import time
from datetime import datetime

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOT_DIR = os.path.join(PROJECT_ROOT, "screenshots")


def parse_price(text):
    """'Item total: $39.98' or '$29.99' -> 39.98 / 29.99"""
    match = re.search(r"\$\s*([\d,]+\.\d{2})", text)
    if not match:
        raise ValueError(f"No price found in text: {text!r}")
    return float(match.group(1).replace(",", ""))


def product_slug(product_name):
    """Builds the id suffix SauceDemo uses for add/remove buttons."""
    return product_name.lower().replace(" ", "-")


def is_sorted(values, descending=False):
    return list(values) == sorted(values, reverse=descending)


def is_sorted_by_name(names, descending=False):
    return list(names) == sorted(names, key=str.lower, reverse=descending)


def safe_filename(text):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", text)


def build_screenshot_path(test_name):
    """Unique name: test + xdist worker + timestamp, so parallel runs never collide."""
    worker = os.environ.get("PYTEST_XDIST_WORKER", "main")
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    return os.path.join(SCREENSHOT_DIR, f"{safe_filename(test_name)}__{worker}__{stamp}.png")



def slow_down(seconds):
    """DEMO-ONLY pause so people can watch the browser (off by default, see config.SLOW_MOTION_DELAY).
    It is never used for synchronisation: all real waiting is done with WebDriverWait."""
    if seconds and seconds > 0:
        time.sleep(seconds)
