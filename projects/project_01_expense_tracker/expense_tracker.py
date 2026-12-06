"""
Project 01 - Expense Tracker (Python + Files)
---------------------------------------------
Saves all your expenses in a local JSON file (expenses.json).
Run: python expense_tracker.py
"""

import json
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"


def load_expenses():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    title = input("Expense name (e.g. Coffee): ").strip()
    category = input("Category (e.g. Food, Travel): ").strip() or "General"
    try:
        amount = float(input("Amount (Rs.): ").strip())
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    expenses.append({
        "title": title,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    })
    save_expenses(expenses)
    print(f"Added: {title} - Rs.{amount:.2f}")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\n--- All Expenses ---")
    total = 0
    for idx, item in enumerate(expenses, start=1):
        print(f"{idx}. [{item['date']}] {item['title']} ({item['category']}) - Rs.{item['amount']:.2f}")
        total += item["amount"]
    print(f"Total Spent: Rs.{total:.2f}")


def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return
    try:
        idx = int(input("Enter number to delete: ")) - 1
        removed = expenses.pop(idx)
        save_expenses(expenses)
        print(f"Deleted: {removed['title']}")
    except (ValueError, IndexError):
        print("Invalid number!")


def main():
    expenses = load_expenses()
    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid choice, try 1-4.")


if __name__ == "__main__":
    main()
