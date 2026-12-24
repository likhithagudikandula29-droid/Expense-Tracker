from expense_manager import add_expense
while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Total Expenses")
    print("6. Category Summary")
    print("7. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        print("View Expenses - Coming Soon")
    elif choice == "3":
        print("Search Expense - Coming Soon")
    elif choice == "4":
        print("Delete Expense - Coming Soon")
    elif choice == "5":
        print("Total Expenses - Coming Soon")
    elif choice == "6":
        print("Category Summary - Coming Soon")
    elif choice == "7":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!")
