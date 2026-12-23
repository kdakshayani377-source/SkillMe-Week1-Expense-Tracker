import json

def export_json(expenses, path="report.json"):
    data = []

    for expense in expenses:
        data.append({
            "date": expense.date,
            "category": expense.category,
            "description": expense.description,
            "amount": expense.amount
        })

    with open(path, "w") as file:
        json.dump(data, file, indent=4)

    print("JSON report exported successfully!")
