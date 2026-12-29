# Playwright + Python + pytest Test Automation Framework

![Playwright Tests](https://github.com/bhattizahid/playwright-python-pytest-framework/actions/workflows/playwright.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)
![Allure](https://img.shields.io/badge/Allure%20Reports-FF5A00)

A UI test automation framework for the [Sauce Demo](https://www.saucedemo.com) practice store, built with **Playwright**, **Python**, and **pytest** using the **Page Object Model**.

> Sauce Demo is a public website made for practising test automation. The login details used here are the demo accounts shown on its login page.

## What It Tests

| Area | Checks |
| --- | --- |
| Login | Valid login, locked-out user, empty username, empty password, wrong credentials |
| Product list | Product count, sort by name (A–Z, Z–A), sort by price (low–high, high–low) |
| Cart | Add one product, add several products, remove a product |
| Checkout | Full purchase from cart to order confirmation, price total check, required-field errors |

## Key Features

- **Page Object Model** — each page has its own class in `pages/`, so tests stay short and easy to read
- **pytest fixtures** — tests start already logged in, with no repeated setup code
- **Data-driven tests** — `@pytest.mark.parametrize` runs one test with many inputs
- **Test markers** — run only `smoke`, `regression`, or `negative` tests
- **Allure reports** — steps, titles, and a screenshot attached for every failed test
- **Failure evidence** — Playwright saves screenshots, videos, and traces when a test fails
- **Parallel runs** — `pytest-xdist` runs tests at the same time to save time
- **Flaky-test retry** — `pytest-rerunfailures` retries a failed test once in CI
- **CI/CD** — GitHub Actions runs the suite on every push, pull request, and every Monday
- **Linting** — `ruff` checks code style before the tests run

## Project Structure

```
playwright-python-pytest-framework/
├── .github/workflows/playwright.yml   # CI pipeline
├── pages/                              # Page objects
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/                              # Test files
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
├── test_data/users.py                  # Test users and data
├── conftest.py                         # Fixtures and report hooks
├── pytest.ini                          # pytest settings
└── requirements.txt
```

## How to Run

**1. Install**

```bash
git clone https://github.com/bhattizahid/playwright-python-pytest-framework.git
cd playwright-python-pytest-framework
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

**2. Run tests**

```bash
pytest                      # all tests
pytest -m smoke             # smoke tests only
pytest -m negative          # negative tests only
pytest --headed             # watch the browser
pytest --browser firefox    # run in Firefox
pytest -n 4                 # run 4 tests at the same time
```

**3. Open the Allure report** (needs the [Allure command-line tool](https://allurereport.org/docs/install/))

```bash
allure serve allure-results
```

## Author

**Zahid Nawaz** — Senior Software Quality Assurance Engineer
[LinkedIn](https://linkedin.com/in/forzahid1)
