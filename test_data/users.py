"""Test users and data for saucedemo.com.

These are the public demo accounts shown on the saucedemo.com login page.
They are not real credentials.
"""

import os

PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")

STANDARD_USER = os.getenv("SAUCE_USERNAME", "standard_user")
LOCKED_OUT_USER = "locked_out_user"
PROBLEM_USER = "problem_user"

CHECKOUT_INFO = {
    "first_name": "Test",
    "last_name": "User",
    "postal_code": "54000",
}

PRODUCTS = {
    "backpack": "Sauce Labs Backpack",
    "bike_light": "Sauce Labs Bike Light",
    "bolt_tshirt": "Sauce Labs Bolt T-Shirt",
}
