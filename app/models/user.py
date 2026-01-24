from datetime import datetime
from typing import Optional
from pydantic import EmailStr, model_validator
from sqlmodel import SQLModel, Field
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
    email: EmailStr = Field(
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


class UserCreate(UserBase):
    password: str = Field(min_length=8)
    password_confirm: str = Field(min_length=8)

    @model_validator(mode='after')
    def check_passwords_match(self):
        if self.password != self.password_confirm:
            raise ValueError('Passwords do not match')
        return self

class UserRead(UserBase):
    id: int
    is_active: bool
    role: str