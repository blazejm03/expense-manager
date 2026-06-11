import sqlite3
from models import Expense

DB_NAME = "expenses.db"

def get_conn():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS expenses( 
                amount REAL, 
                category TEXT, 
                date DATE, 
                description TEXT)""")
    conn.commit()
    conn.close()

def add_expense(expense: Expense):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO expenses(amount, category, date, description) values (?, ?, ?, ?)", expense.get_data())
    conn.commit()
    conn.close()

def get_expenses(limit: int):
    if limit < 0:
        limit = 1
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT rowid, amount, category, date, description FROM expenses LIMIT ?", (limit,))
    expenses = cur.fetchall()
    conn.close()
    return expenses


def truncate_table():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses")
    conn.commit()
    conn.close()
    