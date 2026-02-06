from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class CategoryBase(BaseModel):
    name: str
    icon: str
    color: str
    user_id: Optional[int] = None

class CategoryCreate(CategoryBase):
    name: str
    icon: str
    color: str

class CategoryRead(CategoryBase):
    id: int
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    icon: Optional[str] = None
    color: Optional[str] = None
