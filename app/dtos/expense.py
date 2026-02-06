from datetime import datetime, date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel


class ExpenseBase(BaseModel):
    amount: Decimal
    description: str
    date: date
    account_id: int
    ghost_user_id: Optional[int] = None
    category_id: int
    created_by_id: int

class ExpenseCreate(ExpenseBase):
    amount: Decimal
    description: str
    date: date
    account_id: int
    ghost_user_id: Optional[int] = None
    category_id: int

class ExpenseRead(ExpenseBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]

class ExpenseUpdate(BaseModel):
    amount: Optional[Decimal] = None
    description: Optional[str] = None
    date: Optional[date] = None
    account_id: Optional[int] = None
    ghost_user_id: Optional[int] = None
    category_id: Optional[int] = None
