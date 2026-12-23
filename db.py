
import sqlite3

def connect_db():
    conn = sqlite3.connect("expenses.db")
    return conn

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        category TEXT,
        description TEXT,
        amount INTEGER
    )
    """)

    conn.commit()
    conn.close()

create_table()
print("Database created successfully!")

def add_expense(date, category, description, amount):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses (date, category, description, amount)
    VALUES (?, ?, ?, ?)
    """, (date, category, description, amount))

    conn.commit()
    conn.close()

def get_all():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    conn.close()
    return rows

def totals_by_category():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows

def import_csv(path):
    import csv

    count = 0

    try:
        with open(path, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    amount = int(row["amount"])

                    if not all(row[key] for key in
                               ["date", "category", "description"]):
                        continue

                    add_expense(
                        row["date"],
                        row["category"],
                        row["description"],
                        amount
                    )
                    count += 1

                except (ValueError, KeyError, TypeError):
                    continue

        print(count, "expenses imported successfully!")

    except FileNotFoundError:
        print("Error: CSV file not found!")
