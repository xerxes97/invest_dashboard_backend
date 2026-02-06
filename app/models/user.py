from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.sql import func

class UserBase(SQLModel):
    name: str = Field(
        sa_column=Column(String(100), nullable=False)
    )
    last_name: Optional[str] = Field(
        default=None,
        sa_column=Column(String(100), nullable=True)
    )
    email: str = Field(
        sa_column=Column(String(255), nullable=False, unique=True, index=True)
    )
    alias: Optional[str] = Field(
        default=None,
        sa_column=Column(String(50), nullable=True, unique=True)
    )

class User(UserBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    is_active: bool = Field(
        default=False,
        sa_column=Column(Boolean, nullable=False, server_default="false")
    )
    password: str = Field(
        sa_column=Column(String(255), nullable=False)
    )
    role: str = Field(
        default="user",
        sa_column=Column(String(50), nullable=False, server_default="user")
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
    
    # Relationships
    categories: List["Category"] = Relationship(back_populates="user")
    created_expenses: List["Expense"] = Relationship(back_populates="created_by")
