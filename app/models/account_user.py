from enum import Enum
from sqlmodel import Boolean, Field, SQLModel
from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum as SAEnum
from typing import Optional
from datetime import datetime

class AccountUserType(str, Enum):
    MEMBER = "member"
    ADMIN = "admin"

class AccountUser(SQLModel, table=True):
    account_id: int = Field(
        sa_column=Column(Integer, ForeignKey("account.id"), primary_key=True)
    )
    user_id: int = Field(
        sa_column=Column(Integer, ForeignKey("user.id"), primary_key=True)
    )
    role: AccountUserType = Field(
        sa_column=Column(SAEnum(AccountUserType, name="account_user_type"), nullable=False)
    )
    active: bool = Field(
        default=True,
        sa_column=Column(Boolean, nullable=False, server_default="true")
    )
    joined_at: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    left_at: Optional[datetime] = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True)
    )