import database as db
from models import Expense

if __name__ == "__main__":
    db.create_table()
    db.truncate_table()
    expense = Expense(120, "Food", "2026-06-11", "groceries")
    db.add_expense(expense)
    expense = Expense(250, "Clothes", "2026-06-10", "a new suit")
    db.add_expense(expense)
    expense = Expense(500, "Transportation", "2026-06-10", "plane tickets to Rome")
    db.add_expense(expense)
    result = db.get_expenses(20)
    for expense in result:
        print(expense)
