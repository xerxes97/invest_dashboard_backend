from fastapi import APIRouter, Response
from app.models.user import UserCreate
from app.services.auth import register_user, login_user, logout_user
from app.config.db_session import SessionDep
from app.models.user import UserRead
from app.models.auth import Login, LoggedInUser

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.post("/register", response_model=UserRead)
def register(db: SessionDep, user: UserCreate):
    return register_user(db, user)

@auth_router.post("/login", response_model=UserRead)
def login(db: SessionDep, user_login: Login, response: Response):
    user_login_data = login_user(db, user_login)
    response.set_cookie(key="session_token", value=user_login_data.access_token, httponly=True)
    return user_login_data.user

@auth_router.post("/logout")
def logout(db: SessionDep):
    return logout_user(db)