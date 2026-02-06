from datetime import datetime, date
from decimal import Decimal
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship, Index
from sqlalchemy import Column, String, DateTime, ForeignKey, Integer, Numeric, Date
from sqlalchemy.sql import func

class ExpenseBase(SQLModel):
    amount: Decimal = Field(
        sa_column=Column(Numeric(10, 2), nullable=False)
    )
    description: str = Field(
        sa_column=Column(String(255), nullable=False)
    )
    date: date = Field(
        sa_column=Column(Date, nullable=False)
    )
    account_id: int = Field(
        sa_column=Column(Integer, ForeignKey("account.id"), nullable=False),
        foreign_key="account.id"
    )
    ghost_user_id: Optional[int] = Field(
        default=None,
        sa_column=Column(Integer, ForeignKey("ghost_user.id"), nullable=True),
        foreign_key="ghost_user.id"
    )
    category_id: int = Field(
        sa_column=Column(Integer, ForeignKey("category.id"), nullable=False),
        foreign_key="category.id"
    )
    created_by_id: int = Field(
        sa_column=Column(Integer, ForeignKey("user.id"), nullable=False),
        foreign_key="user.id"
    )

class Expense(ExpenseBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    
    created_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            nullable=False,
            server_default=func.now()
        )
    )
    updated_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            nullable=False,
            server_default=func.now(),
            onupdate=func.now()
        )
    )
    deleted_at: Optional[datetime] = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True)
    )
    
    # Relationships
    account: "Account" = Relationship(back_populates="expenses")
    ghost_user: Optional["GhostUser"] = Relationship(back_populates="expenses")
    category: "Category" = Relationship(back_populates="expenses")
    created_by: "User" = Relationship(back_populates="created_expenses")
    
    # Indexes for performance
    __table_args__ = (
        Index('idx_expense_profile', 'created_by_id'),
        Index('idx_expense_account', 'account_id'),
        Index('idx_expense_date', 'date'),
        Index('idx_expense_account_date', 'account_id', 'date'),
        Index('idx_expense_profile_date', 'created_by_id', 'date'),
    )