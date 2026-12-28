from decimal import Decimal
from pydantic import BaseModel
from typing import Optional

# Monthly Spending Response
class MonthlySpendingResponse(BaseModel):
    """
    Schema for returning monthly spending data in responses.
    """
    user_id: int
    month: int
    year: int
    total_spent: Decimal
    expense_count: int
    
# Remaining Budget Response
class RemainingBudgetResponse(BaseModel):
    """
    Schema for returning remaining budget data in responses.
    """
    user_id: int
    month: int
    year: int
    total_budget: Decimal
    total_spent: Decimal
    remaining_budget: Decimal
    
# Top Spending Category
class TopCategoryResponse(BaseModel):
    """
    Schema for returning top spending category data in responses.
    """
    user_id: int
    month: int
    year: int
    category_id: Optional[int]
    category_name: str
    total_spent: Decimal
    
# Budget Status Response
class BudgetStatusResponse(BaseModel):
    """
    Schema for returning budget status data in responses.
    """
    user_id: int
    month: int
    year: int
    total_budget: Decimal
    total_spent: Decimal
    remaining_budget: Decimal
    is_exceeded: bool
    
# Budget Utilization Response
class BudgetUtilizationResponse(BaseModel):
    """
    Schema for returning budget utilization data in responses.
    """
    user_id: int
    month: int
    year: int
    total_budget: Decimal
    total_spent: Decimal
    utilization_percentage: Decimal