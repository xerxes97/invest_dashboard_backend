from pydantic import EmailStr, BaseModel
from .user import UserRead

class Login(BaseModel):
    email: EmailStr
    password: str

class LoggedInUser(BaseModel):
    access_token: str
    user: UserRead | None = None

class JWTToken(BaseModel):
    id: str
    email: str
    is_active: bool
    role: str