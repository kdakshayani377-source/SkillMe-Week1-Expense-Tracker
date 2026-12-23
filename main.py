import argparse
import db

parser = argparse.ArgumentParser(description="Expense Tracker")

parser.add_argument("--show", action="store_true")
parser.add_argument("--totals", action="store_true")

args = parser.parse_args()

try:
    if args.show:
        for expense in db.get_all():
            print(expense)

    elif args.totals:
        for category, total in db.totals_by_category():
            print(category, ":", total)

    else:
        print("Please choose --show or --totals")

except Exception as e:
    print("Error:", e)
