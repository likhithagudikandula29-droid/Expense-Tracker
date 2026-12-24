from storage import load_expenses,save_expenses
from datetime import date
def add_expense():
    expenses = load_expenses()
    expense_id = max(
        [expense["id"] for expense in expenses],
        default=0
    ) + 1
    category = input("Enter category: ")
    description = input("Enter description: ")
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return
    expense = {
        "id": expense_id,
        "date": str(date.today()),
        "category": category,
        "description": description,
        "amount": amount
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Expense added successfully!")