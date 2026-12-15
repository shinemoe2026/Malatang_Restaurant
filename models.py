 #7,9,10,12
"""Object-oriented classes for the restaurant system."""

from decimal import Decimal

from config import (
    PRICE_PER_100G,
    MAX_PAGERS,
    menu_names,
    spice_levels,
    calculate_price
)

#7 
class Order:
    """Represent a customer's food order."""

    def __init__(self, order_id, menu_name, spice, weight):
        """Initialize the order attributes."""
        self._order_id = order_id
        self.set_menu_name(menu_name)
        self.set_spice(spice)
        self.set_weight(weight)

    # Getter methods

    def get_order_id(self):
        """Return the order ID."""
        return self._order_id

    def get_menu_name(self):
        """Return the selected menu."""
        return self._menu_name

    def get_spice(self):
        """Return the selected spice level."""
        return self._spice

    def get_weight(self):
        """Return the food weight."""
        return self._weight

    # Setter methods

    def set_menu_name(self, menu_name):
        """Validate and update the menu name."""
        if menu_name not in menu_names:
            raise ValueError("Invalid menu.")

        self._menu_name = menu_name

    def set_spice(self, spice):
        """Validate and update the spice level."""

        # The first three menu items support spice selection.
        if self._menu_name in menu_names[:3]:

            if spice not in spice_levels:
                raise ValueError("Invalid spice level.")

        elif spice != "Not applicable":
            raise ValueError("Spice selection is not required.")

        self._spice = spice

    def set_weight(self, weight):
        """Validate and update the food weight."""
        weight = Decimal(str(weight))

        if not weight.is_finite() or weight <= 0:
            raise ValueError("Weight must be positive.")

        self._weight = weight

    # Operational methods

    def calculate_total(self):
        """Calculate the total food price."""
        return calculate_price(
            self._weight, PRICE_PER_100G
        ).quantize(Decimal("0.01"))

    def display_order(self):
        """Display the customer order."""
        print("\n========== ORDER DETAILS ==========")
        print("Order ID:", self._order_id)
        print("Menu:", self._menu_name)
        print("Spice:", self._spice)
        print("Weight:", self._weight, "g")
        print(f"Total: EUR {self.calculate_total():.2f}")

#9
class Customer:
    """Represent a customer identified by a pager number."""

    def __init__(self, customer_id, pager_number):
        """Initialize the customer information."""
        self._customer_id = customer_id
        self.set_pager_number(pager_number)

    # Getter methods

    def get_customer_id(self):
        """Return the customer ID."""
        return self._customer_id

    def get_pager_number(self):
        """Return the customer's pager number."""
        return self._pager_number

    # Setter method

    def set_pager_number(self, pager_number):
        """Validate and update the pager number."""

        if not isinstance(pager_number, int):
            raise ValueError("Pager number must be an integer.")

        if not 1 <= pager_number <= MAX_PAGERS:
            raise ValueError("Invalid pager number.")

        self._pager_number = pager_number

    # Operational method

    def display_customer(self):
        """Display customer identification."""

        print("Customer ID:", self._customer_id)
        print("Pager number:", self._pager_number)

#10
class Payment:
    """Represent a customer payment."""

    def __init__(self, amount):
        """Initialize the payment information."""
        self.set_amount(amount)
        self._method = None
        self._received = Decimal("0.00")

    # Getter methods

    def get_amount(self):
        """Return the payment amount."""
        return self._amount

    def get_method(self):
        """Return the payment method."""
        return self._method

    def get_received(self):
        """Return the received amount."""
        return self._received

    # Setter methods

    def set_amount(self, amount):
        """Validate and update the payment amount."""
        amount = Decimal(str(amount))

        if not amount.is_finite() or amount <= 0:
            raise ValueError("Invalid payment amount.")

        self._amount = amount

    def set_method(self, method):
        """Validate and update the payment method."""
        if method not in ["Cash", "Card"]:
            raise ValueError("Invalid payment method.")

        self._method = method

    def set_received(self, received):
        """Validate the received amount."""
        received = Decimal(str(received))

        if not received.is_finite() or received < self._amount:
            raise ValueError("Insufficient or invalid payment.")

        self._received = received

    # Operational methods

    def calculate_change(self):
        """Calculate customer change."""
        return self._received - self._amount

    def display_receipt(self):
        """Display the payment receipt."""
        print("\n========== PAYMENT RECEIPT ==========")
        print("Payment method:", self._method)
        print(f"Total: EUR {self._amount:.2f}")
        print(f"Received: EUR {self._received:.2f}")
        print(f"Change: EUR {self.calculate_change():.2f}")

#12
class Pager:
    """Represent a restaurant customer pager."""

    def __init__(self, pager_number):
        """Initialize an available pager."""

        self._pager_number = pager_number
        self._status = "Available"
        self._order_id = None

    # Getter methods

    def get_pager_number(self):
        """Return the pager number."""
        return self._pager_number

    def get_status(self):
        """Return the current pager status."""
        return self._status

    def get_order_id(self):
        """Return the assigned order ID."""
        return self._order_id

    # Setter method

    def set_status(self, status):
        """Validate and update the pager status."""

        if status not in ["Available", "Assigned", "Ringing"]:
            raise ValueError("Invalid pager status.")

        self._status = status

    # Operational methods

    def assign(self, order_id):
        """Assign the pager to a customer order."""

        if self._status != "Available":
            raise ValueError("Pager is already in use.")

        self._order_id = order_id
        self.set_status("Assigned")

    def ring(self):
        """Notify the customer that their food is ready."""

        if self._status not in ["Assigned", "Ringing"]:
            raise ValueError("Pager has no active order.")

        self.set_status("Ringing")

        print("\nRinging pager:", self._pager_number)
        print("Order ID:", self._order_id)
        print("Customer food is ready for collection.")

    def complete_order(self):
        """Release the pager after confirmed food collection."""

        if self._status != "Ringing":
            raise ValueError("Pager must be activated first.")

        self._order_id = None
        self.set_status("Available")

        print("Food collected successfully.")
        print("Pager is available again.")

    def display(self):
        """Display pager information."""

        print(
            f"{self._pager_number:<10}"
            f"{self._status:<15}"
            f"{self._order_id or '-':<12}"
        )

