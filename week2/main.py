from tracker import Expense, ExpenseTracker
from storage import load_expenses
from report import export_json

def main():
    tracker = ExpenseTracker()
    tracker.expenses = load_expenses("expenses.csv")

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Show All Expenses")
        print("2. Add New Expense")
        print("3. Search Expense")
        print("4. Export JSON Report")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            tracker.show_expenses()

        elif choice == "2":
            date = input("Enter date: ")
            category = input("Enter category: ")
            description = input("Enter description: ")
            amount = input("Enter amount: ")

            expense = Expense(date, category, description, amount)
            tracker.add_expense(expense)
            print("Expense added successfully!")

        elif choice == "3":
            keyword = input("Enter category or description: ")
            tracker.search_expenses(keyword)

        elif choice == "4":
            export_json(tracker.expenses)

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
