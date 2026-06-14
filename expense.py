"""
Expense Tracker 2.0
-------------------
Features:
1. Add expenses with category
2. View all expenses
3. Search expenses by category
4. Calculate total spent per category
5. Calculate monthly spending
6. Data stored in CSV file
"""

import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
HEADERS = ["Date", "Description", "Amount", "Category"]


# Create CSV file if it doesn't exist
def initialize_file():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)


# Add a new expense
def add_expense():
    description = input("Enter description: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Shopping/etc): ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, description, amount, category])

    print("Expense added successfully!\n")


# View all expenses
def view_expenses():
    print("\n----- All Expenses -----")

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader, None)

        found = False
        for row in reader:
            found = True
            print(
                f"Date: {row[0]} | "
                f"Description: {row[1]} | "
                f"Amount: ₹{row[2]} | "
                f"Category: {row[3]}"
            )

        if not found:
            print("No expenses found.")

    print()


# Search expenses by category
def search_by_category():
    category = input("Enter category to search: ").strip().lower()

    print(f"\nExpenses in '{category}' category:\n")

    found = False

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if row[3].lower() == category:
                found = True
                print(
                    f"Date: {row[0]} | "
                    f"Description: {row[1]} | "
                    f"Amount: ₹{row[2]}"
                )

    if not found:
        print("No matching expenses found.")

    print()


# Calculate total spent per category
def total_per_category():
    totals = {}

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            category = row[3]
            amount = float(row[2])

            totals[category] = totals.get(category, 0) + amount

    print("\n----- Total Spending Per Category -----")

    if not totals:
        print("No expenses found.")
    else:
        for category, total in totals.items():
            print(f"{category}: ₹{total:.2f}")

    print()


# Calculate monthly spending
def monthly_spending():
    month = input("Enter month (YYYY-MM): ")

    total = 0

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if row[0].startswith(month):
                total += float(row[2])

    print(f"\nTotal spending for {month}: ₹{total:.2f}\n")


# Main Menu
def main():
    initialize_file()

    while True:
        print("====== Expense Tracker 2.0 ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search By Category")
        print("4. Total Spending Per Category")
        print("5. Monthly Spending")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_by_category()

        elif choice == "4":
            total_per_category()

        elif choice == "5":
            monthly_spending()

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.\n")


if __name__ == "__main__":
    main()
