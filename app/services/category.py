from fastapi import HTTPException
from app.config.db_session import SessionDep
from app.dtos.auth import JWTToken
from app.dtos.category import CategoryCreate, CategoryUpdate
from app.models.category import Category
from sqlmodel import select

def get_category_by_id(db: SessionDep, id: int, user: JWTToken | None = None):
    statement = select(Category).where(Category.id == id)
    if user is not None:
        statement = statement.where(Category.user_id == user.id)
    result = db.execute(statement).scalars().first()
    return result

def get_user_categories(db: SessionDep, user: JWTToken):
    statement = select(Category).where(Category.user_id == user.id)
    results = db.execute(statement).scalars().all()
    return results

def get_all_categories(db: SessionDep):
    statement = select(Category)
    results = db.execute(statement).scalars().all()
    return results

def create_category(db: SessionDep, category: CategoryCreate, user: JWTToken):
    # Check if category name already exists for this user
    existing_category = db.execute(
        select(Category).where(
            Category.name == category.name,
            Category.user_id == user.id
        )
    ).scalars().first()
    
    if existing_category:
        raise HTTPException(status_code=400, detail="Category with this name already exists")
    
    db_category = Category(
        name=category.name,
        icon=category.icon,
        color=category.color,
        user_id=user.id
    )
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def update_category(db: SessionDep, id: int, category: CategoryUpdate, user: JWTToken):
    db_category = get_category_by_id(db, id, user)
    if not db_category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Check if name is being updated and if it conflicts with existing category
    if category.name and category.name != db_category.name:
        existing_category = db.execute(
            select(Category).where(
                Category.name == category.name,
                Category.user_id == user.id,
                Category.id != id
            )
        ).scalars().first()
        
        if existing_category:
            raise HTTPException(status_code=400, detail="Category with this name already exists")
    
    # Update only provided fields
    update_data = category.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_category, key, value)
    
    db.commit()
    db.refresh(db_category)
    return db_category

def delete_category(db: SessionDep, id: int, user: JWTToken):
    db_category = get_category_by_id(db, id, user)
    if not db_category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    db.delete(db_category)
    db.commit()
    return {"message": "Category deleted successfully"}
