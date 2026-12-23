class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = int(amount)

    def __str__(self):
        return f"{self.date} | {self.category} | {self.description} | Rs.{self.amount}"


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def show_expenses(self):
        for expense in self.expenses:
            print(expense)

    def search_expenses(self, keyword):
        found = False

        for expense in self.expenses:
            if (keyword.lower() in expense.category.lower()
                or keyword.lower() in expense.description.lower()):
                print(expense)
                found = True

        if not found:
            print("No matching expenses found!")
