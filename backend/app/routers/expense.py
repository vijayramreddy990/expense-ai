from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate, ExpenseUpdate, ExpenseResponse

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)

# CREATE EXPENSE /expenses/
@router.post("/", response_model=ExpenseResponse)
def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):
    db_expense = Expense(**expense.model_dump())
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

# GET ALL EXPENSES /expenses/
@router.get("/", response_model=list[ExpenseResponse])
def get_expenses(user_id: int, db: Session = Depends(get_db)):
    # /expenses/?user_id=1
    expenses = db.query(Expense).filter(Expense.user_id == user_id).all()
    return expenses