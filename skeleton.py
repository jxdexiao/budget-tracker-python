import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "budget_data.csv")

def save_data(income, expenses):
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["INCOME", income])
        for name, amount in expenses.items():
            writer.writerow(["EXPENSE", name, amount])
    print("--- Data Auto-Saved ---")

def load_data():
    income = 0
    expenses = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == "INCOME":
                    income = float(row[1])
                elif row[0] == "EXPENSE":
                    expenses[row[1]] = float(row[2])
    return income, expenses

income, expenses = load_data()

while True:
    print("\n--- PERSONAL FINANCE MANAGER ---")
    print(f"File Location: {FILE_NAME}")
    print("1: Add Expense | 2: Track Expenses | 3: Check Balance | 4: Add Income | 5: Exit")
    
    ch = input("Enter choice: ")

    if ch == '5' or ch == 'q':
        break
    
    elif ch == '1':
        name = input("Name of Expense: ")
        try:
            amount = float(input("Amount: "))
            expenses[name] = expenses.get(name, 0) + amount
            save_data(income, expenses)
        except ValueError:
            print("Invalid input!")

    elif ch == '2':
        print("\n--- EXPENSES ---")
        if not expenses:
            print("No expenses recorded.")
        for name, amount in expenses.items():
            print(f"{name}: {amount:.2f}")
        print(f"Total Spent: {sum(expenses.values()):.2f}")

    elif ch == '3':
        print(f"Current Balance: {income - sum(expenses.values()):.2f}")

    elif ch == '4':
        try:
            income += float(input("Enter income: "))
            save_data(income, expenses)
        except ValueError:
            print("Invalid input!")