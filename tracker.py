import json, os

FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE) as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Warning: {FILE} is corrupted, starting with an empty list.")
        return []


def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses, category, amount):
    expenses.append({"category": category, "amount": float(amount)})
    return expenses

def total_by_category(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"].strip().lower()] = totals.get(e["category"].strip().lower(), 0) + e["amount"]
    return totals
def parse_amount(raw):
    try:
        amount = float(raw)
    except ValueError:
        return None
    if amount <= 0:
        return None
    return amount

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
        amount = parse_amount(raw_amount)
        if amount is None:
            print("Invalid amount. Please enter a positive number.")
            continue
        add_expense(expenses, category, amount)
        save_expenses(expenses)
        print(f"{len(expenses)} expenses, total {sum(e['amount'] for e in expenses):.2f}")
        print(total_by_category(expenses))

if __name__ == "__main__":
    main()
