import csv

def load_expenses(path):
    with open(path, "r") as file:
        reader = csv.DictReader(file)
        return list(reader)

def total_spent(expenses):
    total = 0
    for item in expenses:
        total += int(item["amount"])
    return total

def totals_by_category(expenses):
    totals = {}
    for item in expenses:
        category = item["category"]
        amount = int(item["amount"])
        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount
    return totals

def biggest_expense(expenses):
    biggest = expenses[0]
    for item in expenses:
        if int(item["amount"]) > int(biggest["amount"]):
            biggest = item
    return biggest

def main():
    expenses = load_expenses("expenses.csv")

    while True:
        print("\n1. Total Expenses")
        print("2. Category-wise Expenses")
        print("3. Biggest Expense")
        print("4. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Total:", total_spent(expenses))
        elif choice == "2":
            print("Category Totals:", totals_by_category(expenses))
        elif choice == "3":
            print("Biggest Expense:", biggest_expense(expenses))
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
