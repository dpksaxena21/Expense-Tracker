import os
import sqlite3

def create_table():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS expenses(
                       id          INTEGER PRIMARY KEY AUTOINCREMENT,
                       amount      REAL,
                       category    TEXT,
                       description TEXT,
                       date        TEXT,
                       payment     TEXT                                           
                   )""")
    
    conn.commit()
    conn.close()
    
def add_expense(amount, category, description, date, payment):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("""
                   INSERT INTO expenses (amount, category, description, date, payment)
                   VALUES(?,?,?,?,?)""", (amount, category, description, date, payment))
    conn.commit()
    conn.close()

def get_all_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    results = cursor.fetchall()
    conn.close()
    return results

def get_by_category(category):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses WHERE category = ?", (category,))
    results = cursor.fetchall()
    conn.close()
    return results

def get_summary():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category ORDER BY SUM(amount) DESC")
    results = cursor.fetchall()
    conn.close()
    return results