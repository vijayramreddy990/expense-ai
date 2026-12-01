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

# GET EXPENSE BY ID /expenses/10
@router.get("/{expense_id}", response_model=ExpenseResponse)
def get_expense(expense_id: int, user_id: int,db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == user_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense

# Update Expense
@router.put("/{expense_id}", response_model=ExpenseResponse)
def update_expense(expense_id: int, updated_data: ExpenseUpdate, user_id:int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == user_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    for key, value in updated_data.model_dump().items():
        setattr(expense, key, value)
    
    db.commit()
    db.refresh(expense)
    return expense

# DELETE Method
@router.delete("/{expense_id}")
def delete_expense(expense_id: int, user_id: int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id, Expense.user_id == user_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    db.delete(expense)
    db.commit()
    return {"detail": "Expense deleted successfully"}