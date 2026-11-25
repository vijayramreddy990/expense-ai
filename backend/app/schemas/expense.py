from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
from datetime import date,datetime
from typing import Optional

class ExpenseCreate(BaseModel):
    """
    Schema for creating a new expense.
    """
    user_id: int
    # category_id: int | None = None
    category_id: Optional[int] = None
    amount: Decimal = Field(gt=0)
    description: str = Field(max_length=500)
    expense_date: date
    
class ExpenseUpdate(BaseModel):
    """
    Schema for updating an existing expense.
    """
    category_id: Optional[int] = None
    amount: Decimal = Field(gt=0)
    description: str = Field(max_length=500)
    expense_date: date
    
class ExpenseResponse(BaseModel):
    """
    Schema for returning expense data in responses.
    """
    id: int
    user_id: int
    category_id: Optional[int] = None
    amount: Decimal
    description: str
    expense_date: date
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)