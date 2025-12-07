from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

# Base class for all our models
Base = declarative_base()

# CATEGORY MODEL
# (A category can have many budgets)

class Category(Base):
    __tablename__ = "categories"

    # Primary key
    id = Column(Integer, primary_key=True)

    # Category name (example: Food, Rent, Transport)
    name = Column(String, nullable=False, unique=True)

    # Relationship → category has many budgets
    budgets = relationship("Budget", back_populates="category")




# BUDGET MODEL
# (Each budget belongs to one category)
# (A budget can have many expenses)


class Budget(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True)

    # Foreign key → link to category
    category_id = Column(Integer, ForeignKey("categories.id"))

    # Money allocated for that category
    amount = Column(Integer, nullable=False)

    # Relationship to Category
    category = relationship("Category", back_populates="budgets")

    # Relationship → budget has many expenses
    expenses = relationship("Expense", back_populates="budget")




# EXPENSE MODEL
# (Each expense belongs to one budget)


class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)

    # Foreign key → link to budget
    budget_id = Column(Integer, ForeignKey("budgets.id"))

    # Expense name (example: Pizza, Fuel, Airtime)
    title = Column(String, nullable=False)

    # Cost of the expense
    cost = Column(Integer, nullable=False)

    # Relationship to Budget
    budget = relationship("Budget", back_populates="expenses")
