#20
"""Automated testing for the restaurant system."""

from decimal import Decimal
from models import Order, Customer, Payment, Pager

# Test order pricing.

test_order = Order(
    "TEST001", "Chicken Soup", "Not applicable", 600
)

assert test_order.calculate_total() == Decimal("18.00")


# Test customer identification.

test_customer = Customer("TEST001", 5)

assert test_customer.get_pager_number() == 5


# Test payment and change.

test_payment = Payment(18)

test_payment.set_method("Cash")
test_payment.set_received(20)

assert test_payment.calculate_change() == Decimal("2.00")


# Test pager assignment and food collection.

test_pager = Pager(5)

test_pager.assign("TEST001")

assert test_pager.get_status() == "Assigned"

test_pager.ring()

assert test_pager.get_status() == "Ringing"

test_pager.complete_order()

assert test_pager.get_status() == "Available"

print("All tests passed successfully.")