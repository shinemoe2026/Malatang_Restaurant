# 4, 6, 8, 11, 13, 14, 15, 16, 17, 18
"""Main command-line restaurant application."""

import csv
from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation

from config import (
    PRICE_PER_100G,
    MAX_PAGERS,
    menu_names,
    spice_levels
)

from models import Order, Customer, Payment, Pager


#4
def display_food_menu():
    """Display the available restaurant menu."""

    print("=" * 45)
    print("          MALATANG FOOD MENU")
    print("=" * 45)

    for index in range(len(menu_names)):
        print(f"{index + 1}. {menu_names[index]}")

    print("=" * 45)

#6
def select_menu():
    """Allow the user to select a food item."""

    display_food_menu()

    while True:
        try:
            choice = input(
                f"Select menu (1-{len(menu_names)}) or B/C: "
            ).strip().upper()

            # Handle navigation commands.
            if choice in ["B", "C"]:
                return choice

            choice = int(choice)

            # Validate the menu selection.
            if 1 <= choice <= len(menu_names):
                return choice

            print("Invalid menu selection.")

        except ValueError:
            print("Enter a valid number, B or C.")

#8

def enter_food_weight():
    """Request and validate the customer's food weight."""

    while True:
        try:
            choice = input(
                "Enter food weight (grams) or B/C: "
            ).strip().upper()

            # Handle navigation commands.
            if choice in ["B", "C"]:
                return choice

            weight = int(choice)

            if weight <= 0:
                raise ValueError("Weight must be positive.")

            return Decimal(weight)

        except ValueError as error:
            print("Error:", error)

#11
def process_payment(order):
    """Process cash or simulated card payments."""

    payment = Payment(order.calculate_total())

    print(f"\nAmount to pay: EUR {payment.get_amount():.2f}")

    while True:

        print("\n========== PAYMENT METHOD ==========")
        print("1. Cash")
        print("2. Card")
        print("B. Go back")
        print("C. Cancel order")

        choice = input("Select payment method: ").strip().upper()

        if choice in ["B", "C"]:
            return choice

        try:
            if choice == "1":

                received = input(
                    "Enter cash received or B/C: "
                ).strip().upper()

                # Return to payment method selection.
                if received == "B":
                    continue

                elif received == "C":
                    return "C"

                payment.set_received(Decimal(received))
                payment.set_method("Cash")
                break

            elif choice == "2":

                confirmation = input(
                    "Payment approved (Y/N) or B/C: "
                ).strip().upper()

                if confirmation == "B":
                    continue

                elif confirmation == "C":
                    return "C"

                elif confirmation == "Y":
                    payment.set_received(payment.get_amount())
                    payment.set_method("Card")
                    break

                else:
                    print("Payment not approved.")

            else:
                print("Invalid payment method.")

        except (ValueError, InvalidOperation) as error:
            print("Payment error:", error)

    payment.display_receipt()

    return payment

#13
# Create all available restaurant pagers.

pagers = []

for number in range(1, MAX_PAGERS + 1):
    pagers.append(Pager(number))


def find_pager(pager_number):
    """Find a pager using its number."""

    for pager in pagers:
        if pager.get_pager_number() == pager_number:
            return pager

    return None


def select_pager():
    """Request an available pager number."""

    while True:
        try:
            choice = input(
                "Enter customer pager number or B/C: "
            ).strip().upper()

            # Handle navigation commands.
            if choice in ["B", "C"]:
                return choice

            number = int(choice)
            pager = find_pager(number)

            if pager is None:
                print("Invalid pager number.")

            elif pager.get_status() != "Available":
                print("Pager is already in use.")

            else:
                return pager

        except ValueError:
            print("Enter a valid pager number, B or C.")


def display_pagers():
    """Display restaurant pager numbers and statuses."""

    print("\n========== PAGER STATUS ==========")

    print(
        f"{'PAGER':<10}"
        f"{'STATUS':<15}"
        f"{'ORDER ID':<12}"
    )

    print("-" * 37)

    for pager in pagers:
        pager.display()


def ring_customer_pager():
    """Ring a pager and confirm food collection."""

    try:
        choice = input(
            "Enter pager number to ring or B/C: "
        ).strip().upper()

        if choice in ["B", "C"]:
            return

        number = int(choice)
        pager = find_pager(number)

        if pager is None:
            print("Pager not found.")
            return

        pager.ring()

        confirmation = input(
            "Food collected (Y/N): "
        ).strip().upper()

        if confirmation == "Y":
            pager.complete_order()

        else:
            print("Waiting for customer collection.")

    except ValueError as error:
        print("Error:", error)

#14
TRANSACTION_FILE = "pager_transactions.csv"

FIELD_NAMES = [
    "order_id",
    "customer_id",
    "pager_number",
    "menu",
    "spice",
    "weight",
    "amount",
    "payment_method",
    "date"
]


def load_transactions():
    """Read transaction records from the CSV file."""

    try:
        with open(TRANSACTION_FILE, "r",
                  encoding="utf-8") as file:

            return list(csv.DictReader(file))

    except FileNotFoundError:
        return []


def save_transaction(record):
    """Append a completed transaction to the CSV file."""

    with open(TRANSACTION_FILE, "a+",
              newline="", encoding="utf-8") as file:

        # Check whether the file is empty.
        file.seek(0)
        empty = file.read(1) == ""

        writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)

        if empty:
            writer.writeheader()

        writer.writerow(record)

#15
def display_transactions():
    """Display recorded customer transactions."""

    transactions = load_transactions()

    print("\n========== TRANSACTION HISTORY ==========")

    if not transactions:
        print("No transactions found.")

    for record in transactions:

        print(
            record["order_id"],
            "Pager:", record["pager_number"],
            record["menu"],
            "EUR", record["amount"],
            record["payment_method"]
        )

def income_report(period):
    """Calculate daily, weekly or monthly sales revenue."""

    today = datetime.now().date()

    total = Decimal("0.00")
    cash_income = Decimal("0.00")
    card_income = Decimal("0.00")
    count = 0

    # Determine the beginning of the reporting period.
    if period == "Daily":
        start_date = today

    elif period == "Weekly":
        start_date = today - timedelta(days=today.weekday())

    elif period == "Monthly":
        start_date = today.replace(day=1)

    else:
        raise ValueError("Invalid report period.")

    # Read completed transactions.
    for record in load_transactions():

        transaction_date = datetime.fromisoformat(
            record["date"]
        ).date()

        if start_date <= transaction_date <= today:

            amount = Decimal(record["amount"])

            total += amount
            count += 1

            if record["payment_method"] == "Cash":
                cash_income += amount

            elif record["payment_method"] == "Card":
                card_income += amount

    # Display the income report.
    print("\n" + "=" * 45)
    print(f"          {period.upper()} INCOME REPORT")
    print("=" * 45)

    print("From:", start_date)
    print("To:", today)
    print("Total orders:", count)
    print(f"Cash income: EUR {cash_income:.2f}")
    print(f"Card income: EUR {card_income:.2f}")
    print(f"Total income: EUR {total:.2f}")

    print("=" * 45)


def daily_sales_report():
    """Display today's income."""
    income_report("Daily")


def weekly_sales_report():
    """Display the current week's income."""
    income_report("Weekly")


def monthly_sales_report():
    """Display the current month's income."""
    income_report("Monthly")

#16
def select_spice(selected_menu):
    """Request a spice level when required."""

    # Menus 4 to 7 do not require spice selection.
    if selected_menu > 3:
        return "Not applicable"

    print("\n========== SPICE LEVELS ==========")

    for index in range(len(spice_levels)):
        print(f"{index + 1}. {spice_levels[index]}")

    while True:
        try:
            choice = input(
                "Select spice level (1-4) or B/C: "
            ).strip().upper()

            # Handle navigation commands.
            if choice in ["B", "C"]:
                return choice

            choice = int(choice)

            if 1 <= choice <= len(spice_levels):
                return spice_levels[choice - 1]

            print("Invalid spice level.")

        except ValueError:
            print("Enter a valid number, B or C.")

#17
def create_new_order():
    """Create an order with back and cancel functionality."""

    # Check pager availability.
    if not any(
        pager.get_status() == "Available" for pager in pagers
    ):
        print("No pagers available.")
        return

    print("\n========== CREATE NEW ORDER ==========")
    print("B - Go back")
    print("C - Cancel order")

    # Generate order and customer IDs.
    number = len(load_transactions()) + 1

    order_id = f"ORD{number:03d}"
    customer_id = f"C{number:03d}"

    # Start from the first ordering step.
    step = 1

    while True:

        # Step 1: Enter food weight.
        if step == 1:

            weight = enter_food_weight()

            if weight in ["B", "C"]:
                print("Order cancelled.")
                return

            step = 2

        # Step 2: Select food menu.
        elif step == 2:

            selected_menu = select_menu()

            if selected_menu == "B":
                step = 1
                continue

            elif selected_menu == "C":
                print("Order cancelled.")
                return

            menu_name = menu_names[selected_menu - 1]

            # Skip spice selection for regular soups.
            if selected_menu <= 3:
                step = 3

            else:
                spice = "Not applicable"
                step = 4

        # Step 3: Select spice level.
        elif step == 3:

            spice = select_spice(selected_menu)

            if spice == "B":
                step = 2
                continue

            elif spice == "C":
                print("Order cancelled.")
                return

            step = 4

        # Step 4: Select customer pager.
        elif step == 4:

            pager = select_pager()

            if pager == "B":

                if selected_menu <= 3:
                    step = 3

                else:
                    step = 2

                continue

            elif pager == "C":
                print("Order cancelled.")
                return

            step = 5

        # Step 5: Review and confirm the order.
        elif step == 5:

            order = Order(
                order_id,
                menu_name,
                spice,
                weight
            )

            customer = Customer(
                customer_id,
                pager.get_pager_number()
            )

            order.display_order()
            customer.display_customer()

            print("\n========== CONFIRM ORDER ==========")
            print("Y. Confirm and proceed to payment")
            print("B. Go back")
            print("C. Cancel order")

            choice = input(
                "Enter your choice: "
            ).strip().upper()

            if choice == "Y":
                step = 6

            elif choice == "B":
                step = 4

            elif choice == "C":
                print("Order cancelled.")
                return

            else:
                print("Invalid choice.")

        # Step 6: Process payment.
        elif step == 6:

            payment = process_payment(order)

            if payment == "B":
                step = 5
                continue

            elif payment == "C":
                print("Order cancelled.")
                return

            # Payment completed successfully.
            break

    # Save the completed transaction.
    record = {
        "order_id": order.get_order_id(),
        "customer_id": customer.get_customer_id(),
        "pager_number": customer.get_pager_number(),
        "menu": order.get_menu_name(),
        "spice": order.get_spice(),
        "weight": str(order.get_weight()),
        "amount": str(payment.get_amount()),
        "payment_method": payment.get_method(),
        "date": datetime.now().isoformat()
    }

    save_transaction(record)

    # Assign the pager after successful payment.
    pager.assign(order_id)

    print("\n" + "=" * 45)
    print("          ORDER COMPLETED SUCCESSFULLY")
    print("=" * 45)

    print("Order ID:", order_id)
    print("Pager number:", pager.get_pager_number())
    print("Payment method:", payment.get_method())
    print(f"Amount paid: EUR {payment.get_amount():.2f}")

    print("=" * 45)

#18
def main():
    """Run the restaurant ordering and payment system."""

    while True:

        print("\n" + "=" * 48)
        print("     MALATANG RESTAURANT ORDERING SYSTEM")
        print("                Berlin, Germany")
        print("=" * 48)

        print("1. Create New Order")
        print("2. View Food Menu")
        print("3. View Ringing Cards")
        print("4. Ring Customer Pager")
        print("5. Transaction History")
        print("6. Daily Income Report")
        print("7. Weekly Income Report")
        print("8. Monthly Income Report")
        print("0. Exit")

        print("=" * 48)

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                create_new_order()

            elif choice == "2":
                display_food_menu()

            elif choice == "3":
                display_pagers()

            elif choice == "4":
                ring_customer_pager()

            elif choice == "5":
                display_transactions()

            elif choice == "6":
                daily_sales_report()

            elif choice == "7":
                weekly_sales_report()

            elif choice == "8":
                monthly_sales_report()

            elif choice == "0":
                print("Thank you. Program closed.")
                break

            else:
                print("Invalid choice. Try again.")

        except (ValueError, InvalidOperation, OSError) as error:
            print("Error:", error)

if __name__ == "__main__":
    main()