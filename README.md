# Design and Implementation of Ordering and Payment System


## Project Overview

This project is a Python-based Command-Line Interface (CLI)
application designed for a self-service Malatang restaurant
in Berlin, Germany.

The system manages customer orders, food selection,
weight-based pricing, payments, customer pagers,
invoice generation and sales reports.

The application uses Object-Oriented Programming (OOP)
and file handling without requiring a graphical user
interface or an external database.

## Key Features

- Seven food menu options
- Four spice levels for selected dishes
- Automatic price calculation (€3 per 100 grams)
- Automatic order and customer ID generation
- Cash and simulated card payments
- Automatic cash change calculation
- Management of 30 customer pagers
- Pager ringing and food collection confirmation
- Customer invoice generation in TXT format
- Transaction storage in CSV format
- Transaction history
- Daily, weekly and monthly income reports
- Berlin local time zone (Europe/Berlin)
- Back and cancellation functionality
- Uppercase and lowercase command input
- Input validation and exception handling
- Automated testing

## Food Menu

| No. | Menu | Spice Selection |
|-----|------|-----------------|
| 1 | Spicy Beef Bone Soup | Yes |
| 2 | Tom Yum Soup | Yes |
| 3 | Mala Salad | Yes |
| 4 | Regular Beef Bone Soup | No |
| 5 | Tomato Soup | No |
| 6 | Mushroom Soup | No |
| 7 | Chicken Soup | No |

### Spice Levels

1. Light spicy
2. Medium spicy
3. High spicy
4. Extra extra spicy

## Technologies and Python Concepts

- Python 3
- Command-Line Interface (CLI)
- Classes and objects
- Attributes and methods
- Encapsulation, getters and setters
- Functions
- Loops and conditional statements
- Exception handling
- File handling and data persistence
- Modules and packages
- Decimal-based financial calculations
- Comments and docstrings

### Python Libraries

- csv
- datetime
- decimal
- zoneinfo

## Project Structure

```text
Malatang_Restaurant/
├── config.py
├── models.py
├── main.py
├── test_system.py
├── README.md
└── sample_data/
    ├── sample_transactions.csv
    └── sample_invoice.txt
```

### File Descriptions

| File | Description |
|------|-------------|
| config.py | Menu, spice levels, constants and price calculation |
| models.py | Order, Customer, Payment and Pager classes |
| main.py | Main application, ordering, payments and reports |
| test_system.py | Automated tests for core system functions |
| README.md | Project documentation and execution instructions |
| sample_transactions.csv | Example transaction records |
| sample_invoice.txt | Example customer invoice |

### Why Modular Programming Is Used

The application is divided into three main Python modules
(config.py, models.py and main.py) to separate configuration,
object-oriented classes and application operations.

This modular structure provides several advantages:

- Readability: Smaller files are easier to understand.
- Maintainability: Individual modules can be updated independently.
- Reusability: Functions and classes can be imported and reused.
- Testing: Individual components can be tested independently.
- Organization: Each module has a clear responsibility.

The test_system.py file is kept separate to perform automated
testing without starting the interactive application.

## Installation and Execution

### Requirements

- Python 3.9 or later
- Command Prompt, Terminal or GitHub Codespaces

The application mainly uses Python standard libraries.

If time zone data is unavailable, install it using:

```bash
python -m pip install tzdata
```

### Running the Application

Download or clone the GitHub repository.

Open a terminal inside the project directory and run:

```bash
python main.py
```

On systems where Python is accessed using python3, run:

```bash
python3 main.py
```

## Main Menu

```text
=============================================
    MALATANG RESTAURANT ORDERING SYSTEM
              Berlin, Germany
=============================================

1. Create New Order
2. View Food Menu
3. View Ringing Cards
4. Ring Customer Pager
5. Transaction History
6. Daily Income Report
7. Weekly Income Report
8. Monthly Income Report
0. Exit
```

## Example Usage

1. Select option 1 to create a new order.
2. Enter the food weight in grams.
3. Select a food menu item.
4. Select a spice level if applicable.
5. Enter an available pager number.
6. Review and confirm the order.
7. Select cash or card payment.
8. Complete the payment.
9. Choose whether to generate a customer invoice.
10. Ring the customer's pager when the food is ready.
11. Confirm food collection.

### Example Price Calculation

```text
Food weight: 600 grams
Price per 100 grams: EUR 3.00
Total amount: EUR 18.00

Cash received: EUR 20.00
Change: EUR 2.00
```

### Navigation Commands

| Command | Function |
|---------|----------|
| B or b | Go back where available |
| C or c | Cancel the current order |
| Y or y | Confirm |
| N or n | Decline where available |
| 0 | Exit from the main menu |

## File Handling and Data Storage

Completed transactions are automatically saved in:

```text
pager_transactions.csv
```

The file contains order IDs, customer IDs, pager numbers,
food selections, spice levels, food weights, payment
amounts, payment methods and transaction dates.

The system retrieves these records to display transaction
history and calculate daily, weekly and monthly income.

Customer invoices are displayed in the terminal and saved
as text files when requested.

Example:

```text
Invoice_ORD001.txt
```

Transaction dates and invoice timestamps use the
Europe/Berlin time zone.

Generated transaction and invoice files are stored in the
current working directory when running the application.

## Sample Data

The sample_data folder contains example files for
demonstration and testing purposes:

- sample_transactions.csv
- sample_invoice.txt

These are separate examples of the files generated
by the application.

The application does not automatically load or update
the files inside the sample_data folder.

## Testing

Automated tests are included in test_system.py.

The tests cover:

- Food price calculation
- Customer pager identification
- Payment and change calculation
- Pager assignment
- Pager ringing
- Food collection confirmation

To execute the tests:

```bash
python test_system.py
```

Expected output:

```text
All tests passed successfully.
```

Manual testing can also be performed using valid and
invalid inputs to evaluate the system's functionality
and exception handling.

## Limitations

- The application operates through a terminal only.
- Card payments and pager ringing are simulated.
- Transaction records are stored in CSV files.
- Pager statuses are maintained during the running session.
- No external database or physical printer is connected.

## Future Improvements

- Database integration
- Restaurant table and seating management
- Customer loyalty programme
- Food inventory management
- Employee and shift management
- Integration with physical pager and payment devices
- Physical receipt printer integration

## Academic Information

University: GISMA University of Applied Sciences

Programme: BSc Computer Science

Module: B100 - Introduction to Computer Programming
with Python

Project: Design and Implementation of Ordering
and Payment System

Author: Shine Moe Aung
