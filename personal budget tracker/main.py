# Beginning of the code for the app
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

root = tk.Tk()
root.title("Personal Budget Tracker")
root.geometry("1000x1000")
root.configure(bg = "white")

title_label = tk.Label(root, text= "Personal Budget Tracker", font = ("Arial", 26, "bold"), bg = "white", fg = "black")
title_label.pack(pady = 10)

# Main dashboard that displays the income, expenses, and money remaining
dashboard_frame = tk.Frame(root, bg = "white")
dashboard_frame.pack(pady = 5)

income_label = tk.Label(dashboard_frame, text = "Income: $0", font = ("Arial", 16), bg = "forest green", fg = "black", width = 20, height = 2)
income_label.grid(row = 0, column = 0, padx = 10)

expense_label = tk.Label(dashboard_frame,text = "Expenses: $0", font = ("Arial", 16), bg = "red", fg = "black", width = 20, height = 2)
expense_label.grid(row = 0, column = 1, padx = 10)

balance_label = tk.Label(dashboard_frame, text = "Money Remaining: $0", font = ("Arial", 16), bg = "light blue", fg = "black", width = 30, height = 2)
balance_label.grid(row = 0, column = 2, padx = 10)

# Input area where user will add transactions to the corresponding sections
input_frame = tk.LabelFrame(root, text = "Add a Transaction", font = ("Arial", 16), bg = "white", fg = "black", padx = 10, pady = 5)
input_frame.pack(pady = 8, padx = 20, fill = "x")

tk.Label(input_frame, text = "Description:", font = ("Arial", 16), bg = "white", fg = "black").grid(row = 0, column = 0, padx = 10, pady = 10)
description_entry = tk.Entry(input_frame, font = ("Arial", 16), width = 20)
description_entry.grid(row = 0, column = 1, padx = 10, pady = 10)

tk.Label(input_frame, text = "Amount ($):", font = ("Arial", 16), bg = "white", fg = "black").grid(row = 1, column = 0, padx = 10, pady = 10)
amount_entry = tk.Entry(input_frame, font = ("Arial", 16), width = 20)
amount_entry.grid(row = 1, column = 1, padx = 10, pady = 10)

tk.Label(input_frame, text = "Transaction Type:", font = ("Arial", 16), bg = "white", fg = "black").grid(row = 0, column = 2, padx = 10, pady = 10)
type_dropdown = ttk.Combobox(input_frame, values = ["Income", "Expense"], state = "readonly", width = 20)
type_dropdown.grid(row = 0, column = 3, padx = 10)
type_dropdown.set("Income")

tk.Label(input_frame, text = "Category:", font = ("Arial", 16), bg = "white", fg = "black").grid(row = 1, column = 2, padx = 10, pady = 10)
category_dropdown = ttk.Combobox(input_frame, values = ["Job", "Food", "Transportation", "Entertainment", "Utilities", "Saving", "Other"], state = "readonly", width = 20)
category_dropdown.grid(row = 1, column = 3, padx = 10)
category_dropdown.set("Job")

tk.Label(input_frame, text = "Frequency:", font = ("Arial", 16), bg = "white", fg = "black").grid(row = 2, column = 0, padx = 10, pady = 10)
frequency_dropdown = ttk.Combobox(input_frame, values = ["Once", "Daily", "Weekly", "Monthly", "Yearly"], state = "readonly", width = 20)
frequency_dropdown.grid(row = 2, column = 1, padx = 10)
frequency_dropdown.set("Monthly")

# User is able to see the transactions that have been added to the tracker
history_frame = tk.LabelFrame(root, text = "Transaction History", font = ("Arial", 16), bg = "white", fg = "black", padx = 20, pady = 20)
history_frame.pack(pady = 5, padx = 20, fill = "x")

history_list = tk.Listbox(history_frame, font = ("Arial", 14), bg = "white", fg = "black", width = 100, height = 5)
history_list.pack(side = "left", fill = "both", expand = True)

scrollbar = tk.Scrollbar(history_frame)
scrollbar.pack(side = "right", fill = "y")
history_list.config(yscrollcommand = scrollbar.set)
scrollbar.config(command = history_list.yview)

# Visual chart/pie graph of expenses and income
chart_frame = tk.LabelFrame(root, text = "Income vs Expenses Chart", font = ("Arial", 16), bg = "white", fg = "black", padx = 20, pady = 20)
chart_frame.pack(pady = 20, padx = 20, fill = "both", expand = True)
chart_canvas = tk.Canvas(chart_frame, bg = "white", width = 600, height = 250, highlightthickness = 0)
chart_canvas.pack(fill = "both", expand = True)

# User adds transactions into budget tracker and dashboard updates
transactions = []
def add_transaction():
    description = description_entry.get()
    amount = amount_entry.get()
    transaction_type = type_dropdown.get()
    category = category_dropdown.get()
    frequency = frequency_dropdown.get()

    if description == "":
        messagebox.showerror("Error", "Please enter a description.")
        return

    try:
        amount = float(amount)
        if amount <= 0:
            messagebox.showerror("Error", "Please enter a number greater than 0.")
            return
    except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
            return

    transaction = { "description": description, "amount": amount, "type": transaction_type, "category": category, "frequency": frequency }
    transactions.append(transaction)
    save_transactions()
    messagebox.showinfo("Success", "Transaction added successfully!")
    description_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    update_dashboard()
    update_history()

def reset_tracker():
    confirm = messagebox.askyesno("Reset Tracker", "Are you sure you want to delete all transactions?")
    if confirm:
        transactions.clear()
        save_transactions()
        update_dashboard()
        update_history()
        messagebox.showinfo("Success", "All transactions have been deleted.")

def update_dashboard():
    total_income = 0
    total_expenses = 0
    for transaction in transactions:
        if transaction["type"] == "Income":
            total_income += transaction["amount"]
        elif transaction["type"] == "Expense":
            total_expenses += transaction["amount"]
    balance = total_income - total_expenses
    income_label.config(text = f"Income: ${total_income:.2f}")
    expense_label.config(text = f"Expenses: ${total_expenses:.2f}")
    balance_label.config(text = f"Money Remaining: ${balance:.2f}")
    draw_chart(total_income, total_expenses)

def draw_chart(income,expenses):
    chart_canvas.delete("all")
    maximum = max(income, expenses, 1)
    chart_width = 350
    income_width = (income/maximum) * chart_width
    chart_canvas.create_text(70, 35, text = "Income", font = ("Arial", 16), fill = "black")
    chart_canvas.create_rectangle(150, 20, 150 + income_width, 60, fill = "forest green")
    chart_canvas.create_text(210 + income_width, 40, text = f"${income:.2f}", font = ("Arial", 16), fill = "black")
    expense_width = (expenses/maximum) * chart_width
    chart_canvas.create_text(70, 100, text = "Expenses", font = ("Arial", 16), fill = "black")
    chart_canvas.create_rectangle(150, 85, 150 + expense_width, 125, fill = "red")
    chart_canvas.create_text(210 + expense_width, 105, text = f"${expenses:.2f}", font = ("Arial", 16), fill = "black")

def update_history():
    history_list.delete(0, tk.END)
    for transaction in transactions:
        record = (f"{transaction['description']} | " f"${transaction['amount']:.2f} | "f"{transaction['type']} | " f"{transaction['category']} | " f"{transaction['frequency']}")
        history_list.insert(tk.END, record)

def save_transactions():
    with open("budget.txt", "w") as file:
        for transaction in transactions:
            file.write(f"{transaction['description']}|{transaction['amount']}|{transaction['type']}|{transaction['category']}|{transaction['frequency']}\n")

def load_transactions():
    try:
        with open("budget.txt", "r") as file:
            for line in file:
                try:
                    parts = line.strip().split("|")
                    transaction = { "description": parts[0], "amount": float(parts[1]), "type": parts[2], "category": parts[3], "frequency": parts[4] }
                    transactions.append(transaction)
                except (IndexError, ValueError):
                    continue
    except FileNotFoundError:
        return

add_button = tk.Button(input_frame, text = "Add Transaction", font = ("Arial", 14), bg = "navy blue", fg = "black", padx = 15, pady = 8, command = add_transaction)
add_button.grid(row = 2, column = 2, pady = 15)

reset_button = tk.Button(input_frame, text = "Reset Tracker", font = ("Arial", 14), bg = "red", fg = "black", padx = 15, pady = 8, command = reset_tracker)
reset_button.grid(row = 2, column = 3, pady = 15)

load_transactions()
update_dashboard()
update_history()

root.mainloop()