from datetime import datetime
from enum import Enum
from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship
from sqlalchemy import Column, String, Integer, ForeignKey, DateTime, Enum as SAEnum

class AccountType(str, Enum):
    PERSONAL = "personal"
    SHARED = "shared"

class Account(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(sa_column=Column(String(100), nullable=False))
    type: AccountType = Field(sa_column=Column(SAEnum(AccountType, name="account_type", create_type=True), nullable=False))
    owner_id: int = Field(sa_column=Column(Integer, ForeignKey("user.id"), nullable=False))
    currency: str = Field(sa_column=Column(String(3), nullable=False))
    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True), nullable=False))
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True), nullable=False))
    deleted_at: Optional[datetime] = Field(sa_column=Column(DateTime(timezone=True), nullable=True))
    
    # Relationships
    expenses: List["Expense"] = Relationship(back_populates="account")