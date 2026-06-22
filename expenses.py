from database import add_expense, get_all_expenses, get_by_category, get_summary
from datetime import date


def add(amount, category, description, payment, expense_date = None):
    if expense_date is None:
        expense_date = str(date.today())
    add_expense(amount, category, description, expense_date, payment)
    print(f"\nAdded: ₹ {amount} for {category} on {expense_date}")
    
    
def view_all():
    rows = get_all_expenses()
    if not rows:
        print("\nNo expenses found.")
        return
    
    print(f"\n{'ID':<5} {'Date':<12} {'Category':<15} {'Description':<25} {'Amount':>8} {'Payment':<10}")
    print("-" * 78)
    
    for row in rows:
        id, amount, category, description, date, payment = row
        print(f"{id:<5} {date:<12} {category:<15} {description:<25} ₹{amount:>7.2f} {payment:<10}")
    
    print("-" * 63)
    total = sum(row[1] for row in rows)
    print(f"{'Total':>40} ₹{total:>7.2f}")

def view_by_category(category):
    rows = get_by_category(category)
    if not rows:
        print(f"\nNo expenses found for category: {category}")
        return

    print(f"\nExpenses for: {category}")
    print(f"\n{'ID':<5} {'Date':<12} {'Description':<25} {'Amount':>8} {'Payment':<10}")
    print("-" * 63)

    for row in rows:
        id, amount, category, description, date, payment = row
        print(f"{id:<5} {date:<12} {description:<25} ₹{amount:>7.2f} {payment:<10}")

    print("-" * 63)
    total = sum(row[1] for row in rows)
    print(f"{'Total':>40} ₹{total:>7.2f}")
    
def summary():
    rows = get_summary()
    if not rows:
        print("\nNo expenses yet.")
        return
    all_expenses = get_all_expenses()
    grand_total = sum(row[1] for row in all_expenses)
    
    print("\n" + "=" * 40)
    print("         EXPENSE SUMMARY")
    print("=" * 40)
    
    for category, total in rows:
        pct = (total/ grand_total) * 100
        bar = "█" * int(pct/5)
        print(f"{category:<15} ₹{total:>8.2f}  {bar} {pct:.1f}%")

    print("-" * 40)
    print(f"{'TOTAL':<15} ₹{grand_total:>8.2f}")
    print("=" * 40)  
        