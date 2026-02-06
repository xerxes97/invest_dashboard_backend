from fastapi import APIRouter, Depends
from app.middleware.jwt_validator import get_current_user
from app.services.category import (
    get_category_by_id, 
    get_user_categories, 
    get_all_categories,
    create_category, 
    update_category, 
    delete_category
)
from app.config.db_session import SessionDep
from app.dtos.category import CategoryCreate, CategoryUpdate, CategoryRead

category_router = APIRouter(prefix="/category", tags=["category"])

@category_router.get("/all")
async def get_all_categories_endpoint(db: SessionDep, current_user = Depends(get_current_user)) -> list[CategoryRead]:
    return get_all_categories(db)

@category_router.get("/my")
async def get_user_categories_endpoint(db: SessionDep, current_user = Depends(get_current_user)) -> list[CategoryRead]:
    return get_user_categories(db, current_user)

@category_router.get("/{id}")
async def get_category_by_id_endpoint(db: SessionDep, id: int, current_user = Depends(get_current_user)) -> CategoryRead:
    category = get_category_by_id(db, id, current_user)
    if not category:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@category_router.post("/")
async def create_category_endpoint(db: SessionDep, category: CategoryCreate, current_user = Depends(get_current_user)) -> CategoryRead:
    return create_category(db, category, current_user)

@category_router.put("/{id}")
async def update_category_endpoint(db: SessionDep, id: int, category: CategoryUpdate, current_user = Depends(get_current_user)) -> CategoryRead:
    return update_category(db, id, category, current_user)

@category_router.delete("/{id}")
async def delete_category_endpoint(db: SessionDep, id: int, current_user = Depends(get_current_user)):
    return delete_category(db, id, current_user)
