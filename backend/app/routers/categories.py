from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.category import Category
from app.models.user import User
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse

router=APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

# CREATE CATEGORY /categories/
@router.post("/", response_model=CategoryResponse, status_code=201)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.id == category.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check duplicate category
    existing_category = db.query(Category).filter(Category.user_id == category.user_id, Category.name == category.name).first()
    if existing_category:
        raise HTTPException(status_code=409, detail="Category with this name already exists for the user")

    # Create the category
    db_category = Category(**category.model_dump())
    try:
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Error creating category")
    return db_category

# GET ALL CATEGORIES /categories/
@router.get("/", response_model=list[CategoryResponse])
def get_categories(user_id: int,db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    categories = db.query(Category).filter(Category.user_id == user_id).all()
    if not categories:
        raise HTTPException(status_code=404, detail="No categories found for the user")
    return categories

# GET CATEGORY BY ID /categories/{category_id}
@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(category_id: int,user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    category = db.query(Category).filter(Category.id == category_id, Category.user_id == user_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

# UPDATE CATEGORY /categories/{category_id}
@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(category_id: int, user_id: int, category_update: CategoryUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    category = db.query(Category).filter(Category.id == category_id, Category.user_id == user_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Check for duplicate category name
    existing_category = db.query(Category).filter(Category.user_id == user_id, Category.name == category_update.name, Category.id != category_id).first()
    if existing_category:   
        raise HTTPException(status_code=409, detail="Category with this name already exists for the user")

    # Update the category
    category.name = category_update.name

    try:
        db.commit()
        db.refresh(category)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Error updating category")
    return category

# DELETE CATEGORY /categories/{category_id}
@router.delete("/{category_id}")
def delete_category(category_id: int, user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    category = db.query(Category).filter(Category.id == category_id, Category.user_id == user_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # PREVENT DELETION IF CATEGORY IS BEING USED
    if category.expenses or category.budgets:
        raise HTTPException(status_code=409, detail="Cannot delete category that is being used by expenses")

    db.delete(category)
    db.commit()

    return {'detail': "Category deleted successfully"}
