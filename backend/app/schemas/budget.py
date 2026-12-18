from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

# Schema for creating a budget
class BudgetCreate(BaseModel):
    """
    Schema for creating a new budget.
    """
    user_id: int
    category_id: int | None = None
    amount: Decimal = Field(gt=0)
    month: int = Field(ge=1, le=12)
    year: int = Field(ge=1947, le=2200)
    
    
# Schema for updating a budget
class BudgetUpdate(BaseModel):
    """
    Schema for updating an existing budget.
    """
    amount: Decimal = Field(gt=0)
    
# Schema for returning a budget
class BudgetResponse(BaseModel):
    """
    Schema for returning a budget.
    """
    id: int
    user_id: int
    category_id: int | None
    amount: Decimal
    month: int
    year: int

    model_config = ConfigDict(from_attributes=True)