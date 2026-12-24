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

def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("\n========== EXPENSE HISTORY ==========")
    print(f"{'ID':<5}{'DATE':<15}{'CATEGORY':<15}{'DESCRIPTION':<18}{'AMOUNT':<10}")
    print("-" * 65)

    for expense in expenses:
        print(f"{expense['id']:<5}{expense['date']:<15}{expense['category']:<15}{expense['description']:<18}{expense['amount']:<10}")

    print("=" * 65)

def search_expenses():
    expenses=load_expenses()
    if not expenses:
        print("No expenses found")
        return
    search_category=input("Enter category to search: ")
    found=False
    for expense in expenses:
        if expense['category'].lower()== search_category.lower():
            print("\nExpense Found")
            print("-----------------------------")
            print("ID           :",expense["id"])
            print("Date         :",expense["date"])
            print("Category     :",expense["category"])
            print("Description  :",expense["description"])
            print("Amount       :",expense["amount"])
            found=True
    if not found:
        print("No express found in this category.")

def delete_expense():
    expenses=load_expenses()
    if not expenses:
        print("No expenses found!")
        return
    expense_id=input("Enter expenses ID to delete:")
    found=False
    for expense in expenses:
        if str(expense["id"])==expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Exprense deleted sucessfully")
            found=True
            break
    if not found:
        print("Expense ID not found!")


from storage import load_expenses

def total_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\n========== TOTAL EXPENSES ==========")
    print(f"Total Number of Expenses: {len(expenses)}")
    print(f"Total Money Spent: Rs.{total:.2f}")
    print("====================================")


def category_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\n========== CATEGORY SUMMARY ==========")

    for category, amount in summary.items():
        print(f"{category:<15}: Rs.{amount:.2f}")

    print("=" * 40)
