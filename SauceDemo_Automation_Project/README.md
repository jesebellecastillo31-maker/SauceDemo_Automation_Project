# SauceDemo Automation Project

Design and Implementation of an Automated Software Testing Framework Using Python, Pytest and
Selenium WebDriver - a case study of https://www.saucedemo.com/ (IT-TESTQUA31 Final Project).

## Stack
Python 3.x, Selenium WebDriver 4, Pytest, pytest-html, pytest-xdist, pytest-rerunfailures, Google Chrome.
Selenium 4.6+ downloads the matching chromedriver/geckodriver automatically (Selenium Manager).

## Setup in PyCharm
1. File > Open > select `SauceDemo_Automation_Project`.
2. Create a virtual environment (Settings > Project > Python Interpreter > Add Interpreter > Virtualenv).
3. Open the PyCharm Terminal and run: `pip install -r requirements.txt`
4. Settings > Tools > Python Integrated Tools > Default test runner = **pytest**.
5. Right-click `tests/` > Run 'pytest in tests'  (or use the terminal commands below).

## Run (from the folder that contains pytest.ini)
| Purpose | Command |
|---|---|
| All tests + HTML report (`reports/test_report.html`) | `pytest` |
| One module | `pytest tests/test_login.py` |
| One test case by its documented ID (works for every case) | `pytest -k "TC-LOGIN-008"` |
| A group of test cases | `pytest -k "TC-CART"` |
| By marker | `pytest -m smoke` / `pytest -m negative` / `pytest -m regression` |
| Screenshot of every test (evidence), not only failures | `pytest --evidence` |
| Live demo: pause after every click/typing (seconds) | `pytest --slow 1` |
| Keep the browser open at the end of each test (seconds) | `pytest -k "TC-LOGIN-008" --hold 15` |
| Headless | `pytest --headless` |
| Firefox (cross-browser) | `pytest --browser firefox` |
| Parallel (4 workers) | `pytest -n 4` |
| Rerun unstable failures once | `pytest --reruns 1` |
| Detailed summary of all outcomes | `pytest -v -ra` |

Report: `reports/test_report.html`. Screenshots: `screenshots/` (failures always; every test with `--evidence`), also embedded in the report.

## Architecture
```
config/       config.py          URLs, users, expected data, messages
pages/        base_page.py       explicit-wait wrappers, cart badge, logout
              login/inventory/cart/checkout/overview/complete pages (Page Object Model)
tests/        test_login, test_inventory, test_cart, test_checkout,
              test_order (overview + completion), test_logout
utilities/    helpers.py         price parsing, sort checks, unique screenshot names
conftest.py   driver fixture, state fixtures, screenshot-on-failure hook, CLI options
pytest.ini    paths, markers, default report options
```
Fixture chain: `login_page -> inventory_page -> cart_page -> checkout_page -> overview_page -> complete_page`.
A failed precondition shows as **ERROR** (automation/setup problem), a failed assertion as **FAILED**
(candidate application defect) - investigate before logging a bug.

## Notes
* special accounts (problem/error/visual) are marked `xfail(strict=False)` = *observation*, not auto-bug.
* Synchronisation uses only `WebDriverWait` (no implicit wait, no hard-coded `time.sleep` in the framework). The optional demo pause (`--slow`, `--hold`) is OFF by default and lives only in `utilities/helpers.slow_down()`.
* Pass rate = Passed / (Passed + Failed) x 100 (skipped excluded).
