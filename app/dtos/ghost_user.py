from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class GhostUserBase(BaseModel):
    name: str
    user_id: int | None = None

class GhostUserCreate(GhostUserBase):
    name: str

class GhostUserRead(GhostUserBase):
    id: int
    claimed_by: int
    claimed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]