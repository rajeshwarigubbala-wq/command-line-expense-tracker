
import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"


def add_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD format.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    amount_text = input("Enter amount: ").strip()

    try:
        amount = float(amount_text)
        if amount <= 0:
            print("Amount must be greater than zero!")
            return
    except ValueError:
        print("Please enter a valid amount!")
        return

    note = input("Enter note: ").strip()

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(["Date", "Category", "Amount", "Note"])

        writer.writerow([date, category, amount, note])

    print("Expense added successfully!")


def monthly_summary():
    print("\n--- Monthly Expense Summary ---")

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month! Use YYYY-MM format.")
        return

    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    total = 0
    categories = defaultdict(float)
    largest_expense = None

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            if expense["Date"].startswith(month):
                amount = float(expense["Amount"])
                total += amount

                category = expense["Category"]
                categories[category] += amount

                if largest_expense is None or amount > largest_expense["Amount"]:
                    largest_expense = {
                        "Amount": amount,
                        "Category": category,
                        "Note": expense["Note"]
                    }

    print("\nMonth:", month)
    print("Total spent: Rs.", round(total, 2))

    print("\nCategory-wise spending:")
    if categories:
        for category, amount in categories.items():
            print(category, ": Rs.", round(amount, 2))
    else:
        print("No expenses found for this month.")

    if largest_expense:
        print("\nLargest expense:")
        print("Category:", largest_expense["Category"])
        print("Amount: Rs.", largest_expense["Amount"])
        print("Note:", largest_expense["Note"])


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. Monthly Summary")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            monthly_summary()
        elif choice == "3":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
