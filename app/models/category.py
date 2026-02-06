from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, String, DateTime, ForeignKey, Integer
from sqlalchemy.sql import func

class CategoryBase(SQLModel):
    name: str = Field(
        sa_column=Column(String(100), nullable=False)
    )
    icon: str = Field(
        sa_column=Column(String(50), nullable=False)
    )
    color: str = Field(
        sa_column=Column(String(7), nullable=False)  # Hex color format #RRGGBB
    )

class Category(CategoryBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(
        default=None,
        sa_column=Column(Integer, ForeignKey("user.id"), nullable=True),
        foreign_key="user.id"
    )
    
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
    
    # Relationship to User model
    user: Optional["User"] = Relationship(back_populates="categories")
    expenses: List["Expense"] = Relationship(back_populates="category")