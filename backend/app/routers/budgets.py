from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.budget import Budget
from app.models.user import User
from app.models.category import Category
from app.schemas.budget import BudgetCreate, BudgetUpdate, BudgetResponse

router=APIRouter(
    prefix="/budgets",
    tags=["Budgets"]
)

# CREATE BUDGET /budgets/
@router.post("/", response_model=BudgetResponse, status_code=status.HTTP_201_CREATED)
def create_budget(budget: BudgetCreate, db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.id == budget.user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    # Check if the category exists for the user if category_id is provided
    if budget.category_id is not None:
        category = db.query(Category).filter(Category.id == budget.category_id, Category.user_id == budget.user_id).first()
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found for the user")
        
    # Check for duplicate budget for the same month and year
    existing_budget = db.query(Budget).filter(Budget.user_id == budget.user_id, Budget.category_id == budget.category_id, Budget.month == budget.month, Budget.year == budget.year).first()
    if existing_budget:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Budget for this month and year already exists for the user")
    
    # CREATE a new budget
    new_budget = Budget(
        user_id=budget.user_id,
        category_id=budget.category_id,
        month=budget.month,
        year=budget.year,
        amount=budget.amount
    )
    try:
        db.add(new_budget)
        db.commit()
        db.refresh(new_budget)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Error creating budget")
    return new_budget

# GET ALL BUDGETS FOR A USER /budgets/
@router.get("/", response_model=list[BudgetResponse])
def get_all_budgets(user_id: int, db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    budgets = db.query(Budget).filter(Budget.user_id == user_id).all()
    return budgets

# GET A BUDGET BY ID /budgets/{budget_id}
@router.get("/{budget_id}", response_model=BudgetResponse)
def get_budget_by_id(budget_id: int, user_id: int ,db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Check if the budget exists for the user
    budget = db.query(Budget).filter(Budget.id == budget_id, Budget.user_id == user_id).first()
    if not budget:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found for the user")
    return budget

# Update an existing budget /budgets/{budget_id}
@router.put("/{budget_id}", response_model=BudgetResponse)
def update_budget(budget_id: int, user_id: int, budget_data: BudgetUpdate, db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Check if the budget exists for the user
    budget = db.query(Budget).filter(Budget.id == budget_id, Budget.user_id == user_id).first()
    if not budget:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found for the user")

    # Update the budget
    budget.amount = budget_data.amount
    try:
        db.commit()
        db.refresh(budget)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Error updating budget")
    return budget

# Delete an existing budget
@router.delete("/{budget_id}")
def delete_budget(budget_id: int, user_id: int, db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Check if the budget exists for the user
    budget = db.query(Budget).filter(Budget.id == budget_id, Budget.user_id == user_id).first()
    if not budget:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Budget not found for the user")

    # Delete the budget
    try:
        db.delete(budget)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Error deleting budget")
    return {"message": "Budget deleted successfully"}