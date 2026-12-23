import json, os

FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f)

def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses, category, amount):
    expenses.append({"category": category, "amount": float(amount)})
    return expenses

def total_by_category(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals

def main():
    expenses = load_expenses()
    # add_expense(expenses, "restaurant", 21.50)
    # add_expense(expenses, "groceries", 6.00)
    # add_expense(expenses, "restaurant", 10.00)
    # add_expense(expenses, "parking", 525.00)
    # add_expense(expenses, "groceries", 32.75)
    # add_expense(expenses, "groceries", 8.00)
    # add_expense(expenses, "groceries", 13.75)
    # add_expense(expenses, "restaurant", 42.75)
    # add_expense(expenses, "restaurant", 32.00)
    # add_expense(expenses, "groceries", 5.78)
    while True:
        category = input("Category (or 'done' to finish): ").strip()
        if category.lower() == "done":
            break
        if not category:
            print("Category cannot be empty.")
            continue

        raw_amount = input(f"Amount for '{category}': ").strip()
        if raw_amount.lower() == "done":
            break
        add_expense(expenses, category, raw_amount)
        save_expenses(expenses)
        print(f"{len(expenses)} expenses, total {sum(e['amount'] for e in expenses):.2f}")
        print(total_by_category(expenses))

if __name__ == "__main__":
    main()
