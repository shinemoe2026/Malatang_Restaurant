# Malatang_Restaurant
# Malatang Restaurant Ordering and Payment System

## 1. Project Overview

This project is a Python-based command-line interface (CLI)
application designed for a self-service Malatang restaurant
in Berlin, Germany.

The system manages customer orders, weight-based pricing,
payments, customer pagers, transaction history and
restaurant income reports.

The project applies fundamental Python programming concepts
and Object-Oriented Programming (OOP).

## 2. Project Objectives

- Simplify the restaurant ordering process.
- Calculate food prices automatically.
- Manage customer identification using pager numbers.
- Process cash and simulated card payments.
- Store completed transactions using CSV files.
- Generate daily, weekly and monthly income reports.
- Reduce input errors through validation and navigation.

## 3. System Features

### Food Menu

1. Spicy Beef Bone Soup
2. Tom Yum Soup
3. Mala Salad
4. Regular Beef Bone Soup
5. Tomato Soup
6. Mushroom Soup
7. Chicken Soup

### Spice Levels

The first three menu items support four spice levels:

- Light spicy
- Medium spicy
- High spicy
- Extra extra spicy

### Food Pricing

The restaurant charges EUR 3.00 per 100 grams.

For example, 500 grams of food costs EUR 15.00.

### Payment Management

- Cash payments
- Simulated card payments
- Payment validation
- Automatic change calculation
- Payment receipt display

### Pager Management

- 30 customer pagers
- Customer identification using pager numbers
- Pager assignment after successful payment
- Simulated pager activation
- Food collection confirmation
- Automatic pager availability after food collection

### Order Navigation

- B or b: Go back to the previous step.
- C or c: Cancel the current order.
- Y or y: Confirm an action when requested.
- N or n: Reject a payment approval or indicate that
  food has not been collected.
- 0: Exit the main application.

### Income Reports

- Daily income
- Weekly income
- Monthly income
- Cash income
- Card income
- Total sales revenue
- Number of completed orders

## 4. Project Structure

| File | Description |
|------|-------------|
| config.py | Restaurant constants, menu and pricing |
| models.py | Order, Customer, Payment and Pager classes |
| main.py | Main CLI application and management functions |
| test_system.py | Automated system testing |
| pager_transactions.csv | Automatically generated transaction records |
| README.md | Project documentation |

## 5. Technologies and Programming Concepts

- Python 3
- Command-Line Interface (CLI)
- Object-Oriented Programming (OOP)
- Constructors
- Getter and setter methods
- Lists and dictionaries
- Conditional statements
- For and while loops
- Functions and modules
- Exception handling
- CSV file handling
- Decimal calculations
- Date and time operations

## 6. System Requirements

- Python 3
- Windows Command Prompt or another terminal

The application uses standard Python libraries:

- csv
- datetime
- decimal

No external Python packages are required.

## 7. How to Run the Application

Download or clone this repository.

Open a terminal in the project directory and execute:

```bash
python main.py
```

The main restaurant menu will appear in the terminal.

The application can also be executed using GitHub Codespaces.

## 8. Main Menu

```text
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

## 9. How to Run the Tests

Execute the following command:

```bash
python test_system.py
```

The automated tests verify:

- Order price calculations
- Customer identification
- Payment and change calculations
- Pager assignment
- Pager activation
- Food collection

Expected final output:

```text
All tests passed successfully.
```

## 10. System Limitations

- Card payments are simulated.
- Physical pager activation is simulated.
- Active pager assignments reset when the program restarts.
- The system calculates sales revenue rather than net profit.
- The application does not include a graphical user interface.

## 11. Future Improvements

- Integration with physical pager devices
- Integration with actual payment terminals
- Database integration
- Permanent storage of active pager assignments
- Improved transaction reporting

## 12. Author

- Name: Shine Moe Aung
- University: GISMA University of Applied Sciences
- Programme: BSc Computer Science
- Module: B100 - Introduction to Computer Programming
- Year: 2026

This project was developed for academic purposes.

## 13. Sample Data

The sample_data folder contains fictional restaurant
transaction records and an example customer invoice.

- sample_transactions.csv: Example completed orders
  and payment records.
- sample_invoice.txt: Example customer invoice.

These files demonstrate the application's CSV file
handling and invoice generation functionality. 
