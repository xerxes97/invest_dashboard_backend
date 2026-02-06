from fastapi import APIRouter, Depends, Query
from app.middleware.jwt_validator import get_current_user
from app.services.expense import (
    get_expense_by_id, 
    get_user_expenses, 
    get_expenses_by_account,
    get_expenses_by_category,
    create_expense, 
    update_expense, 
    delete_expense
)
from app.config.db_session import SessionDep
from app.dtos.expense import ExpenseCreate, ExpenseUpdate, ExpenseRead
from datetime import date

expense_router = APIRouter(prefix="/expense", tags=["expense"])

@expense_router.get("/my")
async def get_user_expenses_endpoint(db: SessionDep, current_user = Depends(get_current_user)) -> list[ExpenseRead]:
    return get_user_expenses(db, current_user)

@expense_router.get("/account/{account_id}")
async def get_expenses_by_account_endpoint(db: SessionDep, account_id: int, current_user = Depends(get_current_user)) -> list[ExpenseRead]:
    return get_expenses_by_account(db, account_id, current_user)

@expense_router.get("/category/{category_id}")
async def get_expenses_by_category_endpoint(db: SessionDep, category_id: int, current_user = Depends(get_current_user)) -> list[ExpenseRead]:
    return get_expenses_by_category(db, category_id, current_user)

@expense_router.get("/{id}")
async def get_expense_by_id_endpoint(db: SessionDep, id: int, current_user = Depends(get_current_user)) -> ExpenseRead:
    expense = get_expense_by_id(db, id, current_user)
    if not expense:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense

@expense_router.post("/")
async def create_expense_endpoint(db: SessionDep, expense: ExpenseCreate, current_user = Depends(get_current_user)) -> ExpenseRead:
    return create_expense(db, expense, current_user)

@expense_router.put("/{id}")
async def update_expense_endpoint(db: SessionDep, id: int, expense: ExpenseUpdate, current_user = Depends(get_current_user)) -> ExpenseRead:
    return update_expense(db, id, expense, current_user)

@expense_router.delete("/{id}")
async def delete_expense_endpoint(db: SessionDep, id: int, current_user = Depends(get_current_user)):
    return delete_expense(db, id, current_user)
