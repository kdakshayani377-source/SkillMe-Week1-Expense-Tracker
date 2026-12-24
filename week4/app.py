from flask import Flask, render_template, request, redirect
import db

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def dashboard():
    if request.method == "POST":
        date = request.form["date"]
        category = request.form["category"]
        description = request.form["description"]
        amount = int(request.form["amount"])

        if date and category and description and amount > 0:
            db.add_expense(date, category, description, amount)

        return redirect("/")

    month = request.args.get("month", "")
    expenses = db.get_all()

    if month:
        expenses = [e for e in expenses if e[1].startswith(month)]

    category_totals = {}
    for expense in expenses:
        category_totals[expense[2]] = category_totals.get(expense[2], 0) + expense[4]

    totals = list(category_totals.items())
    total_spent = sum(item[4] for item in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        totals=totals,
        total_spent=total_spent,
        month=month
    )

if __name__ == "__main__":
    app.run(debug=True)
