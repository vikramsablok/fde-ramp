import sqlite3

con = sqlite3.connect("expenses.db")
con.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY,
        category TEXT,
        amount REAL,
        note TEXT
    )
""")
rows = [
    ("food", 120.50, "groceries"),
    ("travel", 45.00, "taxi"),
    ("food", 32.75, "coffee"),
    ("utilities", 460.32, "du bill"),
    ("groceries", 6.0, "groceries"),
    ("groceries", 32.75, "groceries"),
    ("groceries", 32.75, "groceries"),
    ("restaurant", 42.75, "restaurant"),
    ("restaurant", 32.0, "restaurant"),
    ("groceries", 5.78, "groceries"),
    ("restaurant", 10.0, "restaurant"),
    ("groceries", 12.5, "groceries"),
    ("groceries", 10.0, "groceries"),
]
con.executemany(
    "INSERT INTO expenses (category, amount, note) VALUES (?, ?, ?)", rows
)
con.commit()
# Everything, biggest first
for row in con.execute(
    "SELECT category, amount, note FROM expenses ORDER BY amount DESC"
):
    print(row)
# Only the bigger spends
for row in con.execute(
    "SELECT category, amount FROM expenses WHERE amount > 40 ORDER BY amount DESC"
):
    print(row)
# One category, totalled
total = con.execute(
    "SELECT SUM(amount) FROM expenses WHERE category = ?", ("food",)
).fetchone()[0]
print("food total:", total)   # 153.25

# Three cheapest expenses
print("cheapest 3:")
for row in con.execute(
    "SELECT category, amount, note FROM expenses ORDER BY amount ASC LIMIT 3"
):
    print(row)

