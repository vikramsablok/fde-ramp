import csv
from collections import defaultdict
from pathlib import Path

rows = []
csv_path = Path(__file__).with_name("expenses.csv")
if not csv_path.is_file():
    csv_path = csv_path.with_name("expenses_new.csv")

with csv_path.open(newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["amount"] = float(row["amount"])
        rows.append(row)

# TODO 1: print how many rows there are
print(len(rows))
# TODO 2: print the total of all amounts (hint: sum(...))
print(sum(row["amount"] for row in rows))
# TODO 3: total per category
#        hint: totals = defaultdict(float); loop and add
totals = defaultdict(float)
for row in rows:
    totals[row["category"]] += row["amount"]
for category, total in totals.items():
    print(category, total)
# TODO 4: print the single largest expense (hint: max(rows, key=...))
largest = max(rows, key=lambda row: row["amount"])
print("largest:", largest)
# ```
# Run it with:
# ```bash
# python3 summarise.py    # Windows: py summarise.py
# ```
