import csv
from tracker import Expense

def load_expenses(path):
    expenses = []

    with open(path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                if not row["date"] or not row["category"] or not row["description"]:
                    continue

                amount = int(row["amount"])

                if amount <= 0:
                    continue

                expense = Expense(
                    row["date"],
                    row["category"],
                    row["description"],
                    amount
                )

                expenses.append(expense)

            except (ValueError, TypeError, KeyError):
                continue

    return expenses
