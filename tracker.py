import json, os

# ```python
class Expense:
    def __init__(self, category, amount):
        self.category = category.strip().lower()
        self.amount = float(amount)

    def to_dict(self):
        return {"category": self.category, "amount": self.amount}

    @classmethod
    def from_dict(cls, data):
        return cls(data["category"], data["amount"])

    def __repr__(self):
        return f"Expense(category={self.category!r}, amount={self.amount:.2f})"

#```

FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE) as f:
            return [Expense.from_dict(item) for item in json.load(f)]
    except json.JSONDecodeError:
        print(f"Warning: {FILE} is corrupted, starting with an empty list.")
        return []


def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump([e.to_dict() for e in expenses], f, indent=2)

def add_expense(expenses, category, amount):
    expenses.append(Expense(category, amount))
    return expenses

def total_by_category(expenses):
    totals = {}
    for e in expenses:
        category = e.category.strip().lower()
        totals[category] = totals.get(category, 0) + e.amount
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
        total = sum(expense.amount for expense in expenses)
        print(f"{len(expenses)} expenses, total {total:.2f}")
        print(total_by_category(expenses))

if __name__ == "__main__":
    main()
