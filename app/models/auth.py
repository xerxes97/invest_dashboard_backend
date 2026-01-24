from pydantic import EmailStr, BaseModel
from .user import UserRead

class Login(BaseModel):
    email: EmailStr
    password: str

class LoggedInUser(BaseModel):
    access_token: str
    user: UserRead | None = None