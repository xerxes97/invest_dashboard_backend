from fastapi import APIRouter, Response, Depends
from app.core.constants import SESSION_COOKIE_NAME
from app.services.auth import register_user, login_user, logout_user
from app.config.db_session import SessionDep
from app.dtos.user import UserRead, UserCreate
from app.dtos.auth import Login
from app.middleware.jwt_validator import get_current_user

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.post("/register", response_model=UserRead)
def register(db: SessionDep, user: UserCreate):
    return register_user(db, user)

@auth_router.post("/login", response_model=UserRead)
def login(db: SessionDep, user_login: Login, response: Response):
    user_login_data = login_user(db, user_login)
    response.set_cookie(key=SESSION_COOKIE_NAME, value=user_login_data.access_token, httponly=True)
    return user_login_data.user

@auth_router.post("/logout")
def logout(db: SessionDep, response: Response, current_user = Depends(get_current_user)):
    logout_user(db, current_user)
    response.delete_cookie(key=SESSION_COOKIE_NAME)
    return {"detail": "Logged out successfully"}