from fastapi import ApiRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from decimal import Decimal

from app.database import get_db
from app.models.user import User
from app.models.expense import Expense

from app.schemas.analytics import (MonthlySpendingResponse)

router = ApiRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

# GET MONTHLY SPENDING /analytics/monthly-spending/
@router.get("/monthly-spending/", response_model=MonthlySpendingResponse)
def get_monthly_spending(user_id: int, month: int, year: int, db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    # Check if the month and year are valid
    if month < 1 or month > 12:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid month. Must be between 1 and 12.")
    
    if year < 2000 or year > 2100:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid year. Must be between 2000 and 2100.")

    # Calculate total spending and expense count for the specified month and year
    result = db.query(func.coalesce(func.sum(Expense.amount), 0), func.count(Expense.id)).filter(
        Expense.user_id == user_id,
        extract('month', Expense.expense_date) == month,
        extract('year', Expense.expense_date) == year
    ).first()

    expense_count = result[1] if result[1] is not None else 0

    return MonthlySpendingResponse(
        user_id=user_id,
        month=month,
        year=year,
        total_spent=Decimal(result[0]),
        expense_count=expense_count
    )