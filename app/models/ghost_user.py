from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Boolean
from sqlmodel import Field, SQLModel, Relationship


class GhostUser(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(sa_column=Column(String(100), nullable=False))
    user_id: int = Field(sa_column=Column(Integer, ForeignKey("user.id"), primary_key=True))
    icon: str = Field(sa_column=Column(String(255), nullable=False))
    visible: bool = Field(
        default=True,
        sa_column=Column(Boolean, nullable=False, server_default="true")
    )
    claimed_by: int = Field(sa_column=Column(Integer, ForeignKey("user.id"), primary_key=True))
    claimed_at: Optional[datetime] = Field(sa_column=Column(DateTime(timezone=True), nullable=True))
    created_at: datetime = Field(sa_column=Column(DateTime(timezone=True), nullable=False))
    updated_at: datetime = Field(sa_column=Column(DateTime(timezone=True), nullable=False))
    deleted_at: Optional[datetime] = Field(sa_column=Column(DateTime(timezone=True), nullable=True))
    
    # Relationships
    expenses: List["Expense"] = Relationship(back_populates="ghost_user")