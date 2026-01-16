import tkinter as tk
from tkinter import messagebox
import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "budget_data.csv")

class BudgetApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Finance Manager")
        self.root.geometry("400x500")

        self.income = 0.0
        self.expenses = {}
        self.load_data()

        # --- UI ELEMENTS ---
        tk.Label(root, text="Income:", font=('Arial', 10, 'bold')).pack(pady=5)
        self.income_entry = tk.Entry(root)
        self.income_entry.pack()
        tk.Button(root, text="Set/Add Income", command=self.add_income).pack(pady=5)

        tk.Frame(root, height=2, bd=1, relief="sunken").pack(fill="x", padx=5, pady=10)

        tk.Label(root, text="Expense Name:").pack()
        self.exp_name_entry = tk.Entry(root)
        self.exp_name_entry.pack()

        tk.Label(root, text="Amount:").pack()
        self.exp_amt_entry = tk.Entry(root)
        self.exp_amt_entry.pack()

        tk.Button(root, text="Add Expense", command=self.add_expense, bg="#ffcccb").pack(pady=10)

        self.display_area = tk.Text(root, height=10, width=40)
        self.display_area.pack(pady=10)

        self.update_display()

    def add_income(self):
        try:
            val = float(self.income_entry.get())
            self.income += val
            self.save_data()
            self.update_display()
            self.income_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number for income")

    def add_expense(self):
        name = self.exp_name_entry.get()
        try:
            amt = float(self.exp_amt_entry.get())
            if name:
                self.expenses[name] = self.expenses.get(name, 0) + amt
                self.save_data()
                self.update_display()
                self.exp_name_entry.delete(0, tk.END)
                self.exp_amt_entry.delete(0, tk.END)
            else:
                messagebox.showwarning("Warning", "Expense name cannot be empty")
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number for expense")

    def update_display(self):
        self.display_area.delete('1.0', tk.END)
        total_exp = sum(self.expenses.values())
        balance = self.income - total_exp
        
        self.display_area.insert(tk.END, f"Total Income: ${self.income:.2f}\n")
        self.display_area.insert(tk.END, f"Total Expenses: ${total_exp:.2f}\n")
        self.display_area.insert(tk.END, f"Current Balance: ${balance:.2f}\n")
        self.display_area.insert(tk.END, "-"*30 + "\n")
        for item, price in self.expenses.items():
            self.display_area.insert(tk.END, f"{item}: ${price:.2f}\n")

    def save_data(self):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["INCOME", self.income])
            for name, amount in self.expenses.items():
                writer.writerow(["EXPENSE", name, amount])

    def load_data(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, mode='r') as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] == "INCOME":
                        self.income = float(row[1])
                    elif row[0] == "EXPENSE":
                        self.expenses[row[1]] = float(row[2])

if __name__ == "__main__":
    root = tk.Tk()
    app = BudgetApp(root)
    root.mainloop()