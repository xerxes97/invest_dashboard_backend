from fastapi import HTTPException
from app.config.db_session import SessionDep
from app.dtos.auth import JWTToken
from app.dtos.expense import ExpenseCreate, ExpenseUpdate
from app.models.expense import Expense
from sqlmodel import select
from app.models.account import Account
from app.models.ghost_user import GhostUser
from app.models.category import Category

def get_expense_by_id(db: SessionDep, id: int, user: JWTToken | None = None):
    statement = select(Expense).where(Expense.id == id)
    if user is not None:
        statement = statement.where(Expense.created_by_id == user.id)
    result = db.execute(statement).scalars().first()
    return result

def get_user_expenses(db: SessionDep, user: JWTToken):
    statement = select(Expense).where(Expense.created_by_id == user.id)
    results = db.execute(statement).scalars().all()
    return results

def get_expenses_by_account(db: SessionDep, account_id: int, user: JWTToken):
    statement = select(Expense).where(
        Expense.account_id == account_id,
        Expense.created_by_id == user.id
    )
    results = db.execute(statement).scalars().all()
    return results

def get_expenses_by_category(db: SessionDep, category_id: int, user: JWTToken):
    statement = select(Expense).where(
        Expense.category_id == category_id,
        Expense.created_by_id == user.id
    )
    results = db.execute(statement).scalars().all()
    return results

def create_expense(db: SessionDep, expense: ExpenseCreate, user: JWTToken):
    # Verify user has access to the account
    account = db.execute(
        select(Account).where(
            Account.id == expense.account_id,
            Account.owner_id == user.id
        )
    ).scalars().first()
    
    if not account:
        raise HTTPException(status_code=403, detail="Access denied to this account")
    
    # Verify category exists and belongs to user
    category = db.execute(
        select(Category).where(
            Category.id == expense.category_id,
            Category.user_id == user.id
        )
    ).scalars().first()
    
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Verify ghost user if provided
    if expense.ghost_user_id:
        ghost_user = db.execute(
            select(GhostUser).where(
                GhostUser.id == expense.ghost_user_id,
                GhostUser.user_id == user.id
            )
        ).scalars().first()
        
        if not ghost_user:
            raise HTTPException(status_code=404, detail="Ghost user not found")
    
    db_expense = Expense(
        amount=expense.amount,
        description=expense.description,
        date=expense.date,
        account_id=expense.account_id,
        ghost_user_id=expense.ghost_user_id,
        category_id=expense.category_id,
        created_by_id=user.id
    )
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense

def update_expense(db: SessionDep, id: int, expense: ExpenseUpdate, user: JWTToken):
    db_expense = get_expense_by_id(db, id, user)
    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    # Verify account access if being updated
    if expense.account_id and expense.account_id != db_expense.account_id:
        account = db.execute(
            select(Account).where(
                Account.id == expense.account_id,
                Account.owner_id == user.id
            )
        ).scalars().first()
        
        if not account:
            raise HTTPException(status_code=403, detail="Access denied to this account")
    
    # Verify category if being updated
    if expense.category_id and expense.category_id != db_expense.category_id:
        category = db.execute(
            select(Category).where(
                Category.id == expense.category_id,
                Category.user_id == user.id
            )
        ).scalars().first()
        
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
    
    # Verify ghost user if being updated
    if expense.ghost_user_id is not None and expense.ghost_user_id != db_expense.ghost_user_id:
        if expense.ghost_user_id:
            ghost_user = db.execute(
                select(GhostUser).where(
                    GhostUser.id == expense.ghost_user_id,
                    GhostUser.user_id == user.id
                )
            ).scalars().first()
            
            if not ghost_user:
                raise HTTPException(status_code=404, detail="Ghost user not found")
    
    # Update only provided fields
    update_data = expense.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_expense, key, value)
    
    db.commit()
    db.refresh(db_expense)
    return db_expense

def delete_expense(db: SessionDep, id: int, user: JWTToken):
    db_expense = get_expense_by_id(db, id, user)
    if not db_expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    
    db.delete(db_expense)
    db.commit()
    return {"message": "Expense deleted successfully"}
