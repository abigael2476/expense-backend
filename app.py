from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS - allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


#
# Database Dependency
# 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



#       CATEGORY CRUD

@app.post("/categories")
def create_category(name: str, db: Session = Depends(get_db)):
    category = models.Category(name=name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


@app.get("/categories")
def get_categories(db: Session = Depends(get_db)):
    return db.query(models.Category).all()


@app.put("/categories/{id}")
def update_category(id: int, name: str, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    category.name = name
    db.commit()
    db.refresh(category)
    return category


@app.delete("/categories/{id}")
def delete_category(id: int, db: Session = Depends(get_db)):
    category = db.query(models.Category).filter(models.Category.id == id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    db.delete(category)
    db.commit()
    return {"message": "Category deleted"}



#         BUDGET CRUD


@app.post("/budgets")
def create_budget(category_id: int, amount: int, db: Session = Depends(get_db)):
    budget = models.Budget(category_id=category_id, amount=amount)
    db.add(budget)
    db.commit()
    db.refresh(budget)
    return budget


@app.get("/budgets")
def get_budgets(db: Session = Depends(get_db)):
    return db.query(models.Budget).all()


@app.put("/budgets/{id}")
def update_budget(id: int, amount: int, db: Session = Depends(get_db)):
    budget = db.query(models.Budget).filter(models.Budget.id == id).first()
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")

    budget.amount = amount
    db.commit()
    db.refresh(budget)
    return budget


@app.delete("/budgets/{id}")
def delete_budget(id: int, db: Session = Depends(get_db)):
    budget = db.query(models.Budget).filter(models.Budget.id == id).first()
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")

    db.delete(budget)
    db.commit()
    return {"message": "Budget deleted"}



#
#         EXPENSE CRUD
# 

@app.post("/expenses")
def create_expense(budget_id: int, title: str, cost: int, db: Session = Depends(get_db)):
    expense = models.Expense(budget_id=budget_id, title=title, cost=cost)
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense


@app.get("/expenses")
def get_expenses(db: Session = Depends(get_db)):
    return db.query(models.Expense).all()


@app.put("/expenses/{id}")
def update_expense(id: int, title: str, cost: int, db: Session = Depends(get_db)):
    expense = db.query(models.Expense).filter(models.Expense.id == id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    expense.title = title
    expense.cost = cost
    db.commit()
    db.refresh(expense)
    return expense


@app.delete("/expenses/{id}")
def delete_expense(id: int, db: Session = Depends(get_db)):
    expense = db.query(models.Expense).filter(models.Expense.id == id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(expense)
    db.commit()
    return {"message": "Expense deleted"}
