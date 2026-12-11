from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime

# CREATE USER
class UserCreate(BaseModel):
    """
    Schema for creating a new user.
    """
    email: EmailStr

#USER RESPONSE 
class UserResponse(BaseModel):
    """
    Schema for returning user data in responses.
    """
    id: int
    email: EmailStr
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)