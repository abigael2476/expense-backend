"""
Seed database with typical Kenyan household budget data.
Run with: pipenv run python seed.py
"""
from database import SessionLocal, engine
from models import Base, Category, Budget, Expense

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Clear existing data
db.query(Expense).delete()
db.query(Budget).delete()
db.query(Category).delete()
db.commit()

# Categories for a typical Kenyan household
categories_data = [
    "Rent & Housing",
    "Groceries & Food",
    "Transport",
    "Utilities",
    "Entertainment",
    "Healthcare",
    "Savings",
]

categories = {}
for name in categories_data:
    cat = Category(name=name)
    db.add(cat)
    db.commit()
    db.refresh(cat)
    categories[name] = cat

# Monthly budgets (typical middle-class Kenyan - ~KSh 80,000/month)
budgets_data = [
    ("Rent & Housing", 25000),
    ("Groceries & Food", 15000),
    ("Transport", 8000),
    ("Utilities", 7000),
    ("Entertainment", 5000),
    ("Healthcare", 3000),
    ("Savings", 10000),
]

budgets = {}
for cat_name, amount in budgets_data:
    budget = Budget(category_id=categories[cat_name].id, amount=amount)
    db.add(budget)
    db.commit()
    db.refresh(budget)
    budgets[cat_name] = budget

# Sample expenses (realistic Kenyan expenses)
expenses_data = [
    ("Rent & Housing", "Monthly Rent - Kilimani", 25000),
    ("Groceries & Food", "Naivas Weekly Shopping", 3500),
    ("Groceries & Food", "Mama Mboga Vegetables", 800),
    ("Groceries & Food", "Butchery - Nyama", 1200),
    ("Groceries & Food", "Carrefour Groceries", 2800),
    ("Transport", "Matatu to Work (Monthly)", 3000),
    ("Transport", "Uber Weekend Trip", 850),
    ("Transport", "Fuel Top-up", 2500),
    ("Utilities", "KPLC Electricity", 2500),
    ("Utilities", "Nairobi Water", 800),
    ("Utilities", "Safaricom Fibre", 3500),
    ("Entertainment", "Netflix Subscription", 1100),
    ("Entertainment", "Dinner at Java", 1800),
    ("Entertainment", "Movie Night - IMAX", 1200),
    ("Healthcare", "NHIF Contribution", 1700),
    ("Healthcare", "Pharmacy - Dawa", 650),
    ("Savings", "M-Shwari Deposit", 5000),
    ("Savings", "SACCO Contribution", 3000),
]

for cat_name, title, cost in expenses_data:
    expense = Expense(
        budget_id=budgets[cat_name].id,
        title=title,
        cost=cost
    )
    db.add(expense)

db.commit()
db.close()

print("Database seeded with Kenyan budget data!")
print(f"Categories: {len(categories_data)}")
print(f"Budgets: {len(budgets_data)}")
print(f"Expenses: {len(expenses_data)}")
