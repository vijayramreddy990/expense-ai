from pydantic import BaseModel, Field, ConfigDict

# CATEGORY CREATE
class CategoryCreate(BaseModel):
    """
    Schema for creating a new category.
    """
    name: str = Field(..., min_length=3, max_length=255)
    user_id: int
    
    
# CATEGORY UPDATE
class CategoryUpdate(BaseModel):
    """
    Schema for updating an existing category.
    """
    name: str = Field(..., min_length=3, max_length=255)
    
# CATEGORY RESPONSE
class CategoryResponse(BaseModel):
    """
    Schema for returning category data in responses.
    """
    id: int
    name: str
    user_id: int
    
    model_config = ConfigDict(from_attributes=True)